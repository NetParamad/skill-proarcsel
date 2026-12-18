[EN](README.md) | [TH](README.th.md)

<h1 align="center">proarcsel</h1>

<p align="center">
  A repository-architecture and tech-stack gate for new software projects.<br>
  Built for DeepSeek Harness (DSH).
</p>

<p align="center">
  <a href="SKILL.md"><strong>Open SKILL.md</strong></a>
</p>

<p align="center">
  <a href="#overview">Overview</a> ·
  <a href="#features">Features</a> ·
  <a href="#tech-stack">Tech stack</a> ·
  <a href="#project-structure">Structure</a> ·
  <a href="#getting-started">Getting started</a> ·
  <a href="#usage">Usage</a> ·
  <a href="#validation">Validation</a> ·
  <a href="#notes">Notes</a>
</p>

---

## Overview

`proarcsel` is a small, Markdown-only skill for DeepSeek Harness (DSH). It makes a new-project workflow pause before the first project file is created or the first initialization command runs, then helps the user settle two choices: **repository architecture** and **tech stack**. It runs a short grill-style interview: each round numbers the questions whose prerequisites are settled and gives a recommended answer for each, then waits before asking anything that depends on those answers.

The skill is deliberately narrow: it covers new repositories and scaffolding for new apps, services, starter templates, and boilerplate, not general coding work. It also handles the practical cases around that gate: choices already stated in the request, an unclear project goal, adding an app or service to an existing project, and a user who delegates the decision back to the agent.

> This is an instruction-level guardrail for agents, not a filesystem or tool-level block.

## Features

- **Grill-style decision interview** — every decision whose prerequisites are settled is asked in the same numbered round; the agent waits for the answers, then recomputes the frontier.
- **Recommended answer on every question** — each question includes viable choices, a marked recommendation with a one-line reason, and the main tradeoff of the alternative. Questions are worded so “yes” accepts the recommendation.
- **Situation-aware choices** — architecture and stack recommendations use the project goal, platform, constraints, team setup, and existing code. If that context is too thin, the agent asks for it before offering a generic menu.
- **Repository architecture choice** — covers **Monorepo** and **Polyrepo**, using component ownership, shared code, and release coupling to shape the recommendation.
- **Tech stack choice** — recommends a concrete stack from the project goal, platform, constraints, and any technologies the user has already named.
- **Facts are the agent’s job** — it inspects files, tools, and existing docs instead of asking the user for facts it can look up; the user decides the rest.
- **No silent gate defaults** — a recommendation is still a proposal: “whatever” or delegation is not an explicit answer.
- **Ask only what is missing** — reuses choices already settled for this project, and never carries choices from a different project.
- **Scope-aware** — skips ordinary code edits, bug fixes, feature work inside an existing app, snippets, and general programming questions. Adding a new app or service to an existing project reuses only choices that are clearly established and applicable, and asks about the rest.
- **Focused follow-ups** — if a stack answer leaves a core-stack choice open (for example, TypeScript vs JavaScript for a Next.js project), the agent asks about just that choice in the next round. Optional tooling uses standard defaults that are stated in the plan.
- **Shared-understanding confirmation** — once the frontier is empty, the agent restates the settled decisions, presents a concise layout and stack plan with any standard defaults, and waits for confirmation before scaffolding. Afterward it verifies that the layout and stack match the agreed decisions.
- **Language-aware** — asks in the user’s language while retaining the terms Monorepo, Polyrepo, and tech stack.
- **Reference examples** — illustrative Monorepo and Polyrepo layouts live outside the main skill file in [`references/structure-examples.md`](references/structure-examples.md).
- **Behavioral scenarios** — manual, prompt-level evaluations for the gate, its decision interview, and edge cases live in [`evals/scenarios.md`](evals/scenarios.md).
- **Markdown-only skill** — the skill itself has no runtime, dependencies, build step, or scripts. Repository validation and evals are optional contributor tooling and are not invoked by the skill.

## Tech stack

| Area | Choice |
| --- | --- |
| Skill format | `SKILL.md` with YAML frontmatter (`name` + `description`) |
| Agent platform | DeepSeek Harness (DSH) |
| Instruction language | English; questions are asked in the user’s language |
| Documentation | Markdown — `README.md` and `README.th.md` |
| Validation | Python 3 + PyYAML; [GitHub Actions workflow](.github/workflows/validate.yml) |
| Dependencies | None for the skill; `PyYAML` for contributors and CI |
| Runtime / build | None for the skill; no build step |

## Project structure

```text
skill-proarcsel/
  SKILL.md                      the mandatory gate and agent instructions
  README.md                     English documentation
  README.th.md                  Thai documentation
  LICENSE                       MIT license
  requirements-dev.txt          PyYAML for validation
  references/
    structure-examples.md       illustrative Monorepo and Polyrepo layouts
  evals/
    README.md                   how to run the behavioral scenarios
    scenarios.md                manual behavioral scenarios
  scripts/
    validate.py                 static repository checks
    test_validate.py            validator unit tests
  .github/
    workflows/
      validate.yml              GitHub Actions validation
```

The repository is named `skill-proarcsel`, while the installed skill directory and frontmatter name are `proarcsel`.

## Getting started

Requirements for using the skill: DeepSeek Harness (DSH) and Git. There is nothing to install or build. Contributors also need Python 3.9+ for [validation](#validation).

Clone the skill into your user-level skills directory:

```bash
git clone https://github.com/NetParamad/skill-proarcsel.git ~/.agents/skills/proarcsel
```

For a single project, clone it into `<project>/.agents/skills/proarcsel` instead. On Windows, the user-level path is `%USERPROFILE%\.agents\skills\proarcsel`.

DSH discovers new, renamed, and deleted skills in these roots without a restart.

## Usage

Invoke the skill directly:

```text
/proarcsel create a new repository called my-app
```

Or simply ask for a new project scaffold:

```text
Scaffold a new Go service.
```

Once the agent understands the project, it asks the current frontier in a numbered round. Each question includes a recommended answer:

> ❓ **Q1** - **Repository architecture**: Should we use **Polyrepo** rather than **Monorepo** for this single tool?
>
> ➡️ Recommend **Polyrepo** — one repository for one independently shipped tool. Monorepo is the alternative if related tools or shared packages will live together, trading independent releases for shared tooling.
>
> ---
>
> ❓ **Q2** - **Tech stack**: Should we use **Go** rather than **Node.js** for this todo CLI?
>
> ➡️ Recommend **Go** — a small single binary with little runtime setup for this CLI. **Node.js** is a viable alternative if JavaScript tooling and faster iteration matter more than deployment simplicity.

You can reply “yes” to accept the recommendations, answer separately, or choose another option. The agent waits for your answers, then asks only the questions that the answers unlock. If the project goal or a major constraint is unclear, it asks for that context first.

When the frontier is empty, it restates the settled decisions, presents a concise plan with any standard defaults, and asks you to confirm the shared understanding. It scaffolds only after you confirm. After scaffolding, it verifies that the layout and stack match the agreed decisions.

## Validation

Static checks run for pushes to `main` and every pull request through [`.github/workflows/validate.yml`](.github/workflows/validate.yml). Run the same checks locally:

```bash
python3 -m pip install -r requirements-dev.txt
python3 scripts/validate.py
```

The script checks the skill frontmatter, description length, model/user invocation flags, relative links and heading anchors, required files, the license, trailing whitespace, and final newlines.

CI runs the validator unit tests and static checks on Python 3.9 and 3.12.

Behavioral scenarios are manual. Follow [`evals/README.md`](evals/README.md) and run the cases in [`evals/scenarios.md`](evals/scenarios.md) against a fresh DSH session in a disposable directory. Static validation cannot prove that an agent obeys the gate.

## Notes

- **Source of truth** — [`SKILL.md`](SKILL.md) contains the actual instructions. Keep this README and [`README.th.md`](README.th.md) in sync when the skill changes.
- **Not a hard block** — an instruction-level guardrail only; the agent is expected to follow it, but it does not enforce permissions at the tool or filesystem level.
- **Scope** — new software repositories and project-level scaffolding only. General programming questions, existing-app feature work, bug fixes, snippets, and routine code edits are out of scope.
- **Existing projects** — reuse only an architecture or stack that is clearly established and applicable to the new component. If an app or service is being added to an existing project, use the decision interview for any gate decision that remains open.
- **Structure examples** — [`references/structure-examples.md`](references/structure-examples.md) is optional and illustrative. Omit entries the project does not need.
- **License** — MIT (see [LICENSE](LICENSE)).
