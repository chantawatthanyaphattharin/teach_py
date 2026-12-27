# บท 03 · LAB: Iterations 15 ข้อ ไล่จากง่ายไปยาก

ลงมือเขียนลูปจริง 15 LAB จากเนื้อหา [ทฤษฎีบท 03](../01_theory/README.md)
ทุก LAB **สอนด้วยตัวอย่างก่อน** แล้วค่อยให้ลงมือทำโจทย์ มี **ไฟล์โจทย์** ใน `labs/` ให้แก้ และ **ตัวตรวจอัตโนมัติ** `check.py` บอกผลทันทีว่าผ่านหรือไม่ ผิดตรงไหน พร้อมคำใบ้

![เส้นทาง 15 LAB แบ่ง 3 ระดับ: ง่าย 01–05 range, for, ตัวสะสม, while, break/continue · กลาง 06–10 รับข้อมูลจน done, รหัสผ่าน, ตัดหลัก, ลวดลาย, ลูปซ้อน · ยาก 11–15 ล่าบั๊ก เมนูธนาคาร จำนวนเฉพาะ ตะแกรง เกมทายเลข](../img/journey.svg)

| ระดับ | LAB | เรื่อง | ต้องเขียนฟังก์ชันไหม | เวลาโดยประมาณ |
|---|---|---|---|---|
| 🟢 ง่าย | 01–05 | `range` · `for` · ตัวสะสม · `while` · `break`/`continue` | ไม่ต้อง | 1–1.5 ชม. |
| 🟡 กลาง | 06–10 | รับข้อมูลจน done · จำกัดครั้ง · ตัดหลัก · ลูปซ้อน | ไม่ต้อง | 1.5–2 ชม. |
| 🔴 ยาก | 11–15 | ล่าบั๊ก · เมนู · จำนวนเฉพาะ · ตะแกรง · เกม | LAB 11, 13, 14 (มี `def` ให้แล้ว) | 2–2.5 ชม. |

## 🔁 อ่าน 📖 ก่อน แล้วทำ 4 จังหวะ

![4 จังหวะ: คิดก่อน · เขียนเอง · รันตัวตรวจ · สรุปเอง](../../01_basic-python/img/rhythm.svg)

| สัญลักษณ์ | ความหมาย |
|---|---|
| 📖 **สอนก่อนทำ** | อ่านตัวอย่างที่คล้ายโจทย์ พร้อมตามรอยทีละรอบ ใครไม่เคยเรียนเริ่มจากตรงนี้ |
| 🧑 **คิดก่อน** | ทายผลในกระดาษก่อนแตะคีย์บอร์ด |
| ✍️ **ลงมือ** | เปิดไฟล์ใน `labs/` แก้ตรง `TODO` |
| ▶️ **ตรวจ** | `python check.py N` จนขึ้น "ผ่าน 🎉" |
| 💬 **ถาม AI (ถ้าติด)** | ให้ AI เป็น **ติวเตอร์** ไม่ใช่คนเขียนแทน ทุกพรอมต์ต้องมีบรรทัด "ห้ามเฉลยโค้ด" |
| ✅ **เฉลย** | เปิดหลังทำเองแล้วเท่านั้น |

> 🛑 **บทนี้มีลูป** ถ้ารันไฟล์ของตัวเองแล้วโปรแกรมค้างหรือพิมพ์ไม่หยุด ให้กด **Ctrl + C** ใน terminal · ส่วน `check.py` และ `review.py` หยุดให้เองภายในไม่กี่วินาที แล้วบอกว่าน่าจะเป็นลูปไม่รู้จบ

---

## 🧰 ก่อนเริ่ม

| ✅ | ต้องมี |
|---|---|
| ☐ | ทำบท 02 มาแล้ว อย่างน้อย LAB 04 (`if-elif-else`) และ 07 (`and or`) |
| ☐ | Python 3.8+ (`python --version` · Windows บางเครื่องใช้ `py`) |
| ☐ | เปิด terminal ใน **โฟลเดอร์ `03_iterations/02_lab`** นี้ |
| ☐ | มีโฟลเดอร์ `01_basic-python` อยู่ข้างกัน เพราะตัวตรวจใช้เครื่องมือร่วมกัน |

| คำสั่ง | ทำอะไร |
|---|---|
| `python check.py 4` | ตรวจ LAB 4 |
| `python check.py 4 5 6` | ตรวจหลาย LAB |
| `python check.py all` | ตรวจทั้ง 15 LAB + สรุปคะแนนแยกระดับ |
| `python review.py 4` | รีวิวละเอียด: อธิบายโค้ดทีละบรรทัด ลองรัน และบอกแนวทางแก้ (จับลูปไม่รู้จบได้) |
| `python review.py 4 --prompt` | แถมพรอมต์สำเร็จรูปไว้ถาม AI แบบติวเตอร์ |
| `python labs/lab04_savings_goal.py` | รันโปรแกรมของตัวเองดูผลด้วยตา (พิมพ์ input เอง) |

✅ **ผลจริง** `python check.py 4` กับไฟล์โจทย์ที่ยังไม่แก้ (ตัดมาบางส่วน)

```text
🟢 LAB 04 · ออมเงินจนถึงเป้า while  (02_lab\labs\lab04_savings_goal.py)
  ✅ รันได้ ไม่มี error
  ❌ ป้อน 200, 50 → Day 1: 50 baht / Day 2: 100 baht / Day 3: 150 baht / Day 4: 200 baht / Reached 200 baht in 4 days
      💡 ได้จริง: Reached 200 baht in 0 days  · วนต่อเมื่อเงินยังไม่ถึงเป้า (total < goal) · ในลูปต้องเพิ่มทั้ง day และ total
  ✅ ป้อน 0, 50 → Reached 0 baht in 0 days
  ❌ ใช้ while (ไม่รู้ล่วงหน้าว่าต้องกี่วัน)
      💡 while total < goal:
  ผล: 2/7 ข้อย่อย → ยังไม่ผ่าน
```

---

# 🟢 ระดับ 1 · ง่าย (LAB 01–05)

ยังไม่ต้องเขียนฟังก์ชัน ฝึกให้ลูปวนถูกจำนวนรอบ

## LAB 01 · range() ทายลำดับตัวเลข 🟢

🎯 `range(start, stop, step)` · ไม่รวม stop · step ติดลบ · 📄 PDF หน้า 10–12 · 📖 T2

### 📖 สอนก่อนทำ LAB 01

ทายลำดับของ `range` ด้วย 3 ขั้น ลองกับ `range(2, 15, 4)`

| ขั้น | ทำอะไร | ผล |
|---|---|---|
| 1 | เขียนตัวแรก = start | 2 |
| 2 | บวก step ไปเรื่อย ๆ | 2, 6, 10, 14, 18, ... |
| 3 | ตัดตั้งแต่ตัวที่ถึงหรือเลย stop ทิ้ง (15 ไม่นับ) | **2 6 10 14** |

```python
print(list(range(2, 15, 4)))
print(len(range(2, 15, 4)))
```

```text
[2, 6, 10, 14]
4
```

ถ้า step ติดลบ ทำเหมือนเดิมแต่ลบไปเรื่อย ๆ และตัดตั้งแต่ตัวที่ถึงหรือต่ำกว่า stop ทิ้ง เช่น `range(9, 2, -3)` → 9 6 (3 ไม่นับ)

### ✍️ ลงมือทำ LAB 01

🧑 **คิดก่อน** `range(4, 4)` มีตัวเลขกี่ตัว?

✍️ **ลงมือ** `labs/lab01_predict_range.py` ทาย 9 ข้อ ตอบเป็นข้อความคั่นด้วยช่องว่าง เช่น `"0 1 2"`

▶️ **ตรวจ** `python check.py 1`

<details>
<summary>✅ เฉลยและคำอธิบาย LAB 01 (ทำเองก่อนแล้วค่อยเปิด)</summary>

**🧑 คำตอบ "คิดก่อน"** ไม่มีเลย เริ่มที่ 4 ซึ่งเท่ากับ stop พอดี และ stop ไม่นับ ลูป `for i in range(4, 4):` จึงไม่วนสักรอบ

| ข้อ | ตอบ | ทำไม |
|---|---|---|
| `range(5)` | `0 1 2 3 4` | ไม่ใส่ start เริ่ม 0 |
| `range(1, 10)` | `1 2 3 4 5 6 7 8 9` | 10 ไม่นับ |
| `range(1, 10, 2)` | `1 3 5 7 9` | |
| `range(10, 1, -2)` | `10 8 6 4 2` | นับถอยหลัง หยุดก่อนถึง 1 |
| `range(3, 8)` | `3 4 5 6 7` | |
| `range(5, 0, -1)` | `5 4 3 2 1` | 0 ไม่นับ |
| `range(0, 20, 5)` | `0 5 10 15` | 20 ไม่นับ |
| `range(4, 4)` | `""` | ไม่มีตัวเลข |
| `len(range(2, 20, 3))` | `6` | 2 5 8 11 14 17 |

**💡 ทำไม** ทุกข้อใช้กฎเดียว: เริ่มที่ start บวก step แล้ว "หยุดก่อนถึง stop"

</details>

---

## LAB 02 · ตารางสูตรคูณ 🟢

🎯 `for` + `range` · ใช้ตัวแปรของลูปทำงาน · 📄 PDF หน้า 3–12 · 📖 T1 T2

### 📖 สอนก่อนทำ LAB 02

ตัวอย่างนี้พิมพ์ราคาตั๋ว 1 ถึง 4 ใบ ใบละ 120 บาท

```python
for tickets in range(1, 5):
    print(tickets, "tickets =", tickets * 120, "baht")
```

```text
1 tickets = 120 baht
2 tickets = 240 baht
3 tickets = 360 baht
4 tickets = 480 baht
```

| รอบ | `tickets` | พิมพ์ |
|---|---|---|
| 1 | 1 | 1 tickets = 120 baht |
| 2 | 2 | 2 tickets = 240 baht |
| 3 | 3 | 3 tickets = 360 baht |
| 4 | 4 | 4 tickets = 480 baht |

สังเกต: อยากได้ 1 ถึง 4 จึงเขียน `range(1, 5)` และในลูปมี `print` บรรทัดเดียว แต่ได้ 4 บรรทัด

### ✍️ ลงมือทำ LAB 02

🧑 **คิดก่อน** อยากได้ x 1 ถึง x 12 ต้องเขียน `range` อย่างไร?

✍️ **ลงมือ** `labs/lab02_times_table.py` เขียนลูปพิมพ์สูตรคูณแม่ n

▶️ **ตรวจ** `python check.py 2`

<details>
<summary>✅ เฉลยและคำอธิบาย LAB 02 (ทำเองก่อนแล้วค่อยเปิด)</summary>

**🧑 คำตอบ "คิดก่อน"** `range(1, 13)` เพราะ 13 ไม่นับ

```python
n = int(input("Times table of: "))

for i in range(1, 13):
    print(n, "x", i, "=", n * i)
```

**💡 ทำไม** `print` ใส่ช่องว่างระหว่างแต่ละค่าให้เอง จึงได้ `3 x 1 = 3` พอดี · n เป็น 0 หรือติดลบก็ยังทำงานถูก เพราะลูปไม่ได้ขึ้นกับค่า n

</details>

---

## LAB 03 · สะสมผลรวมและนับ 🟢

🎯 ตัวสะสม 3 ขั้น: ตั้งก่อนลูป · สะสมในลูป · ใช้หลังลูป · 📄 PDF หน้า 23 (Exercise 1) · 📖 T3

### 📖 สอนก่อนทำ LAB 03

ตัวอย่าง: ผลรวมของ 1 ถึง 6 และนับว่ามีเลขที่มากกว่า 3 กี่ตัว

```python
total = 0
count_big = 0
for i in range(1, 7):
    total = total + i
    if i > 3:
        count_big = count_big + 1
print("Total:", total)
print("Bigger than 3:", count_big)
```

```text
Total: 21
Bigger than 3: 3
```

| รอบ | `i` | `total` | `i > 3` | `count_big` |
|---|---|---|---|---|
| ก่อนลูป | - | 0 | - | 0 |
| 1 | 1 | 1 | False | 0 |
| 2 | 2 | 3 | False | 0 |
| 3 | 3 | 6 | False | 0 |
| 4 | 4 | 10 | True | 1 |
| 5 | 5 | 15 | True | 2 |
| 6 | 6 | 21 | True | 3 |

ตัวสะสมหลายตัวใช้ลูปเดียวกันได้ ถ้าต้องดูหลายเงื่อนไข ใช้ `if` แยกกันคนละตัว (ไม่ใช่ `elif`) เพราะเลขตัวเดียวอาจตรงหลายเงื่อนไข

### ✍️ ลงมือทำ LAB 03

🧑 **คิดก่อน** เลข 6 ควรถูกนับเป็น "เลขคู่" และ "หาร 3 ลงตัว" ทั้งคู่ไหม? แล้วจะใช้ `if-elif` หรือ `if` สองตัว?

✍️ **ลงมือ** `labs/lab03_sum_count.py` เติมลูปที่สะสมค่าทั้ง 3 ตัว

▶️ **ตรวจ** `python check.py 3`

<details>
<summary>✅ เฉลยและคำอธิบาย LAB 03 (ทำเองก่อนแล้วค่อยเปิด)</summary>

**🧑 คำตอบ "คิดก่อน"** นับทั้งคู่ จึงต้องใช้ `if` สองตัวแยกกัน ถ้าใช้ `elif` เลข 6 จะถูกนับแค่เป็นเลขคู่

```python
n = int(input("n: "))

total = 0
even_total = 0
count3 = 0

for i in range(1, n + 1):
    total = total + i
    if i % 2 == 0:
        even_total = even_total + i
    if i % 3 == 0:
        count3 = count3 + 1

print("Sum 1 to", n, "=", total)
print("Even sum =", even_total)
print("Multiples of 3 =", count3)
```

**💡 ทำไม** `range(1, n + 1)` เพื่อให้รวม n · ถ้า n เป็น 0 ลูปไม่วนเลย ตัวสะสมจึงยังเป็น 0 ถูกต้อง · ป้อน 100 ได้ Even sum = 2550 ตรงกับ Exercise 1 ในสไลด์

</details>

---

## LAB 04 · ออมเงินจนถึงเป้า 🟢

🎯 `while` 3 ส่วน: เงื่อนไข · ตัวลูป · ตัวเปลี่ยนค่า · 📄 PDF หน้า 13–17 · 📖 T4 T5

### 📖 สอนก่อนทำ LAB 04

ตัวอย่าง: ลูกบอลตกจากความสูง 100 ซม. เด้งขึ้นได้ครึ่งหนึ่งของครั้งก่อนทุกครั้ง เด้งกี่ครั้งถึงจะต่ำกว่า 10 ซม.

```python
height = 100
bounces = 0
while height >= 10:
    height = height / 2
    bounces = bounces + 1
    print("Bounce", bounces, "->", height)
print("Total bounces:", bounces)
```

```text
Bounce 1 -> 50.0
Bounce 2 -> 25.0
Bounce 3 -> 12.5
Bounce 4 -> 6.25
Total bounces: 4
```

| เช็กครั้งที่ | `height` | `height >= 10` | ในลูป |
|---|---|---|---|
| 1 | 100 | True | height 50.0 · bounces 1 |
| 2 | 50.0 | True | 25.0 · 2 |
| 3 | 25.0 | True | 12.5 · 3 |
| 4 | 12.5 | True | 6.25 · 4 |
| 5 | 6.25 | **False** | ออก |

ไม่รู้ล่วงหน้าว่าต้องกี่ครั้ง จึงใช้ `while` · `height` เปลี่ยนทุกรอบ ลูปจึงจบได้

### ✍️ ลงมือทำ LAB 04

🧑 **คิดก่อน** ถ้าเป้าหมายเป็น 0 บาท ลูปควรวนกี่รอบ?

✍️ **ลงมือ** `labs/lab04_savings_goal.py` เขียน `while` ที่ออมเงินทีละวันจนถึงเป้า

▶️ **ตรวจ** `python check.py 4`

💬 **ถาม AI (ถ้าติด)**

```text
โปรแกรม while ของผมรันแล้วค้าง พิมพ์ไม่หยุด
ช่วยอธิบายว่าลูป while หยุดได้อย่างไร และผมควรเช็กอะไรในโค้ดของตัวเอง
ห้ามเฉลยโค้ด ให้ถามคำถามนำทีละข้อ
```

<details>
<summary>✅ เฉลยและคำอธิบาย LAB 04 (ทำเองก่อนแล้วค่อยเปิด)</summary>

**🧑 คำตอบ "คิดก่อน"** 0 รอบ เพราะ `0 < 0` เป็นเท็จตั้งแต่ครั้งแรก (while เช็กก่อนเริ่มทุกรอบ)

```python
goal = int(input("Goal (baht): "))
per_day = int(input("Save per day: "))

total = 0
day = 0

while total < goal:
    day = day + 1
    total = total + per_day
    print("Day " + str(day) + ":", total, "baht")

print("Reached", goal, "baht in", day, "days")
```

**💡 ทำไม** เงื่อนไขคือ "ยังไม่ถึงเป้า" (`total < goal`) ถึงเป้าพอดีก็หยุด · ถ้าลืม `total = total + per_day` เงื่อนไขจะจริงตลอด ลูปไม่จบ · `"Day " + str(day) + ":"` ต่อข้อความให้ `:` ติดกับเลขวัน

</details>

---

## LAB 05 · break / continue ทายผล 🟢

🎯 `break` ออกทันที · `continue` ข้ามไปรอบถัดไป · 📄 PDF หน้า 19–22 · 📖 T6

### 📖 สอนก่อนทำ LAB 05

ไล่โค้ดที่มี `break` / `continue` ด้วยตาราง "รอบ · ค่า · เกิดอะไร"

```python
for i in range(1, 9):
    if i % 3 == 0:
        continue
    if i == 7:
        break
    print(i)
```

```text
1
2
4
5
```

| `i` | `i % 3 == 0` | `i == 7` | เกิดอะไร |
|---|---|---|---|
| 1 | False | False | พิมพ์ 1 |
| 2 | False | False | พิมพ์ 2 |
| 3 | **True** | - | continue ข้ามรอบนี้ |
| 4 | False | False | พิมพ์ 4 |
| 5 | False | False | พิมพ์ 5 |
| 6 | **True** | - | continue |
| 7 | False | **True** | break จบลูป (8 ไม่ได้ทำ) |

### ✍️ ลงมือทำ LAB 05

🧑 **คิดก่อน** บรรทัดที่อยู่ใต้ `continue` ในบล็อกเดียวกัน ถูกทำเมื่อไหร่?

✍️ **ลงมือ** `labs/lab05_predict_break.py` ทาย 6 โปรแกรม (ทำตารางแบบข้างบนในกระดาษ)

▶️ **ตรวจ** `python check.py 5`

<details>
<summary>✅ เฉลยและคำอธิบาย LAB 05 (ทำเองก่อนแล้วค่อยเปิด)</summary>

**🧑 คำตอบ "คิดก่อน"** ไม่เคยถูกทำ เพราะ `continue` กระโดดไปรอบถัดไปทุกครั้งที่มาถึง

| ข้อ | ตอบ | ทำไม |
|---|---|---|
| b1 | `0 1 2` | เจอ 3 แล้ว break ก่อนพิมพ์ |
| b2 | `0 1 2 4` | ข้ามแค่ 3 |
| b3 | `0 1 2 3 4` | `print(i ** 2)` อยู่หลัง continue |
| b4 | `8` | n เป็น 2 4 6 8 พอเกิน 7 ก็ break แล้วพิมพ์นอกลูป |
| b5 | `1 3 5` | ข้ามเลขคู่ · 7 มากกว่า 6 จึง break |
| b6 | `27` | ข้าม 0 3 6 9 · 1+2+4+5+7+8 |

**💡 ทำไม** b5 ลำดับของ `if` สำคัญ: เลขคู่ถูกข้ามก่อนจะไปถึงการเช็ก `i > 6` · 8 จึงไม่เคยถูกเช็ก แต่ลูปจบที่ 7 อยู่แล้ว

</details>

---

# 🟡 ระดับ 2 · กลาง (LAB 06–10)

รวมลูปเข้ากับ `if` และ `input` และเริ่มซ้อนลูป

## LAB 06 · รับตัวเลขจนพิมพ์ done 🟡

🎯 `while True` + `break` · `.isdigit()` · กันหารด้วย 0 · 📄 PDF หน้า 24–25 (Exercise 2) · 📖 T7

### 📖 สอนก่อนทำ LAB 06

ทฤษฎี T7 มีตัวอย่างหาค่ามากที่สุด ลองดูอีกแบบ: นับว่าผู้ใช้ตอบ `yes` กี่ครั้ง จนกว่าจะพิมพ์ `stop`

```text
count = 0
while True:
    answer = input("Answer: ")
    if answer == "stop":           ← เช็กคำสั่งหยุดก่อนเสมอ
        break
    if answer == "yes":
        count = count + 1
    else:
        print("Not yes")
print("yes:", count)               ← หลังลูป (ไม่เยื้อง)
```

ถ้าพิมพ์ `yes` `no` `yes` `stop` จะเห็น `Not yes` 1 ครั้ง และท้ายสุด `yes: 2`

| ลำดับในลูป | ทำไมต้องอยู่ตรงนี้ |
|---|---|
| 1. `input()` | ต้องได้ข้อมูลก่อน |
| 2. เช็ก `stop` → `break` | ถ้าเช็กทีหลัง `stop` จะถูกนับว่าเป็นคำตอบผิด |
| 3. ทำงานกับข้อมูล | |

LAB นี้มีอีกสองเรื่อง: ข้อความที่เป็นตัวเลขเช็กด้วย `ข้อความ.isdigit()` และหลังลูปต้องกันกรณีที่ count เป็น 0 ก่อนหาร

### ✍️ ลงมือทำ LAB 06

🧑 **คิดก่อน** ถ้าเขียน `number = int(text)` ไว้บรรทัดแรกในลูป แล้วผู้ใช้พิมพ์ done จะเกิดอะไร?

✍️ **ลงมือ** `labs/lab06_until_done.py`

▶️ **ตรวจ** `python check.py 6`

<details>
<summary>✅ เฉลยและคำอธิบาย LAB 06 (ทำเองก่อนแล้วค่อยเปิด)</summary>

**🧑 คำตอบ "คิดก่อน"** พัง `ValueError` เพราะแปลงคำว่า done เป็นตัวเลขไม่ได้ จึงต้องเช็ก done และ `.isdigit()` ก่อนแปลง

```python
total = 0
count = 0

while True:
    text = input("Enter a number: ")
    if text == "done":
        break
    if text.isdigit():
        total = total + int(text)
        count = count + 1
    else:
        print("Invalid input")

if count > 0:
    print(total, count, total / count)
else:
    print("No numbers entered")
```

**ตามรอย** ป้อน `4` `5` `bad data` `7` `done`

| รอบ | `text` | ทำอะไร | total | count |
|---|---|---|---|---|
| 1 | "4" | เป็นตัวเลข สะสม | 4 | 1 |
| 2 | "5" | สะสม | 9 | 2 |
| 3 | "bad data" | Invalid input | 9 | 2 |
| 4 | "7" | สะสม | 16 | 3 |
| 5 | "done" | break | | |

หลังลูป: `16 3 5.333333333333333` ตรงกับสไลด์

</details>

---

## LAB 07 · รหัสผ่าน 3 ครั้ง 🟡

🎯 ลูปจำกัดจำนวนครั้ง + ออกก่อนด้วย `break` + ตัวแปร flag · 📄 PDF หน้า 19–20 · 📖 T6 T7

### 📖 สอนก่อนทำ LAB 07

ตัวอย่าง: ให้ทายสีที่ชอบได้ 2 ครั้ง สีที่ถูกคือ blue

```text
correct = False
for attempt in range(1, 3):        ← ลองได้ 2 ครั้ง (1, 2)
    color = input("Color: ")
    if color == "blue":
        print("Yes!")
        correct = True             ← จำไว้ว่าถูกแล้ว
        break                      ← ไม่ต้องถามต่อ
    print("No.", 2 - attempt, "left")
if not correct:                    ← หลังลูป: ออกเพราะครบ ไม่ใช่เพราะ break
    print("Game over")
```

| ป้อน | สิ่งที่เห็น |
|---|---|
| `blue` | Yes! |
| `red`, `blue` | No. 1 left · Yes! |
| `red`, `green` | No. 1 left · No. 0 left · Game over |

ลูปจบได้ 2 ทาง (ครบรอบ หรือ break) ตัวแปร `correct` บอกว่าจบทางไหน

### ✍️ ลงมือทำ LAB 07

🧑 **คิดก่อน** ถ้าไม่มี `break` แล้วผู้ใช้ใส่ถูกตั้งแต่ครั้งแรก โปรแกรมจะทำอะไรต่อ?

✍️ **ลงมือ** `labs/lab07_password_tries.py`

▶️ **ตรวจ** `python check.py 7`

<details>
<summary>✅ เฉลยและคำอธิบาย LAB 07 (ทำเองก่อนแล้วค่อยเปิด)</summary>

**🧑 คำตอบ "คิดก่อน"** ถามรหัสต่ออีก 2 ครั้งทั้งที่เข้าได้แล้ว (ตัวตรวจจะขึ้น EOFError เพราะถามเกิน)

```python
PASSWORD = "python"
logged_in = False

for attempt in range(1, 4):
    text = input("Password: ")
    if text == PASSWORD:
        print("Welcome!")
        logged_in = True
        break
    print("Wrong password.", 3 - attempt, "tries left.")

if not logged_in:
    print("Account locked.")
```

**💡 ทำไม** ครั้งที่ attempt ผิด เหลือ `3 - attempt` ครั้ง · `"Python"` (P ตัวใหญ่) ไม่เท่ากับ `"python"` จึงนับเป็นผิด

</details>

---

## LAB 08 · ตัดตัวเลขทีละหลัก 🟡

🎯 `while` + `%` + `//` · 📄 PDF หน้า 13–16 · 📖 T4

### 📖 สอนก่อนทำ LAB 08

ทฤษฎี T4 นับจำนวนหลักของ 4321 แล้ว ตัวอย่างนี้ดึงหลักออกมาทีละตัวจากขวาไปซ้าย

```python
n = 905
while n > 0:
    print("last digit:", n % 10)
    n = n // 10
```

```text
last digit: 5
last digit: 0
last digit: 9
```

| เช็กครั้งที่ | `n` | `n % 10` | `n // 10` |
|---|---|---|---|
| 1 | 905 | 5 | 90 |
| 2 | 90 | 0 | 9 |
| 3 | 9 | 9 | 0 |
| 4 | 0 | ออกจากลูป | |

**กลับตัวเลข** ใช้สูตร "ผลเดิม × 10 + หลักใหม่" เหมือนต่อหลักเข้าไปทางขวา: 0 → 5 → 50 → 509

### ✍️ ลงมือทำ LAB 08

🧑 **คิดก่อน** ถ้าป้อน 0 ลูป `while n > 0:` วนกี่รอบ แล้วจำนวนหลักที่ได้ถูกไหม?

✍️ **ลงมือ** `labs/lab08_digits.py`

▶️ **ตรวจ** `python check.py 8`

<details>
<summary>✅ เฉลยและคำอธิบาย LAB 08 (ทำเองก่อนแล้วค่อยเปิด)</summary>

**🧑 คำตอบ "คิดก่อน"** 0 รอบ จำนวนหลักจะได้ 0 ซึ่งผิด (0 มี 1 หลัก) จึงต้องจัดการแยกก่อนลูป

```python
n = int(input("Number: "))

digits = 0
digit_sum = 0
reversed_number = 0

if n == 0:
    digits = 1

while n > 0:
    last = n % 10
    digits = digits + 1
    digit_sum = digit_sum + last
    reversed_number = reversed_number * 10 + last
    n = n // 10

print("Digits:", digits)
print("Sum of digits:", digit_sum)
print("Reversed:", reversed_number)
```

**💡 ทำไม** 1200 กลับหลังได้ `0021` ซึ่งเป็นตัวเลข 21 (เลข 0 ข้างหน้าไม่มีความหมาย) · `n = n // 10` คือบรรทัดที่ทำให้ลูปจบ

</details>

---

## LAB 09 · ลวดลายด้วยลูปซ้อน 🟡

🎯 ลูปซ้อน · `print(..., end="")` · `print()` ขึ้นบรรทัด · 📄 PDF หน้า 27–29, 40 (Exercise 4) · 📖 T8

### 📖 สอนก่อนทำ LAB 09

ตัวอย่าง: สามเหลี่ยมนับเลข 1 ถึง i ในแต่ละบรรทัด

```python
for i in range(1, 5):
    for j in range(1, i + 1):
        print(j, end="")
    print()
```

```text
1
12
123
1234
```

| ลูปนอก `i` | ลูปใน `j` วิ่ง | พิมพ์ในบรรทัด |
|---|---|---|
| 1 | 1 | `1` |
| 2 | 1, 2 | `12` |
| 3 | 1, 2, 3 | `123` |
| 4 | 1, 2, 3, 4 | `1234` |

**วิธีคิดลายใด ๆ** ถาม 2 ข้อ: (1) มีกี่บรรทัด → ลูปนอก (2) บรรทัดที่ i พิมพ์อะไร กี่ตัว → ลูปใน

### ✍️ ลงมือทำ LAB 09

🧑 **คิดก่อน** ลาย A บรรทัดที่ i พิมพ์อะไร กี่ตัว? ลาย B บรรทัดแรกมีดาวกี่ดวง?

✍️ **ลงมือ** `labs/lab09_patterns.py`

▶️ **ตรวจ** `python check.py 9`

<details>
<summary>✅ เฉลยและคำอธิบาย LAB 09 (ทำเองก่อนแล้วค่อยเปิด)</summary>

**🧑 คำตอบ "คิดก่อน"** ลาย A บรรทัดที่ i พิมพ์เลข i จำนวน i ตัว · ลาย B บรรทัดแรกมี n ดวง แล้วลดลงทีละ 1

```python
n = int(input("n: "))

for i in range(1, n + 1):
    for j in range(i):
        print(i, end="")
    print()

for k in range(n, 0, -1):
    for j in range(k):
        print("*", end="")
    print()
```

**💡 ทำไม** ลาย A ลูปในพิมพ์ `i` (ไม่ใช่ `j`) เพราะทุกตัวในบรรทัดเป็นเลขเดียวกัน · ลาย B ใช้ `range(n, 0, -1)` นับถอยหลังจาก n ถึง 1 · `print()` เยื้อง 4 ช่อง อยู่หลังลูปในแต่ยังอยู่ในลูปนอก

</details>

---

## LAB 10 · ลูปซ้อน ทายผล 🟡

🎯 นับจำนวนรอบของลูปซ้อน · `break`/`continue` มีผลแค่ลูปใน · ชื่อตัวแปรซ้ำ · 📄 PDF หน้า 29, 32, 39, 41–43 · 📖 T8

### 📖 สอนก่อนทำ LAB 10

**นับจำนวนบรรทัดของลูปซ้อน** เขียนว่าลูปในวิ่งกี่รอบ ในแต่ละรอบของลูปนอก แล้วบวกกัน

```python
for i in range(1, 4):
    for j in range(i, 4):
        print(i, j)
```

```text
1 1
1 2
1 3
2 2
2 3
3 3
```

| `i` | `range(i, 4)` | ลูปในวิ่ง |
|---|---|---|
| 1 | 1 2 3 | 3 รอบ |
| 2 | 2 3 | 2 รอบ |
| 3 | 3 | 1 รอบ |
| | รวม | **6 บรรทัด** |

ถ้าลูปในวิ่งเท่ากันทุกรอบ ใช้คูณได้เลย เช่น 3 รอบ × 4 รอบ = 12

### ✍️ ลงมือทำ LAB 10

🧑 **คิดก่อน** ใน n3 พอเจอ `break` แล้ว ลูปนอกยังวิ่งต่อไหม?

✍️ **ลงมือ** `labs/lab10_predict_nested.py` ทาย 6 ข้อ

▶️ **ตรวจ** `python check.py 10`

<details>
<summary>✅ เฉลยและคำอธิบาย LAB 10 (ทำเองก่อนแล้วค่อยเปิด)</summary>

**🧑 คำตอบ "คิดก่อน"** วิ่งต่อ `break` ออกแค่ลูปในที่อยู่ใกล้ที่สุด

| ข้อ | ตอบ | ทำไม |
|---|---|---|
| n1 | `6` | 0 + 1 + 2 + 3 (Exercise 3) |
| n2 | `9` | 3 × 3 |
| n3 | `1 0` `2 0` `2 1` | i = 0 break ตั้งแต่ j = 0 · i = 1 พิมพ์ j = 0 แล้ว break · i = 2 พิมพ์ j = 0, 1 |
| n4 | `0 1` `0 2` `1 0` `1 2` `2 0` `2 1` | ข้ามแค่คู่ที่ j เท่ากับ i |
| n5 | `1 1 1` | ลูปในทับค่า i จบที่ 1 ทุกครั้ง |
| n6 | `36` | (1+2+3) × (1+2+3) |

</details>

---

# 🔴 ระดับ 3 · ยาก (LAB 11–15)

แก้บั๊ก ประกอบโปรแกรมจริง และอัลกอริทึมหาจำนวนเฉพาะ

## LAB 11 · ล่าบั๊กลูป 7 ตัว 🔴

🎯 บั๊กลูปที่พบบ่อย · 📖 T3 T4 T5 T6

### 📖 สอนก่อนทำ LAB 11

**บั๊กของลูปส่วนใหญ่ไม่มี error** แค่ได้ผลผิด หรือค้าง ใช้ตารางนี้เป็นรายการตรวจ

| อาการ | สงสัยอะไรก่อน |
|---|---|
| ค้าง ไม่จบ | `while` ไม่ได้เปลี่ยนตัวแปรในเงื่อนไข · เงื่อนไขกลับด้าน |
| ผลรวมขาดไป 1 ตัว | `range` ไม่รวมตัวท้าย ต้อง `+ 1` |
| ได้ 0 ตลอด | ตัวคูณสะสมเริ่มที่ 0 (ต้องเริ่มที่ 1) |
| นับเกิน | บรรทัดนับเยื้องผิด อยู่นอก `if` |
| ตอบเร็วเกินไป | `return` อยู่ใน `else` ของลูป ทำให้ตอบตั้งแต่รอบแรก |

ตัวอย่างบั๊ก "ตอบเร็วเกินไป": อยากรู้ว่ามีเลขคี่ใน 2, 4, 5 ไหม

```python
def has_odd():
    for n in range(2, 6, 3):     # 2, 5
        if n % 2 == 1:
            return True
        else:
            return False         # 😵 ตอบ False ตั้งแต่เลข 2 ไม่ได้ดู 5
    return False

print(has_odd())
```

```text
False
```

✅ ลบ `else: return False` ออก ให้ตอบ False หลังลูปจบ (ดูครบทุกตัวแล้ว)

### ✍️ ลงมือทำ LAB 11

🧑 **คิดก่อน** อ่านทั้งไฟล์ แล้วเดาในกระดาษว่าบั๊กอยู่บรรทัดไหน (มี 7 ตัว)

✍️ **ลงมือ** `labs/lab11_debug_hunt.py` แก้เฉพาะจุดที่ผิด

▶️ **ตรวจ** `python check.py 11` (ฟังก์ชันที่วนไม่จบ ตัวตรวจจะหยุดให้แล้วบอกว่า TooLong)

<details>
<summary>✅ เฉลยและคำอธิบาย LAB 11 (ทำเองก่อนแล้วค่อยเปิด)</summary>

| บั๊ก | ฟังก์ชัน | ผิด | แก้ |
|---|---|---|---|
| 0 | `count_down_sum` | `while n > 0` ไม่มี `:` | เติม `:` |
| 1 | `count_down_sum` | ไม่ลด n วนไม่จบ | เพิ่ม `n = n - 1` |
| 2 | `sum_to` | `range(1, n)` ขาด n | `range(1, n + 1)` |
| 3 | `factorial` | `result = 0` | `result = 1` |
| 4 | `first_multiple` | `while n % k == 0` กลับด้าน | `while n % k != 0` |
| 5 | `average_of_evens` | `count = count + 1` อยู่นอก `if` | เยื้องเข้าไปใน `if` |
| 6 | `has_digit_seven` | `else: return False` ในลูป | ลบออก ให้ดูครบทุกหลัก |

เฉลยเต็มอยู่ที่ `_solution/lab11_debug_hunt.py`

</details>

---

## LAB 12 · เมนูธนาคาร 🔴

🎯 `while True` + `break` + `if-elif-else` · 📖 T6 T7 + บท 02

### 📖 สอนก่อนทำ LAB 12

โปรแกรมเมนูมีโครงเดียวกันเสมอ

```text
while True:
    choice = input("...")
    if choice == "1":
        งานที่ 1
    elif choice == "2":
        งานที่ 2
    elif choice == "0":
        ลาก่อน
        break                  ← ทางออกเดียว
    else:
        Invalid choice         ← รับมือคำสั่งที่ไม่รู้จัก
```

ตัวอย่าง: เครื่องนับคน กด `+` เพิ่ม กด `-` ลด (ไม่ต่ำกว่า 0) กด `q` ออก

```text
people = 0
while True:
    key = input("+ / - / q: ")
    if key == "+":
        people = people + 1
        print("People:", people)
    elif key == "-":
        if people > 0:          ← if ซ้อน: เช็กเพิ่มเฉพาะเมนูนี้
            people = people - 1
        print("People:", people)
    elif key == "q":
        break
    else:
        print("Invalid key")
```

ป้อน `+` `+` `-` `x` `q` → People: 1 · People: 2 · People: 1 · Invalid key

### ✍️ ลงมือทำ LAB 12

🧑 **คิดก่อน** เมนูถอนเงิน ต้องเช็กอะไรบ้าง และเช็กอะไรก่อน?

✍️ **ลงมือ** `labs/lab12_bank_menu.py`

▶️ **ตรวจ** `python check.py 12`

<details>
<summary>✅ เฉลยและคำอธิบาย LAB 12 (ทำเองก่อนแล้วค่อยเปิด)</summary>

**🧑 คำตอบ "คิดก่อน"** 2 อย่าง: จำนวนเงินต้องมากกว่า 0 และต้องไม่เกินยอดเงิน · ลำดับไม่ส่งผลกับโจทย์นี้ แต่เช็ก "ข้อมูลผิดรูปแบบ" ก่อนเป็นนิสัยที่ดี

```python
balance = 1000

while True:
    choice = input("1=deposit 2=withdraw 3=balance 0=exit: ")
    if choice == "1":
        amount = int(input("Deposit: "))
        if amount > 0:
            balance = balance + amount
            print("Balance:", balance)
        else:
            print("Invalid amount")
    elif choice == "2":
        amount = int(input("Withdraw: "))
        if amount <= 0:
            print("Invalid amount")
        elif amount > balance:
            print("Not enough money")
        else:
            balance = balance - amount
            print("Balance:", balance)
    elif choice == "3":
        print("Balance:", balance)
    elif choice == "0":
        print("Goodbye")
        break
    else:
        print("Invalid choice")
```

**💡 ทำไม** `choice` เทียบกับข้อความ `"1"` ไม่ต้องแปลงเป็นตัวเลข จึงไม่พังเมื่อพิมพ์ตัวอักษร · ถามจำนวนเงินเฉพาะในเมนู 1 และ 2

</details>

---

## LAB 13 · จำนวนเฉพาะ แบบลองหาร 🔴

🎯 ลูป + `%` + ออกก่อนด้วย `return` · ลองแค่ `d * d <= n` · 📄 PDF หน้า 33 · 📖 T9

### 📖 สอนก่อนทำ LAB 13

ตัวอย่างที่ใช้วิธีเดียวกัน: เช็กว่า n มีตัวหารที่อยู่ระหว่าง 2 ถึง 5 ไหม แล้วหยุดทันทีที่เจอ

```python
def has_small_divisor(n):
    for d in range(2, 6):
        if n % d == 0:
            return True        # เจอแล้ว ออกจากฟังก์ชัน (และลูป) ทันที
    return False               # ลองครบแล้วไม่เจอ

print(has_small_divisor(49), has_small_divisor(21))
```

```text
False True
```

| `n` | ลอง d | เจอที่ | ผล |
|---|---|---|---|
| 49 | 2 3 4 5 | ไม่เจอ | False (หลังลูป) |
| 21 | 2 3 | d = 3 | True (ในลูป) |

**`return` ในลูป = `break` + ส่งค่ากลับ** ในฟังก์ชัน ใช้แบบนี้แทน flag ได้เลย · ส่วน `return False` ต้องอยู่ **หลังลูป** ไม่ใช่ใน `else` (ดูบั๊ก LAB 11)

### ✍️ ลงมือทำ LAB 13

🧑 **คิดก่อน** เช็ก 97 ต้องลองตัวหารถึงเท่าไหร่ ถ้าใช้หลัก `d * d <= n`?

✍️ **ลงมือ** `labs/lab13_prime_check.py` เขียน `is_prime` `count_primes` และส่วนท้ายไฟล์

▶️ **ตรวจ** `python check.py 13`

<details>
<summary>✅ เฉลยและคำอธิบาย LAB 13 (ทำเองก่อนแล้วค่อยเปิด)</summary>

**🧑 คำตอบ "คิดก่อน"** ถึง 9 เพราะ 9 × 9 = 81 ≤ 97 แต่ 10 × 10 = 100 > 97

```python
def is_prime(n):
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d = d + 1
    return True


def count_primes(n):
    count = 0
    for k in range(2, n + 1):
        if is_prime(k):
            count = count + 1
    return count


n = int(input("Up to: "))
for k in range(2, n + 1):
    if is_prime(k):
        print(k, end=" ")
print()
print("Count:", count_primes(n))
```

**💡 ทำไม** ตัวหารมาเป็นคู่เสมอ (a × b = n) และต้องมีตัวหนึ่งไม่เกิน √n · ถ้าป้อน 1 ไม่มีจำนวนเฉพาะ บรรทัดแรกจึงว่าง แล้วพิมพ์ `Count: 0`

</details>

---

## LAB 14 · ตะแกรงเอราทอสเทนีส 🔴

🎯 ลูปซ้อน + list ของ True/False · ขีดตั้งแต่ i × i · หยุดเมื่อ i × i > n · 📄 PDF หน้า 33–38 · 📖 T9

### 📖 สอนก่อนทำ LAB 14

**ขีดฆ่าพหุคูณด้วย `range` กระโดดทีละ i** ตัวอย่าง: ขีดพหุคูณของ 3 ตั้งแต่ 9 ถึง 30

```python
for j in range(3 * 3, 31, 3):
    print(j, end=" ")
print()
```

```text
9 12 15 18 21 24 27 30 
```

**list True/False ใช้ 2 อย่าง** (เรียนเต็ม ๆ ในบท 04)

```python
marks = [True] * 6           # ช่องที่ 0 ถึง 5
marks[4] = False             # ขีดฆ่าเลข 4
print(marks[3], marks[4])
```

```text
True False
```

เอา 2 อย่างนี้ไปใส่ในลูปนอก "i ตั้งแต่ 2 ตราบที่ i × i ≤ n" ตามขั้นตอนในทฤษฎี T9

### ✍️ ลงมือทำ LAB 14

🧑 **คิดก่อน** ตอน i = 4 ต้องขีดอะไรไหม? ทำไม?

✍️ **ลงมือ** `labs/lab14_sieve.py` เขียนส่วนขีดฆ่า (ส่วนเตรียม list และเก็บผลมีให้แล้ว)

▶️ **ตรวจ** `python check.py 14` (มีทดสอบ n = 200,000 ถ้าเขียนแบบลองหาร อาจช้าจนตัวตรวจหยุด)

<details>
<summary>✅ เฉลยและคำอธิบาย LAB 14 (ทำเองก่อนแล้วค่อยเปิด)</summary>

**🧑 คำตอบ "คิดก่อน"** ไม่ต้อง 4 ถูกขีดไปแล้วตอน i = 2 และพหุคูณของ 4 (8, 12, 16, ...) ก็เป็นพหุคูณของ 2 ซึ่งถูกขีดหมดแล้ว

```python
def sieve(n):
    if n < 2:
        return []
    is_prime = [True] * (n + 1)
    is_prime[0] = False
    is_prime[1] = False

    i = 2
    while i * i <= n:
        if is_prime[i]:
            for j in range(i * i, n + 1, i):
                is_prime[j] = False
        i = i + 1

    primes = []
    for k in range(2, n + 1):
        if is_prime[k]:
            primes.append(k)
    return primes
```

**💡 ทำไม** `if is_prime[i]` ทำให้ขีดเฉพาะพหุคูณของจำนวนเฉพาะ ไม่เสียเวลากับเลขที่ถูกขีดแล้ว · ตะแกรงไม่มีการหารเลย จึงเร็วกว่าการลองหารทีละตัวมากเมื่อ n ใหญ่

</details>

---

## LAB 15 · 🏆 เกมทายตัวเลข 🔴

🎯 รวมทุกอย่าง: `while` นับครั้ง · `continue` ข้ามข้อมูลผิด · `break` เมื่อชนะ · เช็กหลังลูป · 📖 T4–T7

### 📖 สอนก่อนทำ LAB 15

**วางแผนก่อนเขียน** เขียนลำดับงานในลูปเป็นภาษาไทย

```text
ตราบที่ยังทายไม่ครบ 7 ครั้ง:
    รับข้อความ
    ไม่ใช่ตัวเลข        → แจ้ง แล้ว continue (ไม่นับ)
    นอกช่วง 1–100      → แจ้ง แล้ว continue (ไม่นับ)
    นับครั้ง +1
    น้อยไป / มากไป     → แจ้ง
    ถูก               → แจ้ง แล้ว break
หลังลูป: ถ้าครบ 7 ครั้งและยังไม่ถูก → แจ้งเฉลย
```

**`continue` ใช้กรองข้อมูลผิดออกก่อน** ทำให้โค้ดข้างล่างทำงานกับข้อมูลที่ถูกต้องเท่านั้น ไม่ต้องซ้อน `if` ลึก

```python
for text in ["7", "x", "120", "42"]:
    if not text.isdigit():
        print(text, "-> not a number")
        continue
    if int(text) > 100:
        print(text, "-> too big")
        continue
    print(text, "-> OK")
```

```text
7 -> OK
x -> not a number
120 -> too big
42 -> OK
```

### ✍️ ลงมือทำ LAB 15

🧑 **คิดก่อน** ถ้าทายถูกพอดีในครั้งที่ 7 หลังลูปต้องพิมพ์ Out of tries ไหม? จะเขียนเงื่อนไขหลังลูปอย่างไรให้ถูก?

✍️ **ลงมือ** `labs/lab15_guess_game.py` แล้วลองเล่นกับเพื่อน `python labs/lab15_guess_game.py`

▶️ **ตรวจ** `python check.py 15` แล้วปิดท้ายด้วย

```powershell
python check.py all
```

<details>
<summary>✅ เฉลยและคำอธิบาย LAB 15 (ทำเองก่อนแล้วค่อยเปิด)</summary>

**🧑 คำตอบ "คิดก่อน"** ไม่ต้อง ทายถูกแล้ว จึงต้องเช็กทั้ง "ครบ 7 ครั้ง" และ "ยังไม่ถูก"

```python
secret = int(input("Secret number (friend types): "))
tries = 0

while tries < 7:
    guess_text = input("Guess: ")
    if not guess_text.isdigit():
        print("Please enter a number")
        continue
    guess = int(guess_text)
    if guess < 1 or guess > 100:
        print("Out of range (1-100)")
        continue
    tries = tries + 1
    if guess < secret:
        print("Too low")
    elif guess > secret:
        print("Too high")
    else:
        print("Correct! Tries used:", tries)
        break

if tries == 7 and guess != secret:
    print("Out of tries. The number was " + str(secret) + ".")
```

✅ **ผลจริง (ไฟล์เฉลย)** `python check.py all --solution`

```text
🟢 ง่าย  LAB 01–05  5/5   01✅ 02✅ 03✅ 04✅ 05✅
🟡 กลาง LAB 06–10  5/5   06✅ 07✅ 08✅ 09✅ 10✅
🔴 ยาก  LAB 11–15  5/5   11✅ 12✅ 13✅ 14✅ 15✅
รวม 15/15 LAB
```

</details>

👀 **ต่อยอดเอง** เพิ่มการบอกว่า "ใกล้แล้ว" เมื่อทายห่างจากเลขลับไม่เกิน 5 (ใช้ `abs(guess - secret) <= 5`) โดยไม่ทำให้ตัวตรวจเดิมพัง

---

## 🎓 ใช้เป็นข้อสอบ

| รูปแบบ | ทำอย่างไร |
|---|---|
| ควิซท้ายคาบ | ให้ทำ 1 LAB ของระดับนั้น จับเวลา 20 นาที ส่งผล `python check.py N` |
| สอบปฏิบัติ | สุ่ม 🟢 1 + 🟡 1 + 🔴 1 รวม 3 LAB ใน 60 นาที |
| ตัดเกรดด้วยตัวตรวจ | `python check.py all` นับ LAB ที่ผ่าน · ผู้สอนตรวจเฉลยได้ด้วย `python check.py all --solution` |

> 💡 ตัวตรวจเช็กผลจากข้อมูลหลายชุด (รวมค่าตรงขอบ) และเช็กวิธีเขียนบางอย่าง เช่น ต้องใช้ `while` จริง ห้ามใช้ `sum()` ห้ามใช้ `"*" * 5` จึงเขียนผลตายตัวเพื่อหลอกให้ผ่านไม่ได้

## ถ้าเจอปัญหา

| อาการ | ทำอย่างไร |
|---|---|
| รันไฟล์ตัวเองแล้วค้าง พิมพ์ไม่หยุด | กด **Ctrl + C** · ดูว่าตัวแปรในเงื่อนไข `while` เปลี่ยนทุกรอบไหม (ทฤษฎี T5) |
| ตัวตรวจขึ้น `TooLong: โปรแกรมทำงานไม่จบ` | เหมือนข้อบน · ใช้ `python review.py N` ช่วยหาบรรทัดที่น่าสงสัย |
| `EOFError: โปรแกรมเรียก input() มากกว่าที่โจทย์กำหนด` | โปรแกรมถามเกิน เช่น ไม่ `break` หลังได้คำตอบที่ถูก หรือถามตัวเลขในเมนูที่ไม่ต้องถาม |
| ได้ผลขาดไป 1 ตัว | `range` ไม่รวมตัวท้าย ต้อง `+ 1` |
| `python` ไม่รู้จัก | ลอง `py check.py 1` |
| `ไม่พบไฟล์` | เช็กว่า terminal อยู่ในโฟลเดอร์ `03_iterations/02_lab` |

### ไฟล์ในบทนี้

```text
03_iterations/
├─ README.md               # หน้าบท
├─ 01_theory/README.md     # ทฤษฎี T1–T9 + ทบทวน 6 ข้อ
├─ 02_lab/
│  ├─ README.md            # หน้านี้
│  ├─ check.py             # ตัวตรวจอัตโนมัติ (หยุดลูปไม่รู้จบให้เอง)
│  ├─ review.py            # รีวิวละเอียด: อธิบายโค้ดทีละบรรทัด + แนวทางแก้
│  └─ labs/lab01…lab15     # ไฟล์โจทย์ 15 ไฟล์
├─ _solution/              # เฉลย 15 ไฟล์ (ดูหลังทำเสร็จ)
└─ img/                    # ภาพประกอบ
```
