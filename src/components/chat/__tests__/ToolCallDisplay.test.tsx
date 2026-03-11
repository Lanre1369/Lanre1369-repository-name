import { test, expect, afterEach } from "vitest";
import { render, screen, cleanup } from "@testing-library/react";
import { ToolCallDisplay } from "../ToolCallDisplay";
import type { ToolInvocation } from "ai";

afterEach(() => {
  cleanup();
});

function makeInvocation(
  toolName: string,
  args: Record<string, unknown>,
  state: "call" | "partial-call" | "result" = "result"
): ToolInvocation {
  return {
    toolCallId: "test-id",
    toolName,
    args,
    state,
    ...(state === "result" ? { result: "ok" } : {}),
  } as ToolInvocation;
}

test("str_replace_editor create shows Creating filename", () => {
  render(
    <ToolCallDisplay
      toolInvocation={makeInvocation("str_replace_editor", {
        command: "create",
        path: "src/components/Button.tsx",
      })}
    />
  );
  expect(screen.getByText("Creating Button.tsx")).toBeDefined();
});

test("str_replace_editor str_replace shows Editing filename", () => {
  render(
    <ToolCallDisplay
      toolInvocation={makeInvocation("str_replace_editor", {
        command: "str_replace",
        path: "src/components/Card.tsx",
      })}
    />
  );
  expect(screen.getByText("Editing Card.tsx")).toBeDefined();
});

test("str_replace_editor insert shows Editing filename", () => {
  render(
    <ToolCallDisplay
      toolInvocation={makeInvocation("str_replace_editor", {
        command: "insert",
        path: "src/components/Input.tsx",
      })}
    />
  );
  expect(screen.getByText("Editing Input.tsx")).toBeDefined();
});

test("str_replace_editor view shows Reading filename", () => {
  render(
    <ToolCallDisplay
      toolInvocation={makeInvocation("str_replace_editor", {
        command: "view",
        path: "src/lib/utils.ts",
      })}
    />
  );
  expect(screen.getByText("Reading utils.ts")).toBeDefined();
});

test("str_replace_editor undo_edit shows Undoing edit in filename", () => {
  render(
    <ToolCallDisplay
      toolInvocation={makeInvocation("str_replace_editor", {
        command: "undo_edit",
        path: "src/components/Form.tsx",
      })}
    />
  );
  expect(screen.getByText("Undoing edit in Form.tsx")).toBeDefined();
});

test("file_manager rename shows Renaming old to new", () => {
  render(
    <ToolCallDisplay
      toolInvocation={makeInvocation("file_manager", {
        command: "rename",
        old_path: "src/components/Old.tsx",
        new_path: "src/components/New.tsx",
      })}
    />
  );
  expect(screen.getByText("Renaming Old.tsx → New.tsx")).toBeDefined();
});

test("file_manager delete shows Deleting filename", () => {
  render(
    <ToolCallDisplay
      toolInvocation={makeInvocation("file_manager", {
        command: "delete",
        path: "src/components/Trash.tsx",
      })}
    />
  );
  expect(screen.getByText("Deleting Trash.tsx")).toBeDefined();
});

test("loading state renders spinner and no green dot", () => {
  const { container } = render(
    <ToolCallDisplay
      toolInvocation={makeInvocation(
        "str_replace_editor",
        { command: "create", path: "src/components/Button.tsx" },
        "call"
      )}
    />
  );
  expect(container.querySelector(".animate-spin")).toBeDefined();
  expect(container.querySelector(".bg-emerald-500")).toBeNull();
});

test("done state renders green dot and no spinner", () => {
  const { container } = render(
    <ToolCallDisplay
      toolInvocation={makeInvocation("str_replace_editor", {
        command: "create",
        path: "src/components/Button.tsx",
      })}
    />
  );
  expect(container.querySelector(".bg-emerald-500")).toBeDefined();
  expect(container.querySelector(".animate-spin")).toBeNull();
});

test("missing args.path falls back to generic message", () => {
  render(
    <ToolCallDisplay
      toolInvocation={makeInvocation("str_replace_editor", { command: "create" })}
    />
  );
  expect(screen.getByText("Creating file")).toBeDefined();
});

test("unknown tool name shows raw tool name", () => {
  render(
    <ToolCallDisplay
      toolInvocation={makeInvocation("my_custom_tool", {})}
    />
  );
  expect(screen.getByText("my_custom_tool")).toBeDefined();
});

test("deeply nested path extracts just filename", () => {
  render(
    <ToolCallDisplay
      toolInvocation={makeInvocation("str_replace_editor", {
        command: "create",
        path: "src/a/b/Foo.tsx",
      })}
    />
  );
  expect(screen.getByText("Creating Foo.tsx")).toBeDefined();
});
