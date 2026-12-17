---
name: proarcsel
description: Use before creating, scaffolding, or initializing a new software project, app, or starter template. Unless already specified, ask the user to choose a repository architecture (Monorepo or Polyrepo) and the tech stack before writing files or running initialization commands.
---

# Project Architecture Selector

## Mandatory Gate

Before creating any project file or running an initialization command, make sure these decisions are settled by the user or already established for an existing project:

1. **Repository architecture:** Monorepo or Polyrepo.
2. **Tech stack:** primary language(s) or framework(s), runtime, and any database or platform integration that materially affects the scaffold.

Never choose or guess a missing decision. If the user delegates the choice ("you choose" or "whatever"), present viable options with their tradeoffs and a recommendation, then wait for explicit confirmation. Ask in the user's language while keeping the terms Monorepo, Polyrepo, and tech stack.

If the user's stack answer leaves a scaffold-changing choice open (for example, TypeScript vs JavaScript for a Next.js project), ask a focused follow-up about just that choice. Do not ask about layers the project does not need.

## Scope

Use for any new software repository or scaffolding request: a new app, service, starter template, or generated boilerplate, in any language or framework. When adding an app or service to an existing project, reuse any established architecture or stack and ask only about choices that remain open and affect the new scaffold (for example, the stack for a new service).

Do not use for ordinary code edits, bug fixes, feature work inside an existing app, snippets, or general programming questions. Do not change an existing project's architecture or tech stack without permission.

## Ask Once

Check the request, conversation, and existing project for decisions that are already settled. Ask only for what is missing.

- **Repository architecture:** Ask "Which repository architecture would you like to use for this project?" Explain:
  - **Monorepo** — multiple apps and services in one Git repository; shared packages, configuration, and tooling; centralized CI/CD and dependency management.
  - **Polyrepo** — a separate Git repository per app, service, or infrastructure component; independent versioning, CI/CD, deployment, and access; suitable for independently managed services and teams.
- **Tech stack:** Ask "Which technology stack would you like to use for this project?" Keep the question open-ended, or offer project-specific options when helpful. Ask only about choices that change what you will scaffold.
- **Unclear project goal:** If the user has not said what they are building, ask that in the same message.

When both decisions are missing, ask both questions in one message and wait for an explicit answer for each. Already-settled choices need no second question.

## Before Scaffolding

1. Restate the selected architecture and stack in one line.
2. Propose a concise plan: the relevant repository layout and how the selected stack maps to it. Consult [structure examples](references/structure-examples.md) only when a starting layout would help; omit components the project does not need.
3. Proceed if the plan applies only the user's selections. If it introduces a material architecture or technology decision the user has not chosen, explain it and ask for confirmation first.
4. Scaffold the project, then verify and report that the resulting layout and stack match the user's selections.
