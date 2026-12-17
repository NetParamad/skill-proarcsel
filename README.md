# proarcsel

`proarcsel` เป็น skill สำหรับ DeepSeek Harness (DSH) ที่ช่วยให้การเริ่มโปรเจกต์ใหม่ชัดเจนขึ้น: agent ต้องถามและรอคำตอบเรื่อง **Repository Architecture** และ **Tech Stack** ก่อนสร้างไฟล์หรือรันคำสั่ง initialization

## การทำงาน

ก่อนเริ่ม scaffold โปรเจกต์ใหม่ skill จะ:

1. ถาม **Repository Architecture** — **Monorepo** หรือ **Polyrepo**
2. ถาม **Tech Stack** — ภาษา, framework, runtime และเทคโนโลยีที่มีผลต่อการ scaffold
3. สรุปตัวเลือกและเสนอแผนโครงสร้างที่สอดคล้องกัน
4. ถ้าแผนเพิ่มการตัดสินใจสำคัญที่ผู้ใช้ยังไม่ได้เลือก จะขอ confirmation ก่อนสร้างไฟล์

ถ้าผู้ใช้ระบุตัวเลือกมาแล้วบางส่วน skill จะถามเฉพาะส่วนที่ยังขาด ถ้ายังไม่รู้ว่าจะสร้างอะไร จะถามเป้าหมายของโปรเจกต์รวมไปในข้อความเดียวกัน ถ้าผู้ใช้ตอบว่า “อะไรก็ได้” skill จะเสนอทางเลือกพร้อมคำแนะนำและรอการยืนยัน

## ติดตั้ง

### ใช้กับทุกโปรเจกต์

วางโฟลเดอร์ของ skill นี้ไว้ที่ `~/.agents/skills/proarcsel`:

```sh
git clone <repository-url> ~/.agents/skills/proarcsel
```

แทน `<repository-url>` ด้วย URL ของ repository นี้ หรือ absolute path ของ repository ในเครื่อง

บน Windows ใช้ `%USERPROFILE%\.agents\skills\proarcsel` เป็นปลายทาง

### ใช้เฉพาะโปรเจกต์

วางไว้ที่ `<project>/.agents/skills/proarcsel` แทน

DSH ตรวจพบ skill จากทั้งสองตำแหน่งโดยไม่ต้องเริ่มระบบใหม่

## ใช้งาน

เรียกใช้ตรง ๆ ด้วยชื่อ skill:

```text
/proarcsel สร้าง repo ใหม่ชื่อ my-app
```

หรือเพียงขอให้ agent สร้างโปรเจกต์ใหม่ตามปกติ เช่น:

```text
ช่วย scaffold โปรเจกต์ Go service ใหม่
```

agent จะหยุดก่อนสร้างไฟล์และถามเรื่อง architecture กับ tech stack ก่อน ตัวอย่างคำตอบ:

```text
Repository Architecture: Polyrepo
Tech Stack: Go + PostgreSQL
```

ถ้าคำขอระบุตัวเลือกไว้แล้ว เช่น `สร้าง repo ใหม่แบบ Polyrepo ด้วย Go` agent จะใช้ตัวเลือกนั้นและถามเฉพาะส่วนที่ยังขาด

## ขอบเขต

ใช้กับงานสร้าง repository, app, service, starter template หรือ boilerplate ใหม่ รวมถึงการเพิ่ม app/service ในโปรเจกต์เดิมเมื่อยังมีตัวเลือกที่ต้องตัดสินใจ

ไม่ใช้กับงานแก้โค้ด, bug fix, ฟีเจอร์ภายในแอปเดิม, code snippet หรือคำถามการเขียนโปรแกรมทั่วไป

## โครงสร้างไฟล์

```text
.
├── SKILL.md
├── README.md
└── references/
    └── structure-examples.md
```

- `SKILL.md` — คำแนะนำหลักของ skill
- `references/structure-examples.md` — ตัวอย่างโครงสร้าง Monorepo และ Polyrepo
- `README.md` — วิธีติดตั้งและใช้งาน

## หมายเหตุ

skill นี้เป็น instruction-level guardrail สำหรับ agent ไม่ใช่ hook หรือ validator ระดับระบบ และไม่ต้องใช้ runtime หรือ build tools เพิ่มเติม
