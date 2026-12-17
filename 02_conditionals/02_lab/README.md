# บท 02 · LAB: Conditionals 15 ข้อ ไล่จากง่ายไปยาก

ลงมือเขียนเงื่อนไขจริง 15 LAB จากเนื้อหา [ทฤษฎีบท 02](../01_theory/README.md)
ทุก LAB มี **ไฟล์โจทย์** ใน `labs/` ให้แก้ และ **ตัวตรวจอัตโนมัติ** `check.py` บอกผลทันทีว่าผ่านหรือไม่ ผิดตรงไหน พร้อมคำใบ้

![เส้นทาง 15 LAB แบ่ง 3 ระดับ: ง่าย 01–05 if, if-else, if-elif-else · กลาง 06–10 ลำดับ and/or ซ้อน ย่อ · ยาก 11–15 ไล่โค้ด ล่าบั๊ก เกมผจญภัย](../img/journey.svg)

| ระดับ | LAB | เรื่อง | ต้องเขียนฟังก์ชันไหม | เวลาโดยประมาณ |
|---|---|---|---|---|
| 🟢 ง่าย | 01–05 | `if` · `if-else` · `if-elif-else` | ไม่ต้อง | 1–1.5 ชม. |
| 🟡 กลาง | 06–10 | ลำดับเงื่อนไข · `and or not` · ซ้อน · ย่อ | LAB 06–09 (มี `def` ให้แล้ว เติมข้างใน) | 1.5–2 ชม. |
| 🔴 ยาก | 11–15 | ไล่โค้ด · ล่าบั๊ก · ขั้นบันได · เกม | LAB 12–14 (มี `def` ให้แล้ว) | 2–2.5 ชม. |

## 🔁 ทุก LAB มี 4 จังหวะ

![4 จังหวะ: คิดก่อน · เขียนเอง · รันตัวตรวจ · สรุปเอง](../../01_basic-python/img/rhythm.svg)

| สัญลักษณ์ | ความหมาย |
|---|---|
| 🧑 **คิดก่อน** | ทายผลในกระดาษก่อนแตะคีย์บอร์ด |
| ✍️ **ลงมือ** | เปิดไฟล์ใน `labs/` แก้ตรง `TODO` หรือจุดที่มี 😵 |
| ▶️ **ตรวจ** | `python check.py N` จนขึ้น "ผ่าน 🎉" |
| 💬 **ถาม AI (ถ้าติด)** | ให้ AI เป็น **ติวเตอร์** ไม่ใช่คนเขียนแทน ทุกพรอมต์ต้องมีบรรทัด "ห้ามเฉลยโค้ด" |
| ✅ **เฉลย** | เปิดหลังทำเองแล้วเท่านั้น |

---

## 🧰 ก่อนเริ่ม

| ✅ | ต้องมี |
|---|---|
| ☐ | ทำบท 01 มาแล้ว อย่างน้อย LAB 04 (`input`), 09 (`and or`) และ 13 (`return`) |
| ☐ | Python 3.8+ (`python --version` · Windows บางเครื่องใช้ `py`) |
| ☐ | เปิด terminal ใน **โฟลเดอร์ `02_conditionals/02_lab`** นี้ (ไม่ใช่ของบท 01) |
| ☐ | มีโฟลเดอร์ `01_basic-python` อยู่ข้างกัน เพราะตัวตรวจใช้เครื่องมือร่วมกัน |

| คำสั่ง | ทำอะไร |
|---|---|
| `python check.py 4` | ตรวจ LAB 4 |
| `python check.py 4 5 6` | ตรวจหลาย LAB |
| `python check.py all` | ตรวจทั้ง 15 LAB + สรุปคะแนนแยกระดับ |
| `python review.py 4` | รีวิวละเอียด: อธิบายโค้ดทีละบรรทัด ลองรัน และบอกแนวทางแก้ |
| `python review.py 4 --prompt` | แถมพรอมต์สำเร็จรูปไว้ถาม AI แบบติวเตอร์ |
| `python labs/lab04_battery_light.py` | รันโปรแกรมของตัวเองดูผลด้วยตา (พิมพ์ input เอง) |

✅ **ผลจริง** `python check.py 2` กับไฟล์โจทย์ที่ยังไม่แก้

```text
🟢 LAB 02 · ค่าปรับกระเป๋า if ทางเดียว  (02_lab\labs\lab02_luggage_fee.py)
  ✅ รันได้ ไม่มี error
  ❌ ป้อน 50 → Overweight! / Fee: 100 baht / Thank you for your business.
      💡 ได้จริง: Fee: 0 baht / Thank you for your business.  · คำว่า "เกิน 25" รวม 25 พอดีหรือไม่
  ✅ ป้อน 20 → Fee: 0 baht / Thank you for your business.
  ✅ ป้อน 25 → Fee: 0 baht / Thank you for your business.
  ❌ ป้อน 25.5 → Overweight! / Fee: 100 baht / Thank you for your business.
      💡 ได้จริง: Fee: 0 baht / Thank you for your business.
  ❌ ใช้ if ตัวเดียว ไม่มี else
      💡 fee เริ่มที่ 0 อยู่แล้ว จึงต้องเปลี่ยนค่าเฉพาะตอนที่เกิน
  ผล: 3/6 ข้อย่อย → ยังไม่ผ่าน
```

---

# 🟢 ระดับ 1 · ง่าย (LAB 01–05)

ยังไม่ต้องเขียนฟังก์ชัน ฝึกเลือกทางเดินให้ถูกก่อน

## LAB 01 · if ทำหรือข้าม ทายผล 🟢

🎯 เงื่อนไขจริง/เท็จ · การเยื้องบอกว่าอยู่ในบล็อกไหน · 📄 PDF หน้า 9–14 · 📖 T1 T2

🧑 **คิดก่อน** ถ้า `battery = 20` เงื่อนไข `battery > 20` เป็นจริงไหม?

✍️ **ลงมือ** `labs/lab01_predict_if.py` ทายผล 6 โปรแกรม ตอบเป็นตัวอักษรติดกัน เช่น `"XY"`

▶️ **ตรวจ** `python check.py 1`

<details>
<summary>✅ เฉลยและคำอธิบาย LAB 01 (ทำเองก่อนแล้วค่อยเปิด)</summary>

**🧑 คำตอบ "คิดก่อน"** ไม่จริง 20 ไม่ได้ **มากกว่า** 20 ถ้าจะรวม 20 ด้วยต้องเขียน `>=`

| ข้อ | ตอบ | ทำไม |
|---|---|---|
| p1 | `ABC` | เงื่อนไขจริง ทำทั้ง 2 บรรทัดที่เยื้อง แล้วทำ C ต่อ |
| p2 | `C` | `10 != 10` เท็จ ข้ามทั้งบล็อก |
| p3 | `B` | `20 > 20` เท็จ |
| p4 | `ABD` | `if` 3 ตัวแยกกัน ตรวจทุกตัว · `7 > 7` เท็จ |
| p5 | `B` | `0` ถือว่าเป็น False |
| p6 | `AC` | ใน `if` แรก x เปลี่ยนเป็น 2 แล้ว `2 > 3` จึงเท็จ |

**💡 ทำไม** p6 สำคัญที่สุด: เงื่อนไขใช้ค่า **ณ ตอนที่ตรวจ** ไม่ใช่ค่าตอนเริ่มโปรแกรม

</details>

---

## LAB 02 · ค่าปรับกระเป๋าเกินน้ำหนัก 🟢

🎯 `if` ทางเดียว · ตั้งค่าปกติไว้ก่อนแล้วเปลี่ยนเมื่อจำเป็น · 📄 PDF หน้า 11–12 · 📖 T2

🧑 **คิดก่อน** บรรทัดไหนต้องเยื้อง บรรทัดไหนห้ามเยื้อง? แล้ว 25 กิโลกรัมพอดีโดนปรับไหม?

✍️ **ลงมือ** `labs/lab02_luggage_fee.py` เติม `if` ตัวเดียวตรงจุดที่มี TODO

▶️ **ตรวจ** `python check.py 2`

<details>
<summary>✅ เฉลยและคำอธิบาย LAB 02 (ทำเองก่อนแล้วค่อยเปิด)</summary>

**🧑 คำตอบ "คิดก่อน"** เยื้องเฉพาะการพิมพ์ Overweight! และการเปลี่ยน `fee` · 25 พอดี **ไม่โดน** เพราะโจทย์บอกว่า "เกิน" 25

```python
weight = float(input("Luggage weight (kg): "))
fee = 0

if weight > 25:
    print("Overweight!")
    fee = 100

print("Fee:", fee, "baht")
print("Thank you for your business.")
```

**💡 ทำไม** `fee = 0` ตั้งไว้ก่อนแล้ว จึงไม่ต้องมี `else` · ถ้าเผลอเยื้อง 2 บรรทัดสุดท้าย โปรแกรมไม่มี error แต่คนที่กระเป๋าไม่เกินจะไม่เห็นอะไรเลย

</details>

---

## LAB 03 · เลขคู่เลขคี่ และราคาตั๋ว 🟢

🎯 `if-else` สองทาง · 📄 PDF หน้า 16–21 · 📖 T3

🧑 **คิดก่อน** `0 % 2` ได้เท่าไหร่ แล้ว 0 เป็นเลขคู่หรือคี่? เด็กอายุ 12 ปีพอดีจ่ายเท่าไหร่?

✍️ **ลงมือ** `labs/lab03_even_ticket.py` ส่วน A บอกคู่/คี่ ส่วน B ตั้งค่า `price`

▶️ **ตรวจ** `python check.py 3`

<details>
<summary>✅ เฉลยและคำอธิบาย LAB 03 (ทำเองก่อนแล้วค่อยเปิด)</summary>

**🧑 คำตอบ "คิดก่อน"** `0 % 2` ได้ 0 จึงเป็นเลขคู่ · 12 พอดีจ่าย 100 เพราะโจทย์บอก "ต่ำกว่า 12"

```python
num = int(input("Enter a number: "))

if num % 2 == 0:
    print("Your number is even.")
else:
    print("Your number is odd.")

age = int(input("Age: "))

if age < 12:
    price = 50
else:
    price = 100

print("Ticket:", price, "baht")
```

**💡 ทำไม** ส่วน B ให้แต่ละทางแค่กำหนดค่า `price` แล้ว `print` ครั้งเดียวข้างนอก ถ้าวันหลังจะแก้ข้อความก็แก้จุดเดียว

</details>

---

## LAB 04 · ไฟแบตเตอรี่ 3 สี 🟢

🎯 `if-elif-else` · 📄 PDF หน้า 23–25 · 📖 T4

🧑 **คิดก่อน** แบตเตอรี่ 80 ผ่านทั้ง `> 20` และ `> 10` ทำไมไม่พิมพ์ทั้ง Green และ Yellow?

✍️ **ลงมือ** `labs/lab04_battery_light.py`

▶️ **ตรวจ** `python check.py 4`

💬 **ถาม AI (ถ้าติด)**

```text
ผมกำลังฝึก if-elif-else ใน Python เรื่องไฟแบตเตอรี่ 3 สี
ป้อน 20 แล้วได้สีไม่ตรงโจทย์ ช่วยถามคำถามนำให้ผมหาจุดผิดเอง
ห้ามเฉลยโค้ด บอกเป็นคำใบ้ทีละข้อ
```

<details>
<summary>✅ เฉลยและคำอธิบาย LAB 04 (ทำเองก่อนแล้วค่อยเปิด)</summary>

**🧑 คำตอบ "คิดก่อน"** `if-elif-else` เป็นคำถามชุดเดียว เจอข้อแรกที่จริงแล้วข้ามที่เหลือทั้งหมด

```python
battery_level = int(input("Battery level: "))

if battery_level > 20:
    print("Green")
elif battery_level > 10:      # มาถึงตรงนี้แปลว่าไม่เกิน 20 แน่นอน
    print("Yellow")
else:
    print("Red")

print("Have a nice day")      # ไม่เยื้อง = อยู่นอก if ทำทุกครั้ง
```

**💡 ทำไม** ไม่ต้องเขียน `elif battery_level > 10 and battery_level <= 20` เพราะมาถึง `elif` ได้ก็แปลว่าไม่เกิน 20 แล้ว

</details>

---

## LAB 05 · ทำไมพิมพ์สองคำตอบ? 🟢

🎯 `if` แยกกัน กับ `elif` · `else` เป็นของใคร · 📄 PDF หน้า 24, 36 · 📖 T5

🧑 **คิดก่อน** ป้อน 38 เข้าโค้ดเดิม จะพิมพ์กี่บรรทัด?

✍️ **ลงมือ** `labs/lab05_one_answer_only.py` ตอบ `ANSWERS` จากโค้ด **ก่อนแก้** แล้วค่อยแก้โค้ด

▶️ **ตรวจ** `python check.py 5`

<details>
<summary>✅ เฉลยและคำอธิบาย LAB 05 (ทำเองก่อนแล้วค่อยเปิด)</summary>

**🧑 คำตอบ "คิดก่อน"** 2 บรรทัด คือ `hot` และ `nice`

```python
ANSWERS = {
    "lines_38": 2,   # hot จาก if แรก และ nice จาก else ของ if ที่สอง
    "lines_15": 1,   # cold
    "lines_28": 1,   # nice
}

temp = float(input("Temperature: "))

if temp >= 35:
    print("hot")
elif temp < 20:      # เปลี่ยน if เป็น elif ทั้งหมดจึงเป็นชุดเดียวกัน
    print("cold")
else:
    print("nice")
```

**💡 ทำไม** เดิมมี `if` 2 ชุด 38 ผ่านชุดแรก (hot) แล้วยังไปชุดที่สอง `38 < 20` เท็จ จึงเข้า `else` (nice) ด้วย · เปลี่ยน `if` เป็น `elif` คำเดียว ทั้งหมดก็กลายเป็นชุดเดียวกัน

</details>

---

# 🟡 ระดับ 2 · กลาง (LAB 06–10)

เริ่มใช้เงื่อนไขในฟังก์ชัน อย่าลืมว่าต้อง `return` ไม่ใช่ `print`

## LAB 06 · ตัดเกรด ลำดับเงื่อนไขสำคัญ 🟡

🎯 เรียงเงื่อนไขจากผ่านยากไปง่าย · กันค่าที่ผิดปกติ · 📄 PDF หน้า 23–24, 37 · 📖 T5

🧑 **คิดก่อน** โค้ดเดิมมีเกรดไหนบ้างที่ไม่มีวันได้เลย?

✍️ **ลงมือ** `labs/lab06_grade_order.py` ตอบ `ANSWERS` จากโค้ด **ก่อนแก้** แล้วแก้ `grade`

▶️ **ตรวจ** `python check.py 6`

<details>
<summary>✅ เฉลยและคำอธิบาย LAB 06 (ทำเองก่อนแล้วค่อยเปิด)</summary>

**🧑 คำตอบ "คิดก่อน"** A, B และ C ไม่มีวันได้ เพราะทุกคะแนนที่ถึง 60 ผ่าน `>= 50` ไปตั้งแต่ข้อแรกแล้ว

```python
ANSWERS = {
    "grade_95_before": "D",   # 95 >= 50 จริงตั้งแต่เงื่อนไขแรก จบเลย
    "grade_40_before": "F",
}


def grade(score):
    if score < 0 or score > 100:
        return "invalid"
    elif score >= 80:
        return "A"
    elif score >= 70:
        return "B"
    elif score >= 60:
        return "C"
    elif score >= 50:
        return "D"
    else:
        return "F"
```

**💡 ทำไม** ตรวจคะแนนผิดปกติก่อน (`or` เพราะผิดข้างเดียวก็ใช้ไม่ได้แล้ว) แล้วไล่จากเกรดสูงลงมา

</details>

---

## LAB 07 · รวมเงื่อนไขด้วย and / or 🟡

🎯 `and` กับ `or` · เงื่อนไขที่จริงเสมอหรือไม่มีวันจริง · 📄 PDF หน้า 31–33, 39 · 📖 T7

🧑 **คิดก่อน** สไลด์หน้า 32 มีตัวอย่าง `if age < 60 or age > 18:` มีอายุไหนที่ไม่ผ่านไหม?

✍️ **ลงมือ** `labs/lab07_and_or_trap.py` ส่วน A ตัดสินเงื่อนไข 5 ข้อ · ส่วน B เขียน 3 ฟังก์ชัน

▶️ **ตรวจ** `python check.py 7`

💬 **ถาม AI (ถ้าติด)**

```text
ผมสับสนว่าเมื่อไหร่ใช้ and เมื่อไหร่ใช้ or เวลาเขียนเงื่อนไขช่วงตัวเลข
ช่วยยกตัวอย่างอื่นที่ไม่ใช่อายุ แล้วให้ผมลองตอบทีละข้อ
ห้ามเฉลยโค้ดในไฟล์ของผม
```

<details>
<summary>✅ เฉลยและคำอธิบาย LAB 07 (ทำเองก่อนแล้วค่อยเปิด)</summary>

**🧑 คำตอบ "คิดก่อน"** ไม่มี ทุกอายุผ่านหมด เงื่อนไขนี้จึงไม่ได้กรองอะไรเลย ถ้าอยากได้คนที่อายุอยู่ระหว่าง 18 กับ 60 ต้องใช้ `and`

```python
ANSWERS = {
    "c1": "always",      # อายุ 10 จริงเพราะ < 60 · อายุ 70 จริงเพราะ > 18 ไม่มีใครหลุด
    "c2": "sometimes",   # จริงเฉพาะ 11
    "c3": "never",       # ไม่มีเลขที่น้อยกว่า 10 และมากกว่า 20 พร้อมกัน
    "c4": "always",      # x เป็น 5 และ 8 พร้อมกันไม่ได้ ต้องมีสักข้างที่จริง
    "c5": "sometimes",   # เท็จเมื่อ x เป็น 5 หรือ 8
}


def is_working_age(age):
    return age >= 18 and age <= 60


def should_picnic(temp, weather):
    is_warm = temp > 20
    is_sunny = weather == "sunny"
    return is_warm and is_sunny


def ticket_price(age, is_student):
    if age < 6 or age >= 60:
        return 0
    elif is_student and age <= 22:
        return 50
    else:
        return 100
```

**💡 ทำไม** ฟังก์ชันสองตัวแรกคืนเงื่อนไขได้ตรง ๆ ไม่ต้องมี `if` (ฝึกต่อใน LAB 09) · `ticket_price` ตรวจกรณีฟรีก่อน เด็กนักเรียนอายุ 4 ปีจึงได้ 0 ไม่ใช่ 50

</details>

---

## LAB 08 · if ซ้อน if และการคลี่ออก 🟡

🎯 nested if · เปลี่ยนเป็นชั้นเดียวด้วย `and` · 📄 PDF หน้า 27–30 · 📖 T6

🧑 **คิดก่อน** ถ้าฝนไม่ตก โปรแกรมต้องถามเรื่องร่มไหม?

✍️ **ลงมือ** `labs/lab08_nested_if.py` ส่วน A เขียนแบบซ้อน · ส่วน B เปลี่ยนแบบซ้อนให้เหลือชั้นเดียว

▶️ **ตรวจ** `python check.py 8`

<details>
<summary>✅ เฉลยและคำอธิบาย LAB 08 (ทำเองก่อนแล้วค่อยเปิด)</summary>

**🧑 คำตอบ "คิดก่อน"** ไม่ต้อง ร่มมีความหมายเฉพาะตอนฝนตก จึงอยู่ข้างในบล็อกของ `if raining`

```python
def battery_light(level, low_power_mode):
    if level > 20:
        return "Green"
    elif level > 10:
        return "Yellow"
    else:
        if low_power_mode:
            return "Red"
        else:
            return "Blinking red"


def go_out(raining, has_umbrella):
    if raining and has_umbrella:
        return "take umbrella"
    elif raining:                 # ฝนตก แต่ไม่มีร่ม (ถ้ามีร่ม จบไปตั้งแต่ข้อแรกแล้ว)
        return "wear raincoat"
    else:
        return "enjoy sunny day"
```

**💡 ทำไม** ใน `go_out` พอมาถึง `elif raining` แปลว่าไม่ได้ "ฝนตกและมีร่ม" ดังนั้นถ้าฝนตกก็คือไม่มีร่มแน่นอน · ไม่มีแบบไหนถูกกว่า เลือกแบบที่อ่านง่าย

</details>

---

## LAB 09 · ย่อเงื่อนไขให้สั้น 🟡

🎯 `return เงื่อนไข` · ไม่เทียบกับ True/False · กลับเงื่อนไข · 📄 PDF หน้า 2, 31–33 · 📖 T8

🧑 **คิดก่อน** `n % 2 == 0` มีค่าเป็นชนิดอะไร?

✍️ **ลงมือ** `labs/lab09_simplify.py` ย่อ 5 ฟังก์ชันให้เหลือ `return` บรรทัดเดียว ผลต้องเหมือนเดิม

▶️ **ตรวจ** `python check.py 9` (ก่อนแก้จะผ่านเกือบทุกข้อ เพราะโค้ดเดิมทำงานถูกแล้ว เหลือแค่เรื่องวิธีเขียน)

<details>
<summary>✅ เฉลยและคำอธิบาย LAB 09 (ทำเองก่อนแล้วค่อยเปิด)</summary>

**🧑 คำตอบ "คิดก่อน"** `bool` คือ True หรือ False อยู่แล้ว จึงส่งกลับได้เลย

```python
def is_even(n):
    return n % 2 == 0


def is_weekend(day):
    return day == "sat" or day == "sun"


def is_passed(score, attended):
    return score >= 50 and attended


def can_enter(age, banned):
    return age >= 18 and not banned


def outside_range(x):
    return x < 10 or x > 20
```

**💡 ทำไม** `if` ซ้อนที่ต้องจริงทั้งสองชั้นคือ `and` · `outside_range`: "ไม่ใช่ (ตั้งแต่ 10 และไม่เกิน 20)" เท่ากับ "น้อยกว่า 10 **หรือ** มากกว่า 20"

</details>

---

## LAB 10 · แปลงอุณหภูมิตามหน่วยที่เลือก 🟡

🎯 เลือกการคำนวณจากคำตอบผู้ใช้ · รับมือคำตอบที่ไม่รู้จัก · 📄 PDF หน้า 42 (Live Demo) · 📖 T4 T7

🧑 **คิดก่อน** `if unit == "C" or "c":` ผิดตรงไหน?

✍️ **ลงมือ** `labs/lab10_temperature_menu.py`

▶️ **ตรวจ** `python check.py 10`

<details>
<summary>✅ เฉลยและคำอธิบาย LAB 10 (ทำเองก่อนแล้วค่อยเปิด)</summary>

**🧑 คำตอบ "คิดก่อน"** ข้างขวาของ `or` เป็น `"c"` เฉย ๆ ซึ่งเป็นข้อความไม่ว่าง จึงจริงเสมอ ป้อนอะไรก็ถูกแปลงจาก C หมด

```python
value = float(input("Temperature: "))
unit = input("Unit (C/F): ")

if unit == "C" or unit == "c":
    result = 9 / 5 * value + 32
    print("{:.1f} C = {:.1f} F".format(value, result))
elif unit == "F" or unit == "f":
    result = (value - 32) * 5 / 9
    print("{:.1f} F = {:.1f} C".format(value, result))
else:
    print("Error: unknown unit")
```

**💡 ทำไม** `else` ท้ายสุดคือตาข่ายรับคำตอบที่ไม่คาดคิด · ใช้ `unit.upper() == "C"` แทน `or` ก็ได้

</details>

---

# 🔴 ระดับ 3 · ยาก (LAB 11–15)

รวมทุกอย่างในบท

## LAB 11 · ไล่โค้ดทีละบรรทัด แนวข้อสอบ 🔴

🎯 อ่านโค้ดคนอื่น · `else` คู่กับใคร · ค่าตรงขอบ · 📄 PDF หน้า 35–40 · 📖 ทุกหัวข้อ

🧑 **คิดก่อน** q4 กับ q5 ต่างกันตรงไหน?

✍️ **ลงมือ** `labs/lab11_trace_quiz.py` ห้ามรันโค้ดดูคำตอบ ให้เขียน True/False กำกับทุกเงื่อนไขในกระดาษ

▶️ **ตรวจ** `python check.py 11`

<details>
<summary>✅ เฉลยและคำอธิบาย LAB 11 (ทำเองก่อนแล้วค่อยเปิด)</summary>

**🧑 คำตอบ "คิดก่อน"** ต่างแค่การเยื้องของ `else` ใน q4 เป็นคู่ของ `if a > 3` ส่วน q5 เป็นคู่ของ `if b > 3`

| ข้อ | ตอบ | ทำไม |
|---|---|---|
| q1 | `C` | ข้อแรก `(False and True) or False` · ข้อสอง `True and False` · ข้อสาม `not (False or False) and True` = True |
| q2 | `ACD` | `if` สองชุดแยกกัน `else` เป็นของชุดที่สอง |
| q3 | `B` | `7 > 5` จริงก่อน ไม่ได้ตรวจ `7 > 6` |
| q4 | `C` | `5 > 3` จริง เข้าไปข้างใน `0 > 3` เท็จ ไม่มีอะไรพิมพ์ และไม่ทำ `else` ตัวนอก |
| q5 | `BC` | `0 > 3` เท็จ จึงทำ `else` ตัวใน |
| q6 | `B` | `false` เก็บค่า False จึงข้าม A · `x == 1 or 5` ได้ 5 ซึ่งถือว่าจริง |
| q7 | `80` | `80 < 80` เท็จ จึงตกมาที่ fast |
| q8 | `119` | `120 < 120` เท็จ จึงเป็น danger |

</details>

---

## LAB 12 · เครื่องคิดเลขที่ไม่พัง 🔴

🎯 เลือกการคำนวณ · กันหารด้วยศูนย์ด้วย `if` ซ้อน · 📄 PDF หน้า 23, 27–28 · 📖 T4 T6

🧑 **คิดก่อน** `calculate(8, "*", 0)` ควรได้ 0 หรือ error?

✍️ **ลงมือ** `labs/lab12_calculator.py` เขียนฟังก์ชัน แล้วรับ `input()` 3 ค่าท้ายไฟล์

▶️ **ตรวจ** `python check.py 12`

<details>
<summary>✅ เฉลยและคำอธิบาย LAB 12 (ทำเองก่อนแล้วค่อยเปิด)</summary>

**🧑 คำตอบ "คิดก่อน"** ได้ 0 ตามปกติ ศูนย์มีปัญหาเฉพาะตอนเป็น **ตัวหาร** จึงเช็กข้างในทางของ `"/"` เท่านั้น

```python
def calculate(a, op, b):
    if op == "+":
        return a + b
    elif op == "-":
        return a - b
    elif op == "*":
        return a * b
    elif op == "/":
        if b == 0:
            return "cannot divide by zero"
        else:
            return a / b
    else:
        return "unknown operator"


a = float(input("First number: "))
op = input("Operator (+ - * /): ")
b = float(input("Second number: "))
print(calculate(a, op, b))
```

**💡 ทำไม** เช็กก่อนหาร โปรแกรมจึงไม่เจอ ZeroDivisionError · เขียนเป็น `elif op == "/" and b == 0:` ไว้ก่อน `elif op == "/":` ก็ได้ผลเหมือนกัน

</details>

---

## LAB 13 · ล่าบั๊กเงื่อนไข 7 ตัว 🔴

🎯 อ่าน error · หาบั๊กที่ไม่มี error · 📄 รวมทั้งบท · 📖 T1–T7

🧑 **คิดก่อน** ในไฟล์มี SyntaxError 2 จุด ทำไม Python บอกทีละจุด?

✍️ **ลงมือ** `labs/lab13_debug_hunt.py` แก้เฉพาะจุดที่ผิด ห้ามเขียนใหม่ทั้งฟังก์ชัน

▶️ **ตรวจ** `python check.py 13`

💬 **ถาม AI (ถ้าติด)**

```text
ฟังก์ชัน is_vowel ของผมตอบ True ทุกตัวอักษร
ช่วยถามคำถามนำให้ผมเข้าใจว่า Python อ่านเงื่อนไขที่มี or อย่างไร
ห้ามเฉลยโค้ด ห้ามแก้ไฟล์ให้
```

<details>
<summary>✅ เฉลยและคำอธิบาย LAB 13 (ทำเองก่อนแล้วค่อยเปิด)</summary>

**🧑 คำตอบ "คิดก่อน"** Python หยุดอ่านทันทีที่เจอจุดแรกที่อ่านไม่ออก ต้องแก้แล้วรันใหม่จึงเห็นจุดถัดไป

```python
def is_zero(n):
    if n == 0:                           # บั๊ก 1: = คือกำหนดค่า ต้องใช้ ==
        return True
    else:
        return False


def shipping(total):
    if total >= 500:
        return 0
    else:                                # บั๊ก 2: ลืม : หลัง else
        return 40


def shirt_size(height):
    if height >= 170:                    # บั๊ก 3: ต้องตรวจค่าที่เข้มกว่าก่อน
        return "L"
    elif height >= 150:
        return "M"
    else:
        return "S"


def is_vowel(letter):                    # บั๊ก 4: ต้องเขียน letter == ให้ครบทุกตัว
    if letter == "a" or letter == "e" or letter == "i" or letter == "o" or letter == "u":
        return True
    else:
        return False


def discount(total):
    rate = 0
    if total > 1000:
        rate = 10
    elif total > 500:                    # บั๊ก 5: if แยกกัน ทำให้ 10 ถูกทับด้วย 5
        rate = 5
    return rate


def can_drive(age, has_license):
    if age >= 18 and has_license:        # บั๊ก 6: ต้องครบทั้งสองอย่าง ใช้ and
        return True
    else:
        return False


def water_state(temp):
    if temp <= 0:                        # บั๊ก 7: ขอบเขตต้องรวม 0
        return "ice"
    elif temp >= 100:
        return "steam"
    else:
        return "water"
```

**💡 ทำไม** บั๊ก 2 ตัวแรกมี error บอก แต่อีก 5 ตัว **รันได้ปกติแต่ตอบผิด** จึงต้องทดสอบด้วยค่าตรงขอบเสมอ

</details>

---

## LAB 14 · ค่าไฟขั้นบันได 🔴

🎯 คิดเฉพาะส่วนที่เกินในแต่ละขั้น · ฟังก์ชันเรียกฟังก์ชัน · 📄 รวมทั้งบท · 📖 T4–T6

🧑 **คิดก่อน** คำนวณด้วยมือ: ใช้ไฟ 200 หน่วย จ่ายเท่าไหร่?

✍️ **ลงมือ** `labs/lab14_electric_tiers.py`

▶️ **ตรวจ** `python check.py 14`

<details>
<summary>✅ เฉลยและคำอธิบาย LAB 14 (ทำเองก่อนแล้วค่อยเปิด)</summary>

**🧑 คำตอบ "คิดก่อน"**

| ขั้น | หน่วย | คิดเป็นเงิน |
|---|---|---|
| 1–50 | 50 × 3 | 150 |
| 51–150 | 100 × 4 | 400 |
| 151 ขึ้นไป | 50 × 5 | 250 |
| รวม | 200 หน่วย | **800 บาท** |

```python
def electric_bill(units):
    if units < 0:
        return "invalid"
    elif units <= 50:
        return units * 3
    elif units <= 150:
        return 50 * 3 + (units - 50) * 4
    else:
        return 50 * 3 + 100 * 4 + (units - 150) * 5


def final_bill(units, is_member):
    bill = electric_bill(units)
    if bill == "invalid":            # ต้องตรวจก่อน เพราะ "invalid" > 500 จะพัง
        return "invalid"
    elif bill > 500:
        if is_member:
            return bill * 0.90
        else:
            return bill * 0.95
    else:
        return bill
```

**💡 ทำไม** ขั้นที่เต็มแล้วเป็นเงินคงที่ บวกเฉพาะหน่วยที่เกิน · ต้องตรวจ `"invalid"` ก่อน เพราะ `"invalid" > 500` ทำให้เกิด TypeError

</details>

---

## LAB 15 · 🏆 Choose Your Own Adventure 🔴

🎯 ออกแบบโปรแกรมเองด้วย `if` ซ้อน `if` · 📄 PDF หน้า 44–47 · 📖 ทุกหัวข้อ

🧑 **คิดก่อน** วาดต้นไม้เส้นทางในกระดาษ ทุกปลายกิ่งคือตอนจบ 1 แบบ

```text
                  เริ่มเรื่อง
         ┌───────────┼───────────┐
       ทาง 1        ทาง 2       ตอบมั่ว
      ┌──┴──┐      ┌──┴──┐         │
   จบ A   จบ B   จบ C   จบ D      จบ E
```

✍️ **ลงมือ** `labs/lab15_adventure_game.py` ทำคนเดียวหรือกลุ่ม 2–3 คน แต่งเรื่องเองได้เต็มที่ ขอแค่ครบ 5 ข้อในไฟล์โจทย์

▶️ **ตรวจ** `python check.py 15` ตัวตรวจ **เล่นเกมของคุณทุกเส้นทางเอง** รวมถึงลองพิมพ์คำตอบมั่ว

| เกณฑ์ให้คะแนนในห้อง (ถ้าโหวตแข่งกัน) | ดูอะไร |
|---|---|
| ตัวตรวจผ่าน | เล่นได้ครบทุกทางโดยไม่พัง |
| ความสนุก | เนื้อเรื่องหักมุม ตอนจบแต่ละแบบต่างกันจริง |
| โค้ดอ่านง่าย | ชื่อตัวแปรสื่อความหมาย ไม่ซ้อนลึกเกิน 3 ชั้น |

<details>
<summary>✅ ตัวอย่างเกมที่ผ่านตัวตรวจ (แต่งเองก่อนแล้วค่อยเปิด)</summary>

```python
print("Welcome to my adventure game!")
print("You wake up in front of an old temple.")
choice = input("Go inside or walk away? (in/away) ")

if choice == "in":
    print("The door closes behind you. You see a golden box and a ladder.")
    action = input("Open the box or climb the ladder? (box/ladder) ")
    if action == "box":
        print("ENDING: A friendly ghost gives you a treasure map. You win!")
    elif action == "ladder":
        print("ENDING: You reach the roof and a balloon takes you home.")
    else:
        print("ENDING: You stand still until the lights go out.")
elif choice == "away":
    print("You walk into the forest and meet a hungry tiger.")
    action = input("Share your sandwich or run? (share/run) ")
    if action == "share":
        print("ENDING: The tiger becomes your best friend.")
    else:
        print("ENDING: You trip over a root. Game over.")
else:
    print("ENDING: You could not decide, so you went back to sleep.")

print("Thank you for playing!")
```

**💡 ทำไม** ทุก `if` มี `else` รับคำตอบที่ไม่รู้จัก ผู้เล่นพิมพ์อะไรก็จบเรื่องได้ · บรรทัดขอบคุณอยู่นอก `if` ทั้งหมด จึงเขียนครั้งเดียว

</details>

---

## 🎓 ใช้เป็นข้อสอบ

| รูปแบบ | ทำอย่างไร |
|---|---|
| ควิซท้ายคาบ | ทบทวน 6 ข้อท้าย[ทฤษฎี](../01_theory/README.md#-ทบทวน-6-ข้อ-ลองตอบก่อนเปิดเฉลย) หรือ LAB 11 ในกระดาษ 15 นาที |
| สอบปฏิบัติ | สุ่ม 🟢 1 + 🟡 1 + 🔴 1 รวม 3 LAB ใน 60 นาที |
| งานกลุ่ม | LAB 15 ในห้อง 20–30 นาที แล้วโหวตเกมที่สนุกที่สุด (ตามสไลด์หน้า 43–46) |
| ผู้สอนตรวจเฉลย | `python check.py all --solution` |

## ถ้าเจอปัญหา

| อาการ | ทำอย่างไร |
|---|---|
| `expected ':'` | ลืม `:` ท้าย `if` `elif` หรือ `else` |
| `expected an indented block` | บรรทัดหลัง `:` ต้องเยื้องเข้าไป 4 ช่อง |
| `invalid syntax` ที่ `else` | `else` เยื้องไม่ตรงกับ `if` หรือมีบรรทัดไม่เยื้องมาคั่น |
| `Maybe you meant '=='` | ใช้ `=` ในเงื่อนไข ต้องเป็น `==` |
| พิมพ์ออกมา 2 คำตอบ | ใช้ `if` แทน `elif` (ดู LAB 05) |
| เงื่อนไขจริงตลอดไม่ว่าใส่อะไร | เขียน `x == "a" or "b"` (ดู LAB 10) หรือสลับ `and` กับ `or` (ดู LAB 07) |
| `❌ ไม่พบ ...01_basic-python...` | ต้องดาวน์โหลดทั้งโปรเจกต์ ไม่ใช่เฉพาะโฟลเดอร์ `02_conditionals` |
| ตรวจแล้วเจอ LAB ของบท 01 | terminal อยู่ผิดโฟลเดอร์ ต้องอยู่ใน `02_conditionals/02_lab` |

### ไฟล์ในบทนี้

```text
02_conditionals/
├─ README.md               # หน้าบท
├─ 01_theory/README.md     # ทฤษฎี T1–T8 + ทบทวน 6 ข้อ
├─ 02_lab/
│  ├─ README.md            # หน้านี้
│  ├─ check.py             # ตัวตรวจอัตโนมัติ (ใช้เครื่องมือร่วมกับบท 01)
│  ├─ review.py            # รีวิวละเอียด (ใช้เครื่องมือร่วมกับบท 01)
│  ├─ reports/             # (สร้างเมื่อใช้ --md) ไม่ขึ้น git
│  └─ labs/lab01…lab15     # ไฟล์โจทย์ 15 ไฟล์
├─ _solution/              # เฉลย 15 ไฟล์ (ดูหลังทำเสร็จ)
└─ img/                    # ภาพประกอบ
```
