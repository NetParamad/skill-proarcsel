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

`proarcsel` is a small, Markdown-only skill for DeepSeek Harness (DSH). It makes a new-project workflow pause before the first project file is created or the first initialization command runs, then helps the user settle two choices: **repository architecture** and **tech stack**. For each missing choice, it recommends an option suited to the situation, explains why, and offers alternatives before asking the user to choose.

The skill is deliberately narrow: it covers new repositories and scaffolding for new apps, services, starter templates, and boilerplate, not general coding work. It also handles the practical cases around that gate: choices already stated in the request, an unclear project goal, adding an app or service to an existing project, and a user who delegates the decision back to the agent.

> This is an instruction-level guardrail for agents, not a filesystem or tool-level block.

## Features

- **Recommend before asking** — for each missing decision, the agent proposes 2–3 options, recommends the best fit with a one-line reason, states the main tradeoff, and waits for the user to confirm or choose another option.
- **Situation-aware choices** — architecture and stack recommendations use the project goal, platform, constraints, team setup, and existing code. If that context is too thin, the agent asks for it before offering a generic menu.
- **Repository architecture choice** — covers **Monorepo** and **Polyrepo**, using component ownership, shared code, and release coupling to shape the recommendation.
- **Tech stack choice** — recommends a concrete stack from the project goal, platform, constraints, and any technologies the user has already named.
- **No silent gate defaults** — a recommendation is still a proposal: “whatever” or delegation is not an explicit choice.
- **Ask only what is missing** — reuses choices already settled for this project, and never carries choices from a different project.
- **Scope-aware** — skips ordinary code edits, bug fixes, feature work inside an existing app, snippets, and general programming questions. Adding a new app or service to an existing project reuses only choices that are clearly established and applicable, and asks about the rest.
- **Focused follow-ups** — if a stack answer leaves a core-stack choice open (for example, TypeScript vs JavaScript for a Next.js project), the agent recommends an option and asks about just that choice. Optional tooling uses standard defaults that are stated in the plan.
- **Deterministic handoff** — restates the chosen architecture and stack in one line, presents a concise layout and stack plan with any standard defaults, and proceeds without waiting unless the plan adds a new service, database, framework, runtime, or repository boundary not already chosen. Then it verifies the scaffold.
- **Language-aware** — asks in the user’s language while retaining the terms Monorepo, Polyrepo, and tech stack.
- **Reference examples** — illustrative Monorepo and Polyrepo layouts live outside the main skill file in [`references/structure-examples.md`](references/structure-examples.md).
- **Behavioral scenarios** — manual, prompt-level evaluations for the gate, its recommendation flow, and edge cases live in [`evals/scenarios.md`](evals/scenarios.md).
- **Markdown-only skill** — the skill itself has no runtime, dependencies, build step, or scripts; validation tooling lives outside the installed bundle.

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

Once the agent understands the project, it recommends a fit and offers alternatives before asking you to choose. For example:

> For this single todo CLI, I recommend **Polyrepo** — one repository for one independently shipped tool. **Monorepo** is the alternative if you expect to add related tools or shared packages soon.
>
> For the stack, I recommend **Go** because it produces a small single binary and needs little runtime setup for this CLI. **Node.js** is a viable alternative if you want JavaScript tooling and faster iteration.
>
> Would you like to use these recommendations, or choose another option?

The agent waits for your explicit confirmation. If the project goal or a major constraint is unclear, it asks for that context first instead of presenting a generic options menu. If only one gate decision is missing, it recommends and asks about just that decision.

When both decisions are settled, it restates them, presents a concise plan with any standard defaults, and proceeds without waiting unless the plan adds a new service, database, framework, runtime, or repository boundary you have not chosen. After scaffolding, it verifies that the layout and stack match your selections.

## Validation

Static checks run on every push and pull request through [`.github/workflows/validate.yml`](.github/workflows/validate.yml). Run the same checks locally:

```bash
python3 -m pip install -r requirements-dev.txt
python3 scripts/validate.py
```

The script checks the skill frontmatter, description length, model/user invocation flags, relative links and heading anchors, required files, the license, trailing whitespace, and final newlines.

Behavioral scenarios are manual. Follow [`evals/README.md`](evals/README.md) and run the cases in [`evals/scenarios.md`](evals/scenarios.md) against a fresh DSH session in a disposable directory. Static validation cannot prove that an agent obeys the gate.

## Notes

- **Source of truth** — [`SKILL.md`](SKILL.md) contains the actual instructions. Keep this README and [`README.th.md`](README.th.md) in sync when the skill changes.
- **Not a hard block** — an instruction-level guardrail only; the agent is expected to follow it, but it does not enforce permissions at the tool or filesystem level.
- **Scope** — new software repositories and scaffolding only. General programming questions, existing-app feature work, bug fixes, snippets, and routine code edits are out of scope.
- **Existing projects** — reuse only an architecture or stack that is clearly established and applicable to the new component. If an app or service is being added to an existing project, use the recommendation flow for any gate decision that remains open.
- **Structure examples** — [`references/structure-examples.md`](references/structure-examples.md) is optional and illustrative. Omit entries the project does not need.
- **License** — MIT (see [LICENSE](LICENSE)).
