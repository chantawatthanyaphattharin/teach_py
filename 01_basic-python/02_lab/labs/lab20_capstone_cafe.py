"""
🔴 LAB 20 · Capstone ใบเสร็จร้านกาแฟ                          (รวมทั้งบท)

ร้านกาแฟอยากได้โปรแกรมออกใบเสร็จ กว้าง 30 ตัวอักษร
ป้อน Latte / 65 / 2 / 10 ต้องพิมพ์

    ********** CAFE CMU **********
    Latte x2                130.00
    Discount 10%             13.00
    VAT 7%                    8.19
    Total                   125.19
    ******************************

ฟังก์ชันที่ต้องมี
  line_total(price, qty=1)              price * qty
  apply_discount(amount, member_rate=0) หักส่วนลด member_rate %
  add_vat(amount, vat=7)                บวก VAT vat %
  format_line(label, amount)            1 บรรทัดกว้าง 30: label ชิดซ้ายกว้าง 18 · amount ชิดขวากว้าง 12 ทศนิยม 2
  make_receipt(item, price, qty=1, member_rate=0, vat=7)
                                        คืนใบเสร็จทั้งใบเป็นข้อความเดียว (คั่นบรรทัดด้วย "\n")
                                        ต้องเรียกใช้ 4 ฟังก์ชันข้างบน
      บรรทัด Discount = ยอดก่อนลด - ยอดหลังลด
      บรรทัด VAT      = ยอดรวมสุทธิ - ยอดหลังลด

ส่วนล่างสุดของไฟล์: รับ input 4 ค่า (item, price, qty, member_rate) แล้ว print ใบเสร็จ
  price เป็น float · qty และ member_rate เป็น int

ตรวจ:  python check.py 20
"""


def line_total(price, qty=1):
    pass  # TODO


def apply_discount(amount, member_rate=0):
    pass  # TODO


def add_vat(amount, vat=7):
    pass  # TODO


def format_line(label, amount):
    pass  # TODO


def make_receipt(item, price, qty=1, member_rate=0, vat=7):
    pass  # TODO


# TODO: รับ input 4 ค่า แล้ว print(make_receipt(...))
