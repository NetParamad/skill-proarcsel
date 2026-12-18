[EN](README.md) | [TH](README.th.md)

<h1 align="center">proarcsel</h1>

<p align="center">
  ด่านตรวจสอบ repository architecture และ tech stack สำหรับโปรเจกต์ใหม่<br>
  สร้างสำหรับ DeepSeek Harness (DSH)
</p>

<p align="center">
  <a href="SKILL.md"><strong>เปิด SKILL.md</strong></a>
</p>

<p align="center">
  <a href="#ภาพรวม">ภาพรวม</a> ·
  <a href="#ฟีเจอร์">ฟีเจอร์</a> ·
  <a href="#เทคโนโลยีที่ใช้">เทคโนโลยีที่ใช้</a> ·
  <a href="#โครงสร้างโปรเจกต์">โครงสร้าง</a> ·
  <a href="#เริ่มต้นใช้งาน">เริ่มต้นใช้งาน</a> ·
  <a href="#วิธีใช้งาน">วิธีใช้งาน</a> ·
  <a href="#การตรวจสอบ">การตรวจสอบ</a> ·
  <a href="#หมายเหตุ">หมายเหตุ</a>
</p>

---

## ภาพรวม

`proarcsel` เป็น skill ขนาดเล็กแบบ Markdown-only สำหรับ DeepSeek Harness (DSH) ช่วยให้ขั้นตอนเริ่มโปรเจกต์ใหม่หยุดก่อนสร้างไฟล์แรกหรือรันคำสั่ง initialization แรก แล้วช่วยผู้ใช้ตัดสินใจสองเรื่องอย่างชัดเจน: **repository architecture** และ **tech stack** สำหรับตัวเลือกที่ยังขาด agent จะทำ decision interview แบบ grill สั้น ๆ เป็นรอบ: แต่ละรอบจะถามคำถามที่ prerequisite settled แล้วในรูปแบบมีเลขกำกับ พร้อมคำแนะนำสำหรับทุกคำถาม แล้วรอคำตอบก่อนถามคำถามที่ขึ้นกับคำตอบนั้น

ขอบเขตของ skill ตั้งใจให้แคบ: ครอบคลุม repository ใหม่และงาน scaffold สำหรับ app, service, starter template และ boilerplate ใหม่ ไม่ใช่ general coding workflow นอกจากนี้ยังรองรับกรณีรอบ ๆ ด่านตรวจสอบ เช่น ตัวเลือกที่ระบุไว้ในคำขอแล้ว เป้าหมายโปรเจกต์ที่ยังไม่ชัด การเพิ่ม app หรือ service ในโปรเจกต์เดิม และผู้ใช้ที่มอบการตัดสินใจให้ agent

> นี่เป็น guardrail ระดับคำสั่งสำหรับ agent ไม่ใช่การบล็อกระดับไฟล์หรือเครื่องมือ

## ฟีเจอร์

- **Decision interview แบบ grill** — ทุก decision ที่ prerequisite settled แล้วจะถูกถามในรอบเลขเดียวกัน จากนั้น agent รอคำตอบและคำนวณ frontier ใหม่
- **มีคำแนะนำในทุกคำถาม** — แต่ละคำถามมีตัวเลือกที่ใช้ได้ มีข้อแนะนำที่ทำเครื่องหมายชัดเจนพร้อมเหตุผลหนึ่งบรรทัด และ tradeoff หลักของทางเลือกอื่น ถามในแบบที่ตอบ “yes” แล้วยอมรับข้อแนะนำได้
- **เลือกโดยดูจากสถานการณ์** — คำแนะนำด้าน architecture และ stack ใช้เป้าหมาย แพลตฟอร์ม ข้อจำกัด โครงสร้างทีม และโค้ดเดิมของโปรเจกต์ ถ้าข้อมูลยังน้อย agent จะถามก่อนแทนที่จะยื่นเมนูแบบทั่วไป
- **เลือก repository architecture** — ครอบคลุม **Monorepo** และ **Polyrepo** โดยใช้เจ้าของ component การใช้โค้ดร่วมกัน และความเกี่ยวข้องของการ deploy มาเป็นเหตุผล
- **เลือก tech stack** — แนะนำ stack ที่เป็นรูปธรรมจากเป้าหมาย แพลตฟอร์ม ข้อจำกัด และเทคโนโลยีที่ผู้ใช้ระบุไว้แล้ว
- **ข้อเท็จจริงเป็นหน้าที่ของ agent** — agent ตรวจไฟล์ เครื่องมือ และเอกสารที่มีอยู่เอง แทนที่จะถามผู้ใช้ในสิ่งที่ค้นหาได้ ส่วนการตัดสินใจเป็นของผู้ใช้
- **ไม่เดา gate decision เองอย่างเงียบ ๆ** — recommendation ยังเป็นเพียงข้อเสนอ: การตอบ “อะไรก็ได้” หรือมอบให้ agent เลือกยังไม่ถือเป็นคำตอบที่ชัดเจน
- **ถามเฉพาะส่วนที่ขาด** — ใช้ตัวเลือกที่ระบุไว้แล้วสำหรับโปรเจกต์นี้ และไม่ยกตัวเลือกจากโปรเจกต์อื่นมาใช้
- **รู้ขอบเขต** — ข้ามงานแก้โค้ดทั่วไป, bug fix, ฟีเจอร์ภายในแอปเดิม, code snippet และคำถามการเขียนโปรแกรมทั่วไป การเพิ่ม app หรือ service ในโปรเจกต์เดิมจะใช้เฉพาะตัวเลือกที่ชัดเจนและเหมาะสมกับ component ใหม่ และถามเฉพาะเรื่องที่ยังเปิดอยู่
- **ถามต่อเฉพาะจุด** — ถ้าคำตอบเรื่อง stack ยังเหลือตัวเลือกที่กระทบ core stack (เช่น TypeScript หรือ JavaScript สำหรับโปรเจกต์ Next.js) agent จะถามเฉพาะเรื่องนั้นในรอบถัดไป ส่วน tooling เสริมใช้ standard defaults และระบุไว้ในแผน
- **ยืนยันความเข้าใจร่วมกัน** — เมื่อ frontier ว่าง agent จะสรุปตัวเลือกที่ตกลงไว้ นำเสนอแผนโครงสร้างและ stack สั้น ๆ พร้อม standard defaults แล้วรอการยืนยันก่อน scaffold หลังสร้างจะตรวจสอบว่าโครงสร้างและ stack ตรงกับข้อตกลง
- **ตามภาษาของผู้ใช้** — ถามเป็นภาษาของผู้ใช้ แต่ยังคงคำว่า Monorepo, Polyrepo และ tech stack
- **ตัวอย่างอ้างอิง** — ตัวอย่างโครงสร้าง Monorepo และ Polyrepo อยู่ใน [`references/structure-examples.md`](references/structure-examples.md) แยกจากไฟล์ skill หลัก
- **Behavioral scenarios** — การทดสอบระดับ prompt แบบ manual สำหรับ gate, decision interview และกรณีขอบ อยู่ใน [`evals/scenarios.md`](evals/scenarios.md)
- **Markdown-only skill** — ตัว skill ไม่มี runtime, dependency, build step หรือ script ส่วน validation และ evals เป็นเครื่องมือเสริมสำหรับผู้ร่วมพัฒนา และไม่ได้ถูกเรียกใช้โดย skill

## เทคโนโลยีที่ใช้

| ด้าน | ตัวเลือก |
| --- | --- |
| รูปแบบ skill | `SKILL.md` พร้อม YAML frontmatter (`name` + `description`) |
| แพลตฟอร์ม agent | DeepSeek Harness (DSH) |
| ภาษาของคำสั่ง | อังกฤษ; คำถามจะถามตามภาษาของผู้ใช้ |
| เอกสาร | Markdown — `README.md` และ `README.th.md` |
| Validation | Python 3 + PyYAML; [GitHub Actions workflow](.github/workflows/validate.yml) |
| Dependencies | ไม่มีสำหรับตัว skill; ใช้ `PyYAML` สำหรับผู้ร่วมพัฒนาและ CI |
| Runtime / build | ไม่มีสำหรับตัว skill; ไม่มี build step |

## โครงสร้างโปรเจกต์

```text
skill-proarcsel/
  SKILL.md                      ด่านบังคับและคำสั่งสำหรับ agent
  README.md                     เอกสารภาษาอังกฤษ
  README.th.md                  เอกสารภาษาไทย
  LICENSE                       สัญญาอนุญาต MIT
  requirements-dev.txt          PyYAML สำหรับการตรวจสอบ
  references/
    structure-examples.md       ตัวอย่างโครงสร้าง Monorepo และ Polyrepo
  evals/
    README.md                   วิธีรัน behavioral scenarios
    scenarios.md                behavioral scenarios แบบ manual
  scripts/
    validate.py                 การตรวจสอบ repository แบบ static
    test_validate.py            unit tests ของ validator
  .github/
    workflows/
      validate.yml              GitHub Actions validation
```

repository ชื่อ `skill-proarcsel` แต่โฟลเดอร์ที่ติดตั้งและชื่อใน frontmatter คือ `proarcsel`

## เริ่มต้นใช้งาน

ความต้องการสำหรับการใช้งาน skill: DeepSeek Harness (DSH) และ Git — ไม่มีอะไรต้องติดตั้งหรือ build ผู้ร่วมพัฒนาต้องใช้ Python 3.9+ สำหรับ[การตรวจสอบ](#การตรวจสอบ)ด้วย

clone skill ไปไว้ในโฟลเดอร์ skills ระดับผู้ใช้:

```bash
git clone https://github.com/NetParamad/skill-proarcsel.git ~/.agents/skills/proarcsel
```

ถ้าใช้เฉพาะโปรเจกต์เดียว ให้ clone ไปที่ `<project>/.agents/skills/proarcsel` แทน บน Windows ใช้ `%USERPROFILE%\.agents\skills\proarcsel`

DSH ตรวจพบ skill ใหม่ เปลี่ยนชื่อ หรือลบออกจาก root เหล่านี้ได้โดยไม่ต้องรีสตาร์ต

## วิธีใช้งาน

เรียกใช้ skill โดยตรง:

```text
/proarcsel สร้าง repo ใหม่ชื่อ my-app
```

หรือ простоขอให้ scaffold โปรเจกต์ใหม่:

```text
ช่วย scaffold โปรเจกต์ Go service ใหม่
```

เมื่อ agent เข้าใจโจทย์แล้ว จะถาม frontier ปัจจุบันเป็นรอบที่มีหมายเลข แต่ละคำถามมีคำแนะนำ:

> ❓ **Q1** - **Repository architecture**: สำหรับเครื่องมือเดี่ยวนี้ ควรใช้ **Polyrepo** แทน **Monorepo** ใช่ไหม?
>
> ➡️ แนะนำ **Polyrepo** — หนึ่ง repository สำหรับเครื่องมือเดียวที่ deploy แยกอิสระ **Monorepo** เป็นทางเลือกถ้าเครื่องมือที่เกี่ยวข้องหรือ shared package จะอยู่ร่วมกัน โดยแลกการ deploy อิสระกับ tooling ร่วม
>
> ---
>
> ❓ **Q2** - **Tech stack**: todo CLI นี้ควรใช้ **Go** แทน **Node.js** สำหรับ stack ใช่ไหม?
>
> ➡️ แนะนำ **Go** — binary เดียวขนาดเล็ก ตั้ง runtime น้อยสำหรับ CLI นี้ **Node.js** เป็นทางเลือกที่ใช้ได้ถ้าเครื่องมือ JavaScript และการ iterate เร็วสำคัญกว่าความง่ายในการ deploy

คุณตอบ “yes” เพื่อรับข้อแนะนำทั้งหมด แยกตอบแต่ละข้อ หรือเลือกทางเลือกอื่นได้ agent จะรอคำตอบของคุณ แล้วจึงถามเฉพาะคำถามที่ขึ้นกับคำตอบนั้น ถ้าเป้าหมายโปรเจกต์หรือข้อจำกัดสำคัญยังไม่ชัด จะถามบริบทนั้นก่อน

เมื่อ frontier ว่าง agent จะสรุปตัวเลือกที่ตกลงไว้ นำเสนอแผนสั้น ๆ พร้อม standard defaults และขอให้คุณยืนยันความเข้าใจร่วมกัน จะ scaffold หลังคุณยืนยันแล้วเท่านั้น หลัง scaffold จะตรวจสอบว่าโครงสร้างและ stack ตรงกับข้อตกลง

## การตรวจสอบ

งานตรวจสอบแบบ static จะถูกรันเมื่อ push ไปที่ `main` และทุก pull request ผ่าน [`.github/workflows/validate.yml`](.github/workflows/validate.yml) รันชุดเดียวกันได้ในเครื่อง:

```bash
python3 -m pip install -r requirements-dev.txt
python3 scripts/validate.py
```

สคริปต์ตรวจ frontmatter ของ skill, ความยาว description, flag การเรียกใช้โดย model/ผู้ใช้, ลิงก์แบบ relative และ heading anchor, ไฟล์ที่จำเป็น, license, ช่องว่างท้ายบรรทัด และ final newline

CI จะรัน unit tests ของ validator และ static checks บน Python 3.9 และ 3.12

ส่วน behavioral scenarios เป็นการทดสอบแบบ manual: ทำตาม [`evals/README.md`](evals/README.md) แล้วรันกรณีใน [`evals/scenarios.md`](evals/scenarios.md) กับเซสชัน DSH ใหม่ในโฟลเดอร์ชั่วคราว การตรวจแบบ static ไม่สามารถยืนยันได้ว่า agent จะปฏิบัติตาม gate

## หมายเหตุ

- **แหล่งข้อมูลหลัก** — [`SKILL.md`](SKILL.md) เก็บคำสั่งจริง ควรอัปเดต [README.md](README.md) และ [README.th.md](README.th.md) ให้ตรงกันเมื่อแก้ skill
- **ไม่ใช่การบล็อกระดับระบบ** — เป็นเพียง guardrail ระดับคำสั่ง agent ควรปฏิบัติตาม แต่ไม่ได้บังคับสิทธิ์ในระดับ tool หรือ filesystem
- **ขอบเขต** — ใช้กับ repository ใหม่และงาน scaffold ระดับโปรเจกต์เท่านั้น คำถามการเขียนโปรแกรมทั่วไป งานฟีเจอร์ในแอปเดิม bug fix, code snippet และการแก้โค้ดทั่วไปอยู่นอกขอบเขต
- **โปรเจกต์เดิม** — ใช้เฉพาะ architecture หรือ stack ที่ชัดเจนและเหมาะสมกับ component ใหม่ หากเพิ่ม app หรือ service ในโปรเจกต์เดิม ให้ใช้ decision interview กับ gate decision ใด ๆ ที่ยังเปิดอยู่
- **ตัวอย่างโครงสร้าง** — [`references/structure-examples.md`](references/structure-examples.md) เป็นเพียงตัวอย่างเสริม ให้ตัดส่วนที่โปรเจกต์ไม่ได้ใช้ออก
- **สัญญาอนุญาต** — MIT (ดู [LICENSE](LICENSE))
