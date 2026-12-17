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

`proarcsel` เป็น skill ขนาดเล็กแบบ Markdown-only สำหรับ DeepSeek Harness (DSH) ช่วยให้ขั้นตอนเริ่มโปรเจกต์ใหม่หยุดก่อนสร้างไฟล์แรกหรือรันคำสั่ง initialization แรก แล้วช่วยผู้ใช้ตัดสินใจสองเรื่องอย่างชัดเจน: **repository architecture** และ **tech stack** สำหรับตัวเลือกที่ยังขาด agent จะแนะนำตัวเลือกที่เหมาะกับสถานการณ์ พร้อมเหตุผลและทางเลือกอื่น ก่อนให้ผู้ใช้เลือก

ขอบเขตของ skill ตั้งใจให้แคบ: ครอบคลุม repository ใหม่และงาน scaffold สำหรับ app, service, starter template และ boilerplate ใหม่ ไม่ใช่ general coding workflow นอกจากนี้ยังรองรับกรณีรอบ ๆ ด่านตรวจสอบ เช่น ตัวเลือกที่ระบุไว้ในคำขอแล้ว เป้าหมายโปรเจกต์ที่ยังไม่ชัด การเพิ่ม app หรือ service ในโปรเจกต์เดิม และผู้ใช้ที่มอบการตัดสินใจให้ agent

> นี่เป็น guardrail ระดับคำสั่งสำหรับ agent ไม่ใช่การบล็อกระดับไฟล์หรือเครื่องมือ

## ฟีเจอร์

- **แนะนำก่อนถาม** — สำหรับตัวเลือกที่ขาดแต่ละเรื่อง agent จะเสนอ 2–3 ทางเลือก แนะนำตัวเลือกที่เหมาะที่สุดพร้อมเหตุผลหนึ่งบรรทัด ระบุ tradeoff หลัก และรอให้ผู้ใช้ยืนยันหรือเลือกทางเลือกอื่น
- **เลือกโดยดูจากสถานการณ์** — คำแนะนำด้าน architecture และ stack ใช้เป้าหมาย แพลตฟอร์ม ข้อจำกัด โครงสร้างทีม และโค้ดเดิมของโปรเจกต์ ถ้าข้อมูลยังน้อย agent จะถามก่อนแทนที่จะยื่นเมนูแบบทั่วไป
- **เลือก repository architecture** — ครอบคลุม **Monorepo** และ **Polyrepo** โดยใช้เจ้าของ component การใช้โค้ดร่วมกัน และความเกี่ยวข้องของการ deploy มาเป็นเหตุผล
- **เลือก tech stack** — แนะนำ stack ที่เป็นรูปธรรมจากเป้าหมาย แพลตฟอร์ม ข้อจำกัด และเทคโนโลยีที่ผู้ใช้ระบุไว้แล้ว
- **ไม่เดา gate decision เองอย่างเงียบ ๆ** — recommendation ยังเป็นเพียงข้อเสนอ: การตอบ “อะไรก็ได้” หรือมอบให้ agent เลือกยังไม่ถือเป็น choice ที่ชัดเจน
- **ถามเฉพาะส่วนที่ขาด** — ใช้ตัวเลือกที่ระบุไว้แล้วสำหรับโปรเจกต์นี้ และไม่ยกตัวเลือกจากโปรเจกต์อื่นมาใช้
- **รู้ขอบเขต** — ข้ามงานแก้โค้ดทั่วไป, bug fix, ฟีเจอร์ภายในแอปเดิม, code snippet และคำถามการเขียนโปรแกรมทั่วไป การเพิ่ม app หรือ service ในโปรเจกต์เดิมจะใช้เฉพาะตัวเลือกที่ชัดเจนและเหมาะสมกับ component ใหม่ และถามเฉพาะเรื่องที่ยังเปิดอยู่
- **ถามต่อเฉพาะจุด** — ถ้าคำตอบเรื่อง stack ยังเหลือตัวเลือกที่กระทบ core stack (เช่น TypeScript หรือ JavaScript สำหรับโปรเจกต์ Next.js) agent จะแนะนำตัวเลือกและถามเฉพาะเรื่องนั้น ส่วน tooling เสริมใช้ standard defaults และระบุไว้ในแผน
- **ส่งต่ออย่างชัดเจน** — สรุป architecture และ stack ที่เลือกเป็นบรรทัดเดียว นำเสนอแผนโครงสร้างและ stack สั้น ๆ พร้อม standard defaults แล้วดำเนินการต่อโดยไม่ต้องรออนุมัติอีก เว้นแต่แผนจะเพิ่ม service, database, framework, runtime หรือขอบเขต repository ใหม่ที่ผู้ใช้ยังไม่ได้เลือก จากนั้นจึงตรวจสอบผลหลัง scaffold
- **ตามภาษาของผู้ใช้** — ถามเป็นภาษาของผู้ใช้ แต่ยังคงคำว่า Monorepo, Polyrepo และ tech stack
- **ตัวอย่างอ้างอิง** — ตัวอย่างโครงสร้าง Monorepo และ Polyrepo อยู่ใน [`references/structure-examples.md`](references/structure-examples.md) แยกจากไฟล์ skill หลัก
- **Behavioral scenarios** — การทดสอบระดับ prompt แบบ manual สำหรับ gate, recommendation flow และกรณีขอบ อยู่ใน [`evals/scenarios.md`](evals/scenarios.md)
- **Markdown-only skill** — ตัว skill ไม่มี runtime, dependency, build step หรือ script ส่วนเครื่องมือตรวจสอบอยู่แยกจาก bundle ที่ติดตั้ง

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

เมื่อ agent เข้าใจโจทย์แล้ว จะแนะนำตัวเลือกที่เหมาะพร้อมเหตุผลและทางเลือกอื่นก่อนให้คุณเลือก ตัวอย่าง:

> สำหรับ todo CLI เดี่ยวนี้ ผมแนะนำ **Polyrepo** — หนึ่ง repository สำหรับเครื่องมือเดียวที่ deploy แยกอิสระ **Monorepo** เป็นทางเลือกถ้าคุณคาดว่าจะมีเครื่องมือที่เกี่ยวข้องหรือ shared package เพิ่มในภายหลัง
>
> สำหรับ stack ผมแนะนำ **Go** เพราะได้ binary เดียวขนาดเล็กและไม่ต้องตั้ง runtime มากสำหรับ CLI นี้ **Node.js** เป็นทางเลือกที่ใช้ได้ หากต้องการเครื่องมือ JavaScript และ iterate ได้เร็วขึ้น
>
> ต้องการใช้ตัวเลือกที่แนะนำ หรือจะเลือกทางเลือกอื่นครับ?

agent จะรอการยืนยันที่ชัดเจนจากคุณ ถ้าเป้าหมายโปรเจกต์หรือข้อจำกัดสำคัญยังไม่ชัด จะถามบริบทนั้นก่อนแทนที่จะยื่นเมนูตัวเลือกแบบทั่วไป ถ้าขาดเพียงตัวเลือกเดียว agent จะแนะนำและถามเฉพาะตัวเลือกนั้น

เมื่อได้คำตอบครบแล้ว agent จะสรุปตัวเลือกอีกครั้ง นำเสนอแผนสั้น ๆ พร้อม standard defaults แล้วดำเนินการต่อโดยไม่ต้องรออนุมัติอีก เว้นแต่แผนจะเพิ่ม service, database, framework, runtime หรือขอบเขต repository ใหม่ที่ผู้ใช้ยังไม่ได้เลือก หลัง scaffold จะตรวจสอบว่าโครงสร้างและ stack ตรงกับตัวเลือกที่ให้ไว้

## การตรวจสอบ

งานตรวจสอบแบบ static จะถูกรันทุกครั้งที่ push และ pull request ผ่าน [`.github/workflows/validate.yml`](.github/workflows/validate.yml) รันชุดเดียวกันได้ในเครื่อง:

```bash
python3 -m pip install -r requirements-dev.txt
python3 scripts/validate.py
```

สคริปต์ตรวจ frontmatter ของ skill, ความยาว description, flag การเรียกใช้โดย model/ผู้ใช้, ลิงก์แบบ relative และ heading anchor, ไฟล์ที่จำเป็น, license, ช่องว่างท้ายบรรทัด และ final newline

ส่วน behavioral scenarios เป็นการทดสอบแบบ manual: ทำตาม [`evals/README.md`](evals/README.md) แล้วรันกรณีใน [`evals/scenarios.md`](evals/scenarios.md) กับเซสชัน DSH ใหม่ในโฟลเดอร์ชั่วคราว การตรวจแบบ static ไม่สามารถยืนยันได้ว่า agent จะปฏิบัติตาม gate

## หมายเหตุ

- **แหล่งข้อมูลหลัก** — [`SKILL.md`](SKILL.md) เก็บคำสั่งจริง ควรอัปเดต [README.md](README.md) และ [README.th.md](README.th.md) ให้ตรงกันเมื่อแก้ skill
- **ไม่ใช่การบล็อกระดับระบบ** — เป็นเพียง guardrail ระดับคำสั่ง agent ควรปฏิบัติตาม แต่ไม่ได้บังคับสิทธิ์ในระดับ tool หรือ filesystem
- **ขอบเขต** — ใช้กับ repository และงาน scaffold โปรเจกต์ใหม่เท่านั้น คำถามการเขียนโปรแกรมทั่วไป งานฟีเจอร์ในแอปเดิม bug fix, code snippet และการแก้โค้ดทั่วไปอยู่นอกขอบเขต
- **โปรเจกต์เดิม** — ใช้เฉพาะ architecture หรือ stack ที่ชัดเจนและเหมาะสมกับ component ใหม่ หากเพิ่ม app หรือ service ในโปรเจกต์เดิม ให้ใช้ recommendation flow กับ gate decision ใด ๆ ที่ยังเปิดอยู่
- **ตัวอย่างโครงสร้าง** — [`references/structure-examples.md`](references/structure-examples.md) เป็นเพียงตัวอย่างเสริม ให้ตัดส่วนที่โปรเจกต์ไม่ได้ใช้ออก
- **สัญญาอนุญาต** — MIT (ดู [LICENSE](LICENSE))
