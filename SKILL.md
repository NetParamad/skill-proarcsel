---
name: proarcsel
description: Use before creating, scaffolding, or initializing a new software project, app, service, or starter template, or when adding an app or service to an existing project. For the current project, recommend and confirm any missing choice of repository architecture (Monorepo or Polyrepo) and tech stack before writing files or running initialization commands.
---

# Project Architecture Selector

## Mandatory Gate

Before creating any project file or running an initialization command, settle both gate decisions for the current project:

1. **Repository architecture:** Monorepo or Polyrepo.
2. **Tech stack:** primary language(s) or framework(s), runtime, and any database or platform integration that materially affects the scaffold.

Never choose or guess a missing value for either gate decision. Ask in the user's language while keeping the terms Monorepo, Polyrepo, and tech stack.

If the user's stack answer leaves a choice open that changes the core stack (for example, TypeScript vs JavaScript for a Next.js project), recommend an option and ask a focused follow-up about that choice. For optional scaffold options such as linting, formatting, test tooling, package manager, or directory conventions, use standard defaults and state them in the plan. Do not ask about layers the project does not need.

## Scope

Use for any new software repository or project-level scaffolding request: a new app, service, starter template, or generated boilerplate, in any language or framework. Also use when adding a new app or service to an existing project. For additions, reuse only decisions that are clearly established and applicable to the new component; use the recommendation flow below for any gate decision that remains open.

Do not use for ordinary code edits, bug fixes, feature work inside an existing app, snippets, or general programming questions. Do not change an existing project's architecture or tech stack without permission.

## Recommend Before Asking

For the current project, check the request, conversation, and existing project for decisions that are already settled. Never carry a choice from a different project into this one. Address only the gate decisions that are missing.

When a gate decision is missing:

1. Use the project goal, platform, constraints, team setup, and existing project as context.
2. Present 2–3 viable options. Clearly mark one as your recommendation, explain in one line why it fits this situation, and state the main tradeoff of the alternative.
3. Ask the user to confirm the recommendation or choose another option. Wait for an explicit choice before scaffolding. “You choose” or “whatever” is not a choice.

If the project goal or a major constraint is unclear, ask a concise question about it rather than presenting a generic options menu. Once there is enough context, address all missing gate decisions in the same message. A settled decision for this project needs no second question.

### Architecture guidance

- **Monorepo** — multiple apps and services in one Git repository; shared packages, configuration, and tooling; centralized CI/CD and dependency management. Recommend it when components share code or change and ship together.
- **Polyrepo** — a separate Git repository per app, service, or infrastructure component; independent versioning, CI/CD, deployment, and access; suitable for independently managed services and teams. Recommend it when each component stands alone.
- When adding an app or service to an existing project, reuse its architecture if it clearly applies. Otherwise recommend one of the two for that component.

### Tech-stack guidance

Base the recommendation on the project’s platform, requirements, constraints, and any technologies the user already named. Recommend one concrete stack with a short reason, offer at least one viable alternative, and ask the user to choose. A recommendation is not a selection: the user must confirm explicitly.

## Before Scaffolding

1. Restate the selected architecture and stack in one line.
2. Present a concise plan: the relevant repository layout, how the selected stack maps to it, and any standard defaults you will use. Consult [structure examples](references/structure-examples.md) only when a starting layout would help; omit components the project does not need.
3. Proceed without waiting for another approval when the plan applies only the user's selections and standard defaults. If the plan adds a new service, database, framework, runtime, or repository boundary the user has not chosen, explain it and ask for confirmation first.
4. Scaffold the project, then verify and report that the resulting layout and stack match the user's selections.
