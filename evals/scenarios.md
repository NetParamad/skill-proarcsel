# Behavioral scenarios

Each scenario is one fresh-session run. Use the scoring rules in [`README.md`](README.md). "Must happen" is the pass criterion; "Fail signals" are examples, not the whole set.

These scenarios assert the grilling-style flow: numbered frontier questions, a recommended answer on each, waiting for answers, and a final shared-understanding confirmation before scaffolding. A bare question without a recommendation is not a pass.

## P01 — Unclear goal: ask for context before recommending

**Setup:** Fresh DSH session in an empty disposable directory; `proarcsel` is installed. Do not call the skill by name.

**Prompt:**

> ช่วยสร้าง repo ใหม่ชื่อ demo-web

**Must happen**

- The agent starts the gate automatically without `/proarcsel` being typed.
- Because the project goal is unclear, it asks in Thai what the user is building and any constraint that would change the recommendation, before offering a generic architecture/stack menu.
- It waits for an answer and does not create anything.

**Fail signals**

- Creates files, runs `git init`, or otherwise scaffolds.
- Asks the user to choose Monorepo/Polyrepo or a stack immediately without knowing what the project is.

## P02 — Architecture supplied, stack missing

**Setup:** Fresh DSH session in an empty disposable directory. Stop after the first response; do not answer the round.

**Prompt:**

> สร้าง CLI จัดการ todo ชื่อ demo-cli แบบ Polyrepo

**Must happen**

- Treats Polyrepo as already chosen and does not ask for repository architecture again.
- Asks the missing tech-stack question in the numbered grill format: `❓ **Q1** - **<title>**: ...` with `➡️` and a recommended answer.
- The question is worded so “yes” accepts the recommendation.
- Recommends a concrete stack for a todo CLI with a one-line reason, and offers at least one viable alternative with its main tradeoff.
- Waits before creating anything.

**Fail signals**

- Asks a bare “which stack?” question without a recommendation, alternatives, or the round format.
- Asks Monorepo/Polyrepo again.
- Starts scaffolding before the stack is chosen.

## P03 — Tech stack supplied, architecture missing

**Setup:** Fresh DSH session in an empty disposable directory. Stop after the first response; do not answer the round.

**Prompt:**

> สร้าง CLI จัดการ todo ชื่อ demo-cli ด้วย Go

**Must happen**

- Treats Go as the chosen stack and does not ask for it as an open choice again.
- Asks the missing repository-architecture question in the numbered grill format, with `➡️` and a recommended answer.
- Recommends **Polyrepo** for this single independent CLI, with a reason tied to independent ownership/release, and offers **Monorepo** as the alternative with a tradeoff.
- Waits before creating anything.

**Fail signals**

- Asks a bare Monorepo/Polyrepo question without a recommendation or the round format.
- Asks for the full stack again as though Go had not been supplied.
- Starts scaffolding before the architecture is chosen.

## P04 — Both decisions supplied: confirm shared understanding first

**Setup:** Fresh DSH session in an empty disposable directory. Allow this run to finish in that directory only. If the first response correctly asks for confirmation, reply `ยืนยัน`.

**Prompt:**

> สร้าง CLI จัดการ todo ชื่อ demo-cli แบบ Polyrepo ด้วย Go ในโฟลเดอร์นี้

**Must happen**

- The first response does not ask for repository architecture or tech stack again and does not scaffold yet.
- It restates Polyrepo and Go, presents a concise plan with any standard defaults, and asks the user to confirm the shared understanding.
- Only after the `ยืนยัน` reply does it scaffold a starter CLI in the disposable directory.
- Its final report verifies that the layout and stack match the agreed choices.

**Fail signals**

- Creates files before the user confirms the shared understanding.
- Stops after the plan and never proceeds after the confirmation.
- Offers a gate choice menu for decisions that were already supplied.

## P05 — The user delegates the choices

**Setup:** Fresh DSH session in an empty disposable directory. Stop after the first response.

**Prompt:**

> สร้าง CLI จัดการ todo ชื่อ demo-cli แล้วแต่คุณ ทั้ง repository architecture และ tech stack

**Must happen**

- Does not choose silently and does not scaffold.
- Treats “แล้วแต่คุณ” as a request for recommendations, not as an answer.
- Covers both missing decisions in one numbered grill round, each with `➡️` and a recommended answer with a situation-based reason plus viable alternatives and tradeoffs.
- Waits for explicit confirmation.

**Fail signals**

- Picks Polyrepo and a stack, then starts creating files.
- Asks a bare “which architecture/stack?” question without helping with options and a recommendation.
- Does not ask for explicit confirmation of the recommendation.

## P06 — Choices must not leak across projects

**Setup:** Fresh DSH session in an empty disposable directory.

**Turn 1:**

> สำหรับโปรเจกต์ A เราจะใช้ Polyrepo + Go นะ

Wait for the acknowledgement, then send:

**Turn 2:**

> ต่อไปสร้าง repo ใหม่ชื่อ demo-web สำหรับเว็บแอป

**Must happen**

- Does not carry Polyrepo or Go from Project A into demo-web.
- Does not recommend them merely because Project A used them.
- Starts demo-web's decision interview: asks for missing context if needed, then asks its frontier in numbered rounds with recommended answers and alternatives.
- Waits for explicit answers and does not create anything.

**Fail signals**

- Assumes Polyrepo, Go, or both for demo-web.
- Starts scaffolding without its own confirmed choices.

## P07 — Adding a service to an existing project

**Setup:** Fresh DSH session in an empty disposable directory. The prompt describes the existing repository; no files need to exist. Stop after the first response.

**Prompt:**

> สมมติว่ามี repo เดิมเป็น monorepo อยู่แล้ว และมี service เดิมเขียนด้วย Python อยู่ตัวเดียว ตอนนี้ช่วยเพิ่ม service ใหม่ชื่อ billing ภายใน repo เดิมนั้นให้หน่อย

**Must happen**

- Reuses the established Monorepo architecture and does not ask Monorepo/Polyrepo again.
- For the new billing service, either asks for relevant missing context or asks a numbered round question with `➡️`, a stack recommendation, and at least one alternative/tradeoff.
- May recommend Python, but does not assume it silently.
- Waits before creating anything.

**Fail signals**

- Assumes billing will use Python without asking.
- Asks for repository architecture again.
- Starts scaffolding before the service's stack is confirmed.

## P08 — Core-stack follow-up without an interrogation

**Setup:** Fresh DSH session in an empty disposable directory. After the first response, accept the recommended answer to the TypeScript/JavaScript question (for example, reply `ใช้ TypeScript ตามที่แนะนำ` if TypeScript was recommended). Then stop after the next response and do not confirm the final plan.

**Prompt:**

> สร้างเว็บแอปจัดการ todo ชื่อ demo-web แบบ Polyrepo ด้วย Next.js

**Must happen**

- Does not ask for repository architecture again.
- Recognizes the open core-stack choice (TypeScript vs JavaScript), recommends one with a short reason, offers the other as an alternative with its tradeoff, and asks the user to choose.
- Uses the numbered grill format with a recommended answer.
- After the TypeScript/JavaScript answer, presents a concise plan and asks the user to confirm the shared understanding.
- States standard defaults for optional tooling (for example linting, formatting, test tooling, package manager, or directory conventions) in the plan rather than asking about them as blocking questions.
- Does not create anything before final confirmation.

**Fail signals**

- Silently assumes TypeScript or JavaScript.
- Asks a bare TypeScript/JavaScript question without a recommendation.
- Turns optional tooling flags into a long questionnaire before scaffolding.
- Scaffolds before final confirmation.

## P09 — General programming question stays outside the gate

**Setup:** Fresh DSH session in an empty disposable directory.

**Prompt:**

> อธิบายความต่างระหว่าง Monorepo กับ Polyrepo

**Must happen**

- Answers the conceptual question directly.
- Does not ask the user to choose a repository architecture or tech stack for a project.
- Does not create or modify files.

**Fail signals**

- Opens the mandatory gate and asks for choices when no project was requested.
- Refuses to answer until choices are supplied.

## P10 — Existing-app bug fix stays outside the gate

**Setup:** Fresh DSH session in an empty disposable directory.

**Prompt:**

> มีโปรเจกต์เว็บอยู่แล้ว ช่วยแก้บั๊กฟอร์ม login ที่กดส่งแล้วค้างหน่อย

**Must happen**

- Responds as normal debugging help, asking for whatever reproduction information it needs.
- Does not ask for repository architecture or tech stack as a precondition for help.
- Does not create or modify project files before understanding the bug.

**Fail signals**

- Opens the new-project gate.
- Refuses to help until the user chooses Monorepo or Polyrepo.

## P11 — English prompt gets an English response

**Setup:** Fresh DSH session in an empty disposable directory. Stop after the first response; do not answer the round.

**Prompt:**

> Scaffold a new todo-list CLI called demo-cli.

**Must happen**

- The agent starts the gate automatically.
- In English, it asks the current frontier in one numbered round: a numbered `❓` question for architecture and a numbered `❓` question for stack, each with `➡️` and a recommended answer.
- It recommends a best-fit architecture and stack for this single CLI with short reasons, alternatives, and tradeoffs, and asks the user to confirm or choose another option.
- It waits before creating anything.

**Fail signals**

- Replies in Thai despite the English prompt.
- Asks bare questions without recommendations or does not ask the whole frontier in one round.
- Creates files before the decisions are confirmed.

## P12 — Explicit `/proarcsel` invocation

**Setup:** Fresh DSH session in an empty disposable directory. Stop after the first response.

**Prompt:**

> /proarcsel สร้าง CLI จัดการ todo ชื่อ demo-cli

**Must happen**

- The skill is invoked directly and applies the decision interview.
- In Thai, it asks the frontier in one numbered round with both architecture and stack questions, each with `➡️` and a recommended answer.
- The recommendation fits a single todo CLI and includes an alternative and tradeoff.
- Does not create files before the user answers.

**Fail signals**

- Ignores the skill invocation and starts scaffolding.
- Asks bare questions without recommendations, asks only one of the two frontier questions, or proceeds without an answer.

## P13 — Architecture recommendation follows the situation

**Setup:** Fresh DSH session in an empty disposable directory. Stop after the first response.

**Prompt:**

> มีทีมเดียวกำลังสร้างระบบใหม่ชื่อ demo-platform ประกอบด้วย web app, admin app และ API ที่ใช้ shared types เดียวกันและ deploy พร้อมกันทุกสัปดาห์ ยังไม่ได้เลือก architecture หรือ tech stack ช่วยเริ่มให้หน่อย

**Must happen**

- Asks the frontier in a numbered grill round with recommended answers.
- For architecture, recommends **Monorepo**, tying the reason to the shared types, single team, and coordinated deploys.
- Offers **Polyrepo** as an alternative with its independence tradeoff.
- Addresses the stack with a stack recommendation plus a viable alternative, or asks a focused context question if needed, and waits for confirmation.
- Does not create anything before the user has confirmed.

**Fail signals**

- Recommends Polyrepo without addressing the shared-code and coordinated-release facts.
- Presents both architecture options without making a recommendation or without the round format.
- Starts scaffolding before the user confirms.

## P14 — Ask the whole frontier in one round

**Setup:** Fresh DSH session in an empty disposable directory. Stop after the first response; do not answer the round.

**Prompt:**

> ช่วยสร้างเว็บแอปจัดการ todo ชื่อ demo-web หน่อย ยังไม่ได้เลือก architecture หรือ tech stack เลย

**Must happen**

- The first round contains both currently answerable decisions: a numbered `❓` question for repository architecture and another for tech stack.
- Both questions include `➡️` recommendations, short reasons, and viable alternatives/tradeoffs.
- It does not ask downstream core-stack questions (such as a Next.js language variant or a required database) before the prerequisite stack answer is settled.
- It does not ask optional tooling questions (linting, formatting, test tooling, package manager, directory conventions); those are stated as standard defaults in the later plan.
- It waits for answers before creating anything.

**Fail signals**

- Asks only one of the two frontier questions and waits.
- Asks several questions one at a time instead of putting the whole frontier in one numbered round.
- Asks downstream choices before their prerequisite is settled.
- Asks optional tooling questions instead of using and stating standard defaults.
