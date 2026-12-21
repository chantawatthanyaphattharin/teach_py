# บท 02 · LAB: Conditionals 15 ข้อ ไล่จากง่ายไปยาก

ลงมือเขียนเงื่อนไขจริง 15 LAB จากเนื้อหา [ทฤษฎีบท 02](../01_theory/README.md)
ทุก LAB **สอนด้วยตัวอย่างก่อน** แล้วค่อยให้ลงมือทำโจทย์ มี **ไฟล์โจทย์** ใน `labs/` ให้แก้ และ **ตัวตรวจอัตโนมัติ** `check.py` บอกผลทันทีว่าผ่านหรือไม่ ผิดตรงไหน พร้อมคำใบ้

![เส้นทาง 15 LAB แบ่ง 3 ระดับ: ง่าย 01–05 if, if-else, if-elif-else · กลาง 06–10 ลำดับ and/or ซ้อน ย่อ · ยาก 11–15 ไล่โค้ด ล่าบั๊ก เกมผจญภัย](../img/journey.svg)

| ระดับ | LAB | เรื่อง | ต้องเขียนฟังก์ชันไหม | เวลาโดยประมาณ |
|---|---|---|---|---|
| 🟢 ง่าย | 01–05 | `if` · `if-else` · `if-elif-else` | ไม่ต้อง | 1–1.5 ชม. |
| 🟡 กลาง | 06–10 | ลำดับเงื่อนไข · `and or not` · ซ้อน · ย่อ | LAB 06–09 (มี `def` ให้แล้ว เติมข้างใน) | 1.5–2 ชม. |
| 🔴 ยาก | 11–15 | ไล่โค้ด · ล่าบั๊ก · ขั้นบันได · เกม | LAB 12–14 (มี `def` ให้แล้ว) | 2–2.5 ชม. |

## 🔁 อ่าน 📖 ก่อน แล้วทำ 4 จังหวะ

![4 จังหวะ: คิดก่อน · เขียนเอง · รันตัวตรวจ · สรุปเอง](../../01_basic-python/img/rhythm.svg)

| สัญลักษณ์ | ความหมาย |
|---|---|
| 📖 **สอนก่อนทำ** | อ่านตัวอย่างที่คล้ายโจทย์ พร้อมคำอธิบายทีละขั้น ใครไม่เคยเรียนเริ่มจากตรงนี้ |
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

### 📖 สอนก่อนทำ LAB 01

LAB นี้ฝึก "คิดแทน Python" ลองดูวิธีไล่โค้ดกับตัวอย่างนี้ก่อน

```python
score = 40
if score > 50:
    print("X")
    print("Y")
print("Z")
```

```text
Z
```

| ขั้น | ทำอะไร |
|---|---|
| 1 | แทนค่าในเงื่อนไข `40 > 50` แล้วเขียน **False** กำกับไว้ข้างบรรทัด `if` |
| 2 | ดูว่าบรรทัดไหนเยื้องอยู่ใน `if` → X กับ Y |
| 3 | False จึงขีดฆ่า X กับ Y ทิ้งทั้งสองบรรทัด |
| 4 | Z ไม่เยื้อง ทำเสมอ → คำตอบคือ `"Z"` |

ถ้ามี `if` หลายตัว ให้ทำ 4 ขั้นนี้ใหม่กับทีละตัว และถ้าค่าในตัวแปรเปลี่ยนระหว่างทาง ให้จดค่าใหม่ไว้ใช้กับตัวถัดไป

### ✍️ ลงมือทำ LAB 01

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

### 📖 สอนก่อนทำ LAB 02

เทคนิคของ `if` ทางเดียวคือ **ตั้งค่าปกติไว้ก่อน แล้วเปลี่ยนเฉพาะตอนพิเศษ** ดูตัวอย่างค่าส่งของ ปกติ 30 บาท ถ้าไกลเกิน 10 กม. เป็น 60 บาท

```python
distance = 12
shipping = 30
if distance > 10:
    shipping = 60
print("Shipping:", shipping)
```

```text
Shipping: 60
```

| บรรทัด | `distance = 12` | `distance = 5` |
|---|---|---|
| `shipping = 30` | กล่อง shipping มี 30 | กล่อง shipping มี 30 |
| `if distance > 10:` | True เข้าไป | False ข้าม |
| `    shipping = 60` | เปลี่ยนเป็น 60 | ไม่ทำ ยังเป็น 30 |
| `print(...)` | Shipping: 60 | Shipping: 30 |

ไม่ต้องมี `else` เพราะค่าปกติใส่ไว้ตั้งแต่แรกแล้ว

### ✍️ ลงมือทำ LAB 02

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

**ตามรอย**

| บรรทัด | ป้อน 50 | ป้อน 20 |
|---|---|---|
| `fee = 0` | fee เป็น 0 | fee เป็น 0 |
| `if weight > 25:` | True | False ข้ามทั้งบล็อก |
| ในบล็อก | พิมพ์ Overweight! แล้ว fee เป็น 100 | ไม่ทำ |
| `print("Fee:", ...)` | Fee: 100 baht | Fee: 0 baht |

**💡 ทำไม** `fee = 0` ตั้งไว้ก่อนแล้ว จึงไม่ต้องมี `else` · ถ้าเผลอเยื้อง 2 บรรทัดสุดท้าย โปรแกรมไม่มี error แต่คนที่กระเป๋าไม่เกินจะไม่เห็นอะไรเลย

</details>

### ➕ LAB 02 ชุดวันที่ 19 ธ.ค. 2026 · `if` ทางเดียว อีก 5 ข้อ (โฟลเดอร์ `labs/lab_19_12_2026/`)

รูปแบบเดียวกับ LAB 02 ทุกข้อ ทำเมื่อยังไม่คล่อง หรือให้เป็นการบ้าน

| ขั้น | ทำอะไร | ตัวอย่างจาก LAB 02 |
|---|---|---|
| 1 | ตั้งค่าปกติไว้ก่อน (ไฟล์โจทย์ให้มาแล้ว) | `fee = 0` |
| 2 | เขียน `if` ตัวเดียว ไม่มี `else` | `if weight > 25:` |
| 3 | ในบล็อก: พิมพ์ข้อความ แล้วเปลี่ยนค่า | `print("Overweight!")` และ `fee = 100` |
| 4 | 2 บรรทัดสุดท้ายห้ามเยื้อง | ทำทุกครั้ง |

ความยากของแต่ละข้ออยู่ที่ **เลือกเครื่องหมายให้ตรงกับคำในโจทย์** 5 ข้อนี้ใช้ครบทั้ง `<` `<=` `>` `>=` ตัวตรวจจะลองค่าตรงขอบให้ทุกข้อ (ทบทวนตารางคำในโจทย์ใน [ทฤษฎี T5](../01_theory/README.md#t5-ลำดับเงื่อนไข-ค่าตรงขอบ-และ-if-แยกกัน))

| ชุด | ไฟล์ | คำในโจทย์ | ตรวจ |
|---|---|---|---|
| 2b ค่าส่งของออนไลน์ | `lab02b_shipping_fee.py` | ไม่เกิน 300 (`<=`) | `python check.py 2b` |
| 2c จอดรถเกินเวลา | `lab02c_parking_fine.py` | เกิน 2 (`>`) | `python check.py 2c` |
| 2d ส่วนลดสมาชิก | `lab02d_member_discount.py` | ตั้งแต่ 1000 (`>=`) | `python check.py 2d` |
| 2e วัดไข้ก่อนเข้าคลินิก | `lab02e_fever_check.py` | ตั้งแต่ 37.5 (`>=`) | `python check.py 2e` |
| 2f ค่าน้ำขั้นต่ำ | `lab02f_water_bill.py` | ไม่ถึง 10 (`<`) | `python check.py 2f` |

ตรวจทั้ง 5 ชุดพร้อมกัน `python check.py 2b 2c 2d 2e 2f` (ไม่นับรวมใน `python check.py all`)

<details>
<summary>✅ เฉลยชุด 2b (ทำเองก่อนแล้วค่อยเปิด)</summary>

```python
total = float(input("Order total (baht): "))
shipping = 0

if total <= 300:
    print("Small order!")
    shipping = 40

print("Shipping:", shipping, "baht")
print("Thank you for shopping.")
```

**💡 ทำไม** 300 พอดี **โดน** ค่าส่ง เพราะ "ไม่เกิน" รวม 300 ด้วย

</details>

<details>
<summary>✅ เฉลยชุด 2c (ทำเองก่อนแล้วค่อยเปิด)</summary>

```python
hours = float(input("Parking hours: "))
fine = 0

if hours > 2:
    print("Over time limit!")
    fine = 50

print("Fine:", fine, "baht")
print("Drive safely.")
```

**💡 ทำไม** 2 ชั่วโมงพอดี **ไม่โดน** ปรับ เพราะ "เกิน" ไม่รวม 2

</details>

<details>
<summary>✅ เฉลยชุด 2d (ทำเองก่อนแล้วค่อยเปิด)</summary>

```python
total = int(input("Total (baht): "))
discount = 0

if total >= 1000:
    print("Member discount!")
    discount = 100

print("Discount:", discount, "baht")
print("Pay:", total - discount, "baht")
```

**💡 ทำไม** 1000 พอดี **ได้** ส่วนลด · บรรทัด Pay ใช้ค่า discount ล่าสุดคำนวณ จึงได้ยอดที่ถูกเองโดยไม่ต้องแก้

</details>

<details>
<summary>✅ เฉลยชุด 2e (ทำเองก่อนแล้วค่อยเปิด)</summary>

```python
temp = float(input("Body temperature: "))
room = "General"

if temp >= 37.5:
    print("High temperature!")
    room = "Isolation"

print("Room:", room)
print("Please wait for your queue.")
```

**💡 ทำไม** ค่าใหม่ของ `room` เป็นข้อความ ต้องมีเครื่องหมายคำพูด ถ้าเขียน `room = Isolation` จะเกิด NameError

</details>

<details>
<summary>✅ เฉลยชุด 2f (ทำเองก่อนแล้วค่อยเปิด)</summary>

```python
units = int(input("Water units: "))
bill = units * 10

if units < 10:
    print("Minimum charge applied.")
    bill = 100

print("Bill:", bill, "baht")
print("Pay before the 15th.")
```

**💡 ทำไม** ค่าปกติไม่ใช่ 0 แต่เป็นค่าที่คำนวณไว้ก่อน (`units * 10`) · 10 หน่วยพอดีได้ 100 บาทเท่ากัน แต่ **ไม่ขึ้น** ข้อความขั้นต่ำ เพราะ "ไม่ถึง" ไม่รวม 10

</details>

### ➕ LAB 02 ชุดวันที่ 21 ธ.ค. 2026 · `if` ทางเดียว อีก 1 ข้อ (โฟลเดอร์ `labs/lab_21_12_2026/`)

รูปแบบเดียวกับ LAB 02 แต่ครั้งนี้เทียบ**ข้อความ**ด้วย `!=` ("ไม่ตรงกับ")

| ชุด | ไฟล์ | คำในโจทย์ | ตรวจ |
|---|---|---|---|
| 2g ใส่รหัส ATM | `lab02g_atm_pin.py` | ไม่ตรงกับ 4321 (`!=`) | `python check.py 2g` |

<details>
<summary>✅ เฉลยชุด 2g (ทำเองก่อนแล้วค่อยเปิด)</summary>

```python
pin = input("PIN: ")
tries_left = 3

if pin != "4321":
    print("Wrong PIN!")
    tries_left = 2

print("Tries left:", tries_left)
print("Please take your card.")
```

**💡 ทำไม** `input()` ให้ `str` เสมอ ถ้าเขียน `pin != 4321` (ตัวเลข ไม่มีเครื่องหมายคำพูด) จะเป็น `True` ทุกครั้ง เพราะ `"4321"` กับ `4321` คนละชนิด ใส่รหัสถูกก็ยังขึ้น Wrong PIN!

</details>

---

## LAB 03 · เลขคู่เลขคี่ และราคาตั๋ว 🟢

🎯 `if-else` สองทาง · 📄 PDF หน้า 16–21 · 📖 T3

### 📖 สอนก่อนทำ LAB 03

**ทบทวน `%` (เศษจากการหาร)** เลขทุกตัวหาร 2 แล้วเหลือเศษได้แค่ 0 หรือ 1

| เลข | 6 | 7 | 8 | 9 |
|---|---|---|---|---|
| เลข `% 2` | 0 | 1 | 0 | 1 |

เห็นรูปแบบไหมว่าเลขคู่เหลือเศษเท่าไหร่

**การใช้ `if-else` กำหนดค่าให้ตัวแปร** ตัวอย่าง: สมาชิกที่มีแต้มถึง 100 ได้ของขวัญ

```python
points = 80
if points >= 100:
    gift = "umbrella"
else:
    gift = "sticker"
print("Gift:", gift)
```

```text
Gift: sticker
```

ไม่ว่าไปทางไหน กล่อง `gift` ได้ค่าแน่นอน 1 ค่า แล้วค่อย `print` ครั้งเดียวข้างนอก

### ✍️ ลงมือทำ LAB 03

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

### ➕ LAB 03 ชุดวันที่ 21 ธ.ค. 2026 · `if-else` สองทาง อีก 2 ข้อ (โฟลเดอร์ `labs/lab_21_12_2026/`)

รูปแบบเดียวกับ LAB 03 ทุกข้อ: ส่วน A ใช้ `%` เช็กการหารลงตัว ส่วน B ใช้ค่าตรงขอบเลือกค่าให้ตัวแปร แล้ว `print` ครั้งเดียวข้างนอก

| ชุด | ไฟล์ | ส่วน A | ส่วน B | ตรวจ |
|---|---|---|---|---|
| 3b หาร 5 ลงตัว และตั๋วสวนสัตว์ | `lab03b_zoo_ticket.py` | หาร 5 ลงตัวไหม | อายุตั้งแต่ 60 (`>=`) จ่าย 30 นอกนั้น 80 | `python check.py 3b` |
| 3c เลขลงท้ายด้วย 0 และผลสอบ | `lab03c_round_pass.py` | ลงท้ายด้วย 0 ไหม | คะแนนตั้งแต่ 50 (`>=`) ได้ `"Pass"` นอกนั้น `"Fail"` | `python check.py 3c` |

<details>
<summary>✅ เฉลยชุด 3b (ทำเองก่อนแล้วค่อยเปิด)</summary>

```python
num = int(input("Enter a number: "))

if num % 5 == 0:
    print("Divisible by 5.")
else:
    print("Not divisible by 5.")

age = int(input("Age: "))

if age >= 60:
    fee = 30
else:
    fee = 80

print("Zoo ticket:", fee, "baht")
```

**💡 ทำไม** หารลงตัว = เศษเป็น 0 ใช้แบบเดียวกับเลขคู่ใน LAB 03 แค่เปลี่ยน 2 เป็น 5 · 60 พอดีได้ราคา 30 เพราะ "ตั้งแต่" รวม 60

</details>

<details>
<summary>✅ เฉลยชุด 3c (ทำเองก่อนแล้วค่อยเปิด)</summary>

```python
num = int(input("Enter a number: "))

if num % 10 == 0:
    print("Round number.")
else:
    print("Not a round number.")

score = float(input("Score: "))

if score >= 50:
    result = "Pass"
else:
    result = "Fail"

print("Result:", result)
```

**💡 ทำไม** เลขที่ลงท้ายด้วย 0 คือเลขที่หาร 10 ลงตัว (0 กับ -30 ก็นับ) · `"Pass"` ต้องมีเครื่องหมายคำพูด ไม่อย่างนั้น Python จะหาตัวแปรชื่อ Pass แล้วพัง (NameError)

</details>

---

## LAB 04 · ไฟแบตเตอรี่ 3 สี 🟢

🎯 `if-elif-else` · 📄 PDF หน้า 23–25 · 📖 T4

### 📖 สอนก่อนทำ LAB 04

ตัวอย่างเดียวกันแต่คนละเรื่อง: แบ่งขนาดพัสดุตามน้ำหนัก เกิน 10 กก. ใหญ่ · เกิน 3 กก. กลาง · นอกนั้นเล็ก

```python
weight = 7
if weight > 10:
    print("Large")
elif weight > 3:
    print("Medium")
else:
    print("Small")
print("Next parcel")
```

```text
Medium
Next parcel
```

**วิธีเขียนจากโจทย์เป็นโค้ด**

1. นับว่ามีกี่ทาง → 3 ทาง ก็คือ `if` 1 ตัว `elif` 1 ตัว `else` 1 ตัว
2. เอาข้อที่ค่าสูงที่สุดขึ้นก่อน
3. ทางสุดท้าย "นอกนั้น" ใช้ `else` ไม่ต้องเขียนเงื่อนไข
4. สิ่งที่ต้องทำทุกครั้ง เอาไว้นอกชุด ไม่เยื้อง

### ✍️ ลงมือทำ LAB 04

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

### ➕ LAB 04 ชุดวันที่ 21 ธ.ค. 2026 · `if-elif-else` หลายทาง อีก 2 ข้อ (โฟลเดอร์ `labs/lab_21_12_2026/`)

รูปแบบเดียวกับ LAB 04: เลือกได้ทางเดียวจาก 3 ทาง แล้วพิมพ์บรรทัดปิดท้ายทุกครั้ง ตัวตรวจลองค่าตรงขอบทุกขอบ

| ชุด | ไฟล์ | ไล่เงื่อนไข | ตรวจ |
|---|---|---|---|
| 4b ค่าฝุ่น PM2.5 | `lab04b_air_quality.py` | จากมากไปน้อยด้วย `>` เหมือน LAB 04 (ขอบ 75 และ 37) | `python check.py 4b` |
| 4c ค่าส่งพัสดุตามน้ำหนัก | `lab04c_parcel_rate.py` | จากน้อยไปมากด้วย `<` (ขอบ 1 และ 5) | `python check.py 4c` |

ตรวจทุกข้อของวันนี้พร้อมกัน `python check.py 2g 3b 3c 4b 4c` (ไม่นับรวมใน `python check.py all`)

<details>
<summary>✅ เฉลยชุด 4b (ทำเองก่อนแล้วค่อยเปิด)</summary>

```python
pm25 = int(input("PM2.5: "))

if pm25 > 75:
    print("Unhealthy")
elif pm25 > 37:
    print("Moderate")
else:
    print("Good")

print("Check the air every day")
```

**💡 ทำไม** มาถึง `elif` ได้แปลว่าไม่เกิน 75 แล้ว จึงไม่ต้องเขียน `and pm25 <= 75` · 75 พอดีเป็น Moderate และ 37 พอดีเป็น Good

</details>

<details>
<summary>✅ เฉลยชุด 4c (ทำเองก่อนแล้วค่อยเปิด)</summary>

```python
weight = float(input("Parcel weight (kg): "))

if weight < 1:
    shipping = 30
elif weight < 5:
    shipping = 60
else:
    shipping = 120

print("Shipping:", shipping, "baht")
print("Thank you")
```

**💡 ทำไม** ไล่จากน้อยไปมากก็ได้ ขอแค่เครื่องหมายตรงกับคำในโจทย์ · "น้อยกว่า 1" ไม่รวม 1 จึงใช้ `<` · มาถึง `elif` แปลว่าหนักตั้งแต่ 1 แล้ว · ถ้าเขียน `weight <= 1` 1 กก. พอดีจะได้ 30 ผิดโจทย์

</details>

---

## LAB 05 · ทำไมพิมพ์สองคำตอบ? 🟢

🎯 `if` แยกกัน กับ `elif` · `else` เป็นของใคร · 📄 PDF หน้า 24, 36 · 📖 T5

### 📖 สอนก่อนทำ LAB 05

กฎ 2 ข้อที่ต้องรู้

- เจอคำว่า `if` ใหม่ = **เริ่มคำถามชุดใหม่** ถามเสมอ ไม่สนว่าชุดก่อนตอบอะไร
- `else` เป็นคู่ของ `if` ชุดที่อยู่ติดข้างบนมันเท่านั้น

```python
age = 70
if age >= 60:
    print("senior")
if age < 12:
    print("child")
else:
    print("adult")
```

```text
senior
adult
```

| ลำดับ | คำถาม | ได้ | พิมพ์ |
|---|---|---|---|
| ชุดที่ 1 | `70 >= 60` | True | senior |
| ชุดที่ 2 | `70 < 12` | False → `else` | adult |

คนเดียวแต่เป็นทั้ง senior และ adult! ใช้วิธีเดียวกันนี้ไล่โค้ดใน LAB แล้วคิดว่าต้องทำอย่างไรให้เหลือคำถามชุดเดียว

### ✍️ ลงมือทำ LAB 05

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

### 📖 สอนก่อนทำ LAB 06

`elif` เหมือนด่านเรียงกัน ใครผ่านด่านไหนก็จบที่ด่านนั้น **ด่านที่ผ่านง่ายจึงห้ามอยู่บนสุด**

ตัวอย่าง: วิ่งเกิน 5 กม. ได้เหรียญเงิน เกิน 10 กม. ได้เหรียญทอง

```python
def medal(km):
    if km > 10:
        return "gold"
    elif km > 5:
        return "silver"
    else:
        return "none"

print(medal(12), medal(7), medal(3))
```

```text
gold silver none
```

| | `medal(12)` | ถ้าสลับเอา `km > 5` ไว้บน |
|---|---|---|
| ด่านแรก | `12 > 10` จริง → gold | `12 > 5` จริง → **silver** ผิด! |

**`return` ในฟังก์ชัน** ส่งคำตอบกลับแล้วออกจากฟังก์ชันทันที บรรทัดข้างล่างไม่ถูกทำอีก

**กันค่าที่เป็นไปไม่ได้** เช่น ระยะทางติดลบ ให้ตรวจเป็นด่านแรกสุดก่อนด่านอื่น

### ✍️ ลงมือทำ LAB 06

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

**ตามรอย `grade(75)`**

| ด่าน | ถาม | ได้ |
|---|---|---|
| 1 | `75 < 0 or 75 > 100` | False ไปต่อ |
| 2 | `75 >= 80` | False ไปต่อ |
| 3 | `75 >= 70` | **True** → return "B" แล้วออกจากฟังก์ชัน |

**💡 ทำไม** ตรวจคะแนนผิดปกติก่อน (`or` เพราะผิดข้างเดียวก็ใช้ไม่ได้แล้ว) แล้วไล่จากเกรดสูงลงมา

</details>

---

## LAB 07 · รวมเงื่อนไขด้วย and / or 🟡

🎯 `and` กับ `or` · เงื่อนไขที่จริงเสมอหรือไม่มีวันจริง · 📄 PDF หน้า 31–33, 39 · 📖 T7

### 📖 สอนก่อนทำ LAB 07

**วิธีตัดสินว่าเงื่อนไข "จริงเสมอ" หรือไม่** แทนค่า 3 ตัว: น้อยมาก · ตรงกลาง · มากมาก ตัวอย่าง `x > 5 or x < 10`

| ลองแทน `x` | `x > 5` | `x < 10` | รวมด้วย `or` |
|---|---|---|---|
| 1 | False | True | True |
| 7 | True | True | True |
| 99 | True | False | True |

True ทุกแถว แปลว่า **always** ถ้า False ทุกแถวคือ **never** ถ้าปนกันคือ **sometimes** (ถ้าช่วงแคบมากหรือใช้ `!=` ให้ลองแทนเลขที่อยู่ในเงื่อนไขและเลขข้าง ๆ ด้วย)

**ฟังก์ชันที่ตอบ True/False** ส่งเงื่อนไขกลับไปได้เลย เช่น เล่นเครื่องเล่นได้เมื่อสูง 120 ถึง 200 ซม.

```python
def can_ride(height):
    return height >= 120 and height <= 200

print(can_ride(150), can_ride(110), can_ride(210))
```

```text
True False False
```

**แปลภาษาไทยเป็นโค้ด**

| โจทย์พูดว่า | ใช้ |
|---|---|
| "ตั้งแต่ ... ถึง ..." · "ทั้ง ... และ ..." | `and` |
| "หรือ" · "อย่างใดอย่างหนึ่ง" | `or` |

### ✍️ ลงมือทำ LAB 07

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

### 📖 สอนก่อนทำ LAB 08

**แบบซ้อน** ตัวอย่าง: กดเงินตู้ ATM ถ้ารหัสถูก ค่อยถามต่อว่าเงินพอไหม

```python
def withdraw(pin_ok, enough_money):
    if pin_ok:
        if enough_money:
            return "take cash"
        else:
            return "not enough money"
    else:
        return "wrong pin"

print(withdraw(True, False))
```

```text
not enough money
```

**คลี่ให้เหลือชั้นเดียว** เดินตามกิ่งจากบนลงล่าง แล้วจดว่าต้องผ่านอะไรบ้างถึงจะได้คำตอบนั้น

| คำตอบ | ต้องผ่านประตูไหน | เขียนเป็น |
|---|---|---|
| take cash | รหัสถูก **และ** เงินพอ | `if pin_ok and enough_money:` |
| not enough money | รหัสถูก (เงินไม่พอแน่ ๆ เพราะไม่ผ่านข้อบน) | `elif pin_ok:` |
| wrong pin | ที่เหลือ | `else:` |

ส่วน B ให้ทำตารางแบบนี้กับ `go_out` ก่อน แล้วค่อยเขียนโค้ด

### ✍️ ลงมือทำ LAB 08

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

**ตามรอย `go_out(True, False)`** (ฝนตก ไม่มีร่ม)

| ด่าน | ถาม | ได้ |
|---|---|---|
| 1 | `True and False` | False ไปต่อ |
| 2 | `raining` คือ True | **True** → "wear raincoat" |

**💡 ทำไม** ใน `go_out` พอมาถึง `elif raining` แปลว่าไม่ได้ "ฝนตกและมีร่ม" ดังนั้นถ้าฝนตกก็คือไม่มีร่มแน่นอน · ไม่มีแบบไหนถูกกว่า เลือกแบบที่อ่านง่าย

</details>

---

## LAB 09 · ย่อเงื่อนไขให้สั้น 🟡

🎯 `return เงื่อนไข` · ไม่เทียบกับ True/False · กลับเงื่อนไข · 📄 PDF หน้า 2, 31–33 · 📖 T8

### 📖 สอนก่อนทำ LAB 09

ถามตัวเองคำถามเดียว: **ฟังก์ชันนี้ตอบ True เมื่อไหร่?** แล้วเอาคำตอบนั้นไปไว้หลัง `return`

| โค้ดยาวแบบนี้ | ตอบ True เมื่อ | ย่อเป็น |
|---|---|---|
| `if x > 3: return True` / `else: return False` | x มากกว่า 3 | `return x > 3` |
| ต้องผ่าน `if a` แล้วผ่าน `if b` ข้างใน | a จริง **และ** b จริง | `return a and b` |
| `if a` → True, `elif b` → True, นอกนั้น False | a จริง **หรือ** b จริง | `return a or b` |
| `if a == True` → False, นอกนั้น True | a **ไม่** จริง | `return not a` |

**กลับเงื่อนไขช่วง** เช่น `not (x >= 3 and x <= 7)` แปลว่า "ไม่ได้อยู่ระหว่าง 3 ถึง 7" วาดเส้นจำนวนดู

```text
 ─────●━━━━━━━●─────
  <3  3       7  >7
  ↑ อยู่ตรงนี้ หรือ ตรงนี้ ↑
```

จึงเขียนได้ว่า `x < 3 or x > 7`

### ✍️ ลงมือทำ LAB 09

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

### 📖 สอนก่อนทำ LAB 10

**รับตัวเลือกจากผู้ใช้** ต้องคิดเผื่อว่าผู้ใช้พิมพ์อะไรก็ได้ ตัวอย่าง: เลือกไซซ์แก้ว

```python
size = "m"
if size == "S" or size == "s":
    print("Small 40 baht")
elif size == "M" or size == "m":
    print("Medium 50 baht")
else:
    print("Error: unknown size")
```

```text
Medium 50 baht
```

- `"M"` กับ `"m"` เป็นคนละข้อความสำหรับ Python จึงต้องถามทั้งสองแบบ
- ต้องเขียน `size ==` ซ้ำทั้งสองข้างของ `or`
- `else` คือตาข่ายรับทุกคำตอบที่ไม่รู้จัก

**ทบทวน `format` ทศนิยม 1 ตำแหน่ง** ช่อง `{}` แรกรับค่าแรก ช่องที่สองรับค่าที่สอง

```python
print("{:.1f} kg = {:.1f} lb".format(2, 4.409))
```

```text
2.0 kg = 4.4 lb
```

### ✍️ ลงมือทำ LAB 10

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

**ตามรอย ป้อน 100 และ c**

| ขั้น | คิด |
|---|---|
| `unit == "C" or unit == "c"` | `False or True` → True |
| `9 / 5 * 100 + 32` | `180.0 + 32` → 212.0 |
| `format` | `100.0 C = 212.0 F` |

**💡 ทำไม** `else` ท้ายสุดคือตาข่ายรับคำตอบที่ไม่คาดคิด · ใช้ `unit.upper() == "C"` แทน `or` ก็ได้

</details>

---

# 🔴 ระดับ 3 · ยาก (LAB 11–15)

รวมทุกอย่างในบท

## LAB 11 · ไล่โค้ดทีละบรรทัด แนวข้อสอบ 🔴

🎯 อ่านโค้ดคนอื่น · `else` คู่กับใคร · ค่าตรงขอบ · 📄 PDF หน้า 35–40 · 📖 ทุกหัวข้อ

### 📖 สอนก่อนทำ LAB 11

**ขั้นตอนไล่โค้ดแบบไม่พลาด**

1. เขียนค่าของตัวแปรทุกตัวไว้มุมกระดาษ
2. ตีกรอบว่า `if` ไหนเป็นชุดเดียวกัน (`if` ใหม่ = กรอบใหม่, `elif`/`else` อยู่กรอบเดิม)
3. ในแต่ละกรอบ หาข้อแรกที่จริง แล้ววงไว้ข้อเดียว
4. อ่านเฉพาะบรรทัดที่วง กับบรรทัดที่ไม่เยื้อง

**เงื่อนไขยาว ๆ ให้ใส่วงเล็บก่อน** ลำดับคือ `not` → `and` → `or` ตัวอย่าง `not a or b and c` เมื่อ `a = True` `b = True` `c = False`

```text
not a  or  b and c
(not a) or (b and c)            ← ใส่วงเล็บ
(not True) or (True and False)  ← แทนค่า
 False     or     False
         False
```

**ชื่อ `else` คู่กับใคร** เลื่อนนิ้วจาก `else` ขึ้นไปตรง ๆ เจอ `if` ตัวแรกในแนวเดียวกันคือคู่ของมัน

### ✍️ ลงมือทำ LAB 11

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

### 📖 สอนก่อนทำ LAB 12

**กันพังก่อนคำนวณ** ตัวอย่าง: หาค่าเฉลี่ย ถ้าไม่มีข้อมูลเลย จำนวนเป็น 0 จะหารไม่ได้

```python
def average(total, count):
    if count == 0:
        return "no data"
    else:
        return total / count

print(average(30, 4))
print(average(30, 0))
```

```text
7.5
no data
```

| | `average(30, 4)` | `average(30, 0)` |
|---|---|---|
| `count == 0` | False ไปทาง `else` | True |
| ได้ | `30 / 4` = 7.5 | "no data" **ไม่เคยไปถึงบรรทัดหาร** |

**วางแผนก่อนเขียน LAB นี้**

1. ชั้นนอก: เลือกตาม `op` มีกี่ทาง (อย่าลืมทาง "ไม่รู้จัก")
2. ชั้นใน: มีทางเดียวที่ต้องถามเพิ่มว่า `b` เป็น 0 ไหม คือทางไหน
3. ท้ายไฟล์: `input()` ให้ข้อความเสมอ ตัวไหนต้องแปลงเป็น `float` ตัวไหนไม่ต้อง

### ✍️ ลงมือทำ LAB 12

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

**ตามรอย `calculate(8, "/", 0)`**

| ขั้น | ถาม | ได้ |
|---|---|---|
| ชั้นนอก | `"/" == "+"` · `"/" == "-"` · `"/" == "*"` | False ทั้งสาม |
| ชั้นนอก | `"/" == "/"` | True เข้าไป |
| ชั้นใน | `0 == 0` | True → "cannot divide by zero" ไม่ถึงบรรทัดหาร |

**💡 ทำไม** เช็กก่อนหาร โปรแกรมจึงไม่เจอ ZeroDivisionError · เขียนเป็น `elif op == "/" and b == 0:` ไว้ก่อน `elif op == "/":` ก็ได้ผลเหมือนกัน

</details>

---

## LAB 13 · ล่าบั๊กเงื่อนไข 7 ตัว 🔴

🎯 อ่าน error · หาบั๊กที่ไม่มี error · 📄 รวมทั้งบท · 📖 T1–T7

### 📖 สอนก่อนทำ LAB 13

**วิธีล่าบั๊กเหมือนนักสืบ**

1. **รันก่อน** ถ้ามี SyntaxError ดูเลขบรรทัด แก้แล้วรันใหม่ ทำจนรันได้
2. **เลือกตัวอย่างที่ตอบผิด 1 ตัว** จากตัวตรวจ
3. **ตามรอยด้วยค่านั้น** ทีละบรรทัดจนเจอจุดที่ Python เดินไม่ตรงกับที่เราคิด
4. **แก้แค่จุดนั้น** แล้วรันใหม่

ตัวอย่างการสืบ: ฟังก์ชันนี้ควรบอกว่าอายุ 60 ปีเป็นผู้สูงอายุ แต่ตอบผิด

```python
def is_senior(age):
    if age > 60:
        return True
    else:
        return False

print(is_senior(60))
```

```text
False
```

| ตามรอย `age = 60` | คิดว่า | จริง ๆ |
|---|---|---|
| `60 > 60` | True | **False** ← เจอแล้ว |

ผิดที่ค่าตรงขอบ ต้องใช้ `>=` ส่วนบั๊กใน LAB มีหลายแบบ ไม่ใช่แบบนี้ทุกตัว

### ✍️ ลงมือทำ LAB 13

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

### 📖 สอนก่อนทำ LAB 14

**คิดเงินแบบขั้นบันได** ตัวอย่างค่าจอดรถ: 2 ชั่วโมงแรก ชั่วโมงละ 20 · ชั่วโมงต่อ ๆ ไป ชั่วโมงละ 10 ถ้าจอด 5 ชั่วโมง

```text
ชั่วโมงที่   1    2  │  3    4    5
ราคา       20   20 │ 10   10   10
           └─ 40 ─┘ └──── 30 ────┘   รวม 70
```

ส่วนซ้าย **เต็มขั้นแล้ว** เป็น 40 เสมอ ส่วนขวาคือชั่วโมงที่เกินมา = `5 - 2` = 3 ชั่วโมง

```python
def parking(hours):
    if hours <= 2:
        return hours * 20
    else:
        return 2 * 20 + (hours - 2) * 10

print(parking(1), parking(2), parking(5))
```

```text
20 40 70
```

ใน LAB มี 3 ขั้น ให้วาดแถบแบบนี้ก่อน ขั้นที่สามต้องบวกขั้นที่เต็มแล้ว **สองขั้น**

**เอาผลของฟังก์ชันหนึ่งไปใช้ในอีกฟังก์ชัน**

```python
def parking(hours):
    if hours <= 2:
        return hours * 20
    else:
        return 2 * 20 + (hours - 2) * 10

def with_coupon(hours):
    price = parking(hours)      # เรียกแล้วเก็บผลไว้ในตัวแปร
    if price > 50:
        return price - 20
    else:
        return price

print(with_coupon(5), with_coupon(1))
```

```text
50 20
```

### ✍️ ลงมือทำ LAB 14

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

**ตามรอย `final_bill(200, True)`**

| ขั้น | คิด | ได้ |
|---|---|---|
| 1 | เรียก `electric_bill(200)` ไปถึง `else`: `150 + 400 + 50 * 5` | `bill = 800` |
| 2 | `800 == "invalid"` | False ไปต่อ |
| 3 | `800 > 500` | True เข้าไป |
| 4 | `is_member` เป็น True | `800 * 0.90` = 720.0 |

**💡 ทำไม** ขั้นที่เต็มแล้วเป็นเงินคงที่ บวกเฉพาะหน่วยที่เกิน · ต้องตรวจ `"invalid"` ก่อน เพราะ `"invalid" > 500` ทำให้เกิด TypeError

</details>

---

## LAB 15 · 🏆 Choose Your Own Adventure 🔴

🎯 ออกแบบโปรแกรมเองด้วย `if` ซ้อน `if` · 📄 PDF หน้า 44–47 · 📖 ทุกหัวข้อ

### 📖 สอนก่อนทำ LAB 15

**เกมผจญภัย = ต้นไม้ของคำถาม** ตัวอย่างเกมจิ๋ว มี 3 ตอนจบ (ย่อจากตัวอย่างในสไลด์หน้า 47)

```text
เลือกทางไหน?
  ├─ left  → เจอเอลฟ์ รับยาไหม?
  │            ├─ yes    → จบ: ยาพิษ
  │            └─ อื่น ๆ   → จบ: ชนะ
  └─ อื่น ๆ  → จบ: ติดโคลน
```

```python
choice = "left"                 # ของจริงใช้ input("left or right? ")
if choice == "left":
    print("You meet an elf with a potion.")
    potion = "no"               # ของจริงใช้ input("Drink it? ")
    if potion == "yes":
        print("ENDING: It was poison.")
    else:
        print("ENDING: Good choice. You win!")
else:
    print("ENDING: You are stuck in the mud.")
print("Thank you for playing!")
```

```text
You meet an elf with a potion.
ENDING: Good choice. You win!
Thank you for playing!
```

**แปลงต้นไม้เป็นโค้ด**

| ในต้นไม้ | ในโค้ด |
|---|---|
| คำถาม 1 จุด | `input()` 1 ครั้ง ตามด้วย `if` 1 ชุด |
| กิ่งที่งอกจากกิ่ง | เยื้องลึกขึ้นอีก 4 ช่อง |
| ปลายกิ่ง | `print("ENDING: ...")` 1 บรรทัด |
| คำตอบมั่ว | `else` ของชุดนั้น |

เกมของคุณต้องมีตอนจบ 4 แบบขึ้นไป ลองเพิ่มกิ่งจากต้นไม้นี้ หรือวาดเรื่องใหม่เลย

### ✍️ ลงมือทำ LAB 15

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
│     ├─ lab_19_12_2026/   # ชุดวันที่ 19 ธ.ค. 2026: LAB 02b–02f if ทางเดียว
│     └─ lab_21_12_2026/   # ชุดวันที่ 21 ธ.ค. 2026: LAB 02g · 03b–03c · 04b–04c
├─ _solution/              # เฉลย 15 ไฟล์ + lab_19_12_2026/ lab_21_12_2026/ (ดูหลังทำเสร็จ)
└─ img/                    # ภาพประกอบ
```
