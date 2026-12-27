# สอน Python จากสไลด์ 204217 · เรียงจากง่ายไปยาก

ชุด PDF ต้นฉบับ (ไม่ได้อยู่ใน repo นี้เพราะเป็นลิขสิทธิ์ของผู้สอน) มาจากวิชา **204217 Computer Programming Languages** ซึ่งต่อยอดจาก CS 101
เนื้อหาเป็นการเขียน Python ขั้นพื้นฐานถึงกลาง: ตัวแปร → เงื่อนไข → วนซ้ำ → สตริงและลิสต์ → ลิสต์หลายมิติกับการประมวลผลภาพ

หน้านี้สรุปว่า PDF แต่ละไฟล์สอนเรื่องอะไร และควรเรียนตามลำดับไหน
เรียบเรียงใหม่แล้ว 2 บท คือ บท 01 (21 LAB) และบท 02 (15 LAB) ทุก LAB ตรวจคำตอบอัตโนมัติ

![บันไดความยาก 7 ขั้น: LEC02 Basic Python, LEC03 Conditionals, LEC04 Iterations, Prime/Sieve, LEC07 ทบทวน, LEC05 Strings และ Lists, LEC06 ลิสต์ 2D/3D และภาพ](img/pdf-ladder.svg)

## 🔎 ผลตรวจไฟล์ทั้งหมด

| ไฟล์ | หัวข้อ | สอนอะไร | หน้า |
|---|---|---|---|
| `_5BLEC01_5D-CourseOverview.pptx` | แนะนำวิชา | ตารางเรียน เกณฑ์คะแนน (Lab 10 ครั้ง, Quiz 6 ครั้ง) เครื่องมือ (Python 3.8+, VS Code, Colab) **ไม่มีเนื้อหาโค้ด** | 13 สไลด์ |
| `_5BLEC02_5D-BasicPythonRecap.pdf` | Basic Python | ตัวแปรและกฎตั้งชื่อ · ชนิดข้อมูลและ `type()` · dynamic typing · ตัวดำเนินการ 5 กลุ่ม · ลำดับการคำนวณ · Boolean, การเทียบ float, short-circuit, truth value · statement กับ expression · ฟังก์ชัน (`def` `return` `print` `format` `input`) · keyword argument, ค่าเริ่มต้น, scope · แบบทดสอบ 13 ข้อ | 80 |
| `_5BLEC03_5D_ConditionalStatements.pdf` | Conditionals | `if` · `if-else` · `if-elif-else` · nested if · รวมเงื่อนไขด้วย `and or not` · Live demo แปลงอุณหภูมิ · เกมผจญภัยแบบข้อความ | 47 |
| `_5BLEC04_5D-Iterations.pdf` | Iterations | `for` + `range()` · `while` · infinite loop · `break` `continue` · nested loop · บั๊กใช้ตัวแปรวนซ้ำซ้ำชื่อ | 33 |
| `New_Iteration_with_Prime_Number.pdf` | Iterations (ฉบับขยาย) | เหมือน LEC04 **บวก** แบบฝึกหัด 4 ข้อ (ผลรวมเลขคู่, อ่านตัวเลขจนพิมพ์ done, นับ "hi", วาดลวดลาย) และอัลกอริทึม **Sieve of Eratosthenes** หาจำนวนเฉพาะ | 43 |
| `_5BLEC07_5D-Review_Midterm_Conditionals_26Iterations.pdf` | ทบทวนกลางภาค | สรุปผัง `if/elif/else` `for` `while` nested `break` `continue` หน้าละ 1 เรื่อง (ไม่มีเนื้อหาใหม่) | 9 |
| `_5BLEC05_5D-Strings+and+Lists.pdf` | Strings & Lists | indexing (บวก/ลบ) · slicing `[a:b:step]` · string immutable · เปรียบเทียบสตริงด้วย Unicode · `in` · เมธอดของสตริง · list mutable · list ซ้อน list · `append` `pop` `sort` · `split` `join` | 44 |
| `_5BLEC06_5D-Multi-dimensional+lists+and+Images_new.pdf` | ลิสต์หลายมิติ + ภาพ | 2D/3D list · สร้างแบบถูก/ผิด (shallow copy) · `deepcopy` · วนลูปซ้อน · ภาพ grayscale = 2D, RGB = 3D · วาดเครื่องหมาย + และ X · gradient · กลับสี · พลิกภาพ · แปลงเป็นเทา (NTSC) · Pointillism | 45 |

> 💡 สไลด์จำนวนมาก (โดยเฉพาะ LEC02 หน้า 59–80) เป็นรูปภาพล้วน เนื้อหาในตารางนี้อ่านจากทั้งข้อความและภาพในสไลด์

## 🪜 ลำดับการเรียน (ง่าย → ยาก)

| ลำดับ | ไฟล์ | ความยาก | ทำไมอยู่ตรงนี้ | ต้องรู้ก่อน |
|---|---|---|---|---|
| 1 | LEC02 Basic Python | ★ | ทุกบทใช้ตัวแปร ตัวดำเนินการ และฟังก์ชันจากบทนี้ | ไม่มี |
| 2 | LEC03 Conditionals | ★★ | เพิ่มการตัดสินใจ ใช้ Boolean จาก LEC02 ตรง ๆ | 1 |
| 3 | LEC04 Iterations | ★★★ | ต้องคิดเป็นรอบ ๆ และคุมเงื่อนไขหยุดเอง | 1–2 |
| 4 | Iteration + Prime | ★★★ | LEC04 + แบบฝึกที่ต้องรวม loop กับ if และอัลกอริทึมจริง (Sieve) | 3 |
| 5 | LEC07 ทบทวนกลางภาค | ★★ | ไม่มีของใหม่ ใช้เป็นด่านเช็กก่อนสอบ | 2–4 |
| 6 | LEC05 Strings & Lists | ★★★★ | โครงสร้างข้อมูลแบบลำดับ ต้องใช้ loop เดินทีละตัว | 1–4 |
| 7 | LEC06 2D/3D Lists + Images | ★★★★★ | ลิสต์ซ้อนลิสต์ + ลูปซ้อน + กับดัก shallow copy + ไลบรารีภาพ | 1–6 |

## 📚 บทเรียนที่เรียบเรียงแล้ว

| บท | จาก PDF | สถานะ | เข้าเรียน |
|---|---|---|---|
| **01 Basic Python** | LEC02 | ✅ ทฤษฎี T1–T9 + แบบทดสอบ 13 ข้อ + **21 LAB ตรวจอัตโนมัติ** + รีวิวโค้ด `review.py` | [01_basic-python/](01_basic-python/README.md) |
| **02 Conditionals** | LEC03 | ✅ ทฤษฎี T1–T8 + แบบทดสอบ 6 ข้อ + **15 LAB ตรวจอัตโนมัติ** + รีวิวโค้ด `review.py` | [02_conditionals/](02_conditionals/README.md) |
| **03 Iterations + Prime** | LEC04 + New_Iteration | ✅ ทฤษฎี T1–T9 + แบบทดสอบ 6 ข้อ + **15 LAB ตรวจอัตโนมัติ** (หยุดลูปไม่รู้จบให้เอง) + รีวิวโค้ด `review.py` | [03_iterations/](03_iterations/README.md) |
| 04 Strings & Lists | LEC05 | ⏳ ยังไม่ทำ | |
| 05 2D/3D Lists + Images | LEC06 | ⏳ ยังไม่ทำ | |
| ด่านทบทวน | LEC07 | ⏳ ใช้เป็นข้อสอบรวมหลังบท 03 | |

## 🧰 สิ่งที่ต้องมี

| ✅ | ต้องมี |
|---|---|
| ☐ | Python 3.8 ขึ้นไป (เช็กด้วย `python --version` บน Windows อาจเป็น `py --version`) |
| ☐ | VS Code หรือ editor ที่ถนัด |
| ☐ | ไม่ต้องติดตั้งไลบรารีเพิ่มสำหรับบท 01–02 (บท 05 ต้องใช้ `pillow` และ `numpy`) |

### ไฟล์ในโฟลเดอร์นี้

```text
teach_py/
├─ README.md                 # หน้านี้ ภาพรวม + ลำดับความยาก
├─ img/                      # ภาพประกอบหน้ารวม
├─ *.pdf, *.pptx             # สไลด์ต้นฉบับ (เก็บในเครื่องเท่านั้น ไม่อยู่ใน repo)
├─ 01_basic-python/          # บท 01 (LEC02)
│  ├─ README.md              # หน้าบท
│  ├─ 01_theory/README.md    # ทฤษฎีที่เรียบเรียงใหม่ T1–T9 + ทบทวน 13 ข้อ
│  ├─ 02_lab/README.md       # 21 LAB
│  ├─ 02_lab/labs/           # ไฟล์โจทย์ที่นักศึกษาแก้
│  ├─ 02_lab/check.py        # ตัวตรวจอัตโนมัติ (ผ่าน/ไม่ผ่าน)
│  ├─ 02_lab/review.py       # รีวิวละเอียด: อธิบายโค้ดทีละบรรทัด + แนวทางแก้
│  ├─ _solution/             # เฉลย 21 LAB (ดูหลังทำเสร็จ)
│  └─ img/                   # ภาพประกอบบท
├─ 02_conditionals/          # บท 02 (LEC03) โครงเดียวกับบท 01: T1–T8 + 15 LAB
└─ 03_iterations/            # บท 03 (LEC04 + Prime) โครงเดียวกับบท 01: T1–T9 + 15 LAB
                             # check.py และ review.py ใช้เครื่องมือร่วมกับบท 01
```
