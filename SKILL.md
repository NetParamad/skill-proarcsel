---
name: proarcsel
description: Use before creating, scaffolding, or initializing a new software project, app, service, or starter template, or when adding an app or service to an existing project. For the current project, ask for any missing choice of repository architecture (Monorepo or Polyrepo) and tech stack before writing files or running initialization commands.
---

# Project Architecture Selector

## Mandatory Gate

Before creating any project file or running an initialization command, settle both gate decisions for the current project:

1. **Repository architecture:** Monorepo or Polyrepo.
2. **Tech stack:** primary language(s) or framework(s), runtime, and any database or platform integration that materially affects the scaffold.

Never choose or guess a missing value for either gate decision. If the user delegates the choice ("you choose" or "whatever"), present viable options with their tradeoffs and a recommendation, then wait for explicit confirmation. Ask in the user's language while keeping the terms Monorepo, Polyrepo, and tech stack.

If the user's stack answer leaves a choice open that changes the core stack (for example, TypeScript vs JavaScript for a Next.js project), ask a focused follow-up about just that choice. For optional scaffold options such as linting, formatting, test tooling, package manager, or directory conventions, use standard defaults and state them in the plan. Do not ask about layers the project does not need.

## Scope

Use for any new software repository or project-level scaffolding request: a new app, service, starter template, or generated boilerplate, in any language or framework. Also use when adding a new app or service to an existing project. Reuse only architecture and stack decisions that are clearly established and applicable to the new component; ask about any gate decision that remains open.

Do not use for ordinary code edits, bug fixes, feature work inside an existing app, snippets, or general programming questions. Do not change an existing project's architecture or tech stack without permission.

## Ask Once

For the current project, check the request, conversation, and existing project for decisions that are already settled. Never carry a choice from a different project into this one. Ask only for what is missing.

- **Repository architecture:** Ask "Which repository architecture would you like to use for this project?" Explain:
  - **Monorepo** — multiple apps and services in one Git repository; shared packages, configuration, and tooling; centralized CI/CD and dependency management.
  - **Polyrepo** — a separate Git repository per app, service, or infrastructure component; independent versioning, CI/CD, deployment, and access; suitable for independently managed services and teams.
- **Tech stack:** Ask "Which technology stack would you like to use for this project?" Keep the question open-ended, or offer project-specific options when helpful.
- **Unclear project goal:** If the user has not said what they are building, ask that in the same message.

When both gate decisions are missing, ask both questions in one message and wait for an explicit answer for each. A settled decision for this project needs no second question.

## Before Scaffolding

1. Restate the selected architecture and stack in one line.
2. Present a concise plan: the relevant repository layout, how the selected stack maps to it, and any standard defaults you will use. Consult [structure examples](references/structure-examples.md) only when a starting layout would help; omit components the project does not need.
3. Proceed without waiting for another approval when the plan applies only the user's selections and standard defaults. If the plan adds a new service, database, framework, runtime, or repository boundary the user has not chosen, explain it and ask for confirmation first.
4. Scaffold the project, then verify and report that the resulting layout and stack match the user's selections.
