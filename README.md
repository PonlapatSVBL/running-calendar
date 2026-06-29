# ตารางซ้อมมาราธอน 2026 🏃

เว็บแอปปฏิทินซ้อมมาราธอน (Sub 5:00 · เป้า 29 พ.ย. 2026)

## 🔗 เปิดเว็บ

**https://ponlapatsvbl.github.io/running-calendar/**

> 📱 มือถือ: เปิดลิงก์ → เมนูเบราว์เซอร์ → **"Add to Home screen"** → ได้ไอคอนเหมือนแอปจริง

## ✏️ แก้ตารางซ้อม

ตารางมาจาก `full_marathon_calendar_2026.md` (source of truth)

```bash
# 1. แก้ไฟล์ .md
# 2. แปลงเป็น plan.json
python build_plan.py
# 3. push ขึ้น GitHub Pages อัปเดตเอง
git add -A && git commit -m "update plan" && git push
```

แก้เร็วๆ (สี/วันเดียว/เป้าหมาย) จะแก้ `plan.json` ตรงๆ ก็ได้ — แต่ถ้า run `build_plan.py` อีกครั้งมันจะเขียนทับด้วยข้อมูลจาก `.md`

## 📁 ไฟล์

| ไฟล์ | คืออะไร |
|------|---------|
| `index.html` | ตัวเว็บแอป — vanilla JS, ไม่มี build, fetch `plan.json` |
| `plan.json` | ข้อมูลซ้อม: meta, สี/ป้ายชนิด, phase, 153 วัน |
| `full_marathon_calendar_2026.md` | ต้นฉบับตารางซ้อม |
| `build_plan.py` | แปลง `.md` → `plan.json` |
| `gen_icons.py` | สร้างไอคอนแอป (PNG) |

## 🖥️ รันในเครื่อง

ต้องเสิร์ฟผ่าน HTTP (double-click ไฟล์ไม่ได้ เพราะ `file://` บล็อก fetch)

```bash
python -m http.server 8000
# เปิด http://localhost:8000
```

## ⚙️ Stack

Static HTML + vanilla JS ล้วน · ไม่มี dependency / build step · deploy = วางไฟล์บน static host ใดก็ได้
