#!/usr/bin/env python3
"""รีวิวงาน LAB แบบละเอียด · บท 01 Basic Python

ต่างจาก check.py ตรงที่ไม่ได้บอกแค่ผ่าน/ไม่ผ่าน แต่
  1) ตรวจผล (ใช้ตัวตรวจเดียวกับ check.py)
  2) อธิบายว่าโค้ดของเราทำงานอย่างไร ทีละบรรทัด
  3) ลองรันด้วยข้อมูลตัวอย่าง ให้เห็นผลจริง
  4) บอกแนวทางการแก้ไข: สาเหตุของ error · จุดเสี่ยงในโค้ด · ข้อที่ยังไม่ผ่าน · แนวคิดหลัก
     (บอกวิธีคิดและตัวอย่างที่คล้ายกัน แต่ไม่เฉลยโค้ดของข้อนั้น)

วิธีใช้ (เปิด terminal ในโฟลเดอร์ 02_lab)
    python review.py 4              รีวิว LAB 4
    python review.py 4 --md         รีวิว แล้วบันทึกรายงานที่ reports/lab04_review.md
    python review.py 4 --prompt     แถมพรอมต์สำเร็จรูปไว้ถาม AI แบบติวเตอร์
    python review.py all            สรุปทุก LAB สั้น ๆ พร้อมสิ่งที่ควรแก้ก่อน
    python review.py all --md       บันทึกรายงานทุก LAB ลง reports/
    python review.py 4 --solution   (ผู้สอน) รีวิวไฟล์เฉลย
"""
import ast
import difflib
import keyword
import re
import sys
import traceback
from pathlib import Path

import check  # ตัวตรวจตัวเดียวกับ check.py

HERE = Path(__file__).resolve().parent
REPORT_DIR = HERE / "reports"

# ข้อมูลตัวอย่างที่ใช้ "ลองรัน" ให้ดู (ชุดเดียวกับชุดแรกของตัวตรวจ)
SAMPLE_INPUTS = {
    1: [], 2: [], 3: [], 4: [2566, 5, 2, 15.5], 5: [9876], 6: ["Andy", 3], 7: [], 8: [],
    9: [1900], 10: [10, 0], 11: [], 12: ["Latte", 65, 2], 13: [], 14: [], 15: [], 16: [],
    17: [], 18: [], 19: [], 20: ["Latte", "65", "2", "10"], 21: [],
}

# ฟังก์ชันที่ต้อง "คืนค่า" (ห้าม print แทน return)
VOID_FUNCS = {"greet"}

NO_IF_LABS = {9, 19}

# --------------------------------------------------------------------------
# แนวคิดหลัก + ขั้นตอนแก้ของแต่ละ LAB (บอกวิธีคิด ไม่เฉลย)
# --------------------------------------------------------------------------
GUIDE = {
    1: ("ชื่อตัวแปรต้องขึ้นต้นด้วยตัวอักษรหรือ _ มีได้แค่ตัวอักษร ตัวเลข _ และห้ามเป็น keyword",
        ["อ่าน SyntaxError ว่าชี้บรรทัดไหน แก้ทีละบรรทัดแล้วรันใหม่",
         "ตั้งชื่อใหม่เอง: ตัวเล็กคั่นคำด้วย _ ยาว 3 ตัวขึ้นไป และสื่อว่าค่านั้นคืออะไร ค่าเดิมห้ามเปลี่ยน",
         "Python แยกตัวเล็กตัวใหญ่ dorm_number กับ Dorm_number เป็นคนละตัว"]),
    2: ("ชื่อตัวแปรที่สื่อความหมายทำให้คนอ่านเข้าใจสูตรทันที Python ไม่สนชื่อ แต่คนสนใจ",
        ["เปลี่ยนชื่อทุกจุดที่ใช้ ไม่ใช่แค่บรรทัดที่สร้าง",
         "สูตรต้องอ้างชื่อตัวแปร ไม่พิมพ์ตัวเลขผลลัพธ์ตรง ๆ",
         "round(ค่า, จำนวนตำแหน่ง) ใช้ปัดทศนิยม"]),
    3: ("ทุกค่ามีชนิด ดูจากหน้าตา: มีเครื่องหมายคำพูด = str, มีจุด = float, วงเล็บแต่ละแบบ = ชนิดต่างกัน",
        ["ทายในกระดาษก่อน แล้วค่อยเปิด python พิมพ์ type(ค่า) ทดสอบเฉพาะข้อที่ผิด",
         "ตอบชื่อชนิดแบบที่ Python แสดงในวงเล็บ <class '...'>"]),
    4: ("input() คืนค่าเป็น str เสมอ ต้องแปลงด้วย int() หรือ float() ก่อนเอาไปคำนวณ",
        ["หาว่าตัวแปรไหนมาจาก input() แล้วถูกเอาไปคำนวณ",
         "ห่อ input(...) ด้วยตัวแปลงที่เหมาะกับข้อมูล: จำนวนเต็มใช้ int ทศนิยมใช้ float",
         "error บรรทัดแรกแก้แล้ว อย่าลืมบั๊กที่ 'ไม่พังแต่ผลผิด' อีก 2 จุด"]),
    5: ("// ให้ส่วนที่หารได้ (ปัดลง) ส่วน % ให้เศษที่เหลือ ใช้คู่กันแปลงหน่วยได้ทุกแบบ",
        ["1 ชั่วโมง = 3600 วินาที, 1 นาที = 60 วินาที",
         "เอาชั่วโมงออกก่อน แล้วใช้ 'เศษที่เหลือ' คิดนาทีต่อ",
         "ทดสอบเองด้วย 3600 ต้องได้ 1 h 0 m 0 s"]),
    6: ("ตัวดำเนินการเดียวกันทำงานต่างกันตามชนิด: str * int = ทำซ้ำ, str + str = ต่อกัน, str + int = พัง",
        ["นับความยาวบรรทัดกลาง (ดอกจัน ช่องว่าง ชื่อ ช่องว่าง ดอกจัน) ขอบต้องยาวเท่านั้น",
         "times มาจาก input ต้องแปลงก่อนเอาไปคูณข้อความ",
         "จะต่อข้อความกับตัวเลข ต้องแปลงตัวเลขเป็น str ก่อน"]),
    7: ("ลำดับ: () → ** (ขวาไปซ้าย) → +x -x → * / // % → + - · ระดับเท่ากันทำซ้ายไปขวา",
        ["ข้อที่มี / ผลเป็น float เสมอ เช่น 3.0 ไม่ใช่ 3",
         "-2 ** 2 คือ -(2 ** 2) เพราะ ** มาก่อนเครื่องหมายลบ",
         "กระปุกออมสินต้องเขียนแบบย่อ เช่น money += 50 ทีละบรรทัด"]),
    8: ("float เก็บเป็นเลขฐานสองจึงคลาดเคลื่อนนิดหน่อย ห้ามเทียบด้วย == ให้ดูว่าต่างกันน้อยกว่า epsilon ไหม",
        ["แทน x = 5 ลงไปทีละวงเล็บ ได้ True/False ก่อน แล้วค่อยคิด and/or/not",
         "same เทียบตรง ๆ ส่วน close ดูว่าห่างกันน้อยกว่า epsilon ไหม"]),
    9: ("ประกอบเงื่อนไขย่อยด้วย and / or แล้วใส่วงเล็บกำหนดลำดับให้ชัด",
        ["เขียนเงื่อนไขย่อย 3 อัน: หาร 4 ลงตัว · หาร 100 ไม่ลงตัว · หาร 400 ลงตัว",
         "สองอันแรกต้องจริงพร้อมกัน (and) หรือ อันที่สามจริง (or)",
         "ทดสอบเองด้วย 1900 (False) และ 2000 (True)"]),
    10: ("and หยุดทันทีที่เจอ False, or หยุดทันทีที่เจอ True ส่วนที่เหลือไม่ถูกคำนวณเลย",
         ["เอาเงื่อนไขที่ 'ปลอดภัย' (เช็ก y) ไว้ก่อนส่วนที่อาจพัง (การหาร)",
          "ข้อทายผล: นับว่าฟังก์ชันถูกเรียกจริงกี่ครั้งเมื่อ short-circuit ทำงาน"]),
    11: ("ค่าที่ถือว่า False มีแค่: None, False, ศูนย์ทุกชนิด และของว่าง ('' [] () {}) นอกนั้น True หมด",
         ["ข้อความที่ไม่ว่าง (แม้แต่ '0' หรือ 'False') เป็น True",
          "list ที่มีของข้างใน (แม้เป็น [0]) เป็น True"]),
    12: ("format จัดความกว้าง: < ชิดซ้าย > ชิดขวา ^ กลาง ตามด้วยความกว้าง · .2f = ทศนิยม 2 ตำแหน่ง · .2% = เปอร์เซ็นต์",
         ["ใช้แม่แบบในคอมเมนต์ของโจทย์ทีละบรรทัด",
          "sep= กำหนดตัวคั่นระหว่างค่า end= กำหนดตัวปิดท้าย (ปกติคือขึ้นบรรทัดใหม่)",
          "ถ้าไม่ผ่าน ดู 'ต้องได้' กับ 'ได้จริง' ทีละบรรทัด นับช่องว่างด้วย",
          "ส่วน B: ใส่ค่าสัดส่วน (เช่น 0.5) เข้าไปใน {:.2%} แล้ว Python คูณ 100 และเติม % ให้"]),
    13: ("fruitful function ต้อง return ค่ากลับ ส่วน print แค่แสดงบนจอ เอาไปใช้ต่อไม่ได้",
         ["square, hypotenuse, average3 ต้อง return ห้าม print",
          "greet แค่ print ไม่ต้อง return",
          "เรียกฟังก์ชันแล้วเอาผลไปเก็บในตัวแปร result"]),
    14: ("ฟังก์ชันเรียกฟังก์ชันอื่นได้ และพารามิเตอร์ตั้งค่าเริ่มต้นได้ด้วย ชื่อ=ค่า",
         ["เขียนสูตรตามโจทย์ ระวังวงเล็บใน (F - 32)",
          "ค่าเริ่มต้นของพารามิเตอร์เขียนไว้ในวงเล็บของ def",
          "describe เรียก c_to_f แล้วจัดทศนิยม 1 ตำแหน่งด้วย format"]),
    15: ("พารามิเตอร์ที่มีค่าเริ่มต้นต้องอยู่หลังตัวที่ไม่มี · เรียกแบบ keyword สลับลำดับได้ · positional ต้องมาก่อน keyword",
         ["ใส่ค่าเริ่มต้นให้ qty vat discount ตามลำดับในโจทย์",
          "ลดราคาก่อน แล้วบวก VAT แล้ว round(..., 2)",
          "ข้อ parrot: เช็ก 4 แบบที่ผิด ขาดตัวบังคับ · positional หลัง keyword · ส่งซ้ำ · ชื่อที่ไม่มี"]),
    16: ("ตัวแปรในฟังก์ชันเป็น local เปลี่ยนแล้วไม่กระทบข้างนอก · ค่าเริ่มต้นคำนวณตอน def · ผลที่ไม่ได้เก็บจะหายไป",
         ["ไล่โค้ดทีละบรรทัดในกระดาษ เขียนค่าของทุกตัวแปรไว้ข้าง ๆ",
          "ฟังก์ชันอยากเปลี่ยนค่าข้างนอก → return ค่าใหม่ แล้วเอาไปเก็บ"]),
    17: ("return หลายค่าได้เป็น tuple และแกะใส่หลายตัวแปรได้ · *tuple แกะเป็นอาร์กิวเมนต์ตามลำดับ · **dict แกะตามชื่อ",
         ["min_max ใช้ min() และ max() ได้",
          "split_time ใช้ // และ % แบบ LAB 05 แล้ว return 3 ค่า",
          "h, m, s = ฟังก์ชัน(...) แกะในบรรทัดเดียว"]),
    18: ("แก้ SyntaxError ก่อนเสมอ เพราะมันทำให้ Python ไม่รันอะไรเลย แล้วค่อยแก้บั๊กตรรกะทีละฟังก์ชัน",
         ["อ่านเลขบรรทัดจาก error",
          "ทดสอบแต่ละฟังก์ชันกับตัวอย่างในโจทย์ทีละตัว",
          "แก้เฉพาะจุดที่ผิด ไม่เขียนใหม่ทั้งฟังก์ชัน"]),
    19: ("แบ่งปัญหาเป็นฟังก์ชันเล็ก ฟังก์ชันใหม่เรียกใช้ฟังก์ชันเก่า ไม่เขียนสูตรซ้ำ · True มีค่า 1 False มีค่า 0",
         ["ส่วนสูงเป็น cm ต้องแปลงเป็นเมตรก่อน",
          "days_in_february ใช้ผลของ is_leap คำนวณ (True มีค่า 1) ไม่ต้องใช้ if",
          "report เรียก bmi_rounded และ is_normal แล้วจัดรูปแบบข้อความ"]),
    20: ("ประกอบโปรแกรมจากฟังก์ชันย่อย: คำนวณ (line_total → apply_discount → add_vat) แล้วจัดหน้า (format_line)",
         ["เขียนและทดสอบฟังก์ชันย่อยทีละตัวก่อน make_receipt",
          "Discount = ยอดก่อนลด - ยอดหลังลด, VAT = ยอดสุทธิ - ยอดหลังลด",
          "ต่อบรรทัดด้วย \"\\n\".join(list ของบรรทัด)",
          "ท้ายไฟล์รับ input 4 ค่า แปลงชนิดให้ถูก แล้ว print ใบเสร็จ"]),
    21: ("expression คำนวณได้ค่า (เอาไปไว้ขวามือของ = ได้) · statement คือคำสั่ง · ค่าที่ไม่ได้เก็บหรือ return จะหายไป",
         ["ส่วน A: ลองเขียน y = (โค้ดนั้น) ในใจ ถ้าแปลกหรือผิด แปลว่าเป็น statement",
          "ส่วน B: ไล่ทีละบรรทัด จดว่าบรรทัดไหนเก็บค่า บรรทัดไหนค่าหายไป · print คืนค่าอะไร?",
          "ส่วน C: เก็บผลของแต่ละขั้นกลับเข้าตัวแปร และให้ฟังก์ชันส่งค่ากลับ"]),
}

# คำใบ้รายข้อสำหรับ LAB ทายผล (บอกหลักคิด ไม่บอกคำตอบตรง ๆ)
KEY_HINTS = {
    1: {"123MyID": "ดูตัวอักษรตัวแรก", "mylife@CMU": "มีตัวอักษรอะไรที่ไม่ใช่ตัวอักษร ตัวเลข หรือ _",
        "Pin number": "ระหว่างคำมีอะไรคั่นอยู่", "class": "Python ใช้คำนี้สร้างอะไรบางอย่างเอง",
        "_ThinkBig": "ขึ้นต้นด้วย _ ได้ไหม"},
    3: {"2 ** 500": "int ใน Python ใหญ่แค่ไหนก็ได้ ไม่กลายเป็นชนิดอื่น",
        "'2.2'": "มีเครื่องหมายคำพูดครอบ ไม่ว่าข้างในเป็นอะไร",
        "2 < 2.2": "ผลของการเปรียบเทียบ",
        "(1, 2, 3)": "วงเล็บกลมคั่นด้วยจุลภาค",
        "{1, 2}": "ปีกกาที่ไม่มีเครื่องหมาย :",
        "{1: 42}": "ปีกกาที่มีคู่ key: value",
        "None": "ชื่อชนิดของ None ลงท้ายด้วย Type",
        "10 / 2": "/ ให้ทศนิยมเสมอ แม้หารลงตัว",
        "10 // 2": "// ของจำนวนเต็มสองตัว",
        "True + 1": "True ถูกนับเป็นเลข 1 ในการบวก",
        "'3' * 2": "ข้อความคูณจำนวนเต็ม = ทำซ้ำข้อความ",
        "len('hello')": "len นับจำนวนตัวอักษร"},
    5: {"7 / 2": "/ ให้ float เสมอ", "-7 // 2": "// ปัดลงไปทางลบ ไม่ใช่ตัดทศนิยมทิ้ง",
        "-7 % 3": "เศษของ % มีเครื่องหมายตามตัวหาร (บวก)", "7 // 2": "ผลเป็น int ไม่ใช่ 3.0"},
    7: {"2 ** 3 ** 2": "** ทำจากขวาไปซ้าย", "-2 ** 2": "** มาก่อนเครื่องหมายลบหน้าตัวเลข",
        "10 - 4 - 3": "- ทำจากซ้ายไปขวา", "1 + 2 * 3 ** 2 / 9": "มี / จึงเป็น float",
        "17 % 5 * 2": "% กับ * ระดับเท่ากัน ทำซ้ายไปขวา", "7 // 2 * 2": "// กับ * ระดับเท่ากัน ทำซ้ายไปขวา"},
    8: {"odd_one": "ตอบเป็นตัวอักษร a b c หรือ d ของข้อที่ผลไม่เหมือนข้ออื่น"},
    10: {"calls_test1": "isEven(-4) เป็น True หรือ False? ถ้าเป็น True ต้องเรียกตัวที่สองไหม",
         "calls_test2": "isEven(-3) เป็น False แล้ว and ยังต้องดูตัวที่สองไหม",
         "false_and_2_or_3": "ทำ (False and 2) ก่อน แล้วเอาผลไป or 3 · or คืนค่าตัวที่ตัดสินผล ไม่จำเป็นต้องเป็น True/False"},
    16: {"s1": "x = 5 ในฟังก์ชันสร้างตัวแปร local ใหม่", "s2": "value ในฟังก์ชันเป็นอีกตัวหนึ่ง และไม่ได้ return",
         "s3": "มี print 4 ครั้ง (ในฟังก์ชัน 1 + ข้างนอก 3) ตอบ 4 บรรทัดคั่นด้วย \\n",
         "s4": "ค่าเริ่มต้นของ arg ถูกคำนวณตอนบรรทัด def ไม่ใช่ตอนเรียก",
         "s5": "str * int", "s6": "{0} คือตัวแรกใน format, {1} คือตัวที่สอง",
         "s7": "บรรทัด inc(count) ที่ไม่มี = ผลหายไป"},
    21: {"x += 1": "ลองเขียน y = (x += 1) ได้ไหม",
         "y = x + 2": "ทั้งบรรทัดคือคำสั่งกำหนดค่า (ข้างในมี expression อยู่)",
         "len('hello') + 1": "การเรียกฟังก์ชันได้ค่ากลับมา เอาไปบวกต่อได้",
         "p1": "บรรทัด x * 2 และ x + 1 ไม่ได้เก็บค่า",
         "p2": "print พิมพ์ก่อน 1 บรรทัด แล้วค่าที่ print คืนกลับมาคืออะไร",
         "p3": "double(n) คืนค่าแต่ไม่มีใครเก็บ",
         "p5": "show พิมพ์ 1 ครั้ง แต่ไม่มี return"},
}

# --------------------------------------------------------------------------
# อธิบายโค้ดทีละบรรทัด
# --------------------------------------------------------------------------
OP_WORD = {"Add": "+", "Sub": "-", "Mult": "*", "Div": "/", "FloorDiv": "//", "Mod": "%", "Pow": "**"}
OP_NOTE = {"Div": "หารได้ float", "FloorDiv": "หารปัดลง", "Mod": "เอาเศษ", "Pow": "ยกกำลัง"}
AUG_WORD = {"Add": "เพิ่ม {t} ขึ้น {v}", "Sub": "ลด {t} ลง {v}", "Mult": "คูณ {t} ด้วย {v}",
            "Div": "หาร {t} ด้วย {v}", "FloorDiv": "หาร {t} ด้วย {v} แบบปัดลง", "Mod": "เปลี่ยน {t} เป็นเศษของการหารด้วย {v}",
            "Pow": "ยกกำลัง {t} ด้วย {v}"}


def src(node, limit=60):
    try:
        s = ast.unparse(node)
    except Exception:  # Python < 3.9
        s = "..."
    return s if len(s) <= limit else s[: limit - 3] + "..."


def is_call(node, name):
    return isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == name


def is_str_const(node):
    return isinstance(node, ast.Constant) and isinstance(node.value, str)


def describe(node):
    """แปลนิพจน์เป็นภาษาไทยสั้น ๆ"""
    if isinstance(node, ast.Constant):
        v = node.value
        if v is None:
            return "None (ยังไม่มีค่า)"
        if isinstance(v, bool):
            return "ค่าความจริง {}".format(v)
        if isinstance(v, str):
            return "ข้อความ {!r}".format(v if len(v) < 30 else v[:27] + "...")
        return "ตัวเลข {} ({})".format(v, type(v).__name__)
    if isinstance(node, ast.Name):
        return "ค่าของ {}".format(node.id)
    if isinstance(node, ast.Call):
        f = node.func
        name = f.id if isinstance(f, ast.Name) else (f.attr if isinstance(f, ast.Attribute) else "")
        arg = node.args[0] if node.args else None
        if name == "input":
            return "ข้อความที่ผู้ใช้พิมพ์ (ได้ str เสมอ)"
        if name in ("int", "float", "str", "bool") and arg is not None:
            return "{} ที่แปลงเป็น {}".format(describe(arg), name)
        if name == "len" and arg is not None:
            return "ความยาวของ {}".format(src(arg))
        if name == "round" and arg is not None:
            return "{} ปัดทศนิยม {} ตำแหน่ง".format(src(arg), src(node.args[1]) if len(node.args) > 1 else 0)
        if name == "abs" and arg is not None:
            return "ค่าสัมบูรณ์ (ไม่คิดเครื่องหมาย) ของ {}".format(src(arg))
        if name in ("min", "max"):
            return "ค่า{}ของ {}".format("น้อยสุด" if name == "min" else "มากสุด", ", ".join(src(a) for a in node.args))
        if name == "format" and isinstance(f, ast.Attribute):
            return "ข้อความที่จัดรูปแบบด้วยแม่แบบ {}".format(src(f.value, 40))
        if name == "join" and isinstance(f, ast.Attribute):
            return "ข้อความที่เอาสมาชิกของ {} มาต่อกันโดยคั่นด้วย {}".format(src(arg), src(f.value))
        stars = any(isinstance(a, ast.Starred) for a in node.args) or any(k.arg is None for k in node.keywords)
        return "ผลที่ได้จากการเรียก {}(){}".format(name, " (แกะค่าด้วย * หรือ **)" if stars else "")
    if isinstance(node, ast.BinOp):
        op = type(node.op).__name__
        note = OP_NOTE.get(op, "")
        if op == "Mult" and (is_str_const(node.left) or is_str_const(node.right)):
            note = "ทำซ้ำข้อความ"
        elif op == "Add" and (is_str_const(node.left) or is_str_const(node.right)):
            note = "ต่อข้อความ"
        return "ผลของ {}{}".format(src(node), " ({})".format(note) if note else "")
    if isinstance(node, ast.BoolOp):
        word = "and (หยุดทันทีที่เจอ False)" if isinstance(node.op, ast.And) else "or (หยุดทันทีที่เจอ True)"
        return "True/False จากเงื่อนไข {} ที่ใช้ {}".format(src(node), word)
    if isinstance(node, (ast.Compare, ast.UnaryOp)) and not (
            isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.USub)):
        return "True/False จากเงื่อนไข {}".format(src(node))
    if isinstance(node, ast.Tuple):
        return "หลายค่าพร้อมกัน (tuple) {}".format(src(node))
    if isinstance(node, ast.List):
        return "list ที่มี {} ตัว".format(len(node.elts))
    if isinstance(node, ast.Dict):
        return "dict ที่มี {} รายการ".format(len(node.keys))
    return src(node)


def has_return_value(func):
    for n in ast.walk(func):
        if isinstance(n, ast.Return) and n.value is not None:
            return True
    return False


def explain_block(body, lines, depth=0, in_func=None):
    pad = "    " * depth
    for node in body:
        no = getattr(node, "lineno", 0)
        if isinstance(node, ast.Expr) and is_str_const(node.value):
            if depth == 0 and no <= 2:
                lines.append((no, pad + "คำอธิบายโจทย์ (docstring) Python อ่านผ่าน ไม่ได้ทำอะไร"))
            continue
        if isinstance(node, ast.Assign):
            tgt = node.targets[0]
            if isinstance(tgt, ast.Tuple):
                names = ", ".join(src(t) for t in tgt.elts)
                lines.append((no, pad + "แกะค่า (unpack) ของ {} ใส่ตัวแปร {} พร้อมกัน".format(describe(node.value), names)))
            elif isinstance(tgt, ast.Name) and tgt.id == "ANSWERS" and isinstance(node.value, ast.Dict):
                vals = node.value.values
                empty = sum(1 for v in vals if isinstance(v, ast.Constant) and v.value is None)
                lines.append((no, pad + "ANSWERS เก็บคำตอบที่ทาย {} ข้อ (ตอบแล้ว {} · ยังว่าง {})".format(
                    len(vals), len(vals) - empty, empty)))
            else:
                multi = " (หลายชื่อชี้ค่าเดียวกัน)" if len(node.targets) > 1 else ""
                lines.append((no, pad + "ให้ {} ชี้ไปที่ {}{}".format(" = ".join(src(t) for t in node.targets),
                                                                      describe(node.value), multi)))
        elif isinstance(node, ast.AugAssign):
            t, v = src(node.target), src(node.value)
            tmpl = AUG_WORD.get(type(node.op).__name__, "ปรับค่า {t} ด้วย {v}")
            lines.append((no, pad + tmpl.format(t=t, v=v) + "  (ย่อจาก {t} = {t} {o} {v})".format(
                t=t, o=OP_WORD.get(type(node.op).__name__, "?"), v=v)))
        elif isinstance(node, ast.Expr) and isinstance(node.value, ast.Call):
            call_node = node.value
            if is_call(call_node, "print"):
                what = ", ".join(describe(a) for a in call_node.args) or "บรรทัดว่าง"
                extra = []
                for k in call_node.keywords:
                    if k.arg == "sep":
                        extra.append("คั่นแต่ละค่าด้วย {}".format(src(k.value)))
                    if k.arg == "end":
                        extra.append("ปิดท้ายด้วย {} แทนการขึ้นบรรทัดใหม่".format(src(k.value)))
                lines.append((no, pad + "พิมพ์ออกจอ: {}{}".format(what, " · " + " · ".join(extra) if extra else "")))
            else:
                lines.append((no, pad + "เรียก {} แต่ไม่ได้เก็บผลไว้ (ถ้าฟังก์ชันคืนค่า ค่านั้นหายไป)".format(src(call_node))))
        elif isinstance(node, ast.Expr):
            lines.append((no, pad + "⚠️ คำนวณ {} แล้วไม่ได้เก็บที่ไหน ผลหายไปทันที".format(src(node.value))))
        elif isinstance(node, ast.FunctionDef):
            args = node.args.args
            defaults = [None] * (len(args) - len(node.args.defaults)) + list(node.args.defaults)
            params = ", ".join(a.arg + ("={}".format(src(d)) if d is not None else "") for a, d in zip(args, defaults))
            lines.append((no, pad + "นิยามฟังก์ชัน {}({}) ยังไม่ทำงานจนกว่าจะถูกเรียก".format(node.name, params or "")))
            opt = [a.arg for a, d in zip(args, defaults) if d is not None]
            if opt:
                lines.append((no, pad + "    พารามิเตอร์ {} มีค่าเริ่มต้น ไม่ส่งมาก็ได้".format(", ".join(opt))))
            explain_block(node.body, lines, depth + 1, in_func=node.name)
            only_pass = all(isinstance(b, ast.Pass) or (isinstance(b, ast.Expr) and is_str_const(b.value)) for b in node.body)
            if not only_pass and not has_return_value(node):
                lines.append((node.end_lineno or no, pad + "    (ไม่มี return ที่ส่งค่า → ฟังก์ชันนี้คืน None = void function)"))
        elif isinstance(node, ast.Return):
            if node.value is None:
                lines.append((no, pad + "จบฟังก์ชัน คืน None"))
            else:
                lines.append((no, pad + "ส่ง {} กลับไปให้ผู้เรียก (return)".format(describe(node.value))))
        elif isinstance(node, ast.Pass):
            lines.append((no, pad + "pass = ยังไม่ได้เขียนอะไร (ที่ว่างรอ TODO) → ฟังก์ชันคืน None"))
        elif isinstance(node, ast.If):
            lines.append((no, pad + "ถ้า {} เป็นจริง ทำบล็อกข้างล่าง".format(src(node.test))))
            explain_block(node.body, lines, depth + 1, in_func)
            rest = node.orelse
            while len(rest) == 1 and isinstance(rest[0], ast.If) and rest[0].col_offset == node.col_offset:
                lines.append((rest[0].lineno, pad + "ถ้าข้อบน ๆ เป็นเท็จทั้งหมด และ {} เป็นจริง (elif) ทำบล็อกนี้".format(src(rest[0].test))))
                explain_block(rest[0].body, lines, depth + 1, in_func)
                rest = rest[0].orelse
            if rest:
                lines.append((None, pad + "ไม่อย่างนั้น (else) ทำบล็อกนี้"))
                explain_block(rest, lines, depth + 1, in_func)
        elif isinstance(node, (ast.For, ast.While)):
            if isinstance(node, ast.For):
                head = "วนซ้ำ: {} รับค่าทีละตัวจาก {} แล้วทำบล็อกข้างล่างทุกรอบ".format(src(node.target), src(node.iter))
            elif isinstance(node.test, ast.Constant) and node.test.value is True:
                head = "วนซ้ำไม่จำกัด (while True) จะออกได้ด้วย break หรือ return เท่านั้น"
            else:
                head = "วนซ้ำตราบที่ {} ยังเป็นจริง (เช็กก่อนเริ่มทุกรอบ)".format(src(node.test))
            lines.append((no, pad + head))
            explain_block(node.body, lines, depth + 1, in_func)
        elif isinstance(node, ast.Break):
            lines.append((no, pad + "break: ออกจากลูปที่ใกล้ที่สุดทันที"))
        elif isinstance(node, ast.Continue):
            lines.append((no, pad + "continue: ข้ามบรรทัดที่เหลือของรอบนี้ ไปเริ่มรอบถัดไป"))
        elif isinstance(node, (ast.Import, ast.ImportFrom)):
            lines.append((no, pad + "นำเข้าโมดูล {}".format(src(node))))
        else:
            lines.append((no, pad + src(node)))


def explain_code(path):
    text = path.read_text(encoding="utf-8")
    try:
        tree = ast.parse(text)
    except SyntaxError as e:
        return None, e
    lines = []
    explain_block(tree.body, lines)
    return lines, None


# --------------------------------------------------------------------------
# วิเคราะห์หาจุดเสี่ยง (static) และสาเหตุของ error
# --------------------------------------------------------------------------
def code_smells(path, lab):
    text = path.read_text(encoding="utf-8")
    try:
        tree = ast.parse(text)
    except SyntaxError:
        return []
    found = []

    # 1) ค่าจาก input() ที่ไม่ได้แปลง แต่ถูกเอาไปคำนวณ
    raw_inputs = {}
    for n in ast.walk(tree):
        if isinstance(n, ast.Assign) and is_call(n.value, "input"):
            for t in n.targets:
                if isinstance(t, ast.Name):
                    raw_inputs[t.id] = n.lineno
    for n in ast.walk(tree):
        if not isinstance(n, ast.BinOp):
            continue
        names = [s.id for s in (n.left, n.right) if isinstance(s, ast.Name) and s.id in raw_inputs]
        if not names:
            continue
        op = type(n.op).__name__
        numeric_side = any(isinstance(s, ast.Constant) and isinstance(s.value, (int, float)) for s in (n.left, n.right))
        if op in ("Sub", "Div", "FloorDiv", "Mod", "Pow") or (op == "Mult" and not (is_str_const(n.left) or is_str_const(n.right))) \
                or (op == "Add" and (len(names) == 2 or numeric_side)):
            found.append((n.lineno, "ใช้ {} ที่มาจาก input() (บรรทัด {}) ไปคำนวณ {} โดยยังไม่แปลงชนิด".format(
                names[0], raw_inputs[names[0]], src(n)),
                "input() ให้ str เสมอ ห่อด้วย int(...) หรือ float(...) ตอนรับค่า เช่น age = int(input(\"Age: \"))"))

    for n in ast.walk(tree):
        # 2) ฟังก์ชันที่ยังว่าง / print แทน return / ลืม return
        if isinstance(n, ast.FunctionDef):
            body = [b for b in n.body if not (isinstance(b, ast.Expr) and is_str_const(b.value))]
            if all(isinstance(b, ast.Pass) for b in body):
                found.append((n.lineno, "ฟังก์ชัน {}() ยังว่างอยู่ (มีแค่ pass)".format(n.name),
                              "แทน pass ด้วยโค้ดที่คำนวณ แล้ว return ผลลัพธ์"))
                continue
            prints = any(is_call(c, "print") for c in ast.walk(n))
            if n.name not in VOID_FUNCS and not has_return_value(n):
                if prints:
                    found.append((n.lineno, "ฟังก์ชัน {}() ใช้ print แต่ไม่มี return".format(n.name),
                                  "print แค่โชว์บนจอ คนเรียกได้ None กลับไป เปลี่ยนเป็น return ค่า"))
                else:
                    found.append((n.lineno, "ฟังก์ชัน {}() คำนวณแล้วไม่ได้ return".format(n.name),
                                  "ค่าที่คำนวณในฟังก์ชันจะหายไปเมื่อฟังก์ชันจบ ต้อง return ค่านั้นออกมา"))
            elif n.name not in VOID_FUNCS and prints:
                found.append((n.lineno, "ฟังก์ชัน {}() มีทั้ง print และ return".format(n.name),
                              "ฟังก์ชันที่คืนค่าไม่ควร print เอง ให้คนเรียกตัดสินใจว่าจะพิมพ์หรือไม่"))
            # 3) เทียบ float ด้วย ==
            for c in ast.walk(n):
                if isinstance(c, ast.Compare) and any(isinstance(o, ast.Eq) for o in c.ops) and "same" in n.name:
                    found.append((c.lineno, "ใช้ == เทียบตัวเลขใน {}()".format(n.name),
                                  "ถ้าเป็น float ให้เช็ก abs(x - y) < ค่าเล็ก ๆ เช่น 1e-9 แทน =="))
        # 4) นิพจน์ที่คำนวณแล้วทิ้ง
        if isinstance(n, ast.Expr) and not isinstance(n.value, (ast.Call, ast.Constant)):
            found.append((n.lineno, "บรรทัดนี้คำนวณ {} แล้วไม่ได้เก็บ".format(src(n.value)),
                          "ถ้าต้องการเปลี่ยนค่า ใช้ = หรือ += เช่น x = x + 4"))

    # 5) ห้ามใช้ if
    if lab in NO_IF_LABS:
        for n in ast.walk(tree):
            if isinstance(n, (ast.If, ast.IfExp)):
                found.append((n.lineno, "LAB นี้ห้ามใช้ if", "เขียนเป็นนิพจน์ Boolean แทน (True = 1, False = 0)"))

    # 6) ANSWERS ที่ยังไม่ตอบ
    for n in ast.walk(tree):
        if isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id == "ANSWERS" for t in n.targets) \
                and isinstance(n.value, ast.Dict):
            empty = [src(k) for k, v in zip(n.value.keys, n.value.values) if isinstance(v, ast.Constant) and v.value is None]
            if empty:
                found.append((n.lineno, "ANSWERS ยังไม่ได้ตอบ {} ข้อ: {}".format(len(empty), ", ".join(empty[:6]) + (" ..." if len(empty) > 6 else "")),
                              "แทน None ด้วยคำตอบที่ทายเอง"))

    # 7) TODO ที่ค้างอยู่
    todo = [i for i, ln in enumerate(text.splitlines(), 1) if "TODO" in ln]
    if todo:
        found.append((todo[0], "ยังมี TODO ค้างอยู่ {} จุด (บรรทัด {})".format(len(todo), ", ".join(map(str, todo[:8]))),
                      "ทำตาม TODO ให้ครบ แล้วลบคำว่า TODO ออกได้"))
    found.sort(key=lambda x: x[0])
    return found


def diagnose_error(err, path):
    """แปล error เป็นภาษาไทย: สาเหตุ + วิธีแก้ + ตัวอย่างที่คล้ายกัน"""
    text_lines = path.read_text(encoding="utf-8").splitlines()
    if isinstance(err, SyntaxError):
        line = (err.text or "").rstrip("\n")
        no = err.lineno
        left = line.split("=")[0].strip() if "=" in line else ""
        if isinstance(err, IndentationError):
            return no, line, "การเยื้องย่อหน้าไม่ถูกต้อง", \
                "โค้ดในบล็อกเดียวกันต้องเยื้องเท่ากัน (ปกติ 4 ช่องว่าง) และบรรทัดหลัง : ต้องเยื้องเข้าไป"
        if left and left[0].isdigit():
            return no, line, "ชื่อตัวแปร {} ขึ้นต้นด้วยตัวเลข".format(left), "ย้ายตัวเลขไปไว้ข้างหลัง เช่น 2nd_place → place_2nd"
        if left and "@" in left:
            return no, line, "ชื่อตัวแปร {} มีเครื่องหมาย @".format(left), "ชื่อมีได้แค่ตัวอักษร ตัวเลข และ _ เช่น me@home → me_home"
        if left and " " in left and not left.startswith(("def ", "if ", "for ", "while ")):
            return no, line, "ชื่อตัวแปร {!r} มีช่องว่าง".format(left), "ใช้ _ แทนช่องว่าง เช่น first name → first_name"
        if left and left in keyword.kwlist:
            return no, line, "{} เป็น keyword ของ Python".format(left), "เติมคำให้เป็นชื่อใหม่ เช่น for → for_count"
        if re.match(r"\s*(def|if|elif|else|for|while)\b", line) and not line.rstrip().endswith(":"):
            return no, line, "บรรทัดขึ้นบล็อกใหม่แต่ลืมเครื่องหมาย :", "def, if, for, while ต้องจบด้วย : เช่น def area(r):"
        if "positional argument follows keyword" in (err.msg or ""):
            return no, line, "ส่งอาร์กิวเมนต์แบบตำแหน่งตามหลังแบบชื่อ", "ตัวที่ไม่มีชื่อต้องมาก่อนเสมอ เช่น f(1, b=2) ไม่ใช่ f(b=2, 1)"
        return no, line, "Python อ่านบรรทัดนี้ไม่ออก ({})".format(err.msg), "เช็กวงเล็บ เครื่องหมายคำพูด และ : ให้ครบคู่"

    # runtime error: หาบรรทัดในไฟล์ของนักศึกษา
    no, line = None, ""
    for fr in traceback.extract_tb(err.__traceback__):
        if Path(fr.filename).resolve() == path.resolve():
            no, line = fr.lineno, (fr.line or "")
    if no is None and text_lines:
        line = ""
    msg = str(err)
    name = type(err).__name__
    if name == "TypeError":
        if "unsupported operand" in msg and "'str'" in msg:
            return no, line, "เอาข้อความ (str) ไปคำนวณกับตัวเลข", \
                "ค่าที่มาจาก input() เป็น str ต้องแปลงก่อน เช่น n = int(input(\"n: \"))"
        if "can only concatenate str" in msg:
            return no, line, "เอาข้อความไปต่อ (+) กับตัวเลข", "แปลงตัวเลขเป็นข้อความก่อน เช่น \"Age: \" + str(age)"
        if "can't multiply sequence by non-int" in msg:
            return no, line, "ข้อความคูณกับสิ่งที่ไม่ใช่ int", "ตัวคูณต้องเป็น int เช่น \"ab\" * int(times)"
        if "NoneType" in msg:
            return no, line, "เอาค่า None ไปคำนวณ (มักเกิดจากฟังก์ชันที่ลืม return)", "เช็กว่าฟังก์ชันที่เรียกมี return ค่าออกมา"
        if "required positional argument" in msg:
            return no, line, "เรียกฟังก์ชันโดยส่งอาร์กิวเมนต์ไม่ครบ ({})".format(msg), "ส่งให้ครบ หรือกำหนดค่าเริ่มต้นใน def"
        return no, line, "ชนิดข้อมูลไม่เข้ากัน ({})".format(msg), "ดูชนิดของแต่ละค่าด้วย type() แล้วแปลงให้ตรงกัน"
    if name == "ZeroDivisionError":
        return no, line, "หารด้วยศูนย์", "ถ้าตัวหารอาจเป็น 0 ให้เช็กก่อน เช่น (y != 0) and (x / y > 1) เพราะ and หยุดทันทีที่เจอ False"
    if name == "NameError":
        m = re.search(r"name '(\w+)' is not defined", msg)
        bad = m.group(1) if m else "?"
        known = set(re.findall(r"\b[A-Za-z_]\w*\b", "\n".join(text_lines)))
        close_names = difflib.get_close_matches(bad, sorted(known - {bad}) + ["True", "False", "None"], n=3)
        tip = "หรือหมายถึง {} ?".format(" / ".join(close_names)) if close_names else "ตรวจว่าสร้างตัวแปรก่อนใช้"
        return no, line, "ไม่รู้จักชื่อ {} (ยังไม่ได้สร้าง หรือสะกดผิด/ตัวเล็กตัวใหญ่ไม่ตรง)".format(bad), tip
    if name == "ValueError" and "invalid literal for int()" in msg:
        return no, line, "แปลงข้อความที่มีทศนิยมด้วย int()", "ถ้าข้อมูลมีทศนิยมให้ใช้ float() แทน"
    if name == "EOFError":
        return no, line, "เรียก input() มากกว่าที่โจทย์กำหนด", "นับจำนวน input() ให้ตรงโจทย์ ลบบรรทัดที่เกิน"
    return no, line, "{}: {}".format(name, msg), "อ่านข้อความ error แล้วดูบรรทัดที่ชี้"


# --------------------------------------------------------------------------
# สร้างรายงาน
# --------------------------------------------------------------------------
class Report:
    def __init__(self):
        self.blocks = []  # (kind, payload)

    def h(self, text):
        self.blocks.append(("h", text))

    def p(self, text=""):
        self.blocks.append(("p", text))

    def code(self, text):
        self.blocks.append(("code", text))

    def terminal(self):
        out = []
        for kind, t in self.blocks:
            if kind == "h":
                out.append("\n" + t)
                out.append("─" * 60)
            elif kind == "code":
                out.extend("    │ " + ln for ln in t.splitlines())
            else:
                out.append(t)
        return "\n".join(out)

    def markdown(self):
        out = []
        for kind, t in self.blocks:
            if kind == "h":
                out.append("\n## " + t + "\n")
            elif kind == "code":
                out.append("```text\n" + t + "\n```")
            else:
                out.append(t + "  " if t else "")
        return "\n".join(out) + "\n"


def review_lab(n, folder, with_prompt=False):
    level, title, fname, fn = check.LABS[n]
    path = folder / fname
    rep = Report()
    rep.blocks.append(("p", "{} รีวิว LAB {:02d} · {}".format(level, n, title)))
    rep.p("ไฟล์: {}".format(path.relative_to(HERE.parent)))
    if not path.exists():
        rep.p("❌ ไม่พบไฟล์")
        return rep, False

    # 1) ผลตรวจ
    c = fn(path)
    done = sum(ok for ok, _, _ in c.items)
    rep.h("1) ผลตรวจ  {}/{} ข้อย่อย → {}".format(done, len(c.items), "ผ่าน 🎉" if c.passed else "ยังไม่ผ่าน"))
    for ok, msg, hint in c.items:
        rep.p("{} {}".format("✅" if ok else "❌", msg))

    # 2) อธิบายโค้ด
    rep.h("2) โค้ดของคุณทำงานอย่างไร (ทีละบรรทัด)")
    lines, syn = explain_code(path)
    src_lines = path.read_text(encoding="utf-8").splitlines()
    if syn is not None:
        rep.p("Python อ่านไฟล์นี้ไม่ได้ทั้งไฟล์ เพราะมี SyntaxError ที่บรรทัด {} จึงยังไม่มีบรรทัดไหนถูกรันเลย".format(syn.lineno))
        rep.p("แก้ SyntaxError ก่อน (ดูข้อ 4) แล้วรีวิวใหม่จะเห็นคำอธิบายทีละบรรทัด")
    else:
        body = []
        for no, text in lines:
            code_txt = src_lines[no - 1].strip() if no and no <= len(src_lines) else ""
            if "  #" in code_txt:
                code_txt = code_txt[: code_txt.index("  #")].rstrip()
            code_txt = code_txt if len(code_txt) <= 46 else code_txt[:43] + "..."
            if no is None:
                body.append("{:>4} │ {:<46} │ {}".format("", "else:", text))
            elif text.lstrip().startswith(("คำอธิบายโจทย์", "(ไม่มี return", "พารามิเตอร์")):
                body.append("{:>4} │ {:<46} │ {}".format("", "", text))
            else:
                body.append("{:>4} │ {:<46} │ {}".format(no, code_txt, text))
        rep.code("\n".join(body) if body else "(ไฟล์ว่าง)")

    # 3) ลองรันด้วยข้อมูลตัวอย่าง
    inputs = SAMPLE_INPUTS.get(n, [])
    run = check.run_file(path, inputs)
    rep.h("3) ลองรันจริง{}".format(" (ป้อน {})".format(", ".join(map(str, inputs))) if inputs else ""))
    shown = run.out.replace("\r\n", "\n").rstrip()
    rep.code(shown if shown else "(ไม่มีอะไรพิมพ์ออกมา)")
    if run.error is not None:
        rep.p("💥 หยุดกลางทางด้วย {}".format(check.describe_error(run.error)))

    # 4) แนวทางการแก้ไข
    rep.h("4) 🛠️ แนวทางการแก้ไข")
    if c.passed:
        rep.p("ผ่านครบแล้ว 🎉 ไม่มีอะไรต้องแก้")
    step = 1
    err = syn if syn is not None else run.error
    if err is not None and not c.passed:
        no, line, cause, fix = diagnose_error(err, path)
        rep.p("{}. 🔴 แก้ error ก่อน{}".format(step, " (บรรทัด {})".format(no) if no else ""))
        if line:
            rep.code(line.strip())
        rep.p("   สาเหตุ: " + cause)
        rep.p("   วิธีแก้: " + fix)
        step += 1
    smells = code_smells(path, n)
    if smells and not c.passed:
        rep.p("{}. 🟠 จุดเสี่ยงที่พบในโค้ด".format(step))
        for no, what, fix in smells:
            rep.p("   • บรรทัด {}: {}".format(no, what))
            rep.p("     → " + fix)
        step += 1
    failed = [(msg, hint) for ok, msg, hint in c.items if not ok]
    if failed and not (err is not None and len(failed) == 1):
        rep.p("{}. 📌 ข้อที่ยังไม่ผ่าน".format(step))
        key_hints = KEY_HINTS.get(n, {})
        for msg, hint in failed:
            rep.p("   • " + msg.split("\n")[0])
            m = re.match(r"ANSWERS\['(.+)'\]", msg)
            extra = key_hints.get(m.group(1)) if m else None
            if extra:
                rep.p("     💡 " + extra)
            elif hint:
                rep.p("     💡 " + hint.split("\n")[0])
                if "\n" in hint:
                    rep.code("\n".join(h.strip() for h in hint.split("\n")[1:]))
        step += 1
    concept, steps = GUIDE[n]
    rep.p("{}. 🎯 แนวคิดหลักของ LAB นี้".format(step) if not c.passed else "🎯 แนวคิดหลักที่ได้ฝึก")
    rep.p("   " + concept)
    if not c.passed:
        for s in steps:
            rep.p("   ☐ " + s)
        rep.p("")
        rep.p("แก้แล้วตรวจใหม่: python review.py {}   (หรือ python check.py {})".format(n, n))

    if with_prompt and not c.passed:
        rep.h("5) 💬 พรอมต์สำเร็จรูป (คัดลอกไปถาม AI แบบติวเตอร์)")
        fails = "\n".join("- " + m.split("\n")[0] for m, _ in failed) or "- (ไม่มี)"
        code_txt = strip_docstring(path.read_text(encoding="utf-8"))
        rep.code("ผมกำลังทำ LAB {:02d} เรื่อง \"{}\" ในวิชา Python เบื้องต้น\n"
                 "ตัวตรวจบอกว่ายังไม่ผ่านข้อเหล่านี้\n{}\n\n"
                 "นี่คือโค้ดของผม\n{}\n\n"
                 "ช่วยอธิบายว่าผมเข้าใจผิดตรงไหน และถามคำถามนำให้ผมคิดเอง\n"
                 "ห้ามเฉลยโค้ด ห้ามเขียนโค้ดที่ใช้ส่งงานได้ทันที บอกเป็นคำใบ้ทีละขั้น".format(n, title, fails, code_txt.strip()))
    return rep, c.passed


def strip_docstring(text):
    """ตัดคำอธิบายโจทย์ (docstring) ด้านบนออก เหลือแต่โค้ดที่นักศึกษาเขียน"""
    try:
        tree = ast.parse(text)
    except SyntaxError:
        return text
    if tree.body and isinstance(tree.body[0], ast.Expr) and is_str_const(tree.body[0].value):
        return "\n".join(text.splitlines()[tree.body[0].end_lineno:]).strip("\n")
    return text


def short_summary(n, folder):
    """สรุปสั้นสำหรับโหมด all: สถานะ + สิ่งที่ควรแก้ก่อน 1 ข้อ"""
    level, title, fname, fn = check.LABS[n]
    path = folder / fname
    if not path.exists():
        return False, "{} LAB {:02d} · {:<32} ❌ ไม่พบไฟล์".format(level, n, title)
    c = fn(path)
    done = sum(ok for ok, _, _ in c.items)
    status = "✅ ผ่าน" if c.passed else "❌ {}/{}".format(done, len(c.items))
    first = ""
    if not c.passed:
        lines, syn = explain_code(path)
        err = syn or check.run_file(path, SAMPLE_INPUTS.get(n, [])).error
        if err is not None:
            no, _, cause, _ = diagnose_error(err, path)
            first = "แก้ก่อน: บรรทัด {} {}".format(no, cause) if no else "แก้ก่อน: " + cause
        else:
            smells = code_smells(path, n)
            if smells:
                first = "แก้ก่อน: บรรทัด {} {}".format(smells[0][0], smells[0][1])
            else:
                first = "ยังไม่ผ่านข้อ: " + next(m for ok, m, _ in c.items if not ok).split("\n")[0]
    line = "{} LAB {:02d} · {:<32} {}".format(level, n, title, status)
    return c.passed, line + ("\n         ↳ " + first if first else "")


def main(argv):
    folder = check.SOL_DIR if "--solution" in argv else check.LAB_DIR
    want_md = "--md" in argv
    want_prompt = "--prompt" in argv
    args = [a for a in argv if not a.startswith("--")]
    if not args:
        print(__doc__)
        return 0
    if args == ["all"]:
        passed = 0
        print("🔎 รีวิวทุก LAB ({})".format(folder.relative_to(HERE.parent)))
        for n in check.LABS:
            ok, line = short_summary(n, folder)
            passed += ok
            print(line)
            if want_md:
                rep, _ = review_lab(n, folder, want_prompt)
                save_md(n, rep)
        print("─" * 60)
        print("ผ่าน {}/{} LAB · ดูรายละเอียดทีละข้อด้วย python review.py <เลข LAB>".format(passed, len(check.LABS)))
        if want_md:
            print("บันทึกรายงานทุก LAB ไว้ที่ {}".format(REPORT_DIR.relative_to(HERE.parent)))
        return 0
    for a in args:
        n = int(a)
        rep, _ = review_lab(n, folder, want_prompt)
        print(rep.terminal())
        if want_md:
            out = save_md(n, rep)
            print("\n📝 บันทึกรายงานที่ {}".format(out.relative_to(HERE.parent)))
    return 0


def save_md(n, rep):
    REPORT_DIR.mkdir(exist_ok=True)
    out = REPORT_DIR / "lab{:02d}_review.md".format(n)
    out.write_text(rep.markdown(), encoding="utf-8")
    return out


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
