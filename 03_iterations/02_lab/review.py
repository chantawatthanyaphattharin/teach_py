#!/usr/bin/env python3
"""รีวิวงาน LAB แบบละเอียด · บท 03 Iterations

ต่างจาก check.py ตรงที่ไม่ได้บอกแค่ผ่าน/ไม่ผ่าน แต่
  1) ตรวจผล (ใช้ตัวตรวจเดียวกับ check.py)
  2) อธิบายว่าโค้ดของเราทำงานอย่างไร ทีละบรรทัด
  3) ลองรันด้วยข้อมูลตัวอย่าง ให้เห็นผลจริง (มีเพดานกันวนไม่จบ)
  4) บอกแนวทางการแก้ไข (บอกวิธีคิด แต่ไม่เฉลยโค้ดของข้อนั้น)

วิธีใช้ (เปิด terminal ในโฟลเดอร์ 03_iterations/02_lab)
    python review.py 4              รีวิว LAB 4
    python review.py 4 --md         รีวิว แล้วบันทึกรายงานที่ reports/lab04_review.md
    python review.py 4 --prompt     แถมพรอมต์สำเร็จรูปไว้ถาม AI แบบติวเตอร์
    python review.py all            สรุปทุก LAB สั้น ๆ พร้อมสิ่งที่ควรแก้ก่อน
    python review.py 4 --solution   (ผู้สอน) รีวิวไฟล์เฉลย

ตัวโปรแกรมใช้ร่วมกับบท 01 ไฟล์นี้มีเฉพาะคำใบ้ของบท 03 และการจับจุดพลาดเรื่องลูป
"""
import ast
import sys
from pathlib import Path

import check  # ตัวตรวจของบทนี้ (ต้อง import ก่อนโหลด review ของบท 01)

engine = check.load_ch01("review.py", "review_ch01")
HERE = Path(__file__).resolve().parent

SAMPLE_INPUTS = {
    2: [3], 3: [10], 4: [200, 50], 6: ["4", "5", "bad data", "7", "done"], 7: ["a", "python"], 8: [4321], 9: [4],
    12: ["1", "500", "2", "200", "3", "0"], 13: [20], 15: [37, "50", "abc", "25", "37"],
}

# แนวคิดหลัก + ขั้นตอนแก้ของแต่ละ LAB (บอกวิธีคิด ไม่เฉลย)
GUIDE = {
    1: ("range(start, stop, step) เริ่มที่ start หยุดก่อนถึง stop กระโดดทีละ step · step ติดลบคือนับถอยหลัง",
        ["เขียนตัวเลขแรกก่อน แล้วบวก step ไปเรื่อย ๆ",
         "หยุดก่อนถึง stop (ตัว stop ไม่นับ)",
         "ถ้าเริ่มก็เลย stop แล้ว แปลว่าไม่มีตัวเลขเลย"]),
    2: ("for i in range(...) ทำบล็อกที่เยื้องซ้ำ โดย i เปลี่ยนค่าทุกรอบ",
        ["อยากได้ 1 ถึง 12 ต้องเขียน range อย่างไร",
         "ในลูปมีแค่ print บรรทัดเดียว ใช้ i เป็นตัวคูณ"]),
    3: ("ตัวสะสม: ตั้งเป็น 0 ก่อนลูป · บวกในลูป · ใช้ผลหลังลูป",
        ["วนตั้งแต่ 1 ถึง n (ระวัง range ไม่รวมตัวท้าย)",
         "เลขคู่และหาร 3 ลงตัว ใช้ if แยกกัน 2 ตัว",
         "print อยู่นอกลูป (ไม่เยื้อง)"]),
    4: ("while วนตราบที่เงื่อนไขยังจริง · ในลูปต้องเปลี่ยนตัวแปรในเงื่อนไข ไม่งั้นวนไม่จบ",
        ["เงื่อนไขคือ \"ยังไม่ถึงเป้า\"",
         "ในลูปเพิ่มวัน เพิ่มเงิน แล้วพิมพ์",
         "เป้า 0 ต้องไม่เข้าลูปเลย"]),
    5: ("break ออกจากลูปทันที · continue ข้ามส่วนที่เหลือของรอบนี้ไปรอบถัดไป",
        ["เขียนค่า i ทีละรอบในกระดาษ",
         "เจอ break ขีดเส้นจบ · เจอ continue ขีดฆ่าบรรทัดที่เหลือของรอบนั้น"]),
    6: ("while True วนไม่จำกัด แล้วใช้ break เป็นทางออก · เช็กข้อมูลก่อนแปลงเป็นตัวเลข",
        ["ลำดับในลูป: รับ → เช็ก done → เช็กว่าเป็นตัวเลข → สะสม",
         "\"12\".isdigit() ได้ True · \"abc\".isdigit() ได้ False",
         "หลังลูป: ถ้าไม่มีตัวเลขเลย ห้ามหาร"]),
    7: ("วนได้จำกัดจำนวนครั้ง แต่ออกก่อนได้ด้วย break · ใช้ตัวแปร flag จำว่าออกเพราะสำเร็จหรือเพราะครบ",
        ["ใช้ for attempt in range(1, 4) วนไม่เกิน 3 ครั้ง",
         "ถูก: พิมพ์ ตั้ง logged_in = True แล้ว break",
         "หลังลูปเช็ก not logged_in"]),
    8: ("n % 10 ได้หลักสุดท้าย · n // 10 ตัดหลักสุดท้าย · วนจน n เป็น 0",
        ["ทดลองในกระดาษกับ 4321 ทีละรอบ",
         "กลับเลข: ผลเดิม × 10 + หลักใหม่",
         "0 ไม่เข้าลูป จึงต้องจัดการแยก"]),
    9: ("ลูปซ้อน: ลูปนอกนับบรรทัด ลูปในพิมพ์ของในบรรทัดนั้น · print(..., end=\"\") ไม่ขึ้นบรรทัดใหม่",
        ["บรรทัดที่ i ลูปในต้องวิ่งกี่รอบ",
         "print() ว่าง ๆ ขึ้นบรรทัดใหม่ ต้องอยู่หลังลูปใน แต่ยังอยู่ในลูปนอก",
         "ลาย B ใช้ range นับถอยหลัง"]),
    10: ("ลูปในวิ่งครบทุกรอบ ต่อ 1 รอบของลูปนอก · break/continue มีผลแค่ลูปที่ใกล้ที่สุด",
         ["ทำตาราง i กับ j ทีละรอบ",
          "นับจำนวนบรรทัด = รวมจำนวนรอบของลูปในทุกครั้ง",
          "ชื่อตัวแปรซ้ำกัน ลูปในจะทับค่าของลูปนอก"]),
    11: ("บั๊กลูปที่พบบ่อย: ลืมเปลี่ยนตัวแปร · range ขาดตัวท้าย · ค่าเริ่มต้นผิด · เงื่อนไขกลับด้าน · เยื้องผิด · return เร็วเกินไป",
         ["แก้ SyntaxError ก่อน",
          "ทดสอบทีละฟังก์ชันกับตัวอย่างในโจทย์",
          "ถ้าค้าง กด Ctrl + C แล้วดูว่า while ไหนตัวแปรไม่เปลี่ยน"]),
    12: ("โปรแกรมเมนู: while True วนรับคำสั่ง · if-elif เลือกงาน · break เมื่อเลือกออก",
         ["เขียนโครง while True + if-elif-else ให้ครบทุกเมนูก่อน",
          "ถามจำนวนเงินเฉพาะในเมนู 1 และ 2",
          "เมนูถอน: เช็กไม่เกิน 0 ก่อน แล้วเช็กเงินพอไหม"]),
    13: ("ลองหาร: ไล่ตัวหาร d ตั้งแต่ 2 · เจอตัวที่หารลงตัว → ไม่ใช่จำนวนเฉพาะ · ลองแค่ d * d <= n ก็พอ",
         ["น้อยกว่า 2 ตอบ False ทันที",
          "return False ข้างในลูป · return True หลังลูปจบ",
          "count_primes วนเรียก is_prime"]),
    14: ("ตะแกรง: แทนการลองหาร ให้ขีดฆ่าพหุคูณของจำนวนเฉพาะทีละตัว",
         ["ลูปนอก: i เริ่ม 2 วนตราบ i * i <= n",
          "ขีดเฉพาะเมื่อ is_prime[i] ยังเป็น True",
          "ลูปใน: range(i * i, n + 1, i)"]),
    15: ("รวมทุกอย่าง: while นับครั้ง · continue ข้ามข้อมูลไม่ถูกต้อง · break เมื่อชนะ · เช็กหลังลูปว่าแพ้หรือไม่",
         ["เช็ก isdigit ก่อน แล้วค่อยเช็กช่วง 1–100",
          "นับครั้งเฉพาะการทายที่ถูกกติกา",
          "หลังลูป: ถ้าครบ 7 ครั้งแล้วยังไม่ถูก ค่อยพิมพ์ Out of tries"]),
}

# คำใบ้รายข้อสำหรับ LAB ทายผล (บอกหลักคิด ไม่บอกคำตอบตรง ๆ)
KEY_HINTS = {
    1: {"list(range(10, 1, -2))": "นับถอยหลังทีละ 2 หยุดก่อนถึง 1", "list(range(5, 0, -1))": "0 ไม่นับ",
        "list(range(0, 20, 5))": "20 ไม่นับ", "list(range(4, 4))": "เริ่มที่ stop พอดี ได้กี่ตัว",
        "len(range(2, 20, 3))": "เขียนออกมาทีละตัวแล้วนับ"},
    5: {"b3": "บรรทัดหลัง continue ในรอบเดียวกันถูกข้ามเสมอ", "b4": "ไล่ค่า n ทีละรอบ หยุดตอนไหน",
        "b5": "ลำดับของ if สองตัวมีผล", "b6": "เลขไหนบ้างถูกข้าม แล้วบวกที่เหลือ"},
    10: {"n1": "ลูปในวิ่ง i รอบ ลอง i = 0, 1, 2, 3", "n2": "ลูปนอกกี่รอบ คูณลูปในกี่รอบ",
         "n3": "break ออกแค่ลูปใน ลูปนอกยังวิ่งต่อ", "n4": "continue ข้ามแค่คู่ที่ j == i",
         "n5": "หลังลูปในจบ i มีค่าเท่าไหร่", "n6": "แยกคิดผลรวมของ i และของ j"},
}


# --------------------------------------------------------------------------
# จุดพลาดเรื่องลูปที่พบบ่อย (เพิ่มจากของบท 01)
# --------------------------------------------------------------------------
_smells01 = engine.code_smells


def names_in(node):
    return {n.id for n in ast.walk(node) if isinstance(n, ast.Name)}


def assigned_in(stmts):
    out = set()
    for s in stmts:
        for n in ast.walk(s):
            if isinstance(n, (ast.Assign, ast.AugAssign, ast.AnnAssign)):
                targets = n.targets if isinstance(n, ast.Assign) else [n.target]
                for t in targets:
                    out |= names_in(t)
            elif isinstance(n, ast.For):
                out |= names_in(n.target)
    return out


def loop_smells(tree):
    found = []
    for n in ast.walk(tree):
        if isinstance(n, ast.While):
            test_names = names_in(n.test)
            is_true = isinstance(n.test, ast.Constant) and n.test.value is True
            has_exit = any(isinstance(x, (ast.Break, ast.Return)) for x in ast.walk(n))
            if is_true and not has_exit:
                found.append((n.lineno, "while True ไม่มี break หรือ return เลย จะวนไม่จบ",
                              "ใส่ if ... : break ไว้ในลูป เป็นทางออก"))
            elif test_names and not (test_names & assigned_in(n.body)) and not has_exit \
                    and not any(isinstance(x, ast.Call) for x in ast.walk(n.test)):
                found.append((n.lineno, "ตัวแปรในเงื่อนไข while ({}) ไม่ถูกเปลี่ยนในลูป อาจวนไม่จบ".format(
                    ", ".join(sorted(test_names))),
                    "ในลูปต้องมีบรรทัดที่เปลี่ยนค่าตัวแปรนั้น เช่น n = n - 1"))
        if isinstance(n, (ast.For, ast.While)):
            changed = set()
            for s in n.body:
                for k in ast.walk(s):
                    if isinstance(k, ast.AugAssign) and isinstance(k.target, ast.Name):
                        changed.add(k.target.id)
                    if isinstance(k, ast.Assign) and isinstance(k.value, ast.BinOp):
                        for t in k.targets:
                            if isinstance(t, ast.Name) and t.id in names_in(k.value):
                                changed.add(t.id)
            for s in n.body:
                if isinstance(s, ast.Assign) and isinstance(s.value, ast.Constant) and isinstance(s.value.value, (int, float)):
                    for t in s.targets:
                        if isinstance(t, ast.Name) and t.id in changed:
                            found.append((s.lineno, "ตั้ง {} = {} ไว้ข้างในลูป ค่าจึงถูกล้างทุกรอบ".format(t.id, s.value.value),
                                          "ย้ายบรรทัดตั้งค่าเริ่มต้นไปไว้ก่อนลูป"))
        if isinstance(n, ast.For) and isinstance(n.target, ast.Name):
            for inner in ast.walk(n):
                if inner is not n and isinstance(inner, ast.For) and isinstance(inner.target, ast.Name) \
                        and inner.target.id == n.target.id:
                    found.append((inner.lineno, "ลูปในใช้ชื่อตัวแปร {} ซ้ำกับลูปนอก".format(n.target.id),
                                  "ลูปซ้อนต้องใช้ชื่อต่างกัน เช่น i กับ j"))
    return found


def code_smells(path, lab):
    found = _smells01(path, lab)
    try:
        tree = ast.parse(path.read_text(encoding="utf-8"))
    except SyntaxError:
        return found
    return sorted(found + loop_smells(tree), key=lambda x: x[0])


_diagnose01 = engine.diagnose_error


def diagnose_error(err, path):
    if isinstance(err, check.TooLong):
        return None, "", "โปรแกรมวนไม่จบ (infinite loop)", \
            "ดู while ทุกตัว: ตัวแปรในเงื่อนไขเปลี่ยนค่าทุกรอบไหม · while True มี break ที่ไปถึงได้จริงไหม · continue ข้ามบรรทัดที่เปลี่ยนค่าหรือเปล่า"
    if isinstance(err, SyntaxError) and not isinstance(err, IndentationError):
        line = (err.text or "").rstrip("\n")
        stripped = line.strip()
        if stripped.startswith(("for ", "while ")) and not stripped.endswith(":"):
            return err.lineno, line, "บรรทัด for/while ลืมเครื่องหมาย :", "for i in range(5):  ·  while n > 0:"
    return _diagnose01(err, path)


# ใส่ข้อมูลของบท 03 ให้โปรแกรมรีวิวของบท 01
engine.HERE, engine.REPORT_DIR = HERE, HERE / "reports"
engine.SAMPLE_INPUTS, engine.GUIDE, engine.KEY_HINTS = SAMPLE_INPUTS, GUIDE, KEY_HINTS
engine.VOID_FUNCS, engine.NO_IF_LABS = set(), set()
engine.code_smells, engine.diagnose_error = code_smells, diagnose_error


def main(argv):
    args = [a for a in argv if not a.startswith("--")]
    if not args:
        print(__doc__)
        return 0
    unknown = [a for a in args if a != "all" and not (a.isdigit() and int(a) in check.LABS)]
    if unknown:
        print("❌ ไม่มี LAB {} · บทนี้มี LAB 1–{}".format(", ".join(unknown), len(check.LABS)))
        return 2
    return engine.main(argv)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
