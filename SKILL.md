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

## Scope

Use for any new software repository or project-level scaffolding request: a new app, service, starter template, or generated boilerplate, in any language or framework. Also use when adding a new app or service to an existing project. For additions, reuse only decisions that are clearly established and applicable to the new component; use the decision interview below for any gate decision that remains open.

Do not use for ordinary code edits, bug fixes, feature work inside an existing app, snippets, or general programming questions. Do not change an existing project's architecture or tech stack without permission.

## Decision Interview

Run a grilling-style interview in rounds. Build a small decision tree for the current project: the missing gate decisions and any core-stack choices that depend on them. A decision is on the **frontier** when every choice it depends on is already settled.

1. Check the request, conversation, and existing project for settled choices. Never carry a choice from a different project into this one. Ask only about what is missing.
2. Find every decision on the current frontier and ask the whole frontier in one round. Number each question and use this format, translated into the user's language:

```text
❓ **Q1** - **<short title>**: <context, viable choices, and a question that a plain "yes" accepts as the recommendation>

➡️ <recommended answer and a one-line reason>

---

❓ **Q2** - **<short title>**: ...

➡️ <recommended answer and a one-line reason>
```

3. List the viable choices (typically 2–3), mark one as your recommendation, explain in one line why it fits this project, and state the main tradeoff of the alternative. Base this on the project goal, platform, constraints, team setup, and existing project. Word each question so a plain "yes" accepts the recommendation.
4. Wait for the user's answers, then recompute the frontier. Ask newly unblocked choices in the next round; do not ask a question whose prerequisite is still open. For example, ask TypeScript vs JavaScript only after Next.js is chosen, and ask about a database only when it materially changes the scaffold.
5. Find facts yourself by inspecting files, tools, or existing docs; ask the user only for decisions or context you cannot discover. If the project goal or a major constraint is missing, ask a concise context question first rather than guessing a recommendation.
6. If the user says “whatever” or “you choose”, that is not an answer. If a recommendation was already offered, restate it; otherwise present the frontier round with recommended answers. Either way, ask for an explicit yes or a different choice.

### Architecture guidance

- **Monorepo** — a single Git repository for multiple apps and services; often uses shared packages, configuration, and tooling, with CI/CD and dependency management that may be centralized. Recommend it when components share code or change and ship together.
- **Polyrepo** — a separate Git repository per app, service, or infrastructure component; supports independent versioning, CI/CD, deployment, and access; fits independently managed services and teams. Recommend it when each component stands alone.
- When adding an app or service to an existing project, reuse its architecture if it clearly applies. Otherwise recommend one of the two for that component.

### Tech-stack guidance

Base the recommendation on the project’s platform, requirements, constraints, and any technologies the user already named. Recommend one concrete stack with a short reason, offer at least one viable alternative, and ask the user to choose. A recommendation is not a selection: the user must confirm explicitly.

For optional scaffold options such as linting, formatting, test tooling, package manager, or directory conventions, choose standard defaults and state them in the final plan instead of asking a question. Do not ask about layers the project does not need.

## Before Scaffolding

When the frontier is empty, restate the settled choices in one line and present a concise plan: the relevant repository layout, how the chosen stack maps to it, and any standard defaults you will use. Consult [structure examples](references/structure-examples.md) only when a starting layout would help; omit components the project does not need.

Ask the user to confirm this shared understanding. Do not create any project file or run an initialization command until they confirm. If the plan introduces a new service, database, framework, runtime, repository boundary, or other core choice, add it to the interview instead of deciding it silently.

After confirmation, scaffold the project, verify that the resulting layout and stack match the agreed decisions, and report the result.
