"""
🟢 LAB 06 · ตัวดำเนินการกับ str ป้ายชื่อ                   (PDF หน้า 24)

* กับ + ทำงานต่างกันตามชนิดข้อมูล
    3 * 2       → 6           "ab" * 3     → "ababab"
    3 + 2       → 5           "ab" + "cd"  → "abcd"
    3 + "cd"    → 💥 TypeError

รับชื่อ (name) และจำนวนครั้ง (times) แล้วพิมพ์ 5 บรรทัด
ป้อน Andy, 3 ต้องได้

    ********
    * Andy *
    ********
    Andy!Andy!Andy!
    Length: 4

(ขอบบน-ล่างต้องยาวพอดีกับบรรทัดกลางทุกชื่อ · ใช้ len(name) หาความยาวชื่อ)

ตรวจ:  python check.py 6
"""
name = input("Name: ")
times = input("Times: ")

# TODO: บรรทัด 1–3 กรอบชื่อ


# TODO: บรรทัด 4 ชื่อตามด้วย ! ซ้ำ times ครั้ง


print("Length: " + len(name))       # 💥 แก้บรรทัดนี้ด้วย
