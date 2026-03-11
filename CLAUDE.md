# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

UIGen is an AI-powered React component generator with live preview. Users describe components in natural language, and Claude AI generates them in real-time using a virtual file system (no disk writes). Components are previewed instantly via an iframe sandbox with Babel JSX transformation.

## Commands

```bash
npm run setup       # Initial setup: install deps, generate Prisma client, run migrations
npm run dev         # Start dev server at http://localhost:3000 (Turbopack)
npm run dev:daemon  # Start dev server in background, logs to logs.txt
npm run build       # Production build
npm run start       # Start production server
npm run test        # Run Vitest unit tests
npm run lint        # ESLint linting
npm run db:reset    # Drop and recreate SQLite database
```

Run a single test file: `npx vitest src/lib/__tests__/file-system.test.ts`

**Environment**: Copy `.env` and set `ANTHROPIC_API_KEY`. Without a key, the app falls back to a mock provider returning static demo components.

## Architecture

### Core Concepts

**Virtual File System**: All generated component code lives in memory via the `VirtualFileSystem` class (`src/lib/file-system.ts`). Files never touch disk; the FS is serialized to JSON for database persistence per project.

**AI Agent Loop**: `src/app/api/chat/route.ts` streams Claude responses using Vercel AI SDK's `streamText()`. Claude calls two tools to modify the virtual FS:
- `str_replace_editor` (`src/lib/tools/str-replace.ts`) — create/edit file content
- `file_manager` (`src/lib/tools/file-manager.ts`) — rename/delete files

Up to 40 agentic steps allowed (4 for mock provider). Anthropic prompt caching is enabled.

**Live Preview**: `PreviewFrame` (`src/components/preview/PreviewFrame.tsx`) renders components in an iframe sandbox. JSX is transformed to runnable HTML by `src/lib/transform/jsx-transformer.ts` using Babel standalone, with an import map for virtual modules.

### State Management

Two React contexts wrap the main UI:
- `ChatContext` (`src/lib/contexts/chat-context.tsx`) — messages, input, streaming status, Vercel AI SDK integration
- `FileSystemContext` (`src/lib/contexts/file-system-context.tsx`) — virtual FS state and operations

### Layout

`src/app/main-content.tsx` uses `react-resizable-panels` for the split layout:
- Left panel: Chat interface
- Right panel: Tabs switching between live Preview and Code editor (Monaco)

### Authentication & Persistence

- JWT sessions via HTTP-only cookies, managed in `src/lib/auth.ts` and `src/actions/index.ts`
- Prisma + SQLite (`prisma/schema.prisma`): `User` and `Project` models store messages and file data as JSON strings
- Anonymous users: `src/lib/anon-work-tracker.ts` tracks work in localStorage; converted to user projects on sign-up

### Key Files

| File | Role |
|------|------|
| `src/app/api/chat/route.ts` | Main AI streaming endpoint with tool calls |
| `src/lib/file-system.ts` | VirtualFileSystem class |
| `src/lib/provider.ts` | Claude model selection (Haiku 4.5 or mock fallback) |
| `src/lib/prompts/generation.tsx` | System prompt for component generation |
| `src/lib/transform/jsx-transformer.ts` | JSX→HTML conversion for iframe preview |
| `src/app/main-content.tsx` | Root UI layout with resizable panels |

## Tech Stack

- **Framework**: Next.js 15 (App Router), React 19, TypeScript
- **AI**: Anthropic Claude via Vercel AI SDK (`ai` package)
- **Database**: Prisma ORM + SQLite
- **Styling**: Tailwind CSS v4, shadcn/ui (New York style), Lucide icons
- **Testing**: Vitest with jsdom, test files in `__tests__/` directories alongside source

## Testing

```bash
npm run test                          # Run all tests
```

Tests are co-located with source in `__tests__/` subdirectories. Vitest is configured in `vitest.config.mts` with jsdom environment and React plugin.
