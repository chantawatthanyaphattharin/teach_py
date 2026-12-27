# เฉลย LAB 07f · ยืมโน้ตบุ๊กห้องสมุด (⭐⭐⭐⭐⭐)
def can_borrow(role, has_card, has_fine):
    # วงเล็บจำเป็น: ให้คิด "นักศึกษาหรือเจ้าหน้าที่" ให้เสร็จก่อน แล้วค่อย and กับข้ออื่น
    return (role == "student" or role == "staff") and has_card and not has_fine


# เขียนอีกแบบ: ตั้งชื่อเงื่อนไขก่อน อ่านง่ายกว่า และไม่ต้องใช้วงเล็บ
#     is_our_people = role == "student" or role == "staff"
#     return is_our_people and has_card and not has_fine

print("student, card, no fine:", can_borrow("student", True, False))
print("student, no card:", can_borrow("student", False, False))
print("guest, card, no fine:", can_borrow("guest", True, False))
