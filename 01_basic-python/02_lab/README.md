# บท 01 · LAB: Basic Python 21 ข้อ ไล่จากง่ายไปยาก

ลงมือเขียน Python จริง 21 LAB จากเนื้อหา [ทฤษฎีบท 01](../01_theory/README.md)
ทุก LAB มี **ไฟล์โจทย์** ใน `labs/` ให้แก้ และ **ตัวตรวจอัตโนมัติ** `check.py` บอกผลทันทีว่าผ่านหรือไม่ ผิดตรงไหน พร้อมคำใบ้

![เส้นทาง 21 LAB แบ่ง 3 ระดับ: ง่าย 01–07 · กลาง 08–14 และ 21 · ยาก 15–20](../img/journey.svg)

| ระดับ | LAB | เรื่อง | ต้องเขียน def ไหม | เวลาโดยประมาณ |
|---|---|---|---|---|
| 🟢 ง่าย | 01–07 | ตัวแปร · ชนิดข้อมูล · ตัวดำเนินการ · `input()` | ไม่ต้อง | 1–1.5 ชม. |
| 🟡 กลาง | 08–14 · 21 | Boolean · short-circuit · `format` · ฟังก์ชันแรก · statement/expression (LAB 21 ทำต่อจาก 14) | เริ่มที่ LAB 13 | 2–2.5 ชม. |
| 🔴 ยาก | 15–20 | keyword argument · scope · unpacking · ล่าบั๊ก · โปรเจกต์ | ทุกข้อ | 2–2.5 ชม. |

## 🔁 ทุก LAB มี 4 จังหวะ

![4 จังหวะ: คิดก่อน · เขียนเอง · รันตัวตรวจ · สรุปเอง](../img/rhythm.svg)

| สัญลักษณ์ | ความหมาย |
|---|---|
| 🧑 **คิดก่อน** | ทายผลในกระดาษก่อนแตะคีย์บอร์ด |
| ✍️ **ลงมือ** | เปิดไฟล์ใน `labs/` แก้ตรง `TODO` หรือจุดที่มี 💥 😵 |
| ▶️ **ตรวจ** | `python check.py N` จนขึ้น "ผ่าน 🎉" |
| 💬 **ถาม AI (ถ้าติด)** | พรอมต์สำหรับ Claude Code หรือ AI อื่น ให้มันเป็น **ติวเตอร์** ไม่ใช่คนเขียนแทน |
| 👀 **สังเกต** | สิ่งที่ควรจดหลังทำเสร็จ (กดเปิดหลังทำผ่านแล้ว เพราะบางข้อมีคำตอบ) |

> ⚠️ **ทุกพรอมต์ถาม AI ต้องมีบรรทัด "ห้ามเฉลยโค้ด"** ไม่งั้น AI จะเขียนให้ทั้งไฟล์ทันที แล้วเราจะไม่ได้ฝึกอะไรเลย
> LAB ที่ทายผล (มี `ANSWERS`) ตัวตรวจบังคับให้ **พิมพ์คำตอบเอง** ถ้าใช้โค้ดคำนวณแทน เช่น `type(2).__name__` จะไม่ผ่าน

---

## 🧰 ก่อนเริ่ม

| ✅ | ต้องมี |
|---|---|
| ☐ | Python 3.8+ (`python --version` · Windows บางเครื่องใช้ `py`) |
| ☐ | เปิด terminal ใน **โฟลเดอร์ `02_lab`** นี้ |
| ☐ | อ่านทฤษฎี T1–T9 หรืออย่างน้อยเปิดคู่กันไว้ |

ลองรันตัวตรวจครั้งแรก

```powershell
python check.py 1
```

✅ **ผลจริง** (ยังไม่ได้แก้อะไร)

```text
🟢 LAB 01 · ตั้งชื่อตัวแปรให้ถูกกฎ  (02_lab\labs\lab01_variable_names.py)
  ❌ โปรแกรมรันไม่จบ → SyntaxError บรรทัด 32: 123MyID = 650510123
      💡 Python ชี้บรรทัดที่ชื่อผิดกฎให้แล้ว ทบทวนกฎตั้งชื่อในทฤษฎี T2 แล้วตั้งชื่อใหม่ทีละบรรทัด
  ผล: 0/1 ข้อย่อย → ยังไม่ผ่าน
```

| คำสั่ง | ทำอะไร |
|---|---|
| `python check.py 5` | ตรวจ LAB 5 |
| `python check.py 5 6 7` | ตรวจหลาย LAB |
| `python check.py all` | ตรวจทั้ง 21 LAB + สรุปคะแนนแยกระดับ |
| `python labs/lab05_time_convert.py` | รันโปรแกรมของตัวเองดูผลด้วยตา (พิมพ์ input เอง) |

## 🔎 ไม่ผ่านแล้วงง? ใช้ review.py

`check.py` บอกแค่ "ผ่าน/ไม่ผ่าน" ส่วน `review.py` อ่านไฟล์ของเราแล้วอธิบายละเอียด 4 ส่วน

| ส่วน | ได้อะไร |
|---|---|
| 1) ผลตรวจ | ✅ ❌ รายข้อ (ตัวตรวจเดียวกับ check.py) |
| 2) โค้ดทำงานอย่างไร | อธิบายทีละบรรทัดเป็นภาษาไทย เช่น "ให้ year ชี้ไปที่ ข้อความที่ผู้ใช้พิมพ์ (ได้ str เสมอ)" |
| 3) ลองรันจริง | ป้อนข้อมูลตัวอย่างให้ แล้วโชว์ผลที่โปรแกรมพิมพ์ออกมา หรือ error ที่เกิด |
| 4) แนวทางการแก้ไข | 🔴 สาเหตุของ error + วิธีแก้ · 🟠 จุดเสี่ยงในโค้ด (เช่น ลืมแปลง input, print แทน return, ลืม return) · 📌 คำใบ้รายข้อที่ยังไม่ผ่าน · 🎯 แนวคิดหลักของ LAB |

| คำสั่ง | ทำอะไร |
|---|---|
| `python review.py 4` | รีวิว LAB 4 แบบละเอียด |
| `python review.py all` | ดูทุก LAB สั้น ๆ พร้อม "สิ่งที่ควรแก้ก่อน" ข้อละ 1 บรรทัด |
| `python review.py 4 --md` | บันทึกรายงานเป็นไฟล์ `reports/lab04_review.md` (ส่งให้ผู้สอนดูได้) |
| `python review.py 4 --prompt` | แถมพรอมต์สำเร็จรูปที่ใส่โค้ดและข้อที่ไม่ผ่านไว้แล้ว ก๊อปไปถาม AI แบบติวเตอร์ (มีบรรทัดห้ามเฉลยโค้ด) |

✅ **ผลจริง** `python review.py 4` กับไฟล์โจทย์ที่ยังไม่แก้ (ตัดมาบางส่วน)

```text
2) โค้ดของคุณทำงานอย่างไร (ทีละบรรทัด)
    │   13 │ year = input("Enter year (B.E.): ")    │ ให้ year ชี้ไปที่ ข้อความที่ผู้ใช้พิมพ์ (ได้ str เสมอ)
    │   14 │ print("Gregorian year is", year - 543) │ พิมพ์ออกจอ: ข้อความ 'Gregorian year is', ผลของ year - 543

4) 🛠️ แนวทางการแก้ไข
1. 🔴 แก้ error ก่อน (บรรทัด 14)
   สาเหตุ: เอาข้อความ (str) ไปคำนวณกับตัวเลข
   วิธีแก้: ค่าที่มาจาก input() เป็น str ต้องแปลงก่อน เช่น n = int(input("n: "))
2. 🟠 จุดเสี่ยงที่พบในโค้ด
   • บรรทัด 18: ใช้ a ที่มาจาก input() (บรรทัด 16) ไปคำนวณ a + b โดยยังไม่แปลงชนิด
```

> 💡 review.py บอก **วิธีคิดและตัวอย่างที่คล้ายกัน** แต่ไม่เขียนคำตอบของข้อนั้นให้ ยังต้องลงมือแก้เอง

---

# 🟢 ระดับ 1 · ง่าย (LAB 01–07)

ยังไม่ต้องเขียนฟังก์ชัน ฝึกเขียนทีละบรรทัดให้คล่อง

## LAB 01 · ตั้งชื่อตัวแปรให้ถูกกฎ 🟢

🎯 กฎตั้งชื่อ + case sensitive · 📄 PDF หน้า 7–10 · 📖 ทฤษฎี T2

🧑 **คิดก่อน** ชื่อไหนผิด เพราะอะไร: `123MyID` `_ThinkBig` `mylife@CMU` `Pin number` `Dorm_number` `class`

✍️ **ลงมือ** เปิด `labs/lab01_variable_names.py`
- ส่วน A: ตอบใน `ANSWERS` ว่าแต่ละชื่อผิดเพราะอะไร (`"digit"` `"symbol"` `"space"` `"keyword"` หรือ `"ok"`)
- ส่วน B: **ตั้งชื่อใหม่เอง** ให้ตัวที่ผิดกฎ (snake_case ตัวเล็ก ยาว 3 ตัวขึ้นไป ค่าเดิม) เพิ่ม `dorm_number = 8` แล้ว print ทุกตัว

▶️ **ตรวจ** `python check.py 1`

💬 **ถาม AI (ถ้าติด)**

```text
ผมกำลังฝึก Python เรื่องกฎการตั้งชื่อตัวแปร
ไฟล์ labs/lab01_variable_names.py รันแล้วขึ้น SyntaxError
ช่วยอธิบายว่า error บรรทัดนั้นหมายถึงอะไร และกฎข้อไหนที่ถูกละเมิด
ห้ามเฉลยโค้ด ห้ามแก้ไฟล์ให้ บอกเป็นคำใบ้ทีละข้อ
```

<details>
<summary>👀 สังเกต (เปิดหลังทำผ่านแล้ว)</summary>

Python บอก error ทีละจุด แก้จุดแรกแล้วรันใหม่จะเจอจุดถัดไป · `Dorm_number` กับ `dorm_number` อยู่ด้วยกันได้ เพราะเป็นคนละชื่อ

</details>

<details>
<summary>✅ เฉลยและคำอธิบาย LAB 01 (ทำเองก่อนแล้วค่อยเปิด)</summary>

**🧑 คำตอบ "คิดก่อน"**

| ชื่อ | ถูก? | เพราะ |
|---|---|---|
| `123MyID` | ❌ | ขึ้นต้นด้วยตัวเลข |
| `_ThinkBig` | ✅ | ขึ้นต้นด้วย `_` ได้ |
| `mylife@CMU` | ❌ | มี `@` ใช้ได้แค่ตัวอักษร ตัวเลข `_` |
| `Pin number` | ❌ | มีช่องว่าง |
| `Dorm_number` | ✅ | ถูกกฎ |
| `class` | ❌ | เป็น keyword ของ Python |

`ANSWERS`: `"123MyID": "digit"` · `"mylife@CMU": "symbol"` · `"Pin number": "space"` · `"class": "keyword"` · `"_ThinkBig": "ok"` · `"Dorm_number": "ok"`

**✍️ โค้ดเฉลย** (ชื่อใหม่ไม่ต้องตรงกับนี้ ขอแค่ถูกกฎ สื่อความหมาย และเป็น snake_case)

```python
my_id = 650510123        # เดิม 123MyID   (หรือ student_id)
mylife_cmu = "fun"       # เดิม mylife@CMU (หรือ life_at_cmu)
pin_number = 4321        # เดิม Pin number (หรือ pin_code)
class_code = "204217"    # เดิม class      (หรือ course_code)
dorm_number = 8          # คนละตัวกับ Dorm_number
print(my_id, mylife_cmu, pin_number, class_code, _ThinkBig, Dorm_number, dorm_number)
```

**💡 ทำไม** Python แยกตัวเล็ก-ใหญ่ (case sensitive) `Dorm_number` กับ `dorm_number` จึงเป็นตัวแปร 2 ตัว · ชื่อที่ผิดกฎทำให้เกิด SyntaxError ทั้งไฟล์ไม่ได้รันเลย

</details>

### ➕ LAB 01 ชุดฝึกเพิ่มเติม (ทำเมื่อยังไม่คล่อง หรือให้เป็นการบ้าน)

รูปแบบเดียวกับ LAB 01 (ส่วน A ตอบรหัสใน `ANSWERS` · ส่วน B ตั้งชื่อใหม่เอง + ตัวแปรคู่ตัวเล็ก-ใหญ่ + print ทั้ง 7 ตัว) แต่ชื่อชุดใหม่ ไฟล์อยู่ในโฟลเดอร์ `labs/lab01_เพิ่มเติม/`

| ชุด | ไฟล์ | ชื่อที่ต้องตัดสิน | ตรวจ |
|---|---|---|---|
| 01b ประวัตินักศึกษา | `lab01b_student_profile.py` | `first-name` `2nd_year_gpa` `student age` `pass` `nickname2` `Major` | `python check.py 1b` |
| 01c ร้านกาแฟ | `lab01c_cafe_order.py` | `price$` `1st_order` `cup size` `from` `cafeName` `Menu_count` | `python check.py 1c` |

ตรวจทั้งสองชุดพร้อมกัน `python check.py 1b 1c` (ไม่นับรวมใน `python check.py all`)

<details>
<summary>✅ เฉลยชุด 01b (ทำเองก่อนแล้วค่อยเปิด)</summary>

`ANSWERS`: `"first-name": "symbol"` · `"2nd_year_gpa": "digit"` · `"student age": "space"` · `"pass": "keyword"` · `"nickname2": "ok"` · `"Major": "ok"`

```python
first_name = "Somchai"       # เดิม first-name   (- ไม่ใช่ _ Python อ่านเป็น first ลบ name)
second_year_gpa = 3.25       # เดิม 2nd_year_gpa
student_age = 19             # เดิม student age
pass_score = 50              # เดิม pass (keyword)
major = "ISNE"               # คนละตัวกับ Major
print(first_name, second_year_gpa, student_age, pass_score, nickname2, Major, major)
```

**💡 ทำไม** `nickname2` ถูกเพราะตัวเลขอยู่ได้ ขอแค่ไม่ขึ้นต้น · `Major` ถูกกฎแต่ไม่ใช่ snake_case

</details>

<details>
<summary>✅ เฉลยชุด 01c (ทำเองก่อนแล้วค่อยเปิด)</summary>

`ANSWERS`: `"price$": "symbol"` · `"1st_order": "digit"` · `"cup size": "space"` · `"from": "keyword"` · `"cafeName": "ok"` · `"Menu_count": "ok"`

```python
price = 45                   # เดิม price$
first_order = "latte"        # เดิม 1st_order
cup_size = "L"               # เดิม cup size
from_city = "CNX"            # เดิม from (keyword ใช้ใน from ... import ...)
menu_count = 15              # คนละตัวกับ Menu_count
print(price, first_order, cup_size, from_city, cafeName, Menu_count, menu_count)
```

**💡 ทำไม** `cafeName` (camelCase) ถูกกฎ แต่ Python นิยม snake_case · Python อาจฟ้อง error บรรทัดหลังก่อนบรรทัดแรก เพราะตัวเลขนำหน้าถูกจับได้ตั้งแต่ตอนอ่านโค้ด แก้ตามที่ฟ้องทีละจุด

</details>

---

## LAB 02 · พื้นที่วงกลม ตั้งชื่อให้สื่อความหมาย 🟢

🎯 ตัวแปรเป็นป้ายชื่อ · ชื่อดีช่วยจับบั๊ก · `round()` · 📄 PDF หน้า 5, 11 · 📖 T1 T2

🧑 **คิดก่อน** ถ้าเปลี่ยน `b` เป็น `diameter` ทั้งที่สูตรใช้ `b * b` ผลเปลี่ยนไหม? แล้วคนอ่านจะคิดว่าอะไร?

✍️ **ลงมือ** `labs/lab02_circle_area.py` ตั้งชื่อ `a b c` ใหม่เป็น `area` `pi` `radius` (จับคู่เองจากสูตร) เพิ่ม `circumference` และ `area_rounded`

▶️ **ตรวจ** `python check.py 2`

✅ **ผลที่ควรได้** `area_rounded = 394.08`

<details>
<summary>👀 สังเกต (เปิดหลังทำผ่านแล้ว)</summary>

ตัวตรวจเช็กว่า `area` คำนวณจาก `pi` และ `radius` ไม่ได้พิมพ์ 394.08 ตรง ๆ = โปรแกรมต้องใช้ได้แม้เปลี่ยนรัศมี

</details>

<details>
<summary>✅ เฉลยและคำอธิบาย LAB 02 (ทำเองก่อนแล้วค่อยเปิด)</summary>

**🧑 คำตอบ "คิดก่อน"** ผล **ไม่เปลี่ยน** เพราะ Python ไม่รู้ความหมายของชื่อ แต่คนอ่านจะเข้าใจผิดว่าสูตรใช้ "เส้นผ่านศูนย์กลาง" ซึ่งสูตรพื้นที่วงกลมต้องใช้ **รัศมี** = ชื่อที่ดีช่วยให้เห็นบั๊กของสูตร

**✍️ โค้ดเฉลย**

```python
pi = 3.14159
radius = 11.2
area = pi * radius * radius
circumference = 2 * pi * radius
area_rounded = round(area, 2)      # 394.08
```

**💡 ทำไม** ตัวแปรเป็นแค่ "ป้ายชื่อ" ที่ชี้ไปหาค่า ตั้งชื่อให้บอกว่าค่านั้นคืออะไร โค้ดจะอ่านเหมือนสูตรคณิตศาสตร์ · `round(ค่า, 2)` ปัดเหลือทศนิยม 2 ตำแหน่ง

</details>

### ➕ LAB 02 ชุดฝึกเพิ่มเติม (ทำเมื่อยังไม่คล่อง หรือให้เป็นการบ้าน)

รูปแบบเดียวกับ LAB 02: โค้ด 3 บรรทัดที่ใช้ชื่อไม่สื่อความหมาย ให้ตั้งชื่อใหม่โดยจับคู่จากสูตร เพิ่มค่าที่คำนวณต่อ และปัดเศษด้วย `round` ไฟล์อยู่ในโฟลเดอร์ `labs/lab02_เพิ่มเติม/`

| ชุด | ไฟล์ | ตั้งชื่อใหม่ | เพิ่ม | ตรวจ |
|---|---|---|---|---|
| 02b ขับรถไปเที่ยว | `lab02b_road_trip.py` | `x y z` → `distance` `hours` `speed` | `minutes` · `speed_rounded` | `python check.py 2b` |
| 02c ลดราคาเสื้อ | `lab02c_discount.py` | `m n k` → `price` `discount_rate` `final_price` | `saving` · `final_rounded` | `python check.py 2c` |
| 02d ค่าไฟฟ้า | `lab02d_electric_bill.py` | `p q r` → `units` `rate_per_unit` `bill` | `daily_bill` · `daily_rounded` | `python check.py 2d` |
| 02e หารค่าอาหาร | `lab02e_split_bill.py` | `s t u` → `total_bill` `people` `per_person` | `service_charge` · `per_person_rounded` | `python check.py 2e` |
| 02f ดอกเบี้ยเงินฝาก | `lab02f_interest.py` | `g h i` → `deposit` `interest_rate` `interest` | `total` · `interest_rounded` | `python check.py 2f` |

ตรวจทุกชุดพร้อมกัน `python check.py 2b 2c 2d 2e 2f` (ไม่นับรวมใน `python check.py all`)

<details>
<summary>✅ เฉลยชุด 02b (ทำเองก่อนแล้วค่อยเปิด)</summary>

```python
distance = 157               # x เป็นตัวตั้งของการหาร = ระยะทาง (กม.)
hours = 2.4                  # y เป็นตัวหาร = เวลา (ชม.)
speed = distance / hours     # ≈ 65.4167 กม./ชม.
minutes = hours * 60         # 144.0
speed_rounded = round(speed, 2)   # 65.42
```

**💡 ทำไม** ความเร็ว = ระยะทาง ÷ เวลา จึงรู้ว่าตัวตั้งคือระยะทาง · ถ้าสลับชื่อ `distance` กับ `hours` โค้ดยังรันได้ แต่คนอ่านจะเข้าใจผิดทั้งหมด

</details>

<details>
<summary>✅ เฉลยชุด 02c (ทำเองก่อนแล้วค่อยเปิด)</summary>

```python
price = 1249                                   # ราคาเต็ม
discount_rate = 0.13                           # ส่วนลด 13%
final_price = price - price * discount_rate    # ≈ 1086.63
saving = price - final_price                   # หรือ price * discount_rate
final_rounded = round(final_price)             # 1087 (int)
```

**💡 ทำไม** `round(x)` ไม่ใส่ตำแหน่งได้ `int` (1087) แต่ `round(x, 0)` ได้ `float` (1087.0) · `print(saving)` อาจได้ `162.3699999999999` เพราะ float เก็บทศนิยมบางตัวไม่ตรงเป๊ะ (จะเจออีกใน LAB 08)

</details>

<details>
<summary>✅ เฉลยชุด 02d (ทำเองก่อนแล้วค่อยเปิด)</summary>

```python
units = 245                            # จำนวนหน่วยที่ใช้
rate_per_unit = 4.18                   # ราคาต่อหน่วย (บาท)
bill = units * rate_per_unit           # ≈ 1024.1
daily_bill = bill / 30                 # ≈ 34.1367
daily_rounded = round(daily_bill, 2)   # 34.14
```

**💡 ทำไม** การคูณสลับที่ได้ สูตรจึงไม่ได้บอกว่าตัวไหนคือหน่วย ต้อง**อ่านโจทย์**ว่า 245 คือหน่วย 4.18 คือราคาต่อหน่วย · `daily_bill` ใช้ `bill` ที่คำนวณไว้แล้ว ไม่ต้องคูณใหม่

</details>

<details>
<summary>✅ เฉลยชุด 02e (ทำเองก่อนแล้วค่อยเปิด)</summary>

```python
total_bill = 1847                           # ค่าอาหารรวม (ตัวตั้ง)
people = 6                                  # จำนวนคน (ตัวหาร)
per_person = total_bill / people            # ≈ 307.8333
service_charge = total_bill * 0.1           # ≈ 184.7
per_person_rounded = round(per_person, 2)   # 307.83
```

**💡 ทำไม** หารค่าอาหารด้วยจำนวนคน ตัวตั้งจึงเป็นค่าอาหาร · `print(service_charge)` จะได้ `184.70000000000002` เป็นเรื่อง float แบบเดียวกับ 02c

</details>

<details>
<summary>✅ เฉลยชุด 02f (ทำเองก่อนแล้วค่อยเปิด)</summary>

```python
deposit = 25000                        # เงินฝาก
interest_rate = 0.0185                 # ดอกเบี้ย 1.85% ต่อปี
interest = deposit * interest_rate     # 462.5
total = deposit + interest             # 25462.5
interest_rounded = round(interest)     # 462 ไม่ใช่ 463!
```

**💡 ทำไม** เมื่อเศษเป็น `.5` พอดี `round` ของ Python จะปัดไปหา**เลขคู่**ที่ใกล้ที่สุด (banker's rounding) จึงได้ `round(462.5)` = 462 แต่ `round(463.5)` = 464 ซึ่งต่างจากการปัดเศษที่เรียนในวิชาคณิตศาสตร์

</details>

#### ➕ LAB 02 ชุดวันที่ 9 ธ.ค. 2026 (โฟลเดอร์ `labs/lab_09_12_2026/`)

| ชุด | ไฟล์ | ตั้งชื่อใหม่ | เพิ่ม | ตรวจ |
|---|---|---|---|---|
| 02g น้ำมันรถ | `lab02g_fuel.py` | `j k l` → `trip_km` `fuel_liters` `km_per_liter` | `fuel_cost` · `km_per_liter_rounded` | `python check.py 2g` |
| 02h คะแนนสอบ | `lab02h_exam_percent.py` | `d e f` → `score` `full_score` `percent` | `missed` · `percent_rounded` | `python check.py 2h` |
| 02i เก็บเงินซื้อโทรศัพท์ | `lab02i_saving_goal.py` | `v w y` → `goal` `monthly_saving` `months` | `daily_saving` · `months_rounded` | `python check.py 2i` |

<details>
<summary>✅ เฉลยชุด 02g (ทำเองก่อนแล้วค่อยเปิด)</summary>

```python
trip_km = 420                                  # ระยะทาง (ตัวตั้ง)
fuel_liters = 28.5                             # น้ำมันที่ใช้ (ตัวหาร)
km_per_liter = trip_km / fuel_liters           # ≈ 14.7368
fuel_cost = fuel_liters * 33.5                 # 954.75
km_per_liter_rounded = round(km_per_liter, 2)  # 14.74
```

**💡 ทำไม** หน่วย "กิโลเมตรต่อลิตร" บอกสูตรอยู่แล้ว: กิโลเมตร ÷ ลิตร · ค่าน้ำมันคิดจากจำนวนลิตร ไม่ใช่ระยะทาง

</details>

<details>
<summary>✅ เฉลยชุด 02h (ทำเองก่อนแล้วค่อยเปิด)</summary>

```python
score = 83                                     # คะแนนที่ได้ (ตัวตั้ง)
full_score = 120                               # คะแนนเต็ม (ตัวหาร)
percent = score / full_score * 100             # ≈ 69.1667
missed = full_score - score                    # 37
percent_rounded = round(percent, 1)            # 69.2
```

**💡 ทำไม** `missed` ต้องคำนวณจาก `full_score - score` ถ้าพิมพ์ `37` ตรง ๆ พอคะแนนเปลี่ยน ค่านี้จะผิดทันที

</details>

<details>
<summary>✅ เฉลยชุด 02i (ทำเองก่อนแล้วค่อยเปิด)</summary>

```python
goal = 15000                                   # ราคาโทรศัพท์ (ตัวตั้ง)
monthly_saving = 1750                          # เก็บได้ต่อเดือน (ตัวหาร)
months = goal / monthly_saving                 # ≈ 8.5714
daily_saving = monthly_saving / 30             # ≈ 58.3333
months_rounded = round(months)                 # 9 (int)
```

**💡 ทำไม** `round(months)` ได้ 9 ตรงกับชีวิตจริงพอดี เพราะ 8 เดือนยังเก็บไม่ครบ · แต่ระวัง ถ้าได้ 8.4 เดือน `round` จะได้ 8 ซึ่งยังไม่พอ (เรื่องปัดขึ้นเสมอจะได้เรียนทีหลัง)

</details>

#### ➕ LAB 02 ชุดวันที่ 11 ธ.ค. 2026 (โฟลเดอร์ `labs/lab_11_12_2026/`)

| ชุด | ไฟล์ | ตั้งชื่อใหม่ | เพิ่ม | ตรวจ |
|---|---|---|---|---|
| 02j ดาวน์โหลดเกม | `lab02j_download.py` | `n1 n2 n3` → `file_mb` `mb_per_sec` `seconds` | `minutes` · `seconds_rounded` | `python check.py 2j` |
| 02k ราคามังคุด | `lab02k_fruit_price.py` | `v1 v2 v3` → `total_price` `weight_kg` `price_per_kg` | `price_per_100g` · `price_per_kg_rounded` | `python check.py 2k` |
| 02l แลกเงินกลับบ้าน | `lab02l_exchange.py` | `x1 x2 x3` → `usd` `baht_per_usd` `baht` | `after_fee` · `after_fee_rounded` | `python check.py 2l` |

⌨️ ทั้งสามชุดมีข้อ 4 เพิ่ม: เปลี่ยน 2 บรรทัดแรกให้**รับค่าทางแป้นพิมพ์ด้วย `input()`** ตามลำดับเดิมในโค้ด (ทบทวน LAB 04 ว่า `input()` ให้ `str` เสมอ) ตัวตรวจป้อนค่าเดิมก่อน แล้วลองป้อนค่าชุดใหม่ เพื่อดูว่าผลคำนวณเปลี่ยนตามจริง

ตรวจทั้งสามชุดพร้อมกัน `python check.py 2j 2k 2l` (ไม่นับรวมใน `python check.py all`)

<details>
<summary>✅ เฉลยชุด 02j (ทำเองก่อนแล้วค่อยเปิด)</summary>

```python
file_mb = float(input("file size (MB): "))     # ขนาดไฟล์ (ตัวตั้ง) · ป้อน 1536
mb_per_sec = float(input("speed (MB/s): "))    # ความเร็ว (ตัวหาร) · ป้อน 12.5
seconds = file_mb / mb_per_sec                 # 122.88
minutes = seconds / 60                         # ≈ 2.048
seconds_rounded = round(seconds)               # 123 (int)
```

**💡 ทำไม** หน่วย "MB ต่อวินาที" บอกว่า MB ÷ ความเร็ว = วินาที · ชื่อตัวแปรที่มีหน่วยติดมา (`_mb` `_per_sec`) ช่วยกันใส่ผิดหน่วย · ⌨️ ความเร็วมีทศนิยมได้ จึงต้องใช้ `float()` ถ้าใช้ `int("12.5")` จะพัง (ValueError) ส่วนขนาดไฟล์จะใช้ `int()` หรือ `float()` ก็ได้

</details>

<details>
<summary>✅ เฉลยชุด 02k (ทำเองก่อนแล้วค่อยเปิด)</summary>

```python
total_price = float(input("paid (baht): "))    # เงินที่จ่าย (ตัวตั้ง) · ป้อน 189
weight_kg = float(input("weight (kg): "))      # น้ำหนัก (ตัวหาร) · ป้อน 2.35
price_per_kg = total_price / weight_kg         # ≈ 80.4255
price_per_100g = price_per_kg / 10             # ≈ 8.0426 (1 กก. = 10 × 100 กรัม)
price_per_kg_rounded = round(price_per_kg, 2)  # 80.43
```

**💡 ทำไม** "ราคาต่อกิโลกรัม" คือ บาท ÷ กิโลกรัม ถ้าสลับเป็น `weight_kg / total_price` จะได้ "กิโลกรัมต่อบาท" ซึ่งรันได้แต่ความหมายผิด

</details>

<details>
<summary>✅ เฉลยชุด 02l (ทำเองก่อนแล้วค่อยเปิด)</summary>

```python
usd = float(input("USD left: "))               # เงินดอลลาร์ที่เหลือ · ป้อน 245
baht_per_usd = float(input("baht per USD: "))  # อัตราแลกเปลี่ยน · ป้อน 35.87
baht = usd * baht_per_usd                      # ≈ 8788.15
after_fee = baht - 150                         # ≈ 8638.15
after_fee_rounded = round(after_fee)           # 8638
```

**💡 ทำไม** การคูณสลับที่ได้ สูตรจึงบอกไม่ได้ว่าตัวไหนคืออะไร ต้องอ่านโจทย์: 245 คือจำนวนดอลลาร์ 35.87 คืออัตราแลกเปลี่ยน · ชื่อ `baht_per_usd` บอกหน่วยครบว่า "บาทต่อ 1 ดอลลาร์"

</details>

#### ➕ LAB 02 ชุดวันที่ 14 ธ.ค. 2026 (โฟลเดอร์ `labs/lab_14_12_2026/`)

| ชุด | ไฟล์ | ตั้งชื่อใหม่ | เพิ่ม | ตรวจ |
|---|---|---|---|---|
| 02m วิ่งมินิมาราธอน | `lab02m_running_pace.py` | `a1 a2 a3` → `run_minutes` `run_km` `pace` | `speed_kmh` · `pace_rounded` | `python check.py 2m` |
| 02n ภาษีมูลค่าเพิ่ม | `lab02n_vat.py` | `c1 c2 c3` → `price_before_vat` `vat_rate` `vat` | `total_price` · `total_rounded` | `python check.py 2n` |
| 02o งาน part-time | `lab02o_part_time.py` | `t1 t2 t3` → `earned` `work_hours` `wage_per_hour` | `daily_wage` · `wage_rounded` | `python check.py 2o` |

ตรวจทั้งสามชุดพร้อมกัน `python check.py 2m 2n 2o` (ไม่นับรวมใน `python check.py all`)

<details>
<summary>✅ เฉลยชุด 02m (ทำเองก่อนแล้วค่อยเปิด)</summary>

```python
run_minutes = 68                               # เวลาที่วิ่ง (ตัวตั้ง)
run_km = 10.5                                  # ระยะทาง (ตัวหาร)
pace = run_minutes / run_km                    # ≈ 6.4762 นาทีต่อกิโลเมตร
speed_kmh = run_km / (run_minutes / 60)        # ≈ 9.2647 กม./ชม.
pace_rounded = round(pace, 2)                  # 6.48
```

**💡 ทำไม** pace กับความเร็วใช้ตัวเลขชุดเดียวกันแต่หารกลับด้าน: pace = เวลา ÷ ระยะทาง ส่วนความเร็ว = ระยะทาง ÷ เวลา · วงเล็บใน `(run_minutes / 60)` สำคัญ ถ้าไม่ใส่ Python จะหาร `run_km / run_minutes` ก่อนแล้วค่อยหาร 60

</details>

<details>
<summary>✅ เฉลยชุด 02n (ทำเองก่อนแล้วค่อยเปิด)</summary>

```python
price_before_vat = 879                         # ราคาก่อน VAT
vat_rate = 0.07                                # VAT 7%
vat = price_before_vat * vat_rate              # ≈ 61.53
total_price = price_before_vat + vat           # ≈ 940.53 (หรือ price_before_vat * (1 + vat_rate))
total_rounded = round(total_price)             # 941 (int)
```

**💡 ทำไม** `print(vat)` ได้ `61.53000000000001` เพราะ `0.07` เก็บใน float ไม่ตรงเป๊ะ (แบบเดียวกับ 02c) · ตอนแสดงเงินจริงจึงต้องปัดเศษหรือจัดรูปแบบก่อนเสมอ

</details>

<details>
<summary>✅ เฉลยชุด 02o (ทำเองก่อนแล้วค่อยเปิด)</summary>

```python
earned = 3420                                  # เงินที่ได้ (ตัวตั้ง)
work_hours = 36.5                              # ชั่วโมงทำงาน (ตัวหาร)
wage_per_hour = earned / work_hours            # ≈ 93.6986
daily_wage = wage_per_hour * 8                 # ≈ 749.589
wage_rounded = round(wage_per_hour, 2)         # 93.7
```

**💡 ทำไม** `round(..., 2)` ได้ `93.7` ไม่ใช่ `93.70` เพราะตัวเลข float ไม่เก็บ 0 ท้ายทศนิยม · ถ้าอยากให้แสดง 2 ตำแหน่งเสมอต้องใช้ format เช่น `"{:.2f}".format(wage_per_hour)` (จะได้เรียนใน LAB 12)

</details>

---

## LAB 03 · นักสืบ type() 🟢

🎯 ชนิดข้อมูล 9 แบบ · 📄 PDF หน้า 15–20 · 📖 T3

🧑 **คิดก่อน** ทายชนิดทั้ง 15 ค่าในกระดาษ **ก่อน** เปิดไฟล์ ข้อที่น่าสนใจ: `10 / 2` · `True + 1` · `'3' * 2`

✍️ **ลงมือ** `labs/lab03_type_detective.py` เติมชื่อชนิดเป็นข้อความ เช่น `"int"` ลงใน `ANSWERS`

▶️ **ตรวจ** `python check.py 3` ข้อที่ผิดให้ลองใน Python เอง

```text
>>> type(10 / 2)
```

💬 **ถาม AI (ถ้าติด)**

```text
ผมทายชนิดของ <ค่าที่ทายผิด> ผิด
ช่วยถามคำถามนำให้ผมคิดเองว่าชนิดข้อมูลดูจากอะไร โดยไม่บอกคำตอบของข้อไหนใน ANSWERS
ห้ามเฉลยโค้ด
```

<details>
<summary>👀 สังเกต (เปิดหลังทำผ่านแล้ว)</summary>

`/` ได้ float เสมอ · `True` มีค่าเป็น 1 · `None` มีชนิดชื่อ `NoneType`

</details>

<details>
<summary>✅ เฉลยและคำอธิบาย LAB 03 (ทำเองก่อนแล้วค่อยเปิด)</summary>

**🧑 คำตอบ "คิดก่อน"** `10 / 2` → `float` (ได้ `5.0`) · `True + 1` → `int` (ได้ `2`) · `'3' * 2` → `str` (ได้ `'33'`)

**✍️ เฉลย `ANSWERS` ทั้ง 15 ข้อ**

| ค่า | ชนิด | ค่า | ชนิด |
|---|---|---|---|
| `2` | `int` | `{1: 42}` | `dict` |
| `2 ** 500` | `int` (ใหญ่แค่ไหนก็ได้) | `None` | `NoneType` |
| `2.2` | `float` | `10 / 2` | `float` |
| `'2.2'` | `str` | `10 // 2` | `int` |
| `2 < 2.2` | `bool` | `True + 1` | `int` |
| `[1, 2, 3]` | `list` | `'3' * 2` | `str` |
| `(1, 2, 3)` | `tuple` | `len('hello')` | `int` |
| `{1, 2}` | `set` | | |

**💡 ทำไม** มีเครื่องหมายคำพูด = `str` เสมอ · `/` ได้ `float` เสมอแม้หารลงตัว · `True` มีค่าเท่ากับ `1` · `{}` มีคู่ `key: value` = `dict` ถ้ามีแค่ค่า = `set`

</details>

---

## LAB 04 · input() ให้ str เสมอ 🟢

🎯 แปลงชนิดด้วย `int()` `float()` · 📄 PDF หน้า 56, ทบทวนข้อ 8 · 12 · 📖 T8

🧑 **คิดก่อน** `"5" + "2"` ได้อะไร? `"15.5" * 2` ได้อะไร?

✍️ **ลงมือ** `labs/lab04_input_convert.py` มีบั๊ก 3 จุด แก้ให้ป้อน `2566, 5, 2, 15.5` แล้วได้

```text
Gregorian year is 2023
a + b = 7
double price = 31.0
```

▶️ **ตรวจ** `python check.py 4` (ตัวตรวจป้อน input ให้เอง 2 ชุด)

<details>
<summary>👀 สังเกต (เปิดหลังทำผ่านแล้ว)</summary>

บั๊กแรกพัง (TypeError) แต่อีก 2 บั๊ก **ไม่พัง** แค่ได้ผลผิดเงียบ ๆ ซึ่งอันตรายกว่า

</details>

<details>
<summary>✅ เฉลยและคำอธิบาย LAB 04 (ทำเองก่อนแล้วค่อยเปิด)</summary>

**🧑 คำตอบ "คิดก่อน"** `"5" + "2"` → `"52"` (ต่อข้อความ) · `"15.5" * 2` → `"15.515.5"` (ทำซ้ำข้อความ)

**✍️ โค้ดเฉลย** (แก้ 3 จุด ครอบ `input()` ด้วยตัวแปลงชนิด)

```python
year = int(input("Enter year (B.E.): "))   # บั๊ก 1: str - int → TypeError
a = int(input("a: "))                      # บั๊ก 2: "5" + "2" = "52"
b = int(input("b: "))
price = float(input("price: "))            # บั๊ก 3: "15.5" * 2 = "15.515.5"
```

**💡 ทำไม** `input()` คืนค่าเป็น `str` เสมอ แม้ผู้ใช้พิมพ์ตัวเลข · ราคาอาจมีทศนิยมจึงใช้ `float()` ส่วนปีและจำนวนนับใช้ `int()`

</details>

### ➕ LAB 04 ชุดฝึกเพิ่มเติม (ชุดวันที่ 9 ธ.ค. 2026 · โฟลเดอร์ `labs/lab_09_12_2026/`)

รูปแบบเดียวกับ LAB 04: แต่ละไฟล์มีบั๊ก 3 จุดจากการลืมว่า `input()` คืน `str` แก้ให้ได้ผลตามที่โจทย์บอก (ตัวตรวจป้อน input ให้เอง 2 ชุด)

| ชุด | ไฟล์ | ป้อน | ผลที่ควรได้ | ตรวจ |
|---|---|---|---|---|
| 04b อายุและคะแนน | `lab04b_age_score.py` | `2549, 35, 42, 1.72` | `Age in 2569 is 20` · `total = 77` · `height in cm = 172.0` | `python check.py 4b` |
| 04c ร้านกาแฟ | `lab04c_coffee_shop.py` | `3, 500, 0.25` | `total price = 135` · `change = 365` · `beans in grams = 250.0` | `python check.py 4c` |
| 04d เปรียบเทียบตัวเลข | `lab04d_compare_numbers.py` | `10, 9, 36.6` | `a > b is True` · `max = 10` · `fever is False` | `python check.py 4d` |

ตรวจทุกชุดของวันนี้พร้อมกัน `python check.py 2g 2h 2i 4b 4c 4d` (ไม่นับรวมใน `python check.py all`)

<details>
<summary>✅ เฉลยชุด 04b (ทำเองก่อนแล้วค่อยเปิด)</summary>

```python
birth = int(input("Birth year (B.E.): "))      # บั๊ก 1: 2569 - "2549" → TypeError
midterm = int(input("midterm: "))              # บั๊ก 2: "35" + "42" = "3542"
final = int(input("final: "))
height = float(input("height (m): "))          # บั๊ก 3: "1.72" * 100 = ข้อความซ้ำ 100 ครั้ง
```

**💡 ทำไม** `str * int` ไม่พัง แต่ได้ข้อความซ้ำ ๆ จึงต้องสังเกตผลเอง · ความสูงมีทศนิยมจึงใช้ `float()`

</details>

<details>
<summary>✅ เฉลยชุด 04c (ทำเองก่อนแล้วค่อยเปิด)</summary>

```python
cups = int(input("cups: "))                    # บั๊ก 1: "3" * 45 = "333...3"
paid = int(input("paid: "))                    # บั๊ก 2: str - str → TypeError
weight = float(input("coffee beans (kg): "))   # บั๊ก 3: "0.25" * 1000 = ข้อความซ้ำ
```

**💡 ทำไม** แก้ `cups` จุดเดียวแล้วบรรทัด `change` ก็ยังพัง เพราะ `paid` ยังเป็น `str` · บั๊กชนิดข้อมูลต้องแก้ที่ต้นทาง (ตอนรับ input) ทุกตัว

</details>

<details>
<summary>✅ เฉลยชุด 04d (ทำเองก่อนแล้วค่อยเปิด)</summary>

```python
a = int(input("a: "))                          # บั๊ก 1-2: เทียบ str ทีละตัวอักษร
b = int(input("b: "))
temp = float(input("body temperature: "))      # บั๊ก 3: int("36.6") → ValueError
```

**💡 ทำไม** `"10" > "9"` เป็น `False` เพราะ Python เทียบ str ทีละตัวอักษร (`"1"` มาก่อน `"9"`) เหมือนเรียงคำในพจนานุกรม · `max` ก็เทียบแบบเดียวกันจึงได้ `"9"` · `int()` แปลงข้อความที่มีจุดทศนิยมไม่ได้ ต้องใช้ `float()`

</details>

---

## LAB 05 · / // % แปลงวินาที 🟢

🎯 หาร 3 แบบ · 📄 PDF หน้า 23 · 📖 T4

🧑 **คิดก่อน** 9876 วินาที เป็นกี่ชั่วโมง กี่นาที กี่วินาที? คิดด้วยมือก่อน แล้วสังเกตว่าใช้ "หารเอาส่วน" กับ "หารเอาเศษ" ตรงไหน

✍️ **ลงมือ** `labs/lab05_time_convert.py`
- ส่วน A: `9876 seconds = 2 h 44 m 36 s`
- ส่วน B: ทายผล `7 / 2` `-7 // 2` `-7 % 3` ...

▶️ **ตรวจ** `python check.py 5` (ทดสอบ 4 ค่า รวม 86399 = 23 h 59 m 59 s)

<details>
<summary>💡 คำใบ้</summary>

ชั่วโมง = วินาทีทั้งหมดหาร 3600 แบบปัดลง · ที่เหลือหลังเอาชั่วโมงออก = `seconds % 3600` · จากนั้นทำแบบเดียวกันกับ 60

</details>

<details>
<summary>👀 สังเกต (เปิดหลังทำผ่านแล้ว)</summary>

`-7 // 2` ได้ `-4` ไม่ใช่ `-3` เพราะ `//` ปัดลงไปทางลบ

</details>

<details>
<summary>✅ เฉลยและคำอธิบาย LAB 05 (ทำเองก่อนแล้วค่อยเปิด)</summary>

**🧑 คำตอบ "คิดก่อน"** 9876 วินาที = **2 h 44 m 36 s**
`9876 // 3600 = 2` (ชั่วโมง) · เหลือ `9876 % 3600 = 2676` · `2676 // 60 = 44` (นาที) · `9876 % 60 = 36` (วินาที)

**✍️ โค้ดเฉลย**

```python
seconds = int(input("Total seconds: "))
hours = seconds // 3600
minutes = seconds % 3600 // 60
secs = seconds % 60
```

| ทายผล | ได้ | ทำไม |
|---|---|---|
| `7 / 2` | `3.5` | หารปกติ ได้ float |
| `7 // 2` | `3` | หารเอาส่วน ปัดลง |
| `-7 // 2` | `-4` | ปัดลงไปทางลบ ไม่ใช่ตัดทิ้ง |
| `7 % 3` | `1` | เศษ |
| `-7 % 3` | `2` | `-7 = 3 × (-3) + 2` |
| `2 ** 10` | `1024` | ยกกำลัง |

**💡 ทำไม** `//` ตอบ "ได้กี่หน่วยเต็ม" ส่วน `%` ตอบ "เหลือเศษเท่าไหร่" ใช้คู่กันแปลงหน่วยได้ทุกแบบ (วินาที→นาที, บาท→เหรียญ)

</details>

---

## LAB 06 · ตัวดำเนินการกับ str ป้ายชื่อ 🟢

🎯 `*` `+` กับข้อความ · `len()` · `str()` · 📄 PDF หน้า 24 · 📖 T4

🧑 **คิดก่อน** ชื่อ `Andy` (4 ตัว) ต้องมีขอบกี่ดอกจัน ถ้ารูปแบบคือ `* Andy *`?

✍️ **ลงมือ** `labs/lab06_name_banner.py` ป้อน `Andy, 3` ต้องได้

```text
********
* Andy *
********
Andy!Andy!Andy!
Length: 4
```

▶️ **ตรวจ** `python check.py 6`

<details>
<summary>👀 สังเกต (เปิดหลังทำผ่านแล้ว)</summary>

`"Length: " + len(name)` พังเพราะ `str + int` ต้องแปลงด้วย `str()` ก่อน · `times` จาก `input()` ก็ต้องแปลงก่อนเอาไปคูณ

</details>

<details>
<summary>✅ เฉลยและคำอธิบาย LAB 06 (ทำเองก่อนแล้วค่อยเปิด)</summary>

**🧑 คำตอบ "คิดก่อน"** `* Andy *` ยาว `4 + 4 = 8` ตัว ขอบจึงต้องมีดอกจัน **8** ดวง (ชื่อ + `* ` ซ้าย 2 + ` *` ขวา 2)

**✍️ โค้ดเฉลย**

```python
name = input("Name: ")
times = int(input("Times: "))
border = "*" * (len(name) + 4)
print(border)
print("* " + name + " *")
print(border)
print((name + "!") * times)
print("Length: " + str(len(name)))
```

**💡 ทำไม** `str * int` = ทำซ้ำ · `str + str` = ต่อกัน · แต่ `str + int` พัง ต้องแปลงด้วย `str()` ก่อน · ขอบใช้ `len(name)` จึงยาวพอดีกับทุกชื่อ ไม่ต้องนับเอง

</details>

---

## LAB 07 · ลำดับการคำนวณ + กระปุกออมสิน 🟢

🎯 PEMDAS · `**` ขวาไปซ้าย · assignment operator · 📄 PDF หน้า 25, 35–37 · 📖 T5

🧑 **คิดก่อน** `2 ** 3 ** 2` = 64 หรือ 512? `-2 ** 2` = 4 หรือ -4?

✍️ **ลงมือ** `labs/lab07_precedence.py` ทายผล 8 ข้อ แล้วทำกระปุกออมสินด้วย `+=` `*=` `-=` `//=`

▶️ **ตรวจ** `python check.py 7`

✅ **ผลที่ควรได้** `money = 90` (100 → 150 → 300 → 270 → 90)

<details>
<summary>👀 สังเกต (เปิดหลังทำผ่านแล้ว)</summary>

ไม่แน่ใจลำดับเมื่อไหร่ ให้ใส่วงเล็บ โค้ดยาวขึ้นนิดเดียวแต่ไม่มีใครอ่านผิด

</details>

<details>
<summary>✅ เฉลยและคำอธิบาย LAB 07 (ทำเองก่อนแล้วค่อยเปิด)</summary>

**🧑 คำตอบ "คิดก่อน"** `2 ** 3 ** 2` = **512** (`**` ทำจากขวาไปซ้าย = `2 ** 9`) · `-2 ** 2` = **-4** (`**` มาก่อนเครื่องหมายลบ = `-(2 ** 2)`)

**✍️ เฉลย `ANSWERS`**

| นิพจน์ | ได้ | ลำดับที่ทำ |
|---|---|---|
| `2 + 3 * 4` | `14` | `*` ก่อน `+` |
| `(2 + 3) * 4` | `20` | วงเล็บก่อน |
| `2 ** 3 ** 2` | `512` | `3 ** 2` ก่อน |
| `10 - 4 - 3` | `3` | ซ้ายไปขวา |
| `-2 ** 2` | `-4` | `2 ** 2` ก่อนติดลบ |
| `17 % 5 * 2` | `4` | `%` `*` ระดับเดียวกัน ซ้ายไปขวา |
| `7 // 2 * 2` | `6` | `3 * 2` |
| `1 + 2 * 3 ** 2 / 9` | `3.0` | `9` → `18` → `2.0` → `3.0` (มี `/` จึงได้ float) |

```python
money = 100
money += 50     # 150
money *= 2      # 300
money -= 30     # 270
money //= 3     # 90
```

**💡 ทำไม** `x += 5` คือ `x = x + 5` แบบย่อ ใช้ได้กับทุกตัวดำเนินการ · ลำดับ: วงเล็บ → `**` → `* / // %` → `+ -`

</details>

---

# 🟡 ระดับ 2 · กลาง (LAB 08–14 และ 21)

ตรรกะที่ซับซ้อนขึ้น และเริ่มเขียนฟังก์ชันของตัวเอง

## LAB 08 · Boolean และกับดัก float 🟡

🎯 `and or not` · ห้าม `==` กับ float · 📄 PDF หน้า 26–30, ทบทวนข้อ 4 · 📖 T6

🧑 **คิดก่อน** แทน `x = 5` ลงในนิพจน์ a–d ทีละส่วน แล้วหาข้อที่ผลต่างจากเพื่อน

✍️ **ลงมือ** `labs/lab08_compare_float.py` ตอบ a–d และ `odd_one` แล้วเขียน `same` `epsilon` `close`

▶️ **ตรวจ** `python check.py 8`

<details>
<summary>👀 สังเกต (เปิดหลังทำผ่านแล้ว)</summary>

`same` ได้ `False` แต่ `close` ได้ `True` = วิธีเทียบ float ที่ถูกต้อง (จะได้ใช้อีกใน LAB 14 และ 18)

</details>

<details>
<summary>✅ เฉลยและคำอธิบาย LAB 08 (ทำเองก่อนแล้วค่อยเปิด)</summary>

**🧑 คำตอบ "คิดก่อน"** แทน `x = 5`:

| ข้อ | แทนค่า | ผล |
|---|---|---|
| a | `True and not True` | `False` |
| b | `not (True or False)` | `False` |
| c | `False and True` | `False` |
| d | `not True or True` | **`True`** ← `odd_one = "d"` |

**✍️ โค้ดเฉลย**

```python
d1 = 0.1 + 0.1 + 0.1
d2 = 0.3
same = d1 == d2                  # False (d1 จริง ๆ คือ 0.30000000000000004)
epsilon = 10 ** -10
close = abs(d2 - d1) < epsilon   # True
```

**💡 ทำไม** คอมพิวเตอร์เก็บ 0.1 เป็นเลขฐานสองที่ไม่ลงตัว บวกกันจึงคลาดเล็กน้อย · เทียบ float ให้ดูว่า **ห่างกันน้อยกว่าค่าเล็ก ๆ (epsilon)** ไหม แทน `==`

</details>

---

## LAB 09 · and / or / not ปีอธิกสุรทิน 🟡

🎯 Boolean expression ซับซ้อน · วงเล็บ · 📄 PDF หน้า 30, 37 · 📖 T5 T6

🧑 **คิดก่อน** ปี 1900 หาร 4 ลงตัว ทำไมไม่ใช่ปีอธิกสุรทิน? ปี 2000 ล่ะ?

✍️ **ลงมือ** `labs/lab09_leap_year.py` เขียน `is_leap` เป็นนิพจน์บรรทัดเดียว **ห้ามใช้ if**

▶️ **ตรวจ** `python check.py 9` (ทดสอบ 2024 2023 1900 2000 2100 2400)

💬 **ถาม AI (ถ้าติด)**

```text
ผมต้องเขียนนิพจน์ Boolean บรรทัดเดียวเช็กปีอธิกสุรทิน (ห้ามใช้ if)
กฎคือ หาร 4 ลงตัว และ หาร 100 ไม่ลงตัว หรือ หาร 400 ลงตัว
ผมได้ 1900 เป็น True ซึ่งผิด ช่วยถามคำถามนำให้ผมหาจุดผิดเอง
ห้ามเฉลยโค้ด
```

<details>
<summary>👀 สังเกต (เปิดหลังทำผ่านแล้ว)</summary>

นิพจน์นี้จะถูกใช้ซ้ำใน LAB 19 เป็นฟังก์ชัน `is_leap(year)`

</details>

<details>
<summary>✅ เฉลยและคำอธิบาย LAB 09 (ทำเองก่อนแล้วค่อยเปิด)</summary>

**🧑 คำตอบ "คิดก่อน"** 1900 หาร 4 ลงตัว **แต่** หาร 100 ลงตัวด้วยและหาร 400 ไม่ลงตัว → ไม่ใช่ปีอธิกสุรทิน · 2000 หาร 400 ลงตัว → **เป็น** ปีอธิกสุรทิน

**✍️ โค้ดเฉลย**

```python
year = int(input("Year: "))
is_leap = ((year % 4 == 0) and (year % 100 != 0)) or (year % 400 == 0)
```

| ปี | `%4==0 and %100!=0` | `%400==0` | ผล |
|---|---|---|---|
| 2024 | True | False | ✅ True |
| 2023 | False | False | False |
| 1900 | False | False | False |
| 2000 | False | True | ✅ True |

**💡 ทำไม** `and` มาก่อน `or` ในลำดับการคำนวณ ไม่ใส่วงเล็บก็ได้ผลเดียวกัน แต่ใส่แล้วอ่านง่ายและไม่มีใครเข้าใจผิด · ผลของการเปรียบเทียบเป็น `bool` อยู่แล้ว จึงไม่ต้องใช้ `if`

</details>

---

## LAB 10 · Short-circuit หารอย่างปลอดภัย 🟡

🎯 `and` หยุดที่ False · `or` หยุดที่ True · 📄 PDF หน้า 31–33 · 📖 T6

🧑 **คิดก่อน** `False and 2 or 3` ได้อะไร? (ไม่ใช่ True/False!)

✍️ **ลงมือ** `labs/lab10_short_circuit.py` สลับลำดับเงื่อนไขให้ป้อน `y = 0` แล้วไม่พัง และทาย `ANSWERS` 5 ข้อ

▶️ **ตรวจ** `python check.py 10`

✅ **ผลที่ควรได้** ป้อน `10, 0` → `safe: False` และ `safe_or: True` (ไม่มี ZeroDivisionError)

<details>
<summary>👀 สังเกต (เปิดหลังทำผ่านแล้ว)</summary>

โค้ดเดิมกับโค้ดใหม่ "ความหมายเหมือนกัน" แต่ลำดับต่างกันทำให้อันหนึ่งพัง อีกอันไม่พัง

</details>

<details>
<summary>✅ เฉลยและคำอธิบาย LAB 10 (ทำเองก่อนแล้วค่อยเปิด)</summary>

**🧑 คำตอบ "คิดก่อน"** `False and 2 or 3` → **`3`** · `False and 2` ได้ `False` (หยุดทันที) แล้ว `False or 3` ได้ `3` · `and`/`or` คืน **ค่าตัวที่ทำให้รู้ผล** ไม่ใช่ True/False เสมอไป

**✍️ โค้ดเฉลย** (สลับให้เช็ก `y` ก่อนหาร)

```python
safe = (y != 0) and (x / y > 1)       # y = 0 → หยุดที่ False ไม่หาร
safe_or = (y == 0) or (x / y == 0)    # y = 0 → หยุดที่ True ไม่หาร
```

| `ANSWERS` | ตอบ | ทำไม |
|---|---|---|
| `calls_test1` | `2` | `isEven(-4)` เป็น True ต้องเรียก `isPositive` ต่อ |
| `calls_test2` | `1` | `isEven(-3)` เป็น False จบเลย |
| `result_test1` | `False` | -4 ไม่เป็นบวก |
| `result_test2` | `False` | |
| `false_and_2_or_3` | `3` | |

**💡 ทำไม** `and` เจอ False ตัวแรกก็หยุด · `or` เจอ True ตัวแรกก็หยุด ส่วนที่เหลือไม่ถูกรันเลย ใช้เป็น "ยาม" กันโค้ดอันตรายได้

</details>

---

## LAB 11 · ค่าความจริงของทุกอย่าง 🟡

🎯 Truth value testing · 📄 PDF หน้า 34 · 📖 T6

🧑 **คิดก่อน** `bool('0')` กับ `bool(0)` ได้เหมือนกันไหม? `bool(' ')` ล่ะ?

✍️ **ลงมือ** `labs/lab11_truthiness.py` ทาย 13 ค่า

▶️ **ตรวจ** `python check.py 11`

<details>
<summary>👀 สังเกต (เปิดหลังทำผ่านแล้ว)</summary>

จำแค่กลุ่มที่เป็น False (None · ศูนย์ · ของว่าง) ที่เหลือเป็น True ทั้งหมด

</details>

<details>
<summary>✅ เฉลยและคำอธิบาย LAB 11 (ทำเองก่อนแล้วค่อยเปิด)</summary>

**🧑 คำตอบ "คิดก่อน"** `bool('0')` → **True** (เป็นข้อความที่ไม่ว่าง) · `bool(0)` → **False** · `bool(' ')` → **True** (มีช่องว่าง 1 ตัว ไม่ใช่สตริงว่าง)

**✍️ เฉลย `ANSWERS`**

| False ❌ | True ✅ |
|---|---|
| `None` · `0` · `0.0` · `0j` | `-1` (ไม่ใช่ศูนย์) |
| `''` · `[]` · `{}` · `()` | `' '` · `'0'` · `'False'` (ข้อความไม่ว่าง) |
| | `[0]` (ลิสต์มีของ 1 ชิ้น) |

**💡 ทำไม** จำแค่กลุ่ม False: **None · ศูนย์ทุกชนิด · ของว่างทุกชนิด** ที่เหลือเป็น True หมด · ดูที่ "ชนิด" ก่อนเสมอ `'0'` เป็น str ไม่ใช่ตัวเลข

</details>

---

## LAB 12 · print + format ใบเสร็จ 🟡

🎯 `sep` `end` · `format` ชิดซ้าย/ขวา/กลาง ทศนิยม เปอร์เซ็นต์ · 📄 PDF หน้า 48–55 · 📖 T8

🧑 **คิดก่อน** ถ้าหัวตารางมี 3 คอลัมน์กว้าง 14, 5 และ 11 ตัวอักษร รวมกว้างกี่ตัว? และ `"{:.2%}".format(19 / 22)` ได้อะไร?

✍️ **ลงมือ** `labs/lab12_receipt_format.py` ป้อน `Latte, 65, 2` ต้องได้ตรงทุกช่องว่าง

```text
********** RECEIPT ***********
Item            Qty      Price
------------------------------
Latte             2      65.00
------------------------------
Total                   130.00
==============================
Thank-you-for-coming
Paid in full
```

ส่วน B (ไม่ต้อง print): สอบได้ `points = 19` จาก `total = 22` ให้ `score_text` เป็น `'Correct answers: 86.36%'` ด้วยรูปแบบเปอร์เซ็นต์ของ `format` ห้ามพิมพ์ `86.36` เอง

▶️ **ตรวจ** `python check.py 12` ถ้าไม่ผ่าน ตัวตรวจแสดง "ต้องได้" กับ "ได้จริง" ทีละบรรทัดให้เทียบ

<details>
<summary>👀 สังเกต (เปิดหลังทำผ่านแล้ว)</summary>

`"{:*^30}"` เมื่อเติมสองข้างไม่เท่ากัน Python ใส่ส่วนเกินไว้ด้านขวา (ซ้าย 10 ขวา 11)

</details>

<details>
<summary>✅ เฉลยและคำอธิบาย LAB 12 (ทำเองก่อนแล้วค่อยเปิด)</summary>

**🧑 คำตอบ "คิดก่อน"** `14 + 5 + 11` = **30** ตัวอักษร เท่ากับความกว้างของเส้น `"-" * 30` พอดี · `"{:.2%}".format(19 / 22)` ได้ **`86.36%`** (`19 / 22 = 0.86363…` คูณ 100 ปัดทศนิยม 2 ตำแหน่ง แล้วเติม `%`)

**✍️ โค้ดเฉลย**

```python
print("{:*^30}".format(" RECEIPT "))
print("{:<14}{:>5}{:>11}".format("Item", "Qty", "Price"))
print("-" * 30)
print("{:<14}{:>5}{:>11.2f}".format(item, qty, price))
print("-" * 30)
print("{:<19}{:>11.2f}".format("Total", price * qty))
print("=" * 30)
print("Thank", "you", "for", "coming", sep="-")
print("Paid", end=" ")
print("in full")

# ส่วน B
score_text = "Correct answers: {:.2%}".format(points / total)
```

| รูปแบบ | ความหมาย |
|---|---|
| `{:<14}` | ชิดซ้าย กว้าง 14 |
| `{:>11.2f}` | ชิดขวา กว้าง 11 ทศนิยม 2 ตำแหน่ง |
| `{:*^30}` | กึ่งกลาง กว้าง 30 เติม `*` |
| `sep="-"` | คั่นแต่ละค่าด้วย `-` แทนช่องว่าง |
| `end=" "` | ไม่ขึ้นบรรทัดใหม่ บรรทัดถัดไปจึงต่อท้าย |
| `{:.2%}` | เปอร์เซ็นต์ คูณ 100 ให้เอง ทศนิยม 2 ตำแหน่ง แล้วเติม `%` |

**💡 ทำไม** กำหนดความกว้างทุกช่องให้รวมเป็น 30 ตัวเลขจึงตั้งตรงกันทุกบรรทัด ไม่ว่าชื่อสินค้าจะยาวเท่าไหร่

</details>

---

## LAB 13 · ฟังก์ชันแรก def / return 🟡

🎯 นิยามและเรียกใช้ฟังก์ชัน · fruitful vs void · 📄 PDF หน้า 40–59 · 📖 T8

🧑 **คิดก่อน** ถ้า `square(x)` ใช้ `print(x * x)` แทน `return x * x` แล้ว `result = square(5)` จะได้อะไร?

✍️ **ลงมือ** `labs/lab13_first_functions.py` เขียน `square` `hypotenuse` `average3` `greet` และ `result`

▶️ **ตรวจ** `python check.py 13`

💬 **ถาม AI (ถ้าติด)**

```text
ฟังก์ชัน square ของผมรันแล้วเห็นเลขบนจอ แต่ตัวตรวจบอกว่า result เป็น None
ช่วยอธิบายความต่างระหว่าง print กับ return ด้วยตัวอย่างอื่นที่ไม่ใช่ square
ห้ามเฉลยโค้ดในไฟล์ของผม
```

<details>
<summary>👀 สังเกต (เปิดหลังทำผ่านแล้ว)</summary>

`greet` คืน `None` (void) ส่วนอีก 3 ตัวต้องคืนค่า (fruitful) และห้าม print

</details>

<details>
<summary>✅ เฉลยและคำอธิบาย LAB 13 (ทำเองก่อนแล้วค่อยเปิด)</summary>

**🧑 คำตอบ "คิดก่อน"** จอแสดง `25` แต่ `result` ได้ **`None`** เพราะ `print` แค่แสดงผลบนจอ ไม่ได้ส่งค่ากลับ

**✍️ โค้ดเฉลย**

```python
def square(x):
    return x * x

def hypotenuse(a, b):
    return ((a ** 2) + (b ** 2)) ** 0.5

def average3(a, b, c):
    return (a + b + c) / 3

def greet(name):
    print("Hello, " + name + "!")   # void: ไม่มี return

result = square(5)                  # 25
```

**💡 ทำไม** `return` = ส่งค่าคืนให้คนเรียกเอาไปใช้ต่อ (fruitful) · `print` = แสดงให้คนดู · ฟังก์ชันที่ไม่มี `return` คืน `None` เสมอ (void) · `** 0.5` คือรากที่สอง

</details>

### ➕ LAB 13 ชุดวันที่ 15 ธ.ค. 2026 · ประกาศฟังก์ชัน แล้วเรียกใช้โดยส่งค่าหรือตัวแปรให้ตรงกับพารามิเตอร์ (โฟลเดอร์ `labs/lab_15_12_2026/`)

🎯 เขียนฟังก์ชันที่ประกาศพารามิเตอร์ · ประกาศตัวแปร · เรียกใช้ฟังก์ชันโดยส่ง**ค่า**หรือ**ตัวแปร**เข้าไป ให้**ครบ**และ**ตรงลำดับ**กับพารามิเตอร์ที่ประกาศไว้ · 📄 PDF หน้า 40–59 · 📖 T8

```python
def greet(name):          # ประกาศฟังก์ชัน name คือพารามิเตอร์ (ช่องรับค่า)
    return "Hi " + name

a = greet("Ploy")         # ส่งค่าเข้าไปตรง ๆ       → name ได้ "Ploy"
friend = "Bank"           # ประกาศตัวแปรก่อน
b = greet(friend)         # ส่งตัวแปรเข้าไป          → name ได้ค่าใน friend คือ "Bank"
```

| ข้อ | ไฟล์ | ฝึกอะไร | ตรวจ |
|---|---|---|---|
| 13b | `lab13b_value_or_variable.py` | เขียน `square(n)` `make_tag(word)` แล้วเรียกแบบส่งค่า `7` และแบบส่งตัวแปร `side` `subject` | `python check.py 13b` |
| 13c | `lab13c_many_variables.py` | ประกาศ `def` ที่มี 2–3 พารามิเตอร์ ประกาศตัวแปร แล้วส่งตัวแปรหลายตัว (และผสมกับค่า) เข้าไป | `python check.py 13c` |
| 13d | `lab13d_count_arguments.py` | ทายว่าส่งขาด/เกิน/พอดี แล้วแก้การเรียกที่พังด้วย TypeError ให้ส่งตัวแปรครบตามพารามิเตอร์ | `python check.py 13d` |
| 13e | `lab13e_argument_order.py` | ทายว่าพารามิเตอร์ได้ค่าจากตัวแปรไหนเมื่อส่งสลับลำดับ แล้วแก้ให้ส่งตัวแปรตรงลำดับ | `python check.py 13e` |
| 13f | `lab13f_trip_cost.py` | รับค่า 4 ค่าด้วย `input()` เก็บในตัวแปร แล้วส่งตัวแปรทั้ง 4 เข้าฟังก์ชัน 4 พารามิเตอร์ | `python check.py 13f` |

ทุกข้อมี `ANSWERS` ให้ทายว่า "ตอนเรียก พารามิเตอร์ข้างในได้ค่าอะไร" เพื่อฝึกไล่ค่าจากตัวแปรที่ส่งเข้าไป · ตรวจทั้ง 5 ข้อพร้อมกัน `python check.py 13b 13c 13d 13e 13f` (ไม่นับรวมใน `python check.py all`) · ตัวตรวจเช็กว่าส่ง**ตัวแปร**หรือ**ค่า**ตามที่โจทย์สั่งจริง ครบและเรียงถูก ถ้าพิมพ์ตัวเลขแทนตัวแปร หรือพิมพ์ผลลัพธ์ตรง ๆ จะไม่ผ่าน

<details>
<summary>✅ เฉลยข้อ 13b (ทำเองก่อนแล้วค่อยเปิด)</summary>

```python
def square(n):                 # n คือพารามิเตอร์
    return n * n

def make_tag(word):
    return "#" + word

a = square(7)                  # ส่งค่า 7 → n = 7 → 49
side = 12
b = square(side)               # ส่งตัวแปร side → n = 12 → 144
subject = "Python"
tag = make_tag(subject)        # ส่งตัวแปร subject → word = "Python" → "#Python"
print(a, b, tag)
```

`ANSWERS`: `"square(side) → n ได้ค่า": 12` · `"make_tag(subject) → word ได้ค่า": "Python"`

**💡 ทำไม** ตอนเรียก Python เอา**ค่า**ในตัวแปรไปใส่ในพารามิเตอร์ ชื่อตัวแปรข้างนอก (`side`) จึงไม่ต้องเหมือนชื่อพารามิเตอร์ (`n`)

</details>

<details>
<summary>✅ เฉลยข้อ 13c (ทำเองก่อนแล้วค่อยเปิด)</summary>

```python
def rectangle_area(width, height):
    return width * height

def full_name(first, last):
    return first + " " + last

def total_price(price, qty, shipping):
    return price * qty + shipping

room_width = 5
room_length = 3.2
area = rectangle_area(room_width, room_length)   # width = 5, height = 3.2 → 16.0

first_name = "Malee"
last_name = "Suksai"
name = full_name(first_name, last_name)          # first = "Malee", last = "Suksai"

book_price = 89
books = 4
bill = total_price(book_price, books, 35)        # ตัวแปร 2 ตัว + ค่า 1 ค่า = ครบ 3 → 391
print(area, name, bill)
```

`ANSWERS`: width ได้ `5` · height ได้ `3.2` · last ได้ `"Suksai"` · shipping ได้ `35`

**💡 ทำไม** ตัวที่ 1 ที่ส่ง → พารามิเตอร์ตัวที่ 1 ตัวที่ 2 → ตัวที่ 2 · จะส่งตัวแปรหรือส่งค่าก็ได้ ผสมกันก็ได้ ขอแค่ครบและเรียงถูก

</details>

<details>
<summary>✅ เฉลยข้อ 13d (ทำเองก่อนแล้วค่อยเปิด)</summary>

`ANSWERS`: `"total_price(item_price, amount, fee)": "ok"` · `"total_price(item_price, amount)": "missing"` · `"total_price(item_price, amount, fee, 20)": "too_many"` · `"greet(customer)": "missing"` · `"greet(customer, word)": "ok"` · `"greet()": "missing"`

```python
bill = total_price(item_price, amount, fee)     # เติม fee → 340
message = greet(customer, word)                 # เติม word → "Sawasdee, Somsri!"
bill2 = total_price(item_price, 3, fee)         # ตัดตัวที่เกินออก → 490
```

**💡 ทำไม** ส่งขาดได้ `TypeError: total_price() missing 1 required positional argument: 'shipping'` · ส่งเกินได้ `TypeError: total_price() takes 3 positional arguments but 4 were given` · ข้อความ error บอกชื่อพารามิเตอร์ที่ขาดให้แล้ว · ต้องแก้ที่การเรียก ไม่ใช่ไปแก้ `def`

</details>

<details>
<summary>✅ เฉลยข้อ 13e (ทำเองก่อนแล้วค่อยเปิด)</summary>

`ANSWERS`: `divide(friends, food_bill)` → total ได้ `5` people ได้ `1200` · `power(times, number)` → base ได้ `4` exponent ได้ `3`

```python
share = divide(food_bill, friends)       # total ← food_bill, people ← friends → 240.0
big = power(number, times)               # base ← number, exponent ← times → 81
intro = introduce(student, major)        # name ← student, faculty ← major
```

**💡 ทำไม** Python จับคู่ตาม**ตำแหน่ง** ไม่ได้ดูชื่อตัวแปร สลับลำดับจึงไม่ error แต่ได้ผลผิดเงียบ ๆ · วิธีกันพลาด: ดูลำดับพารามิเตอร์ใน `def` ทุกครั้งก่อนเรียก (หรือใช้ keyword argument ใน LAB 15)

</details>

<details>
<summary>✅ เฉลยข้อ 13f (ทำเองก่อนแล้วค่อยเปิด)</summary>

```python
def fuel_needed(distance_km, km_per_liter):
    return distance_km / km_per_liter

def trip_cost_per_person(distance_km, km_per_liter, fuel_price, people):
    liters = fuel_needed(distance_km, km_per_liter)   # ส่งพารามิเตอร์ของตัวเองต่อให้ครบ 2 ตัว
    return liters * fuel_price / people

distance = float(input("distance (km): "))
efficiency = float(input("km per liter: "))
price = float(input("fuel price per liter: "))
friends = int(input("people: "))

cost = trip_cost_per_person(distance, efficiency, price, friends)
print("Cost per person:", round(cost, 2))
```

`ANSWERS`: `"km_per_liter ได้ค่าจากตัวแปร": "efficiency"` · `"people ได้ค่าจากตัวแปร": "friends"`

**💡 ทำไม** ค่าที่รับจาก `input()` เก็บในตัวแปรก่อน แล้วส่งตัวแปรเข้าฟังก์ชันตามลำดับพารามิเตอร์ · ฟังก์ชันเรียกฟังก์ชันอื่นได้ โดยส่งพารามิเตอร์ของตัวเองต่อเป็นอาร์กิวเมนต์

</details>

---

## LAB 14 · ฟังก์ชันแปลงอุณหภูมิ 🟡

🎯 ฟังก์ชันเรียกฟังก์ชัน · ค่าเริ่มต้น · 📄 PDF หน้า 29 + Live demo บท 3 · 📖 T8 T9

🧑 **คิดก่อน** -40 องศาเซลเซียสเป็นกี่ฟาเรนไฮต์?

✍️ **ลงมือ** `labs/lab14_temperature.py` เขียน `c_to_f` `f_to_c` `almost_equal(d1, d2, epsilon=10 ** -10)` และ `describe(c)`

▶️ **ตรวจ** `python check.py 14`

✅ **ผลที่ควรได้** `describe(37)` → `"37.0C = 98.6F"`

<details>
<summary>👀 สังเกต (เปิดหลังทำผ่านแล้ว)</summary>

แปลง 37.5 → F → C กลับมาได้ 37.5 พอดีไหม? ตัวตรวจใช้ `almost_equal` เช็ก ไม่ใช่ `==`

</details>

<details>
<summary>✅ เฉลยและคำอธิบาย LAB 14 (ทำเองก่อนแล้วค่อยเปิด)</summary>

**🧑 คำตอบ "คิดก่อน"** **-40°F** · `9/5 × (-40) + 32 = -72 + 32 = -40` เป็นจุดเดียวที่สองหน่วยเท่ากัน

**✍️ โค้ดเฉลย**

```python
def c_to_f(c):
    return 9 / 5 * c + 32

def f_to_c(f):
    return (f - 32) * 5 / 9

def almost_equal(d1, d2, epsilon=10 ** -10):
    return abs(d2 - d1) < epsilon

def describe(c):
    return "{:.1f}C = {:.1f}F".format(c, c_to_f(c))   # เรียก c_to_f ไม่เขียนสูตรซ้ำ
```

**💡 ทำไม** `describe` เรียก `c_to_f` แทนการเขียนสูตรใหม่ ถ้าสูตรผิดแก้ที่เดียว · `epsilon=10 ** -10` เป็นค่าเริ่มต้น เรียก `almost_equal(a, b)` ได้เลยโดยไม่ต้องใส่ · แปลงไปกลับเป็น float อาจคลาดนิดหน่อย จึงเทียบด้วย `almost_equal` ไม่ใช่ `==`

</details>

---

## LAB 21 · Statement กับ Expression 🟡

🎯 expression ให้ค่า · statement คือคำสั่ง · ค่าที่ไม่ได้เก็บหายไป · `print` คืน `None` · 📄 PDF หน้า 38–39, ทบทวนข้อ 3 · 📖 T7

> 📌 LAB นี้เพิ่มเข้ามาทีหลังจึงเป็นเลข 21 แต่ให้ **ทำต่อจาก LAB 14** ก่อนขึ้นระดับ 🔴 เพราะต้องรู้จัก `def` / `return` ก่อน

🧑 **คิดก่อน** เขียน `y = (x = 5)` ได้ไหม? แล้ว `y = (x + 5)` ล่ะ? ต่างกันตรงไหน

✍️ **ลงมือ** `labs/lab21_statement_expression.py`
- ส่วน A: แยก 7 บรรทัดว่าเป็น `"statement"` หรือ `"expression"`
- ส่วน B: ทายผล 5 โปรแกรมสั้น (p1–p5) **ห้ามรัน**
- ส่วน C: แก้ 3 บรรทัดที่ "คำนวณแล้วไม่ได้เก็บ" ให้ `final_price = 120.0` และ `add_vat(100)` ได้ 107.0

▶️ **ตรวจ** `python check.py 21`

💬 **ถาม AI (ถ้าติด)**

```text
ผมกำลังฝึกเรื่อง statement กับ expression ใน Python
ผมงงว่าการเรียกฟังก์ชัน เช่น len(...) หรือ print(...) นับเป็น expression ไหม และได้ค่าอะไรกลับมา
ช่วยอธิบายด้วยตัวอย่างอื่นที่ไม่อยู่ในโจทย์ของผม
ห้ามเฉลยคำตอบใน ANSWERS ของผม
```

<details>
<summary>👀 สังเกต (เปิดหลังทำผ่านแล้ว)</summary>

บรรทัดที่ไม่มี `=` ไม่มี `return` และไม่ได้ส่งต่อให้ใคร ผลของมันหายไปเฉย ๆ โดย **ไม่ขึ้น error** นี่คือบั๊กที่หายากที่สุดแบบหนึ่ง (ทบทวนข้อ 3 และ LAB 16 ข้อ s7)

</details>

<details>
<summary>✅ เฉลยและคำอธิบาย LAB 21 (ทำเองก่อนแล้วค่อยเปิด)</summary>

**🧑 คำตอบ "คิดก่อน"** `y = (x = 5)` → **SyntaxError** เพราะ `x = 5` เป็นคำสั่ง ไม่ใช่ค่า · `y = (x + 5)` ได้ เพราะ `x + 5` คำนวณได้เป็นค่า = expression

**✍️ ส่วน A** ทดสอบด้วยการเอาไปไว้ขวามือของ `=`

| โค้ด | ตอบ | ทำไม |
|---|---|---|
| `x = 5` | statement | คำสั่งกำหนดค่า เอาไปไว้หลัง `y =` ไม่ได้ |
| `x + 2` | expression | ได้ค่า `7` |
| `x == 10` | expression | ได้ค่า `False` |
| `y = x + 2` | statement | ทั้งบรรทัดเป็นคำสั่ง (ข้างในมี expression `x + 2`) |
| `x += 1` | statement | ย่อจาก `x = x + 1` ยังเป็นคำสั่ง |
| `len('hello') + 1` | expression | เรียกฟังก์ชันได้ค่า `5` แล้วบวกต่อได้ `6` |
| `'CS' * 2` | expression | ได้ค่า `'CSCS'` |

**✍️ ส่วน B**

| ข้อ | พิมพ์ | ทำไม |
|---|---|---|
| p1 | `10` | `x * 2` และ `x + 1` คำนวณแล้วไม่ได้เก็บ `x` ยังเป็น 10 |
| p2 | `hi` `None` | `print("hi")` พิมพ์ก่อน แล้ว **คืนค่า `None`** ให้ `r` |
| p3 | `3` | `double(n)` คืน 6 แต่ไม่มีใครเก็บ `n` ยังเป็น 3 |
| p4 | `14` | การเรียกฟังก์ชันเป็น expression เอามาบวกกันได้ `6 + 8` |
| p5 | `10` `None` | `show` พิมพ์ 10 แต่ไม่มี `return` จึงคืน `None` |

ใน `ANSWERS` ข้อที่มี 2 บรรทัดให้คั่นด้วย `\n` เช่น `"hi\nNone"`

**✍️ ส่วน C**

```python
price = 100
price = price * 0.9    # หรือ price *= 0.9
price = price + 30     # หรือ price += 30
final_price = price    # 120.0

def add_vat(amount):
    return amount * 1.07
```

**💡 ทำไม** expression แค่ "คำนวณได้ค่า" ถ้าไม่มีใครรับค่านั้นไป (เก็บด้วย `=`, ส่งกลับด้วย `return` หรือส่งต่อให้ฟังก์ชันอื่น) ค่าก็หายไป · `print(...)` มีหน้าที่แสดงผลบนจอ ส่วนค่าที่มันคืนกลับมาคือ `None` เสมอ

</details>

---

# 🔴 ระดับ 3 · ยาก (LAB 15–20)

ใช้ฟังก์ชันอย่างมืออาชีพ แก้บั๊กเอง และประกอบเป็นโปรแกรมจริง

## LAB 15 · Keyword argument + ค่าเริ่มต้น 🔴

🎯 positional · keyword · default · การเรียกที่ผิด · 📄 PDF หน้า 60–63 · 📖 T9

🧑 **คิดก่อน** `parrot(110, voltage=220)` ผิดตรงไหน ในเมื่อใส่ voltage ครบ?

✍️ **ลงมือ** `labs/lab15_keyword_default.py`
- `total_price(price, qty=1, vat=7, discount=0)` ลดก่อนแล้วค่อยบวก VAT
- ทาย 9 การเรียก `parrot(...)` ว่า `"ok"` หรือ `"error"`

▶️ **ตรวจ** `python check.py 15`

✅ **ผลที่ควรได้** `total_price(100, discount=10)` → `96.3`

<details>
<summary>👀 สังเกต (เปิดหลังทำผ่านแล้ว)</summary>

ตัวตรวจลองเรียก `parrot` จริงทั้ง 9 แบบแล้วเทียบกับที่ทาย ข้อ `parrot(voltage=5.0, 'dead')` พังตั้งแต่ตอนอ่านโค้ด (SyntaxError) ไม่ต้องรอรัน

</details>

<details>
<summary>✅ เฉลยและคำอธิบาย LAB 15 (ทำเองก่อนแล้วค่อยเปิด)</summary>

**🧑 คำตอบ "คิดก่อน"** `110` ตัวแรกถูกผูกกับ `voltage` ตามตำแหน่งไปแล้ว พอใส่ `voltage=220` อีก จึงเป็นการส่งค่าให้ `voltage` **ซ้ำ 2 ครั้ง** → TypeError

**✍️ โค้ดเฉลย**

```python
def total_price(price, qty=1, vat=7, discount=0):
    amount = price * qty * (1 - discount / 100)   # ลดก่อน
    return round(amount * (1 + vat / 100), 2)     # แล้วบวก VAT
```

`total_price(100, discount=10)` → `100 × 0.9 = 90` → `90 × 1.07 = 96.3`

| การเรียก | ผล | ทำไม |
|---|---|---|
| `parrot(1000)` | ok | ใส่ตัวบังคับครบ |
| `parrot(voltage=1000)` | ok | keyword |
| `parrot(voltage=1000000, action='VOOOOOM')` | ok | |
| `parrot(action='VOOOOOM', voltage=1000000)` | ok | keyword สลับลำดับได้ |
| `parrot('a million', 'bereft of life', 'jump')` | ok | positional 3 ตัว |
| `parrot()` | error | ขาด `voltage` |
| `parrot(voltage=5.0, 'dead')` | error | positional ตามหลัง keyword ไม่ได้ |
| `parrot(110, voltage=220)` | error | `voltage` ซ้ำ |
| `parrot(actor='John Cleese')` | error | ไม่มีพารามิเตอร์ชื่อ `actor` |

**💡 ทำไม** กฎ 3 ข้อ: positional ต้องมาก่อน keyword · ห้ามส่งค่าให้พารามิเตอร์เดียวซ้ำ · ชื่อ keyword ต้องตรงกับที่นิยามไว้

</details>

---

## LAB 16 · Scope ทายผลลัพธ์ 🔴

🎯 local vs global · ค่าเริ่มต้นคำนวณตอน def · ค่าที่ไม่ได้เก็บหายไป · 📄 PDF หน้า 64–66, ทบทวนข้อ 1 5 10 · 📖 T7 T9

🧑 **คิดก่อน** ทาย 7 โปรแกรม (s1–s7) ในกระดาษ **ห้ามรัน** ข้อที่หลอกที่สุดคือ s4 และ s7

✍️ **ลงมือ** `labs/lab16_scope_predict.py`
- เติม `ANSWERS` เป็นข้อความ หลายบรรทัดใช้ `\n` เช่น `"x = 4\nz = 4\nx = 3\ny = 2"`
- แก้ `apply_bonus` ให้ return แล้วเก็บผลใน `final_score`

▶️ **ตรวจ** `python check.py 16`

💬 **ถาม AI (ถ้าติด)**

```text
ผมทายผลของโปรแกรมที่มีพารามิเตอร์ค่าเริ่มต้นผิด
ช่วยถามคำถามนำให้ผมไล่โค้ดทีละบรรทัดเอง ว่าแต่ละบรรทัดทำงานเมื่อไหร่
ห้ามบอกคำตอบของข้อไหนใน ANSWERS
```

<details>
<summary>👀 สังเกต (เปิดหลังทำผ่านแล้ว)</summary>

ข้อผิดพลาดที่พบบ่อยที่สุดของมือใหม่คือ "ฟังก์ชันเปลี่ยนค่าแล้ว ทำไมข้างนอกไม่เปลี่ยน" คำตอบคือ return แล้วเก็บค่า

</details>

<details>
<summary>✅ เฉลยและคำอธิบาย LAB 16 (ทำเองก่อนแล้วค่อยเปิด)</summary>

**🧑 คำตอบ "คิดก่อน"**

| ข้อ | พิมพ์ | ทำไม |
|---|---|---|
| s1 | `8` | `x = 5` ใน `f` เป็น local ไม่กระทบ `x` ข้างนอก |
| s2 | `10` | `value` ใน `f` เป็นอีกตัว และไม่ได้ return |
| s3 | `x = 4` `z = 4` `x = 3` `y = 2` | `x` `y` ใน `f` เป็น local · ค่าที่ return มาเก็บใน `z` |
| s4 | `5` | ค่าเริ่มต้นถูกคำนวณ **ตอน `def`** ตอนนั้น `i = 5` |
| s5 | `101101` | `"101" * 2` ทำซ้ำข้อความ |
| s6 | `a 101, b CS` | `{1}` คือตัวที่สอง `{0}` คือตัวแรก |
| s7 | `2` | `inc(count)` บรรทัดกลางคำนวณแล้วไม่ได้เก็บ ค่าหายไป |

**✍️ โค้ดเฉลยส่วน B**

```python
def apply_bonus(score, bonus=20):
    return score + bonus

score = 70
final_score = apply_bonus(score)    # 90
```

**💡 ทำไม** ตัวแปรในฟังก์ชันเป็นของฟังก์ชันเท่านั้น (local) · อยากได้ค่าออกมาต้อง `return` แล้วเอาไปเก็บในตัวแปรข้างนอก

</details>

---

## LAB 17 · Unpacking อาร์กิวเมนต์และค่าคืน 🔴

🎯 คืนหลายค่า · `a, b = ...` · `*tuple` · `**dict` · 📄 PDF Outline (Unpacking arguments/returns) · 📖 T9

🧑 **คิดก่อน** `total_seconds(*split_time(3725))` ควรได้เท่าไหร่ โดยไม่ต้องคำนวณ?

✍️ **ลงมือ** `labs/lab17_unpacking.py` เขียน 6 ฟังก์ชัน และแกะ `h, m, s = split_time(3725)` ในบรรทัดเดียว

▶️ **ตรวจ** `python check.py 17`

<details>
<summary>👀 สังเกต (เปิดหลังทำผ่านแล้ว)</summary>

`split_time` ใช้ตรรกะเดียวกับ LAB 05 แต่ตอนนี้เป็นฟังก์ชันที่ใช้ซ้ำได้ · ตัวตรวจเช็กว่า `hyp_from_pair` ใช้ `*` และ `area_from_dict` ใช้ `**` จริง

</details>

<details>
<summary>✅ เฉลยและคำอธิบาย LAB 17 (ทำเองก่อนแล้วค่อยเปิด)</summary>

**🧑 คำตอบ "คิดก่อน"** **3725** · `split_time` แยกวินาทีเป็น `(h, m, s)` แล้ว `*` แกะส่งให้ `total_seconds` รวมกลับ = ได้ค่าเดิม

**✍️ โค้ดเฉลย**

```python
def min_max(a, b, c):
    return min(a, b, c), max(a, b, c)          # คืน 2 ค่า (tuple)

def split_time(seconds):
    return seconds // 3600, seconds % 3600 // 60, seconds % 60

def total_seconds(h, m, s):
    return h * 3600 + m * 60 + s

def swap(a, b):
    return b, a

def hyp_from_pair(pair):
    return hypotenuse(*pair)      # (3, 4) → hypotenuse(3, 4)

def area_from_dict(d):
    return area_rect(**d)         # {"width": 3, "height": 4} → area_rect(width=3, height=4)

h, m, s = split_time(3725)        # 1 2 5
```

**💡 ทำไม** `return a, b` คืนเป็น tuple · `x, y = ...` แกะ tuple ใส่หลายตัวแปร · `*` แกะ tuple เป็นอาร์กิวเมนต์ตามตำแหน่ง · `**` แกะ dict เป็น keyword argument

</details>

---

## LAB 18 · ล่าบั๊ก 7 ตัว 🔴

🎯 อ่าน error · แยกบั๊ก syntax กับบั๊กตรรกะ · 📖 ทั้งบท

🧑 **คิดก่อน** อ่านไฟล์ทั้งไฟล์ก่อน แล้วเดาในกระดาษว่าบั๊กอยู่บรรทัดไหนบ้าง (มี 7 ตัว)

✍️ **ลงมือ** `labs/lab18_debug_hunt.py` แก้ **เฉพาะจุดที่ผิด** ห้ามเขียนใหม่ทั้งไฟล์ และจดว่าแต่ละตัวผิดเพราะอะไร

▶️ **ตรวจ** `python check.py 18` ตัวตรวจบอกเลขบั๊กที่ยังเหลือ

| บั๊ก | อาการ | หัวข้อทฤษฎี |
|---|---|---|
| 0 | รันไม่ได้เลย | T8 |
| 1 | ได้ `None` | T8 |
| 2 | `"5" + "2"` | T4 |
| 3 | ค่าเฉลี่ยผิด | T5 |
| 4 | ขอบเขตผิด | T6 |
| 5 | ชื่อติดกัน | T4 |
| 6 | float เทียบไม่เท่า | T6 |

<details>
<summary>👀 สังเกต (เปิดหลังทำผ่านแล้ว)</summary>

บั๊ก 0 ซ่อนบั๊กอื่นทั้งหมด เพราะ SyntaxError ทำให้ Python ไม่รันอะไรเลย = แก้ syntax ก่อนเสมอ

</details>

<details>
<summary>✅ เฉลยและคำอธิบาย LAB 18 (ทำเองก่อนแล้วค่อยเปิด)</summary>

**🧑 คำตอบ "คิดก่อน"** บั๊กทั้ง 7 ตัว:

| บั๊ก | เดิม | แก้เป็น | ทำไม |
|---|---|---|---|
| 0 | `def full_name(first, last)` | เติม `:` | ขาด `:` → SyntaxError ทั้งไฟล์ไม่รัน |
| 1 | `circle_area` ไม่มี return | `return area` | ไม่ return ได้ `None` |
| 2 | `a_text + b_text` | `int(a_text) + int(b_text)` | `"5" + "2"` = `"52"` |
| 3 | `a + b / 2` | `(a + b) / 2` | `/` ทำก่อน `+` |
| 4 | `age > 13 and age < 19` | `age >= 13 and age <= 19` | ต้องรวม 13 และ 19 |
| 5 | `first + last` | `first + " " + last` | ชื่อติดกัน `JonSnow` |
| 6 | `x == y` | `abs(x - y) < 1e-9` | `0.1 * 3 != 0.3` |

**✍️ โค้ดเฉลย** (เฉพาะบรรทัดที่แก้)

```python
    return area                          # บั๊ก 1
    return int(a_text) + int(b_text)     # บั๊ก 2
    return (a + b) / 2                   # บั๊ก 3
    return age >= 13 and age <= 19       # บั๊ก 4
def full_name(first, last):              # บั๊ก 0
    return first + " " + last            # บั๊ก 5
    return abs(x - y) < 1e-9             # บั๊ก 6
```

**💡 ทำไม** บั๊ก syntax ทำให้รันไม่ได้เลย จึงต้องแก้ก่อนเสมอ · บั๊กตรรกะ 6 ตัวที่เหลือ **ไม่ขึ้น error** แค่ได้ผลผิด ต้องทดสอบด้วยค่าที่รู้คำตอบ (เช่น ขอบ 13, 19) ถึงจะเจอ

</details>

---

## LAB 19 · แบ่งงานเป็นฟังก์ชัน BMI 🔴

🎯 divide and conquer · ฟังก์ชันเรียกกันเอง · `True` = 1 · 📄 PDF หน้า 43 · 📖 T3 T8

🧑 **คิดก่อน** ถ้าห้ามใช้ `if` จะคืนค่า 28 หรือ 29 วันได้ยังไง? (คำใบ้: ย้อนดู LAB 03 ว่า `True + 1` ได้เท่าไหร่)

✍️ **ลงมือ** `labs/lab19_bmi_divide_conquer.py` เขียน 6 ฟังก์ชัน แต่ละตัวต้องเรียกตัวที่เขียนไว้แล้ว **ห้ามเขียนสูตรซ้ำ และห้ามใช้ if ทั้งไฟล์**

▶️ **ตรวจ** `python check.py 19`

✅ **ผลที่ควรได้** `report("Andy", 70, 175)` → `"Andy: BMI 22.9 normal=True"`

<details>
<summary>👀 สังเกต (เปิดหลังทำผ่านแล้ว)</summary>

ถ้าวันหนึ่งสูตร BMI เปลี่ยน ต้องแก้แค่ `bmi()` ตัวเดียว ฟังก์ชันอื่นได้ผลใหม่ทันที

</details>

<details>
<summary>✅ เฉลยและคำอธิบาย LAB 19 (ทำเองก่อนแล้วค่อยเปิด)</summary>

**🧑 คำตอบ "คิดก่อน"** `28 + is_leap(year)` · `True` มีค่าเป็น 1 และ `False` เป็น 0 → ปีอธิกสุรทินได้ `29` ปีปกติได้ `28`

**✍️ โค้ดเฉลย**

```python
def bmi(weight_kg, height_cm):
    height_m = height_cm / 100
    return weight_kg / height_m ** 2

def bmi_rounded(weight_kg, height_cm):
    return round(bmi(weight_kg, height_cm), 1)          # เรียก bmi

def is_normal(b):
    return 18.5 <= b < 23                               # เทียบต่อกันได้

def is_leap(year):
    return (year % 4 == 0 and year % 100 != 0) or year % 400 == 0

def days_in_february(year):
    return 28 + is_leap(year)                           # เรียก is_leap

def report(name, weight_kg, height_cm):
    b = bmi_rounded(weight_kg, height_cm)
    return "{}: BMI {:.1f} normal={}".format(name, b, is_normal(b))
```

`report("Andy", 70, 175)` → `70 / 1.75² = 22.857…` → `22.9` → `"Andy: BMI 22.9 normal=True"`

**💡 ทำไม** แต่ละฟังก์ชันทำงานเดียว แล้วเรียกต่อกันเป็นทอด (divide and conquer) · สูตร BMI อยู่ที่ `bmi()` ที่เดียว · `18.5 <= b < 23` คือ `18.5 <= b and b < 23`

</details>

---

## LAB 20 · 🏆 Capstone ใบเสร็จร้านกาแฟ 🔴

🎯 รวมทุกอย่าง: `input` + แปลงชนิด + ฟังก์ชัน + ค่าเริ่มต้น + `format` · 📖 ทั้งบท

🧑 **คิดก่อน** วาดผังว่าฟังก์ชันไหนเรียกฟังก์ชันไหน ก่อนเขียนบรรทัดแรก

```text
make_receipt ─┬─ line_total      ราคา × จำนวน
              ├─ apply_discount  หักส่วนลดสมาชิก
              ├─ add_vat         บวก VAT
              └─ format_line     จัด 1 บรรทัดกว้าง 30
```

✍️ **ลงมือ** `labs/lab20_capstone_cafe.py` ป้อน `Latte / 65 / 2 / 10` ต้องได้

```text
********** CAFE CMU **********
Latte x2                130.00
Discount 10%             13.00
VAT 7%                    8.19
Total                   125.19
******************************
```

▶️ **ตรวจ** `python check.py 20` แล้วปิดท้ายด้วย

```powershell
python check.py all
```

✅ **ผลจริง (ไฟล์เฉลย)**

```text
🟢 ง่าย  LAB 01–07       7/7   01✅ 02✅ 03✅ 04✅ 05✅ 06✅ 07✅
🟡 กลาง LAB 08–14 · 21  8/8   08✅ 09✅ 10✅ 11✅ 12✅ 13✅ 14✅ 21✅
🔴 ยาก  LAB 15–20       6/6   15✅ 16✅ 17✅ 18✅ 19✅ 20✅
รวม 21/21 LAB
```

👀 **ต่อยอดเอง** ลองเพิ่มพารามิเตอร์ `service=0` (ค่าบริการ %) โดยไม่ทำให้ตัวตรวจเดิมพัง = ฝึกใช้ค่าเริ่มต้นให้โค้ดเก่ายังใช้ได้

<details>
<summary>✅ เฉลยและคำอธิบาย LAB 20 (ทำเองก่อนแล้วค่อยเปิด)</summary>

**🧑 คำตอบ "คิดก่อน"** `make_receipt` เป็นตัวหลัก เรียก 4 ฟังก์ชันย่อยตามลำดับ: ราคารวม → หักส่วนลด → บวก VAT → จัดแต่ละบรรทัด

**✍️ โค้ดเฉลย**

```python
def line_total(price, qty=1):
    return price * qty

def apply_discount(amount, member_rate=0):
    return amount * (1 - member_rate / 100)

def add_vat(amount, vat=7):
    return amount * (1 + vat / 100)

def format_line(label, amount):
    return "{:<18}{:>12.2f}".format(label, amount)

def make_receipt(item, price, qty=1, member_rate=0, vat=7):
    subtotal = line_total(price, qty)            # 130.00
    after = apply_discount(subtotal, member_rate) # 117.00
    total = add_vat(after, vat)                  # 125.19
    lines = [
        "{:*^30}".format(" CAFE CMU "),
        format_line("{} x{}".format(item, qty), subtotal),
        format_line("Discount {}%".format(member_rate), subtotal - after),
        format_line("VAT {}%".format(vat), total - after),
        format_line("Total", total),
        "*" * 30,
    ]
    return "\n".join(lines)

item = input("Item: ")
price = float(input("Price: "))
qty = int(input("Qty: "))
member_rate = int(input("Member discount %: "))
print(make_receipt(item, price, qty, member_rate))
```

| ขั้น | คำนวณ | ได้ |
|---|---|---|
| ราคารวม | `65 × 2` | `130.00` |
| ส่วนลด 10% | `130 × 0.10` | `13.00` → เหลือ `117.00` |
| VAT 7% | `117 × 0.07` | `8.19` |
| สุทธิ | `117 + 8.19` | `125.19` |

**💡 ทำไม** ใช้ครบทั้งบท: `input` + แปลงชนิด (T8) · ฟังก์ชันเรียกฟังก์ชัน (T8) · ค่าเริ่มต้น `qty=1 vat=7` (T9) · `format` จัดคอลัมน์กว้าง 30 (T8) · `make_receipt` **return** ข้อความ แล้วค่อย `print` ข้างนอก จึงทดสอบได้ง่าย

</details>

---

## 🎓 ใช้เป็นข้อสอบ

| รูปแบบ | ทำอย่างไร |
|---|---|
| ควิซท้ายคาบ | ให้ทำ 1 LAB ของระดับนั้น จับเวลา 20 นาที ส่งผล `python check.py N` |
| สอบปฏิบัติ | สุ่ม 🟢 1 + 🟡 1 + 🔴 1 รวม 3 LAB ใน 60 นาที |
| ตัดเกรดด้วยตัวตรวจ | `python check.py all` นับ LAB ที่ผ่าน · ผู้สอนตรวจเฉลยได้ด้วย `python check.py all --solution` |

> 💡 ตัวตรวจเช็ก **พฤติกรรม** (ผลลัพธ์จากหลายชุดข้อมูล) และ **วิธีเขียน** บางอย่าง (เช่น ใช้ `+=` จริง, ไม่ใช้ `if`, ฟังก์ชันเรียกกันเอง) จึงเขียน print ผลตายตัวเพื่อหลอกให้ผ่านไม่ได้

## ถ้าเจอปัญหา

| อาการ | ทำอย่างไร |
|---|---|
| `python` ไม่รู้จัก | ลอง `py check.py 1` หรือติดตั้ง Python จาก python.org แล้วติ๊ก "Add to PATH" |
| `ไม่พบไฟล์` | เช็กว่า terminal อยู่ในโฟลเดอร์ `02_lab` (`cd` เข้าไปก่อน) |
| ภาษาไทย/emoji เพี้ยนใน terminal | ใช้ Windows Terminal หรือ terminal ใน VS Code |
| `EOFError: โปรแกรมเรียก input() มากกว่าที่โจทย์กำหนด` | โปรแกรมเรียก `input()` เกินจำนวนในโจทย์ ลบบรรทัดที่เกิน |
| รันไฟล์ตัวเองแล้วค้าง | โปรแกรมกำลังรอ `input()` พิมพ์ค่าแล้วกด Enter |
| ไม่ผ่านแต่ผลดูเหมือนถูก | ดูช่องว่างท้าย/กลางบรรทัด และ `3` กับ `3.0` ตัวตรวจเทียบแบบตรงตัว |

### ไฟล์ในบทนี้

```text
01_basic-python/
├─ README.md               # หน้าบท
├─ 01_theory/README.md     # ทฤษฎี T1–T9 + ทบทวน 13 ข้อ
├─ 02_lab/
│  ├─ README.md            # หน้านี้
│  ├─ check.py             # ตัวตรวจอัตโนมัติ (Python ล้วน ไม่ต้องติดตั้งอะไร)
│  ├─ review.py            # รีวิวละเอียด: อธิบายโค้ดทีละบรรทัด + แนวทางแก้
│  ├─ reports/             # (สร้างเมื่อใช้ --md) รายงานรีวิว ไม่ขึ้น git
│  └─ labs/lab01…lab21     # ไฟล์โจทย์ 21 ไฟล์
│     ├─ lab01_เพิ่มเติม/   # LAB 01 ชุดฝึกเพิ่ม 01b 01c
│     ├─ lab02_เพิ่มเติม/   # LAB 02 ชุดฝึกเพิ่ม 02b–02f
│     ├─ lab_09_12_2026/   # ชุดวันที่ 9 ธ.ค. 2026: LAB 02g–02i และ LAB 04b–04d
│     ├─ lab_11_12_2026/   # ชุดวันที่ 11 ธ.ค. 2026: LAB 02j–02l
│     ├─ lab_14_12_2026/   # ชุดวันที่ 14 ธ.ค. 2026: LAB 02m–02o
│     └─ lab_15_12_2026/   # ชุดวันที่ 15 ธ.ค. 2026: LAB 13b–13f ประกาศฟังก์ชัน + ส่งค่า/ตัวแปรเข้าไป
├─ _solution/              # เฉลย 21 ไฟล์ + lab01_เพิ่มเติม/ lab02_เพิ่มเติม/ lab_09_12_2026/ lab_11_12_2026/ lab_14_12_2026/ lab_15_12_2026/ (ดูหลังทำเสร็จ)
└─ img/                    # ภาพประกอบ
```
