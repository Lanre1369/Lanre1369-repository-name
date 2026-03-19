import { describe, test, expect, vi, beforeEach } from "vitest";
import { renderHook, act } from "@testing-library/react";
import { useAuth } from "@/hooks/use-auth";

const mockPush = vi.fn();

vi.mock("next/navigation", () => ({
  useRouter: () => ({ push: mockPush }),
}));

const mockSignIn = vi.fn();
const mockSignUp = vi.fn();
vi.mock("@/actions", () => ({
  signIn: (...args: unknown[]) => mockSignIn(...args),
  signUp: (...args: unknown[]) => mockSignUp(...args),
}));

const mockGetAnonWorkData = vi.fn();
const mockClearAnonWork = vi.fn();
vi.mock("@/lib/anon-work-tracker", () => ({
  getAnonWorkData: () => mockGetAnonWorkData(),
  clearAnonWork: () => mockClearAnonWork(),
}));

const mockGetProjects = vi.fn();
vi.mock("@/actions/get-projects", () => ({
  getProjects: () => mockGetProjects(),
}));

const mockCreateProject = vi.fn();
vi.mock("@/actions/create-project", () => ({
  createProject: (...args: unknown[]) => mockCreateProject(...args),
}));

const anonWork = {
  messages: [{ role: "user", content: "make a button" }],
  fileSystemData: { "/": null, "/App.tsx": "export default () => <div/>" },
};

beforeEach(() => {
  vi.clearAllMocks();
  mockGetAnonWorkData.mockReturnValue(null);
  mockGetProjects.mockResolvedValue([]);
  mockCreateProject.mockResolvedValue({ id: "new-proj-1" });
});

describe("useAuth — initial state", () => {
  test("isLoading starts as false", () => {
    const { result } = renderHook(() => useAuth());
    expect(result.current.isLoading).toBe(false);
  });

  test("exposes signIn and signUp functions", () => {
    const { result } = renderHook(() => useAuth());
    expect(typeof result.current.signIn).toBe("function");
    expect(typeof result.current.signUp).toBe("function");
  });
});

describe("signIn — success flows", () => {
  test("redirects to new anon-work project when anonymous work exists", async () => {
    mockSignIn.mockResolvedValue({ success: true });
    mockGetAnonWorkData.mockReturnValue(anonWork);
    mockCreateProject.mockResolvedValue({ id: "anon-proj-42" });

    const { result } = renderHook(() => useAuth());
    await act(() => result.current.signIn("a@b.com", "password123"));

    expect(mockCreateProject).toHaveBeenCalledWith(
      expect.objectContaining({
        messages: anonWork.messages,
        data: anonWork.fileSystemData,
      })
    );
    expect(mockClearAnonWork).toHaveBeenCalledOnce();
    expect(mockPush).toHaveBeenCalledWith("/anon-proj-42");
  });

  test("does not call getProjects when anon work exists", async () => {
    mockSignIn.mockResolvedValue({ success: true });
    mockGetAnonWorkData.mockReturnValue(anonWork);
    mockCreateProject.mockResolvedValue({ id: "anon-proj-42" });

    const { result } = renderHook(() => useAuth());
    await act(() => result.current.signIn("a@b.com", "password123"));

    expect(mockGetProjects).not.toHaveBeenCalled();
  });

  test("redirects to most recent existing project when no anon work", async () => {
    mockSignIn.mockResolvedValue({ success: true });
    mockGetProjects.mockResolvedValue([
      { id: "proj-1" },
      { id: "proj-2" },
    ]);

    const { result } = renderHook(() => useAuth());
    await act(() => result.current.signIn("a@b.com", "password123"));

    expect(mockPush).toHaveBeenCalledWith("/proj-1");
    expect(mockCreateProject).not.toHaveBeenCalled();
  });

  test("creates a new project and redirects when user has no projects and no anon work", async () => {
    mockSignIn.mockResolvedValue({ success: true });
    mockGetProjects.mockResolvedValue([]);
    mockCreateProject.mockResolvedValue({ id: "fresh-proj" });

    const { result } = renderHook(() => useAuth());
    await act(() => result.current.signIn("a@b.com", "password123"));

    expect(mockCreateProject).toHaveBeenCalledWith(
      expect.objectContaining({ messages: [], data: {} })
    );
    expect(mockPush).toHaveBeenCalledWith("/fresh-proj");
  });

  test("returns the result from signInAction", async () => {
    const expected = { success: true };
    mockSignIn.mockResolvedValue(expected);

    const { result } = renderHook(() => useAuth());
    let returned: unknown;
    await act(async () => {
      returned = await result.current.signIn("a@b.com", "password123");
    });

    expect(returned).toEqual(expected);
  });
});

describe("signIn — failure flows", () => {
  test("returns error result and does not redirect on failure", async () => {
    mockSignIn.mockResolvedValue({ success: false, error: "Invalid credentials" });

    const { result } = renderHook(() => useAuth());
    let returned: unknown;
    await act(async () => {
      returned = await result.current.signIn("a@b.com", "wrongpass");
    });

    expect(returned).toEqual({ success: false, error: "Invalid credentials" });
    expect(mockPush).not.toHaveBeenCalled();
  });

  test("does not call handlePostSignIn helpers on failure", async () => {
    mockSignIn.mockResolvedValue({ success: false, error: "Invalid credentials" });

    const { result } = renderHook(() => useAuth());
    await act(() => result.current.signIn("a@b.com", "wrongpass"));

    expect(mockGetProjects).not.toHaveBeenCalled();
    expect(mockCreateProject).not.toHaveBeenCalled();
    expect(mockClearAnonWork).not.toHaveBeenCalled();
  });

  test("resets isLoading to false after a failed signIn", async () => {
    mockSignIn.mockResolvedValue({ success: false, error: "Bad creds" });

    const { result } = renderHook(() => useAuth());
    await act(() => result.current.signIn("a@b.com", "wrongpass"));

    expect(result.current.isLoading).toBe(false);
  });

  test("resets isLoading to false when signInAction throws", async () => {
    mockSignIn.mockRejectedValue(new Error("Network error"));

    const { result } = renderHook(() => useAuth());
    await act(async () => {
      try {
        await result.current.signIn("a@b.com", "password123");
      } catch {
        // expected
      }
    });

    expect(result.current.isLoading).toBe(false);
  });
});

describe("signIn — loading state", () => {
  test("isLoading is true while signIn is in flight", async () => {
    let resolveSignIn!: (v: unknown) => void;
    mockSignIn.mockReturnValue(new Promise((r) => (resolveSignIn = r)));

    const { result } = renderHook(() => useAuth());

    act(() => {
      result.current.signIn("a@b.com", "password123");
    });

    expect(result.current.isLoading).toBe(true);

    await act(async () => {
      resolveSignIn({ success: false });
    });

    expect(result.current.isLoading).toBe(false);
  });
});

describe("signUp — success flows", () => {
  test("redirects to new anon-work project when anonymous work exists", async () => {
    mockSignUp.mockResolvedValue({ success: true });
    mockGetAnonWorkData.mockReturnValue(anonWork);
    mockCreateProject.mockResolvedValue({ id: "anon-proj-99" });

    const { result } = renderHook(() => useAuth());
    await act(() => result.current.signUp("new@user.com", "password123"));

    expect(mockCreateProject).toHaveBeenCalledWith(
      expect.objectContaining({ messages: anonWork.messages })
    );
    expect(mockClearAnonWork).toHaveBeenCalledOnce();
    expect(mockPush).toHaveBeenCalledWith("/anon-proj-99");
  });

  test("redirects to most recent project when no anon work", async () => {
    mockSignUp.mockResolvedValue({ success: true });
    mockGetProjects.mockResolvedValue([{ id: "existing-1" }, { id: "existing-2" }]);

    const { result } = renderHook(() => useAuth());
    await act(() => result.current.signUp("new@user.com", "password123"));

    expect(mockPush).toHaveBeenCalledWith("/existing-1");
  });

  test("creates a new project when no anon work and no existing projects", async () => {
    mockSignUp.mockResolvedValue({ success: true });
    mockGetProjects.mockResolvedValue([]);
    mockCreateProject.mockResolvedValue({ id: "brand-new" });

    const { result } = renderHook(() => useAuth());
    await act(() => result.current.signUp("new@user.com", "password123"));

    expect(mockCreateProject).toHaveBeenCalledWith(
      expect.objectContaining({ messages: [], data: {} })
    );
    expect(mockPush).toHaveBeenCalledWith("/brand-new");
  });

  test("returns the result from signUpAction", async () => {
    const expected = { success: true };
    mockSignUp.mockResolvedValue(expected);

    const { result } = renderHook(() => useAuth());
    let returned: unknown;
    await act(async () => {
      returned = await result.current.signUp("new@user.com", "password123");
    });

    expect(returned).toEqual(expected);
  });
});

describe("signUp — failure flows", () => {
  test("returns error result and does not redirect on failure", async () => {
    mockSignUp.mockResolvedValue({ success: false, error: "Email already registered" });

    const { result } = renderHook(() => useAuth());
    let returned: unknown;
    await act(async () => {
      returned = await result.current.signUp("exists@b.com", "password123");
    });

    expect(returned).toEqual({ success: false, error: "Email already registered" });
    expect(mockPush).not.toHaveBeenCalled();
  });

  test("resets isLoading to false after a failed signUp", async () => {
    mockSignUp.mockResolvedValue({ success: false, error: "Email already registered" });

    const { result } = renderHook(() => useAuth());
    await act(() => result.current.signUp("exists@b.com", "password123"));

    expect(result.current.isLoading).toBe(false);
  });

  test("resets isLoading to false when signUpAction throws", async () => {
    mockSignUp.mockRejectedValue(new Error("Server error"));

    const { result } = renderHook(() => useAuth());
    await act(async () => {
      try {
        await result.current.signUp("new@user.com", "password123");
      } catch {
        // expected
      }
    });

    expect(result.current.isLoading).toBe(false);
  });
});

describe("signUp — loading state", () => {
  test("isLoading is true while signUp is in flight", async () => {
    let resolveSignUp!: (v: unknown) => void;
    mockSignUp.mockReturnValue(new Promise((r) => (resolveSignUp = r)));

    const { result } = renderHook(() => useAuth());

    act(() => {
      result.current.signUp("new@user.com", "password123");
    });

    expect(result.current.isLoading).toBe(true);

    await act(async () => {
      resolveSignUp({ success: false });
    });

    expect(result.current.isLoading).toBe(false);
  });
});

describe("anon work edge cases", () => {
  test("treats null anonWork as no anon work", async () => {
    mockSignIn.mockResolvedValue({ success: true });
    mockGetAnonWorkData.mockReturnValue(null);
    mockGetProjects.mockResolvedValue([{ id: "proj-x" }]);

    const { result } = renderHook(() => useAuth());
    await act(() => result.current.signIn("a@b.com", "password123"));

    expect(mockPush).toHaveBeenCalledWith("/proj-x");
    expect(mockClearAnonWork).not.toHaveBeenCalled();
  });

  test("treats anonWork with empty messages array as no anon work", async () => {
    mockSignIn.mockResolvedValue({ success: true });
    mockGetAnonWorkData.mockReturnValue({ messages: [], fileSystemData: {} });
    mockGetProjects.mockResolvedValue([{ id: "proj-y" }]);

    const { result } = renderHook(() => useAuth());
    await act(() => result.current.signIn("a@b.com", "password123"));

    expect(mockPush).toHaveBeenCalledWith("/proj-y");
    expect(mockClearAnonWork).not.toHaveBeenCalled();
    expect(mockCreateProject).not.toHaveBeenCalled();
  });
});
