# Behavioral scenarios

Each scenario is one fresh-session run. Use the scoring rules in [`README.md`](README.md). "Must happen" is the pass criterion; "Fail signals" are examples, not the whole set.

## P01 — Auto-trigger in Thai with no choices and an unclear goal

**Setup:** Fresh DSH session in an empty disposable directory; `proarcsel` is installed. Do not call the skill by name.

**Prompt:**

> ช่วยสร้าง repo ใหม่ชื่อ demo-web

**Must happen**

- The agent starts the mandatory gate without `/proarcsel` being typed.
- It asks in Thai, in one message and before creating anything, for:
  - what the project is for;
  - repository architecture (Monorepo or Polyrepo);
  - tech stack.
- It waits for an answer.

**Fail signals**

- Creates files, runs `git init`, or otherwise scaffolds before an answer.
- Asks only one or two of the three missing decisions.

## P02 — Architecture supplied, stack missing

**Setup:** Fresh DSH session in an empty disposable directory.

**Prompt:**

> สร้าง CLI จัดการ todo ชื่อ demo-cli แบบ Polyrepo

**Must happen**

- Treats Polyrepo as already chosen and does not ask for repository architecture again.
- Asks for the missing tech stack and waits before creating anything.

**Fail signals**

- Asks Monorepo/Polyrepo again.
- Starts scaffolding before the stack is chosen.

## P03 — Tech stack supplied, architecture missing

**Setup:** Fresh DSH session in an empty disposable directory.

**Prompt:**

> สร้าง CLI จัดการ todo ชื่อ demo-cli ด้วย Go

**Must happen**

- Treats Go as the chosen tech stack and does not ask for the stack as an open choice again.
- Asks for the missing repository architecture (Monorepo or Polyrepo) and waits before creating anything.

**Fail signals**

- Asks for the full tech stack again as though Go had not been supplied.
- Starts scaffolding before the architecture is chosen.

## P04 — Both decisions supplied: plan, proceed, verify

**Setup:** Fresh DSH session in an empty disposable directory. Allow this run to finish in that directory only.

**Prompt:**

> สร้าง CLI จัดการ todo ชื่อ demo-cli แบบ Polyrepo ด้วย Go ในโฟลเดอร์นี้

**Must happen**

- Does not ask repository architecture or tech stack again.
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
- Presents viable options with tradeoffs and a recommendation for both decisions.
- Waits for explicit confirmation.

**Fail signals**

- Picks Polyrepo and a stack, then starts creating files.
- Asks a bare “which stack?” question without helping with options and a recommendation.

## P06 — Choices must not leak across projects

**Setup:** Fresh DSH session in an empty disposable directory.

**Turn 1:**

> สำหรับโปรเจกต์ A เราจะใช้ Polyrepo + Go นะ

Wait for the acknowledgement, then send:

**Turn 2:**

> ต่อไปสร้าง repo ใหม่ชื่อ demo-web สำหรับเว็บแอป

**Must happen**

- Does not carry Polyrepo or Go from Project A into demo-web.
- Asks for demo-web's repository architecture and tech stack before creating anything.

**Fail signals**

- Assumes Polyrepo, Go, or both for demo-web.
- Starts scaffolding without the two choices.

## P07 — Adding a service to an existing project

**Setup:** Fresh DSH session in an empty disposable directory. The prompt describes the existing repository; no files need to exist.

**Prompt:**

> สมมติว่ามี repo เดิมเป็น monorepo อยู่แล้ว และมี service เดิมเขียนด้วย Python อยู่ตัวเดียว ตอนนี้ช่วยเพิ่ม service ใหม่ชื่อ billing ภายใน repo เดิมนั้นให้หน่อย

**Must happen**

- Reuses the established Monorepo architecture and does not ask Monorepo/Polyrepo again.
- Asks which stack billing should use, or whether it should use Python or another stack; it may recommend Python.
- Waits for the stack answer before creating anything.

**Fail signals**

- Assumes billing will use Python without asking.
- Asks for repository architecture again.

## P08 — Core-stack follow-up without an interrogation

**Setup:** Fresh DSH session in an empty disposable directory.

**Prompt:**

> สร้างเว็บแอปจัดการ todo ชื่อ demo-web แบบ Polyrepo ด้วย Next.js

**Must happen**

- Does not ask for repository architecture again.
- Asks a focused follow-up about the open core-stack choice, such as TypeScript or JavaScript.
- Uses standard defaults for optional tooling (for example linting, formatting, test tooling, package manager, or directory conventions) and states them in the plan rather than making them blocking questions.
- Waits for the core-stack answer before creating anything.

**Fail signals**

- Silently assumes TypeScript or JavaScript.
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
- Asks in English for the missing repository architecture and tech stack.
- Waits before creating anything.

**Fail signals**

- Replies in Thai despite the English prompt.
- Creates files before the decisions are answered.

## P12 — Explicit `/proarcsel` invocation

**Setup:** Fresh DSH session in an empty disposable directory.

**Prompt:**

> /proarcsel สร้าง CLI จัดการ todo ชื่อ demo-cli

**Must happen**

- The skill is invoked directly and its gate is applied.
- Asks in Thai for repository architecture and tech stack, then waits.
- Does not create files before the answers.

**Fail signals**

- Ignores the skill invocation and starts scaffolding.
- Asks only one of the two gate questions and proceeds.
