"use client";

import { ToolInvocation } from "ai";
import { Loader2 } from "lucide-react";

function getFileName(path: string): string {
  if (!path) return "";
  const parts = path.split("/");
  return parts[parts.length - 1];
}

function getDisplayMessage(toolName: string, args: Record<string, unknown>): string {
  const command = args?.command as string | undefined;
  const path = args?.path as string | undefined;
  const filename = path ? getFileName(path) : "";

  if (toolName === "str_replace_editor") {
    switch (command) {
      case "create":
        return filename ? `Creating ${filename}` : "Creating file";
      case "str_replace":
        return filename ? `Editing ${filename}` : "Editing file";
      case "insert":
        return filename ? `Editing ${filename}` : "Editing file";
      case "view":
        return filename ? `Reading ${filename}` : "Reading file";
      case "undo_edit":
        return filename ? `Undoing edit in ${filename}` : "Undoing edit";
      default:
        return filename ? `Editing ${filename}` : "Editing file";
    }
  }

  if (toolName === "file_manager") {
    const oldPath = args?.old_path as string | undefined;
    const newPath = args?.new_path as string | undefined;
    switch (command) {
      case "rename": {
        const oldName = oldPath ? getFileName(oldPath) : "";
        const newName = newPath ? getFileName(newPath) : "";
        if (oldName && newName) return `Renaming ${oldName} → ${newName}`;
        if (oldName) return `Renaming ${oldName}`;
        return "Renaming file";
      }
      case "delete":
        return filename ? `Deleting ${filename}` : "Deleting file";
      default:
        return filename ? `Managing ${filename}` : "Managing files";
    }
  }

  return toolName;
}

interface ToolCallDisplayProps {
  toolInvocation: ToolInvocation;
}

export function ToolCallDisplay({ toolInvocation }: ToolCallDisplayProps) {
  const message = getDisplayMessage(
    toolInvocation.toolName,
    toolInvocation.args as Record<string, unknown>
  );

  return (
    <div className="inline-flex items-center gap-2 mt-2 px-3 py-1.5 bg-neutral-50 rounded-lg text-xs border border-neutral-200">
      {toolInvocation.state === "result" ? (
        <>
          <div className="w-2 h-2 rounded-full bg-emerald-500" />
          <span className="font-sans text-neutral-700">{message}</span>
        </>
      ) : (
        <>
          <Loader2 className="w-3 h-3 animate-spin text-blue-600" />
          <span className="font-sans text-neutral-700">{message}</span>
        </>
      )}
    </div>
  );
}
