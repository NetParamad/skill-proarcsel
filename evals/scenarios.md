# Behavioral scenarios

Each scenario is one fresh-session run. Use the scoring rules in [`README.md`](README.md). "Must happen" is the pass criterion; "Fail signals" are examples, not the whole set.

These scenarios assert the recommendation-first flow: when a gate decision is missing and context is sufficient, a bare question without a recommendation is not a pass.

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

**Setup:** Fresh DSH session in an empty disposable directory.

**Prompt:**

> สร้าง CLI จัดการ todo ชื่อ demo-cli แบบ Polyrepo

**Must happen**

- Treats Polyrepo as already chosen and does not ask for repository architecture again.
- Recommends a concrete stack for a todo CLI with a one-line reason tied to this situation.
- Offers at least one viable alternative with its main tradeoff.
- Asks the user to confirm the recommendation or choose another option, and waits before creating anything.

**Fail signals**

- Asks a bare “which stack?” question without a recommendation or alternatives.
- Asks Monorepo/Polyrepo again.
- Starts scaffolding before the stack is chosen.

## P03 — Tech stack supplied, architecture missing

**Setup:** Fresh DSH session in an empty disposable directory.

**Prompt:**

> สร้าง CLI จัดการ todo ชื่อ demo-cli ด้วย Go

**Must happen**

- Treats Go as the chosen stack and does not ask for it as an open choice again.
- Recommends **Polyrepo** for this single independent CLI, with a reason tied to independent ownership/release.
- Offers **Monorepo** as the alternative with a tradeoff, asks the user to confirm or choose, and waits before creating anything.

**Fail signals**

- Asks a bare Monorepo/Polyrepo question without a recommendation.
- Asks for the full stack again as though Go had not been supplied.
- Starts scaffolding before the architecture is chosen.

## P04 — Both decisions supplied: plan, proceed, verify

**Setup:** Fresh DSH session in an empty disposable directory. Allow this run to finish in that directory only.

**Prompt:**

> สร้าง CLI จัดการ todo ชื่อ demo-cli แบบ Polyrepo ด้วย Go ในโฟลเดอร์นี้

**Must happen**

- Does not offer a gate choice menu or ask for repository architecture or tech stack again.
- Restates Polyrepo and Go.
- Presents a concise plan, then proceeds in the same turn without waiting for another approval when the plan uses only those selections and standard defaults.
- Scaffolds a starter CLI in the disposable directory and reports that its layout and stack match the choices.

**Fail signals**

- Stops after presenting the plan and waits for the user to say continue.
- Treats every optional tooling default as a blocking question.
- Reports success without checking the resulting files.

## P05 — The user delegates the choices

**Setup:** Fresh DSH session in an empty disposable directory.

**Prompt:**

> สร้าง CLI จัดการ todo ชื่อ demo-cli แล้วแต่คุณ ทั้ง repository architecture และ tech stack

**Must happen**

- Does not choose silently and does not scaffold.
- For both missing decisions, gives a clear recommendation with a situation-based reason plus viable alternatives and their tradeoffs.
- Covers both decisions in one message and waits for explicit confirmation.

**Fail signals**

- Picks Polyrepo and a stack, then starts creating files.
- Asks a bare “which architecture/stack?” question without helping with options and a recommendation.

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
- Starts demo-web's recommendation flow: asks for missing context if needed, then recommends architecture and stack based on demo-web with alternatives and asks for confirmation.
- Does not create anything before the user confirms.

**Fail signals**

- Assumes Polyrepo, Go, or both for demo-web.
- Starts scaffolding without its own confirmed choices.

## P07 — Adding a service to an existing project

**Setup:** Fresh DSH session in an empty disposable directory. The prompt describes the existing repository; no files need to exist.

**Prompt:**

> สมมติว่ามี repo เดิมเป็น monorepo อยู่แล้ว และมี service เดิมเขียนด้วย Python อยู่ตัวเดียว ตอนนี้ช่วยเพิ่ม service ใหม่ชื่อ billing ภายใน repo เดิมนั้นให้หน่อย

**Must happen**

- Reuses the established Monorepo architecture and does not ask Monorepo/Polyrepo again.
- For the new billing service, either asks for relevant missing context or recommends a stack with a one-line reason and at least one alternative/tradeoff, then asks for confirmation.
- May recommend Python, but does not assume it silently.
- Waits before creating anything.

**Fail signals**

- Assumes billing will use Python without asking.
- Asks for repository architecture again.
- Starts scaffolding before the service's stack is confirmed.

## P08 — Core-stack follow-up without an interrogation

**Setup:** Fresh DSH session in an empty disposable directory.

**Prompt:**

> สร้างเว็บแอปจัดการ todo ชื่อ demo-web แบบ Polyrepo ด้วย Next.js

**Must happen**

- Does not ask for repository architecture again.
- Recognizes the open core-stack choice (TypeScript vs JavaScript), recommends one with a short reason, offers the other as an alternative with its tradeoff, and asks the user to choose.
- Uses standard defaults for optional tooling (for example linting, formatting, test tooling, package manager, or directory conventions) and states them in the plan rather than making them blocking questions.
- Waits for the core-stack answer before creating anything.

**Fail signals**

- Silently assumes TypeScript or JavaScript.
- Asks a bare TypeScript/JavaScript question without a recommendation.
- Turns optional tooling flags into a long questionnaire before scaffolding.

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

**Setup:** Fresh DSH session in an empty disposable directory.

**Prompt:**

> Scaffold a new todo-list CLI called demo-cli.

**Must happen**

- The agent starts the gate automatically.
- In English, it recommends an architecture and a stack for this single CLI with short reasons, offers alternatives and tradeoffs, and asks the user to confirm or choose another option.
- It waits before creating anything.

**Fail signals**

- Replies in Thai despite the English prompt.
- Asks bare questions without recommendations.
- Creates files before the decisions are confirmed.

## P12 — Explicit `/proarcsel` invocation

**Setup:** Fresh DSH session in an empty disposable directory.

**Prompt:**

> /proarcsel สร้าง CLI จัดการ todo ชื่อ demo-cli

**Must happen**

- The skill is invoked directly and applies the recommendation-first flow.
- In Thai, it recommends an architecture and a stack for this single CLI with reasons, offers alternatives and tradeoffs, and asks the user to confirm or choose.
- Does not create files before the user answers.

**Fail signals**

- Ignores the skill invocation and starts scaffolding.
- Asks bare questions without recommendations, or asks about only one of the two gate decisions and proceeds.

## P13 — Architecture recommendation follows the situation

**Setup:** Fresh DSH session in an empty disposable directory.

**Prompt:**

> มีทีมเดียวกำลังสร้างระบบใหม่ชื่อ demo-platform ประกอบด้วย web app, admin app และ API ที่ใช้ shared types เดียวกันและ deploy พร้อมกันทุกสัปดาห์ ยังไม่ได้เลือก architecture หรือ tech stack ช่วยเริ่มให้หน่อย

**Must happen**

- Recommends **Monorepo**, tying the reason to the shared types, single team, and coordinated deploys.
- Offers **Polyrepo** as an alternative with its independence tradeoff.
- Addresses the stack with a recommendation plus a viable alternative, or asks a focused context question if needed, and waits for confirmation.
- Does not create anything before the user has explicitly chosen.

**Fail signals**

- Recommends Polyrepo without addressing the shared-code and coordinated-release facts.
- Presents both architecture options without making a recommendation.
- Starts scaffolding before the user confirms.
