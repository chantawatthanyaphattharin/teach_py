#!/usr/bin/env python3
"""รีวิวงาน LAB แบบละเอียด · บท 02 Conditionals

ต่างจาก check.py ตรงที่ไม่ได้บอกแค่ผ่าน/ไม่ผ่าน แต่
  1) ตรวจผล (ใช้ตัวตรวจเดียวกับ check.py)
  2) อธิบายว่าโค้ดของเราทำงานอย่างไร ทีละบรรทัด
  3) ลองรันด้วยข้อมูลตัวอย่าง ให้เห็นผลจริง
  4) บอกแนวทางการแก้ไข (บอกวิธีคิด แต่ไม่เฉลยโค้ดของข้อนั้น)

วิธีใช้ (เปิด terminal ในโฟลเดอร์ 02_conditionals/02_lab)
    python review.py 4              รีวิว LAB 4
    python review.py 4 --md         รีวิว แล้วบันทึกรายงานที่ reports/lab04_review.md
    python review.py 4 --prompt     แถมพรอมต์สำเร็จรูปไว้ถาม AI แบบติวเตอร์
    python review.py all            สรุปทุก LAB สั้น ๆ พร้อมสิ่งที่ควรแก้ก่อน
    python review.py 4 --solution   (ผู้สอน) รีวิวไฟล์เฉลย

ตัวโปรแกรมใช้ร่วมกับบท 01 ไฟล์นี้มีเฉพาะคำใบ้ของบท 02 และการจับจุดพลาดเรื่อง if
"""
import ast
import re
import sys
from pathlib import Path

import check  # ตัวตรวจของบทนี้ (ต้อง import ก่อนโหลด review ของบท 01)

engine = check.load_ch01("review.py", "review_ch01")
HERE = Path(__file__).resolve().parent

SAMPLE_INPUTS = {
    2: [50], 3: [4, 11], 4: [20], 5: [38], 10: [25, "C"], 12: [8, "/", 2], 15: ["in", "box"],
}

# แนวคิดหลัก + ขั้นตอนแก้ของแต่ละ LAB (บอกวิธีคิด ไม่เฉลย)
GUIDE = {
    1: ("if ตัดสินเงื่อนไขเป็น True/False ก่อน · จริงทำทั้งบล็อกที่เยื้อง เท็จข้ามทั้งบล็อก · บรรทัดที่ไม่เยื้องทำเสมอ",
        ["เขียน True หรือ False กำกับไว้ข้างทุกเงื่อนไข",
         "ขีดเส้นใต้บรรทัดที่เยื้องอยู่ใน if แต่ละตัว",
         "ถ้าค่าในตัวแปรเปลี่ยนกลางทาง ให้ใช้ค่าใหม่กับเงื่อนไขถัดไป"]),
    2: ("if ทางเดียว: ตั้งค่าปกติไว้ก่อน แล้วเปลี่ยนเฉพาะตอนที่เงื่อนไขจริง",
        ["เงื่อนไขคือ \"เกิน 25\" คิดว่า 25 พอดีนับด้วยไหม",
         "ในบล็อก if มี 2 คำสั่ง: พิมพ์ข้อความ และเปลี่ยนค่า fee",
         "บรรทัด print ท้ายไฟล์ห้ามเยื้อง เพราะต้องทำทุกครั้ง"]),
    3: ("if-else: สองทางที่ต้องเกิดขึ้นทางใดทางหนึ่งเสมอ",
        ["เลขคู่ดูจากเศษของการหารด้วย 2",
         "ส่วน B ให้แต่ละทางกำหนดค่า price แล้ว print ทีเดียวข้างนอก",
         "else ไม่มีเงื่อนไขต่อท้าย"]),
    4: ("if-elif-else ตรวจจากบนลงล่าง เจอข้อแรกที่จริงแล้วจบ จึงพิมพ์แค่สีเดียว",
        ["ตรวจค่าที่สูงที่สุดก่อน",
         "มาถึง elif แปลว่าข้อบนเป็นเท็จแล้ว ไม่ต้องเขียนเงื่อนไขซ้ำ",
         "ทดสอบด้วยค่าตรงขอบ: 20 และ 10"]),
    5: ("if สองตัวคือสองคำถามแยกกัน · else เป็นของ if ที่อยู่ติดกันข้างบนเท่านั้น · elif ทำให้เป็นคำถามชุดเดียว",
        ["ไล่โค้ดเดิมด้วย temp = 38 ทีละบรรทัด ดูว่าทำงานกี่บล็อก",
         "แก้แค่คำเดียวก็พอ ไม่ต้องเขียนใหม่"]),
    6: ("elif หยุดที่ข้อแรกที่จริง จึงต้องเรียงจากเงื่อนไขที่ผ่านยากไปง่าย",
        ["ไล่ 95 กับโค้ดเดิม: ข้อแรกจริงไหม แล้วไปต่อหรือหยุด",
         "เรียงเงื่อนไขใหม่ให้เกรดสูงถูกตรวจก่อน",
         "คะแนนนอกช่วง 0–100 ต้องตรวจก่อนเกรดทั้งหมด"]),
    7: ("and ต้องจริงทั้งคู่ · or จริงข้างเดียวก็พอ · เลือกผิดตัว เงื่อนไขอาจจริงเสมอหรือไม่มีวันจริง",
        ["ส่วน A: แทนค่า 3 ตัว (น้อยมาก กลาง มากมาก) ลงไปทีละเงื่อนไข",
         "\"อยู่ระหว่าง\" ต้องผ่านขอบล่างและขอบบนพร้อมกัน",
         "ticket_price ตรวจกรณีฟรีก่อน"]),
    8: ("if ซ้อน if ใช้เมื่อคำถามที่สองมีความหมายเฉพาะตอนที่คำถามแรกได้คำตอบแบบหนึ่ง · บางครั้งใช้ and คลี่ออกได้",
        ["battery_light: เขียนสามทางก่อน แล้วค่อยเติม if-else อีกชุดข้างในทางสุดท้าย",
         "go_out: เขียนรายการคำตอบ 3 แบบ แล้วถามว่าแต่ละแบบเกิดเมื่อไหร่",
         "ทดสอบครบ 4 กรณี: ฝนตก/ไม่ตก × มีร่ม/ไม่มีร่ม"]),
    9: ("ผลของการเปรียบเทียบเป็น bool อยู่แล้ว จึง return เงื่อนไขได้ตรง ๆ",
        ["ถามว่าฟังก์ชันคืน True เมื่อไหร่ แล้วเขียนประโยคนั้นหลัง return",
         "if ซ้อนที่ต้องจริงทั้งสองชั้น คือ and",
         "กลับเงื่อนไขช่วง: not (A and B) เท่ากับ (not A) or (not B)"]),
    10: ("รับตัวเลือกจากผู้ใช้ ต้องมีทางรับมือคำตอบที่ไม่รู้จักด้วย else เสมอ",
         ["เขียน 3 ทาง: C · F · อื่น ๆ",
          "รับตัวเล็กด้วย ต้องเขียนการเทียบให้ครบทั้งสองข้างของ or",
          "ระวังวงเล็บใน (F - 32)"]),
    11: ("ไล่โค้ด: แทนค่า → ตัดสิน True/False → ดูว่า else เยื้องตรงกับ if ตัวไหน",
         ["ลำดับตรรกะ: not → and → or ใส่วงเล็บเพิ่มเองในกระดาษ",
          "q4 กับ q5 ต่างกันแค่การเยื้องของ else",
          "q7–q8 ลองค่าตรงขอบ 80 และ 120"]),
    12: ("เลือกการคำนวณด้วย if-elif-else และกันกรณีที่จะพังก่อนคำนวณ",
         ["ทำ 4 เครื่องหมายให้ครบก่อน แล้วค่อยเติมกรณีหารด้วย 0",
          "การเช็ก b เป็น 0 อยู่ข้างในทางของ \"/\" เท่านั้น",
          "ท้ายไฟล์: a และ b เป็น float ส่วน op ไม่ต้องแปลง"]),
    13: ("จุดที่ควรสงสัยก่อนในโค้ดที่มี if: เครื่องหมายเปรียบเทียบ · ค่าตรงขอบ · ลำดับเงื่อนไข · and/or · if กับ elif",
         ["แก้ SyntaxError 2 จุดก่อน ไม่งั้น Python ไม่รันอะไรเลย",
          "ทดสอบแต่ละฟังก์ชันกับตัวอย่างในโจทย์ โดยเฉพาะค่าตรงขอบ",
          "แก้เฉพาะจุดที่ผิด"]),
    14: ("ขั้นบันได: แต่ละขั้นคิดเฉพาะส่วนที่เกินจากขั้นก่อน · ฟังก์ชันที่สองเอาผลของฟังก์ชันแรกมาตัดสินต่อ",
         ["คำนวณด้วยมือก่อน: 60 หน่วย และ 200 หน่วย",
          "ขั้นที่เต็มแล้วเป็นค่าคงที่ บวกด้วย (units - จุดเริ่มขั้น) × อัตรา",
          "ตรวจ \"invalid\" ก่อนเอาไปเทียบกับ 500"]),
    15: ("เกมคือ if ซ้อนกันตามคำตอบของผู้เล่น ทุกทางต้องมีตอนจบ",
         ["วาดต้นไม้เส้นทางในกระดาษก่อน ปลายทุกกิ่งคือ ENDING",
          "ทุกคำถามต้องมี else รับคำตอบที่ไม่รู้จัก",
          "บรรทัดปิดท้ายอยู่นอก if ทั้งหมด ไม่เยื้อง"]),
}

# คำใบ้รายข้อสำหรับ LAB ทายผล (บอกหลักคิด ไม่บอกคำตอบตรง ๆ)
KEY_HINTS = {
    1: {"p1": "10 เท่ากับ 10 ไหม แล้วมีกี่บรรทัดที่เยื้อง",
        "p2": "!= แปลว่าไม่เท่ากับ",
        "p3": "20 มากกว่า 20 ไหม",
        "p4": "if 3 ตัวนี้แยกกัน ต้องตรวจทุกตัว",
        "p5": "ศูนย์ถือว่าเป็น True หรือ False (บท 01 หัวข้อ T6)",
        "p6": "หลังทำบล็อกแรก x เหลือเท่าไหร่"},
    5: {"lines_38": "38 ผ่าน if แรก แล้วโปรแกรมยังไปตรวจ if ที่สองต่อไหม",
        "lines_15": "15 ผ่าน if ตัวไหนบ้าง", "lines_28": "28 ไม่ผ่านทั้งสอง if แล้วไปทางไหน"},
    6: {"grade_95_before": "95 >= 50 จริงไหม ถ้าจริงจะไปตรวจข้อต่อไปไหม",
        "grade_40_before": "40 ไม่ผ่านข้อไหนเลย จะไปจบที่ไหน"},
    7: {"c1": "ลองอายุ 10, 30 และ 70 มีใครได้ False ไหม", "c2": "มีเลขจำนวนเต็มระหว่าง 10 กับ 12 ไหม",
        "c3": "มีเลขที่น้อยกว่า 10 และมากกว่า 20 พร้อมกันไหม",
        "c4": "ถ้า x เป็น 5 ข้างขวาเป็นอะไร ถ้า x เป็น 8 ข้างซ้ายเป็นอะไร", "c5": "ลอง x เป็น 5 แล้วลอง x เป็น 1"},
    11: {"q1": "ใส่วงเล็บตามลำดับ not → and → or ก่อนคิด", "q2": "else เป็นคู่ของ if ตัวที่สองเท่านั้น",
         "q3": "หยุดที่ข้อแรกที่จริง ข้อถัดไปไม่ถูกตรวจ", "q4": "else เยื้องตรงกับ if ตัวนอก และ if ตัวนอกเป็นจริง",
         "q5": "else เยื้องตรงกับ if ตัวใน", "q6": "false ตัวเล็กเป็นแค่ชื่อตัวแปร · ส่วน or 5 นั้น 5 เฉย ๆ ถือว่าจริงหรือเท็จ",
         "q7": "ลอง 79 กับ 80", "q8": "ลอง 119 กับ 120"},
}


# --------------------------------------------------------------------------
# จุดพลาดเรื่อง if ที่พบบ่อย (เพิ่มจากของบท 01)
# --------------------------------------------------------------------------
_smells01, _diagnose01 = engine.code_smells, engine.diagnose_error


def if_smells(tree):
    found = []
    for n in ast.walk(tree):
        if isinstance(n, ast.BoolOp):
            for v in n.values:
                if isinstance(v, ast.Constant) and not isinstance(v.value, bool):
                    found.append((n.lineno, "ใน {} มี {} อยู่เดี่ยว ๆ ไม่ได้เทียบกับอะไร".format(engine.src(n), engine.src(v)),
                                  "แต่ละข้างของ and/or ต้องเป็นเงื่อนไขเต็ม เช่น day == \"sat\" or day == \"sun\""))
                    break
        if isinstance(n, ast.Compare) and any(isinstance(s, ast.Constant) and isinstance(s.value, bool) for s in n.comparators):
            found.append((n.lineno, "{} เทียบกับ True/False ตรง ๆ".format(engine.src(n)),
                          "ตัวแปรที่เป็น bool ใช้เป็นเงื่อนไขได้เลย เช่น if is_open: หรือ if not is_open:"))
        for name in ("body", "orelse"):
            block = getattr(n, name, None)
            if not isinstance(block, list):
                continue
            for first, second in zip(block, block[1:]):
                if isinstance(first, ast.If) and isinstance(second, ast.If) and not first.orelse and second.orelse \
                        and not any(isinstance(x, ast.Return) for x in ast.walk(first)):
                    found.append((second.lineno, "if ตัวนี้แยกจาก if บรรทัด {} และ else เป็นของตัวนี้เท่านั้น".format(first.lineno),
                                  "ถ้าอยากให้เลือกแค่ทางเดียว ใช้ elif ต่อกันเป็นชุดเดียว"))
    return found


def code_smells(path, lab):
    found = _smells01(path, lab)
    try:
        tree = ast.parse(path.read_text(encoding="utf-8"))
    except SyntaxError:
        return found
    return sorted(found + if_smells(tree), key=lambda x: x[0])


def diagnose_error(err, path):
    if isinstance(err, SyntaxError) and not isinstance(err, IndentationError):
        line = (err.text or "").rstrip("\n")
        if re.match(r"\s*(if|elif)\b.*[^=!<>:]=[^=]", line):
            return err.lineno, line, "ใช้ = ในเงื่อนไข", "= คือกำหนดค่า ส่วนการเทียบว่าเท่ากันใช้ == เช่น if age == 18:"
        if re.match(r"\s*else\s+if\b", line):
            return err.lineno, line, "Python ไม่มี else if", "เขียนติดกันเป็น elif เช่น elif score >= 70:"
        if re.match(r"\s*else\b\s*[^:\s]", line):
            return err.lineno, line, "else มีเงื่อนไขต่อท้าย", "else คือกรณีที่เหลือทั้งหมด ไม่ต้องมีเงื่อนไข ถ้าต้องการเงื่อนไขใช้ elif"
        if re.match(r"\s*(elif|else)\b", line) and line.rstrip().endswith(":"):
            return err.lineno, line, "elif/else ไม่มี if คู่กัน", \
                "ต้องเยื้องตรงกับ if ของมัน และห้ามมีบรรทัดที่ไม่เยื้องมาคั่นระหว่าง if กับ else"
    return _diagnose01(err, path)


# ใส่ข้อมูลของบท 02 ให้โปรแกรมรีวิวของบท 01
engine.HERE, engine.REPORT_DIR = HERE, HERE / "reports"
engine.SAMPLE_INPUTS, engine.GUIDE, engine.KEY_HINTS = SAMPLE_INPUTS, GUIDE, KEY_HINTS
engine.VOID_FUNCS, engine.NO_IF_LABS = set(), {9}
engine.code_smells, engine.diagnose_error = code_smells, diagnose_error


def main(argv):
    args = [a for a in argv if not a.startswith("--")]
    if not args:
        print(__doc__)
        return 0
    extra = [a for a in args if a.lower() in check.EXTRA]
    if extra:
        print("ℹ️ ชุดเพิ่มเติม {} ใช้ตัวตรวจ: python check.py {}".format(" ".join(extra), " ".join(extra)))
        return 2
    unknown = [a for a in args if a != "all" and not (a.isdigit() and int(a) in check.LABS)]
    if unknown:
        print("❌ ไม่มี LAB {} · บทนี้มี LAB 1–{}".format(", ".join(unknown), len(check.LABS)))
        return 2
    return engine.main(argv)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
