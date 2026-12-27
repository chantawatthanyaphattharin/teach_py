#!/usr/bin/env python3
"""ตัวตรวจ LAB อัตโนมัติ · บท 02 Conditionals (Lecture 3)

วิธีใช้ (เปิด terminal ในโฟลเดอร์ 02_conditionals/02_lab)
    python check.py 1            ตรวจ LAB 1
    python check.py 1 2 3        ตรวจหลาย LAB
    python check.py all          ตรวจทั้ง 15 LAB + สรุปคะแนน
    python check.py 2b 2c 2d 2e 2f   ตรวจชุดฝึก LAB 02 วันที่ 19 ธ.ค. 2026 (labs/lab_19_12_2026/)
    python check.py 2g 3b 3c 4b 4c   ตรวจชุดฝึกวันที่ 21 ธ.ค. 2026 (labs/lab_21_12_2026/)
    python check.py 8b 8c 8d 8e 8f   ตรวจชุดฝึก if ซ้อน if วันที่ 25 ธ.ค. 2026 (labs/lab_25_12_2026/)
    python check.py 7b 7c 7d 7e 7f 7g   ตรวจชุดฝึก and / or วันที่ 27 ธ.ค. 2026 (labs/lab_27_12_2026/)
    python check.py review           ตรวจ LAB รวม บท 01 + 02 ทั้ง 10 ข้อ (labs/review_01_02/)
    python check.py r01 r02          ตรวจ LAB รวมทีละข้อ (r01–r10)
    python check.py all --solution   (สำหรับผู้สอน) ตรวจไฟล์เฉลยใน ../_solution

ใช้แค่ Python 3.8+ ไม่ต้องติดตั้งอะไรเพิ่ม
ไฟล์นี้ใช้เครื่องมือร่วมกับตัวตรวจของบท 01 จึงต้องมีโฟลเดอร์ 01_basic-python อยู่ข้างกัน
"""
import ast
import importlib.util
import sys
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:  # pragma: no cover
    pass

HERE = Path(__file__).resolve().parent
LAB_DIR = HERE / "labs"
SOL_DIR = HERE.parent / "_solution"
CH01_LAB = HERE.parent.parent / "01_basic-python" / "02_lab"


def load_ch01(filename, name):
    """โหลดไฟล์ .py จากบท 01 มาใช้ซ้ำ (ชื่อไฟล์ซ้ำกับบทนี้ จึง import ตรง ๆ ไม่ได้)"""
    path = CH01_LAB / filename
    if not path.exists():
        sys.exit("❌ ไม่พบ {}\n   ตัวตรวจบทนี้ใช้เครื่องมือร่วมกับบท 01 ต้องดาวน์โหลดทั้งโปรเจกต์ ไม่ใช่เฉพาะโฟลเดอร์ 02".format(path))
    spec = importlib.util.spec_from_file_location(name, str(path))
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


_base = load_ch01("check.py", "check_ch01")
Checker, run_file, call = _base.Checker, _base.run_file, _base.call
describe_error, must_run, check_answers = _base.describe_error, _base.must_run, _base.check_answers
tree_of, find_func, called_names, has_node, close = (
    _base.tree_of, _base.find_func, _base.called_names, _base.has_node, _base.close)


# --------------------------------------------------------------------------
# เครื่องมือดูโครงสร้าง if
# --------------------------------------------------------------------------
def all_ifs(node):
    return [n for n in ast.walk(node) if isinstance(n, ast.If)] if node is not None else []


def elif_of(node):
    """คืน If ที่เขียนเป็น elif ต่อจาก node (ถ้ามี)  else: ที่มี if ข้างในเยื้องลึกกว่า จึงไม่นับ"""
    if len(node.orelse) == 1 and isinstance(node.orelse[0], ast.If) and node.orelse[0].col_offset == node.col_offset:
        return node.orelse[0]
    return None


def has_elif(node):
    return any(elif_of(n) is not None for n in all_ifs(node))


def has_else(node):
    return any(n.orelse and elif_of(n) is None for n in all_ifs(node))


def has_nested_if(node):
    """มี if อยู่ข้างในบล็อกของ if อื่น (elif ไม่นับว่าซ้อน)"""
    for n in all_ifs(node):
        inner = list(n.body) + ([] if elif_of(n) is not None else list(n.orelse))
        if any(all_ifs(b) for b in inner):
            return True
    return False


def same(got, exp):
    """เทียบค่า: ข้อความและ bool ต้องตรงชนิด ตัวเลขยอมให้คลาดเคลื่อนเล็กน้อย"""
    if isinstance(exp, bool) or isinstance(exp, str):
        return type(got) is type(exp) and got == exp
    return close(got, exp)


class HintOnce:
    """คำใบ้ของแต่ละชุดทดสอบขึ้นแค่ครั้งแรกที่ไม่ผ่าน จะได้ไม่ซ้ำทุกบรรทัด"""

    def __init__(self, hint):
        self.hint = hint

    def add(self, text):
        out = text + ("  · " + self.hint if self.hint else "")
        self.hint = ""
        return out


def check_io(c, path, cases, hint=""):
    """รันโปรแกรมด้วย input แต่ละชุด แล้วเทียบบรรทัดที่พิมพ์ · cases = [(inputs, [บรรทัดที่ต้องได้])]"""
    once = HintOnce(hint)
    for inputs, expected in cases:
        run = run_file(path, inputs)
        label = "ป้อน {} → {}".format(", ".join(str(x) or "(ว่าง)" for x in inputs), " / ".join(expected))
        if run.error is not None:
            c.fail(label, once.add("เกิด " + describe_error(run.error)))
        elif run.lines == expected:
            c.check(True, label)
        else:
            c.fail(label, once.add("ได้จริง: " + (" / ".join(run.lines) or "(ไม่มีอะไรพิมพ์ออกมา)")))


def check_calls(c, ns, name, cases, hint=""):
    """เรียกฟังก์ชันด้วยข้อมูลหลายชุด · cases = [(args, ค่าที่ต้องได้)]"""
    fn = ns.get(name)
    if not callable(fn):
        c.fail("ไม่พบฟังก์ชัน {}()".format(name), "ห้ามเปลี่ยนชื่อฟังก์ชันในไฟล์โจทย์")
        return
    once, printed = HintOnce(hint), False
    for args, exp in cases:
        label = "{}({}) → {!r}".format(name, ", ".join(map(repr, args)), exp)
        try:
            got, out = call(fn, *args)
        except Exception as e:  # noqa: BLE001 - รายงานทุก error ให้นักศึกษา
            c.fail(label, once.add("เกิด " + describe_error(e)))
            continue
        printed = printed or bool(out)
        if same(got, exp):
            c.check(True, label)
        else:
            c.fail(label, once.add("ได้จริง: {!r}{}".format(got, " (ยังไม่ได้ return ในกรณีนี้)" if got is None else "")))
    if printed:
        c.fail("{}() ต้อง return ไม่ใช่ print".format(name), "ฟังก์ชันส่งค่ากลับด้วย return แล้วให้คนเรียกเป็นคน print")


def check_letters(c, run, tree, expected, hint):
    """ANSWERS ที่ตอบเป็นตัวอักษรติดกัน (ไม่สนตัวเล็กใหญ่และช่องว่าง) หรือตัวเลข"""
    def compare(got, exp):
        if isinstance(exp, str):
            return isinstance(got, str) and "".join(got.split()).upper() == exp
        return type(got) is int and got == exp
    check_answers(c, run.ns, tree, expected, hint, compare=compare)


# --------------------------------------------------------------------------
# LAB 01–05 · 🟢 ง่าย
# --------------------------------------------------------------------------
def lab01(path):
    c = Checker()
    run = run_file(path)
    if must_run(c, run):
        check_letters(c, run, tree_of(path), {"p1": "ABC", "p2": "C", "p3": "B", "p4": "ABD", "p5": "B", "p6": "AC"},
                      "ตัดสินเงื่อนไขเป็น True/False ก่อน แล้วดูการเยื้องว่าบรรทัดไหนอยู่ในบล็อก if")
    return c


def lab02(path):
    c = Checker()
    if not must_run(c, run_file(path, [20])):
        return c
    thanks = "Thank you for your business."
    over, normal = ["Overweight!", "Fee: 100 baht", thanks], ["Fee: 0 baht", thanks]
    check_io(c, path, [([50], over), ([20], normal), ([25], normal), ([25.5], over)],
             "คำว่า \"เกิน 25\" รวม 25 พอดีหรือไม่")
    tree = tree_of(path)
    c.check(len(all_ifs(tree)) == 1 and not has_else(tree), "ใช้ if ตัวเดียว ไม่มี else",
            "fee เริ่มที่ 0 อยู่แล้ว จึงต้องเปลี่ยนค่าเฉพาะตอนที่เกิน")
    return c


LAB02_SPECS = {
    # ชุดฝึก if ทางเดียว · first = input ชุดแรก · cases = [(input, บรรทัดที่ต้องได้)] · hint = คำใบ้เรื่องค่าตรงขอบ
    "2b": dict(first=[250], hint="\"ไม่เกิน 300\" รวม 300 พอดีหรือไม่",
               cases=[(x, (["Small order!"] if small else []) + ["Shipping: {} baht".format(40 if small else 0),
                                                                "Thank you for shopping."])
                      for x, small in ((250, True), (300, True), (300.5, False), (800, False))]),
    "2c": dict(first=[3], hint="\"เกิน 2 ชั่วโมง\" รวม 2 ชั่วโมงพอดีหรือไม่",
               cases=[(x, (["Over time limit!"] if over else []) + ["Fine: {} baht".format(50 if over else 0), "Drive safely."])
                      for x, over in ((3, True), (2.5, True), (2, False), (1, False))]),
    "2d": dict(first=[1500], hint="\"ตั้งแต่ 1000\" รวม 1000 พอดีหรือไม่",
               cases=[(x, (["Member discount!"] if x >= 1000 else []) +
                       ["Discount: {} baht".format(100 if x >= 1000 else 0), "Pay: {} baht".format(x - 100 if x >= 1000 else x)])
                      for x in (1500, 1000, 999, 200)]),
    "2e": dict(first=[38.2], hint="\"ตั้งแต่ 37.5\" รวม 37.5 พอดีหรือไม่ · ค่าใหม่ของ room เป็นข้อความ ต้องมีเครื่องหมายคำพูด",
               cases=[(x, (["High temperature!"] if hot else []) + ["Room: " + ("Isolation" if hot else "General"),
                                                                    "Please wait for your queue."])
                      for x, hot in ((38.2, True), (37.5, True), (37.4, False), (36.5, False))]),
    "2f": dict(first=[4], hint="\"ไม่ถึง 10\" รวม 10 พอดีหรือไม่",
               cases=[(x, (["Minimum charge applied."] if x < 10 else []) +
                       ["Bill: {} baht".format(max(x * 10, 100) if x < 10 else x * 10), "Pay before the 15th."])
                      for x in (4, 9, 10, 25)]),
    # ชุดวันที่ 21 ธ.ค. 2026 · เทียบข้อความด้วย != (input() ให้ str)
    "2g": dict(first=["1111"], keep_str=True,
               hint="\"ไม่ตรงกับ\" ใช้ != · input() ให้ str ถ้าเทียบกับตัวเลข 4321 จะไม่เท่ากันเลยสักครั้ง",
               cases=[(x, (["Wrong PIN!"] if wrong else []) + ["Tries left: {}".format(2 if wrong else 3),
                                                              "Please take your card."])
                      for x, wrong in (("1111", True), ("4321", False), ("4320", True), ("1234", True))]),
}


def check_one_way(path, spec):
    """ชุดฝึก if ทางเดียว: ผลต้องถูกทุกชุด รวมค่าตรงขอบ และใช้ if ตัวเดียว ไม่มี else"""
    c = Checker()
    if not must_run(c, run_file(path, spec["first"])):
        return c
    check_io(c, path, [([x], lines) for x, lines in spec["cases"]], spec["hint"])
    tree = tree_of(path)
    c.check(len(all_ifs(tree)) == 1 and not has_else(tree), "ใช้ if ตัวเดียว ไม่มี else",
            "ค่าปกติตั้งไว้ก่อน if แล้ว จึงเปลี่ยนค่าเฉพาะตอนที่เงื่อนไขจริง")
    if spec.get("keep_str"):
        c.check(not called_names(tree) & {"int", "float"}, "ไม่แก้บรรทัด input() (เทียบเป็นข้อความ)",
                "โจทย์ให้เก็บรหัสเป็น str แล้วเทียบกับข้อความที่อยู่ในเครื่องหมายคำพูด")
    return c


LAB03_SPECS = {
    # ชุดฝึก if-else สองทาง · cases = [(input 2 ค่า, บรรทัดที่ต้องได้)]
    "3b": dict(hint="หาร 5 ลงตัวคือเศษจาก % 5 เป็นเท่าไหร่ · \"ตั้งแต่ 60\" รวม 60 หรือไม่",
               cases=[([n, age], ["Divisible by 5." if n % 5 == 0 else "Not divisible by 5.",
                                  "Zoo ticket: {} baht".format(30 if age >= 60 else 80)])
                      for n, age in ((25, 60), (12, 59), (0, 75), (-10, 8), (7, 60))]),
    "3c": dict(hint="ลงท้ายด้วย 0 คือหารอะไรลงตัว · \"ตั้งแต่ 50\" รวม 50 หรือไม่ · Pass/Fail เป็นข้อความ",
               cases=[([n, s], ["Round number." if n % 10 == 0 else "Not a round number.",
                                "Result: " + ("Pass" if s >= 50 else "Fail")])
                      for n, s in ((120, 50), (125, 49.5), (0, 100), (-30, 0), (7, 50.5))]),
}


def check_two_way(path, spec):
    """ชุดฝึก if-else: ผลต้องถูกทุกชุด รวมค่าตรงขอบ และใช้ if-else ทั้งสองส่วน"""
    c = Checker()
    if not must_run(c, run_file(path, spec["cases"][0][0])):
        return c
    check_io(c, path, spec["cases"], spec["hint"])
    tree = tree_of(path)
    c.check(sum(1 for n in all_ifs(tree) if n.orelse) >= 2 and not has_elif(tree), "ใช้ if-else ทั้งส่วน A และส่วน B",
            "สองทางเลือกที่ต้องเกิดขึ้นทางใดทางหนึ่งเสมอ ใช้ if-else (ไม่ต้องมี elif)")
    return c


LAB04_SPECS = {
    # ชุดฝึก if-elif-else หลายทาง · cases = [(input, บรรทัดที่ต้องได้)]
    "4b": dict(hint="ดูค่าที่อยู่ตรงขอบพอดี (75 และ 37) และดูการเยื้องของบรรทัดสุดท้าย",
               cases=[([x], [level, "Check the air every day"]) for x, level in
                      ((90, "Unhealthy"), (76, "Unhealthy"), (75, "Moderate"), (38, "Moderate"), (37, "Good"), (5, "Good"))]),
    "4c": dict(hint="\"น้อยกว่า 1\" ไม่รวม 1 · \"ตั้งแต่ 5\" รวม 5 · ไล่จากน้อยไปมากใช้ <",
               cases=[([x], ["Shipping: {} baht".format(fee), "Thank you"]) for x, fee in
                      ((0.5, 30), (0.99, 30), (1, 60), (4.9, 60), (5, 120), (12, 120))]),
}


def check_multi_way(path, spec):
    """ชุดฝึก if-elif-else: ผลต้องถูกทุกชุด รวมค่าตรงขอบ และใช้ if-elif-else ชุดเดียว"""
    c = Checker()
    if not must_run(c, run_file(path, spec["cases"][0][0])):
        return c
    check_io(c, path, spec["cases"], spec["hint"])
    tree = tree_of(path)
    top_ifs = [n for n in tree.body if isinstance(n, ast.If)]
    c.check(len(top_ifs) == 1 and has_elif(tree) and has_else(tree), "ใช้ if-elif-else ชุดเดียว",
            "เงื่อนไขแรก if · เงื่อนไขที่สอง elif · กรณีที่เหลือ else · อย่าแยกเป็น if หลายชุด")
    return c


def if_depth(stmts):
    """ซ้อนลึกกี่ชั้น: if เดี่ยว = 1 · if ใน if = 2 · elif อยู่ชั้นเดียวกับ if ของมัน ไม่นับเพิ่ม"""
    deepest = 0
    for s in stmts:
        if isinstance(s, ast.If):
            nxt = elif_of(s)
            own = 1 + max(if_depth(s.body), 0 if nxt is not None else if_depth(s.orelse))
            deepest = max(deepest, own, if_depth([nxt]) if nxt is not None else 0)
        else:
            for field in ("body", "orelse", "finalbody"):
                block = getattr(s, field, None)
                if isinstance(block, list):
                    deepest = max(deepest, if_depth(block))
    return deepest


def branches(node):
    """แยก if-elif-else ชุดหนึ่งเป็นรายการบล็อกของแต่ละทาง"""
    out = []
    while node is not None:
        out.append(node.body)
        nxt = elif_of(node)
        if nxt is None and node.orelse:
            out.append(node.orelse)
        node = nxt
    return out


ASK_ONLY_INSIDE = "คำถามที่สองต้องอยู่ข้างในบล็อกที่ผ่านด่านแรกเท่านั้น (ถ้าไม่ผ่าน ไม่ต้องถาม)"

LAB08_SPECS = {
    # ชุดวันที่ 25 ธ.ค. 2026 · if ซ้อน if · cases = [(input ที่ป้อน, บรรทัดที่ต้องได้)]
    # input ชุดที่ไม่ผ่านด่านแรกให้มาแค่ค่าเดียว ถ้าโปรแกรมถามต่อจะเกิด EOFError
    "8b": dict(depth=2, hint="\"ตั้งแต่ 120\" รวม 120 · \"น้อยกว่า 12\" ไม่รวม 12 · " + ASK_ONLY_INSIDE,
               cases=[([h, a], ["You can ride.", "{} price: {} baht".format(*(("Kid", 50) if a < 12 else ("Adult", 100))),
                                "Have fun!"]) for h, a in ((130, 10), (125, 15), (120, 11), (180, 12))] +
                     [([h], ["Too short to ride.", "Have fun!"]) for h in (119, 110, 119.9)]),
    "8c": dict(depth=2, both=True, hint="ขนาดอื่นที่ไม่ใช่ \"L\" ถือเป็น S · ทาง cold ต้องถามขนาดของตัวเอง · " + ASK_ONLY_INSIDE,
               cases=[([d, s], ["Price: {} baht".format({("hot", "L"): 50, ("hot", "S"): 40, ("cold", "L"): 60,
                                                          ("cold", "S"): 45}[(d, "L" if s == "L" else "S")]), "Thank you!"])
                      for d, s in (("hot", "L"), ("hot", "S"), ("cold", "L"), ("cold", "S"), ("cold", "M"))] +
                     [([d], ["Unknown drink.", "Thank you!"]) for d in ("tea", "HOT", "")]),
    "8d": dict(depth=2, inner_elif=True, hint="ตัดเกรดเรียงจากสูงไปต่ำ · ค่าตรงขอบ 80 70 60 50 ได้เกรดที่สูงกว่า · " + ASK_ONLY_INSIDE,
               cases=[([at, sc], ["Grade: " + ("A" if sc >= 80 else "B" if sc >= 70 else "C" if sc >= 60 else
                                                "D" if sc >= 50 else "F"), "End of report."])
                      for at, sc in ((90, 85), (80, 80), (95, 79.5), (85, 70), (100, 62), (88, 60), (80, 50), (99, 49), (81, 0))] +
                     [([at], ["Not allowed to take the exam.", "End of report."]) for at in (79.9, 75, 0)]),
    "8e": dict(depth=3, keep_str=True,
               hint="รหัสเทียบเป็นข้อความ \"2580\" · ด่าน 2 ต้องจริงทั้งสองอย่าง (and) · ถอนเท่ากับเงินที่มีได้ (<=) · " + ASK_ONLY_INSIDE,
               cases=[(["2580", 1500], ["Please take your cash: 1500 baht", "Balance: 3500 baht"]),
                      (["2580", 5000], ["Please take your cash: 5000 baht", "Balance: 0 baht"]),
                      (["2580", 100], ["Please take your cash: 100 baht", "Balance: 4900 baht"]),
                      (["2580", 5100], ["Not enough money."]),
                      (["2580", 250], ["Amount must be more than 0 and a multiple of 100."]),
                      (["2580", 0], ["Amount must be more than 0 and a multiple of 100."]),
                      (["2580", -100], ["Amount must be more than 0 and a multiple of 100."]),
                      (["1111"], ["Wrong PIN."]), (["0258"], ["Wrong PIN."])]),
}
for _inputs, _lines in LAB08_SPECS["8e"]["cases"]:
    _lines.append("Thank you for using our ATM.")


def check_nested(path, spec):
    """ชุดฝึก if ซ้อน if: ผลถูกทุกชุด (รวมค่าตรงขอบ และไม่ถามเกินจำเป็น) และซ้อนลึกตามที่โจทย์กำหนด"""
    c = Checker()
    if not must_run(c, run_file(path, spec["cases"][0][0])):
        return c
    check_io(c, path, spec["cases"], spec["hint"])
    tree = tree_of(path)
    depth = if_depth(tree.body)
    c.check(depth >= spec["depth"], "ใช้ if ซ้อนกัน {} ชั้น (ตอนนี้ {} ชั้น)".format(spec["depth"], depth),
            "if ตัวในต้องเยื้องลึกกว่า if ตัวนอก และอยู่ในบล็อกของมัน")
    if spec.get("both"):
        top = next((n for n in tree.body if isinstance(n, ast.If)), None)
        inner = sum(1 for b in branches(top) if all_ifs(ast.Module(body=b, type_ignores=[]))) if top else 0
        c.check(inner >= 2 and top is not None and elif_of(top) is not None,
                "ชั้นนอกเป็น if-elif-else และมี if ซ้อนอยู่ทั้งทาง hot และ cold",
                "ทาง hot มี if-else ของขนาด และทาง cold ก็มี if-else ของขนาดอีกชุด")
    if spec.get("inner_elif"):
        top = next((n for n in tree.body if isinstance(n, ast.If)), None)
        nested = [n for b in (branches(top) if top else []) for s in b for n in all_ifs(s) if isinstance(s, ast.If)]
        c.check(any(elif_of(n) is not None for n in nested), "if ตัวในเป็น if-elif-else",
                "ตัดเกรด 5 ทางใช้ if, elif, elif, elif, else ชุดเดียว")
    if spec.get("keep_str"):
        pin_values = [n.value for n in ast.walk(tree) if isinstance(n, ast.Assign)
                      and any(isinstance(t, ast.Name) and t.id == "pin" for t in n.targets)]
        c.check(bool(pin_values) and all(isinstance(v, ast.Call) and getattr(v.func, "id", "") == "input" for v in pin_values),
                "รหัสยังรับเป็นข้อความ pin = input(...) (ไม่แปลงเป็นตัวเลข)",
                "รหัสอย่าง 0258 ถ้าแปลงเป็น int จะเหลือ 258 จึงต้องเทียบเป็นข้อความ")
    return c


def lab08f(path):
    """ค่าจอดรถ: ฟังก์ชันที่มีด่านกันข้อมูลผิด + if ซ้อน 3 ชั้น + เพดานค่าจอด"""
    c = Checker()
    run = run_file(path)
    if not must_run(c, run):
        return c

    def fee(h, s, m):
        if h < 1:
            return "invalid"
        f = (0 if h <= 3 else (h - 3) * 10) if m else ((0 if h <= 2 else (h - 2) * 20) if s >= 500 else h * 20)
        return min(f, 200)

    check_calls(c, run.ns, "parking_fee",
                [((h, s, m), fee(h, s, m)) for h, s, m in
                 ((2, 0, True), (3, 0, True), (4, 0, True), (5, 0, True), (30, 0, True), (23, 999, True),
                  (2, 500, False), (3, 500, False), (4, 800, False), (12, 500, False), (13, 500, False),
                  (1, 499, False), (4, 300, False), (10, 0, False), (15, 0, False),
                  (0, 0, True), (0, 900, False), (-2, 0, False))],
                "สมาชิกไม่สนยอดซื้อ · \"ตั้งแต่ 500\" รวม 500 · คิดเฉพาะชั่วโมงที่เกินช่วงฟรี · เพดาน 200 ใช้กับทุกกรณี")
    func = find_func(tree_of(path), "parking_fee")
    depth = if_depth(func.body) if func else 0
    c.check(depth >= 3, "ใช้ if ซ้อนกัน 3 ชั้น (ตอนนี้ {} ชั้น)".format(depth),
            "ทางไม่ใช่สมาชิก → เช็กยอดซื้อ → ข้างในเช็กชั่วโมงอีกชั้น")
    return c


def bool_ops(node, kind):
    """จำนวนครั้งที่ใช้ and (ast.And) หรือ or (ast.Or)"""
    return sum(1 for n in ast.walk(node) if isinstance(n, ast.BoolOp) and isinstance(n.op, kind)) if node is not None else 0


def check_full_sides(c, tree):
    """จับกับดัก day == "sat" or "sun" (ขึ้นเฉพาะตอนที่เจอ)"""
    for n in ast.walk(tree):
        if isinstance(n, ast.BoolOp) and any(isinstance(v, ast.Constant) and isinstance(v.value, (str, int, float))
                                             and not isinstance(v.value, bool) for v in n.values):
            c.fail("แต่ละข้างของ and / or เป็นคำถามเต็ม (บรรทัด {})".format(n.lineno),
                   "มีข้างที่เป็นค่าเฉย ๆ ซึ่ง Python ถือว่าจริงเสมอ ต้องมีทั้งตัวแปร เครื่องหมาย และค่า")
            return


NO_NEST = "รวมคำถามไว้ในเงื่อนไขเดียว ไม่ใช้ if ซ้อน if"


def ticket_07e(age, student, day):
    if age < 12 or age >= 60:
        return 80
    if student == "yes" and day == "wed":
        return 100
    return 200 if day in ("sat", "sun") else 160


LAB07_SPECS = {
    # ชุดวันที่ 27 ธ.ค. 2026 · and / or · cases = [(input ที่ป้อน, บรรทัดที่ต้องได้)] · ops = ตัวเชื่อมที่ต้องใช้ · ifs = จำนวน if ชุดนอก
    "7b": dict(ops=(ast.And,), ifs=1, hint="ต้องผ่านทั้งสองข้อ · \"ตั้งแต่ 17\" รวม 17 และ \"ตั้งแต่ 45\" รวม 45",
               cases=[([a, w], ["You can donate." if a >= 17 and w >= 45 else "Not today.", "Thank you."])
                      for a, w in ((20, 60), (17, 45), (20, 40), (15, 60), (16, 45), (17, 44.9), (12, 30))]),
    "7c": dict(ops=(ast.Or,), ifs=1, hint="ผ่านข้อเดียวก็ส่งฟรี · \"ตั้งแต่ 500\" รวม 500 · ยอดรวม = ค่าอาหาร + ค่าส่ง",
               cases=[([f, m], ["Delivery: {} baht".format(d), "Total: {} baht".format(f + d)])
                      for f, m, d in ((600, "no", 0), (200, "yes", 0), (200, "no", 40), (500, "no", 0),
                                      (499, "no", 40), (499, "yes", 0), (900, "yes", 0))]),
    "7d": dict(ops=(ast.And, ast.Or), ifs=2, hint="ลองแทนค่าน้อยมาก ตรงกลาง มากมาก แล้วดูว่าควรผ่านไหม · ค่าขอบ 24 28 6.5 7.5 ถือว่ายังดี",
               cases=[([t, p], ["Temperature OK" if 24 <= t <= 28 else "Check the heater!",
                                "pH OK" if 6.5 <= p <= 7.5 else "Change the water!"])
                      for t, p in ((26, 7), (30, 7), (26, 8), (20, 6), (24, 6.5), (28, 7.5), (23.9, 7.6), (28.1, 6.4))]),
    "7e": dict(ops=(ast.And, ast.Or), ifs=1, chain=True,
               hint="คน 1 คนต้องผ่านกี่ข้อ · ตรวจตามลำดับในตาราง · ต่ำกว่า 12 ไม่รวม 12 · ตั้งแต่ 60 รวม 60",
               cases=[([a, st, d], ["Ticket: {} baht".format(ticket_07e(a, st, d)), "Enjoy the movie!"])
                      for a, st, d in ((8, "yes", "sat"), (20, "yes", "wed"), (20, "yes", "sun"), (30, "no", "mon"),
                                       (11, "yes", "wed"), (12, "no", "tue"), (59, "no", "fri"), (60, "no", "sun"),
                                       (30, "no", "wed"), (20, "yes", "thu"), (30, "no", "sat"))]),
}


def check_and_or(path, spec):
    """ชุดฝึก and / or: ผลถูกทุกชุด (รวมค่าตรงขอบ) ใช้ตัวเชื่อมตามที่โจทย์กำหนด และไม่ซ้อน if"""
    c = Checker()
    if not must_run(c, run_file(path, spec["cases"][0][0])):
        return c
    check_io(c, path, spec["cases"], spec["hint"])
    tree = tree_of(path)
    for kind in spec["ops"]:
        word = "and" if kind is ast.And else "or"
        c.check(bool_ops(tree, kind) >= 1, "ใช้ {} ในเงื่อนไข".format(word),
                "เขียนสองคำถามเต็มแล้วเชื่อมกัน (แบบย่อ a <= x <= b ก็ถูก แต่ข้อนี้ขอให้ฝึกเขียนแบบเต็ม)")
    top_ifs = [n for n in tree.body if isinstance(n, ast.If)]
    if spec.get("chain"):
        c.check(len(top_ifs) == 1 and has_elif(tree) and has_else(tree) and not has_nested_if(tree), "ใช้ if-elif-else ชุดเดียว",
                "ตรวจตามลำดับในตาราง เข้าข้อไหนแล้วจบ · " + NO_NEST)
    else:
        c.check(len(top_ifs) == spec["ifs"] and all(n.orelse for n in top_ifs) and not has_nested_if(tree) and not has_elif(tree),
                "ใช้ if-else {} ชุด ไม่ซ้อนกัน".format(spec["ifs"]), NO_NEST)
    check_full_sides(c, tree)
    return c


def lab07f(path):
    """ยืมโน้ตบุ๊ก: and + or + not ในเงื่อนไขเดียว วัดเรื่องวงเล็บ"""
    c = Checker()
    run = run_file(path)
    if not must_run(c, run):
        return c
    check_calls(c, run.ns, "can_borrow",
                [((r, card, fine), r != "guest" and card and not fine)
                 for card, fine in ((True, False), (False, False), (True, True), (False, True))
                 for r in ("student", "staff", "guest")],
                "Python ทำ and ก่อน or · ส่วนไหนต้องคิดให้เสร็จก่อนให้ใส่วงเล็บ · ข้อ 3 คือ \"ไม่\" ค้างค่าปรับ")
    tree = tree_of(path)
    func = find_func(tree, "can_borrow")
    c.check(bool_ops(func, ast.And) >= 1 and bool_ops(func, ast.Or) >= 1, "can_borrow ใช้ทั้ง and และ or",
            "ข้อ 1 ผ่านอย่างใดอย่างหนึ่งก็พอ แต่ทั้ง 3 ข้อต้องครบ")
    check_full_sides(c, tree)
    return c


def lab07g(path):
    """ทุนการศึกษา: (and) or (and) แล้ว and not + ใช้ฟังก์ชันซ้ำ"""
    c = Checker()
    run = run_file(path)
    if not must_run(c, run):
        return c

    def apply_ok(g, i, ath, pen):
        return ((g >= 3.5 and i <= 30000) or (ath and g >= 2.5)) and not pen

    def money(g, i, ath, pen):
        if g < 0 or g > 4:
            return "invalid"
        return 0 if not apply_ok(g, i, ath, pen) else 20000 if g >= 3.75 or i <= 10000 else 10000

    check_calls(c, run.ns, "can_apply",
                [(a, apply_ok(*a)) for a in
                 ((3.6, 25000, False, False), (3.5, 30000, False, False), (3.49, 30000, False, False), (3.5, 30001, False, False),
                  (2.8, 90000, True, False), (2.5, 90000, True, False), (2.49, 5000, True, False), (2.8, 5000, False, False),
                  (3.6, 25000, False, True), (2.8, 90000, True, True), (3.9, 5000, True, True))],
                "สองแบบเชื่อมกันด้วยอะไร · \"ต้องไม่เคยถูกลงโทษ\" ใช้กับทั้งสองแบบ จึงต้องมีวงเล็บครอบสองแบบไว้ก่อน")
    check_calls(c, run.ns, "scholarship",
                [(a, money(*a)) for a in
                 ((3.8, 25000, False, False), (3.75, 30000, False, False), (3.74, 25000, False, False), (3.6, 10000, False, False),
                  (3.6, 10001, False, False), (2.8, 90000, True, False), (2.6, 8000, True, False), (3.9, 50000, False, False),
                  (3.9, 5000, True, True), (2, 5000, False, False), (4, 5000, False, False),
                  (4.5, 5000, True, False), (-1, 5000, True, False))],
                "ตรวจตามลำดับในตาราง: เกรดผิด → สมัครไม่ได้ → ได้เต็ม → ที่เหลือ")
    tree = tree_of(path)
    func = find_func(tree, "can_apply")
    c.check(bool_ops(func, ast.And) >= 1 and bool_ops(func, ast.Or) >= 1, "can_apply ใช้ทั้ง and และ or",
            "ภายในแต่ละแบบต้องครบทุกข้อ แต่เข้าแบบเดียวก็พอ")
    c.check(lambda: "can_apply" in called_names(find_func(tree, "scholarship")), "scholarship เรียกใช้ can_apply",
            "ส่งค่าทั้ง 4 ตัวต่อไปให้ can_apply ตามลำดับเดิม")
    check_full_sides(c, tree)
    return c


def lab03(path):
    c = Checker()
    if not must_run(c, run_file(path, [4, 11])):
        return c
    even, odd = "Your number is even.", "Your number is odd."
    child, adult = "Ticket: 50 baht", "Ticket: 100 baht"
    check_io(c, path, [([4, 11], [even, child]), ([7, 12], [odd, adult]), ([0, 40], [even, adult]), ([-3, 5], [odd, child])],
             "เลขคู่คือเลขที่หาร 2 แล้วเหลือเศษเท่าไหร่ · ต่ำกว่า 12 รวม 12 หรือไม่")
    tree = tree_of(path)
    c.check(sum(1 for n in all_ifs(tree) if n.orelse) >= 2, "ใช้ if-else ทั้งส่วน A และส่วน B",
            "สองทางเลือกที่ต้องเกิดขึ้นทางใดทางหนึ่งเสมอ ใช้ if-else")
    return c


def lab04(path):
    c = Checker()
    if not must_run(c, run_file(path, [80])):
        return c
    nice = "Have a nice day"
    check_io(c, path, [([n], [color, nice]) for n, color in
                       ((80, "Green"), (21, "Green"), (20, "Yellow"), (11, "Yellow"), (10, "Red"), (0, "Red"))],
             "ดูค่าที่อยู่ตรงขอบพอดี และดูการเยื้องของบรรทัดสุดท้าย")
    tree = tree_of(path)
    c.check(has_elif(tree) and has_else(tree), "ใช้ if-elif-else", "เงื่อนไขที่สองขึ้นต้นด้วย elif และกรณีที่เหลือใช้ else")
    return c


def lab05(path):
    c = Checker()
    run = run_file(path, [28])
    if not must_run(c, run):
        return c
    check_answers(c, run.ns, tree_of(path), {"lines_38": 2, "lines_15": 1, "lines_28": 1},
                  "โค้ดเดิมมี if กี่ชุด และ else เป็นคู่ของ if ตัวไหน")
    check_io(c, path, [([38], ["hot"]), ([35], ["hot"]), ([28], ["nice"]), ([20], ["nice"]), ([15], ["cold"])],
             "ทำอย่างไรให้เงื่อนไขทั้งสามอยู่ในชุดเดียวกัน")
    return c


# --------------------------------------------------------------------------
# LAB 06–10 · 🟡 กลาง
# --------------------------------------------------------------------------
def lab06(path):
    c = Checker()
    run = run_file(path)
    if not must_run(c, run):
        return c
    check_answers(c, run.ns, tree_of(path), {"grade_95_before": "D", "grade_40_before": "F"},
                  "ไล่โค้ดเดิมจากบนลงล่าง หยุดที่เงื่อนไขแรกที่เป็นจริง",
                  compare=lambda got, exp: isinstance(got, str) and got.strip().upper() == exp)
    check_calls(c, run.ns, "grade",
                [((s,), g) for s, g in ((95, "A"), (80, "A"), (79.5, "B"), (70, "B"), (69, "C"), (60, "C"), (59, "D"),
                                        (50, "D"), (49, "F"), (0, "F"), (100, "A"), (-1, "invalid"), (101, "invalid"))],
                "เงื่อนไขไหนควรถูกตรวจก่อน")
    return c


def lab07(path):
    c = Checker()
    run = run_file(path)
    if not must_run(c, run):
        return c
    check_answers(c, run.ns, tree_of(path),
                  {"c1": "always", "c2": "sometimes", "c3": "never", "c4": "always", "c5": "sometimes"},
                  "แทนค่าน้อยมาก ๆ ตรงกลาง และมากมาก ๆ · and ต้องจริงทั้งคู่ or จริงข้างเดียวก็พอ",
                  compare=lambda got, exp: isinstance(got, str) and got.strip().lower() == exp)
    check_calls(c, run.ns, "is_working_age", [((17,), False), ((18,), True), ((40,), True), ((60,), True), ((61,), False)],
                "ต้องผ่านขอบล่างและขอบบนพร้อมกัน")
    check_calls(c, run.ns, "should_picnic", [((22, "sunny"), True), ((22, "rainy"), False), ((20, "sunny"), False),
                                             ((10, "rainy"), False)], "ต้องจริงทั้งสองอย่าง")
    check_calls(c, run.ns, "ticket_price", [((5, False), 0), ((6, False), 100), ((60, False), 0), ((65, True), 0),
                                            ((20, True), 50), ((22, True), 50), ((23, True), 100), ((30, False), 100),
                                            ((4, True), 0)], "กรณีฟรีต้องตรวจก่อนกรณีนักเรียน")
    return c


def lab08(path):
    c = Checker()
    run = run_file(path)
    if not must_run(c, run):
        return c
    tree = tree_of(path)
    check_calls(c, run.ns, "battery_light",
                [((80, False), "Green"), ((80, True), "Green"), ((20, True), "Yellow"), ((11, False), "Yellow"),
                 ((10, True), "Red"), ((10, False), "Blinking red"), ((0, False), "Blinking red")],
                "low_power_mode มีผลเฉพาะตอนแบตเตอรี่ 10 ลงไป")
    c.check(has_nested_if(find_func(tree, "battery_light")), "battery_light ใช้ if ซ้อน if",
            "ในบล็อก else ให้มี if-else อีกชุดที่เยื้องลึกกว่า")
    check_calls(c, run.ns, "go_out",
                [((True, True), "take umbrella"), ((True, False), "wear raincoat"),
                 ((False, True), "enjoy sunny day"), ((False, False), "enjoy sunny day")],
                "ผลต้องเหมือนโค้ดเดิมทุกกรณี")
    go = find_func(tree, "go_out")
    c.check(lambda: bool(all_ifs(go)) and not has_nested_if(go), "go_out เหลือชั้นเดียว ไม่มี if ซ้อน",
            "ฝนตก และมีร่ม รวมเป็นเงื่อนไขเดียวได้ด้วย and")
    return c


def lab09(path):
    c = Checker()
    run = run_file(path)
    if not must_run(c, run):
        return c
    tree = tree_of(path)
    check_calls(c, run.ns, "is_even", [((4,), True), ((7,), False), ((0,), True)])
    check_calls(c, run.ns, "is_weekend", [(("sat",), True), (("sun",), True), (("mon",), False)],
                "ต้องเขียน day == ให้ครบทั้งสองข้างของ or")
    check_calls(c, run.ns, "is_passed", [((50, True), True), ((80, False), False), ((49, True), False), ((10, False), False)])
    check_calls(c, run.ns, "can_enter", [((18, False), True), ((30, True), False), ((17, False), False), ((10, True), False)])
    check_calls(c, run.ns, "outside_range", [((9,), True), ((10,), False), ((15,), False), ((20,), False), ((21,), True)])
    c.check(not has_node(tree, ast.If) and not has_node(tree, ast.IfExp), "ไม่มี if ในไฟล์",
            "การเปรียบเทียบให้ True/False อยู่แล้ว ส่งกลับด้วย return ได้เลย")

    def no_bool_compare():
        for n in ast.walk(tree):
            if isinstance(n, ast.Compare) and any(isinstance(s, ast.Constant) and isinstance(s.value, bool)
                                                  for s in [n.left] + n.comparators):
                return False
        return True
    c.check(no_bool_compare, "ไม่เทียบกับ True / False ตรง ๆ", "ตัวแปรที่เป็น bool ใช้เป็นเงื่อนไขได้เลย ถ้าต้องการกลับค่าใช้ not")
    rng = find_func(tree, "outside_range")
    c.check(lambda: not any(isinstance(n, ast.Not) for n in ast.walk(rng)), "outside_range ไม่ใช้ not",
            "อยู่นอกช่วง 10–20 แปลว่าอยู่ทางไหนของ 10 หรืออยู่ทางไหนของ 20")
    return c


def lab10(path):
    c = Checker()
    if not must_run(c, run_file(path, [25, "C"])):
        return c
    err = ["Error: unknown unit"]
    check_io(c, path, [([25, "C"], ["25.0 C = 77.0 F"]), ([77, "F"], ["77.0 F = 25.0 C"]),
                       ([100, "c"], ["100.0 C = 212.0 F"]), ([-40, "f"], ["-40.0 F = -40.0 C"]),
                       ([36.6, "C"], ["36.6 C = 97.9 F"]), ([25, "K"], err), ([25, ""], err)],
             "เช็กตัวใหญ่และตัวเล็กให้ครบทั้งสองข้างของ or")
    tree = tree_of(path)
    c.check(has_elif(tree) and has_else(tree), "ใช้ if-elif-else", "3 ทาง: C · F · อื่น ๆ")
    return c


# --------------------------------------------------------------------------
# LAB 11–15 · 🔴 ยาก
# --------------------------------------------------------------------------
def lab11(path):
    c = Checker()
    run = run_file(path)
    if must_run(c, run):
        check_letters(c, run, tree_of(path),
                      {"q1": "C", "q2": "ACD", "q3": "B", "q4": "C", "q5": "BC", "q6": "B", "q7": 80, "q8": 119},
                      "เขียน True/False กำกับทุกเงื่อนไข แล้วดูว่า else เยื้องตรงกับ if ตัวไหน")
    return c


def lab12(path):
    c = Checker()
    run = run_file(path, [8, "/", 2])
    if not must_run(c, run):
        return c
    zero, unknown = "cannot divide by zero", "unknown operator"
    check_calls(c, run.ns, "calculate", [((8, "+", 2), 10), ((8, "-", 2), 6), ((8, "*", 2), 16), ((8, "/", 2), 4.0),
                                         ((0, "/", 5), 0.0), ((8, "/", 0), zero), ((8, "*", 0), 0),
                                         ((8, "?", 2), unknown), ((8, "%", 0), unknown)],
                "b เป็น 0 มีปัญหาเฉพาะตอนหาร")
    check_io(c, path, [([8, "/", 2], ["4.0"]), ([1.5, "+", 2], ["3.5"]), ([8, "/", 0], [zero]), ([8, "?", 2], [unknown])],
             "ท้ายไฟล์รับ 3 ค่าตามลำดับ a, op, b แล้ว print(calculate(a, op, b))")
    return c


def lab13(path):
    c = Checker()
    run = run_file(path)
    if not must_run(c, run, "มี SyntaxError 2 จุด แก้จุดแรกแล้วรันใหม่จะเห็นจุดที่สอง"):
        return c
    ns = run.ns
    for name, cases, hint in (
            ("is_zero", [((0,), True), ((3,), False)], "เทียบเท่ากันใช้เครื่องหมายอะไร"),
            ("shipping", [((500,), 0), ((499,), 40)], "ครบ 500 พอดีส่งฟรี"),
            ("shirt_size", [((175,), "L"), ((170,), "L"), ((155,), "M"), ((150,), "M"), ((140,), "S")],
             "175 ผ่านเงื่อนไขไหนก่อน"),
            ("is_vowel", [(("a",), True), (("e",), True), (("u",), True), (("b",), False)],
             "\"e\" เฉย ๆ เป็นข้อความไม่ว่าง ถือว่าจริงหรือเท็จ"),
            ("discount", [((1500,), 10), ((1000,), 5), ((800,), 5), ((500,), 0), ((300,), 0)],
             "1500 ผ่านทั้งสองเงื่อนไข ค่า rate สุดท้ายคืออะไร"),
            ("can_drive", [((20, False), False), ((20, True), True), ((15, True), False), ((15, False), False)],
             "ต้องครบทั้งสองอย่าง หรืออย่างใดอย่างหนึ่ง"),
            ("water_state", [((0,), "ice"), ((-5,), "ice"), ((50,), "water"), ((100,), "steam")], "ดูที่ 0 องศาพอดี")):
        check_calls(c, ns, name, cases, hint)
    return c


def lab14(path):
    c = Checker()
    run = run_file(path)
    if not must_run(c, run):
        return c
    check_calls(c, run.ns, "electric_bill", [((0,), 0), ((50,), 150), ((51,), 154), ((60,), 190), ((150,), 550),
                                             ((151,), 555), ((200,), 800), ((-5,), "invalid")],
                "คิดขั้นที่เต็มแล้วให้ครบก่อน แล้วบวกเฉพาะหน่วยที่เกิน")
    check_calls(c, run.ns, "final_bill", [((200, True), 720.0), ((200, False), 760.0), ((60, True), 190), ((60, False), 190),
                                          ((151, True), 499.5), ((-5, True), "invalid"), ((-5, False), "invalid")],
                "ใช้ค่าไฟก่อนลดตัดสินว่าเกิน 500 หรือไม่ · ตรวจ \"invalid\" ก่อนเทียบกับตัวเลข")
    c.check(lambda: "electric_bill" in called_names(find_func(tree_of(path), "final_bill")),
            "final_bill เรียกใช้ electric_bill", "เก็บผลของ electric_bill(units) ไว้ในตัวแปรก่อน")
    return c


ODD_ANSWER = "zzz"          # คำตอบมั่วที่ไม่มีเกมไหนรู้จัก
MAX_QUESTIONS, MAX_RUNS = 8, 600


def game_options(tree):
    """คำตอบที่เกมรู้จัก = ข้อความที่ถูกนำไปเปรียบเทียบในโค้ด"""
    found = []
    for n in ast.walk(tree):
        if isinstance(n, ast.Compare):
            for side in [n.left] + list(n.comparators):
                for k in ast.walk(side):
                    if isinstance(k, ast.Constant) and isinstance(k.value, str) and k.value not in found:
                        found.append(k.value)
    return found


def play_all(path, options):
    """ลองเล่นทุกเส้นทาง คืน [(คำตอบที่พิมพ์, Run)] และบอกว่าเส้นทางมากเกินไปไหม"""
    finished, queue, runs = [], [()], 0
    while queue:
        answers = queue.pop(0)
        if runs >= MAX_RUNS:
            return finished, True
        runs += 1
        run = run_file(path, answers)
        if isinstance(run.error, EOFError):            # เกมยังถามต่อ
            if len(answers) >= MAX_QUESTIONS:
                return finished, True
            queue.extend(answers + (o,) for o in options + [ODD_ANSWER])
        else:
            finished.append((answers, run))
    return finished, False


def lab15(path):
    c = Checker()
    tree = tree_of(path)
    if tree is None:
        must_run(c, run_file(path))
        return c
    options = game_options(tree)
    if not c.check(bool(options), "เกมเทียบคำตอบของผู้เล่นกับข้อความในโค้ด", "เช่น if choice == \"left\":"):
        return c
    paths, too_many = play_all(path, options)
    if too_many:
        c.fail("เกมมีเส้นทางมากหรือยาวเกินไปจนตรวจไม่หมด",
               "ลดเหลือไม่เกิน {} คำถามต่อเส้นทาง และเช็กว่าไม่มีการถามวนไม่รู้จบ".format(MAX_QUESTIONS))
        return c

    def show(answers):
        return " → ".join(a if a != ODD_ANSWER else "(พิมพ์มั่ว)" for a in answers) or "(ไม่มีคำถาม)"

    crashed = [(a, r) for a, r in paths if r.error is not None]
    c.check(not crashed, "เล่นครบทุกเส้นทางแล้วไม่พัง ({} เส้นทาง)".format(len(paths)),
            "พังเมื่อตอบ {} → {}".format(show(crashed[0][0]), describe_error(crashed[0][1].error)) if crashed else "")
    ok_paths = [(a, r) for a, r in paths if r.error is None]
    c.check(any(len(a) >= 2 for a, _ in ok_paths), "มีเส้นทางที่ถามผู้เล่นอย่างน้อย 2 ครั้ง",
            "ใส่ input() อีกครั้งไว้ในบล็อกของคำตอบแรก")
    c.check(bool(all_ifs(tree)) and has_elif(tree) and has_else(tree), "ใช้ if, elif, else ครบ")
    c.check(has_nested_if(tree), "มี if ซ้อน if", "คำถามที่สองและ if ของมันอยู่ข้างในบล็อกของคำตอบแรก")

    endings, bad = set(), None
    for a, r in ok_paths:
        mine = [ln.strip() for ln in r.lines if ln.strip().startswith("ENDING:")]
        endings.update(mine)
        if len(mine) != 1 and bad is None:
            bad = (a, len(mine))
    c.check(bad is None, "ทุกเส้นทางมีบรรทัด ENDING: พอดี 1 บรรทัด",
            "เมื่อตอบ {} ได้ ENDING: {} บรรทัด · ถ้าเป็นคำตอบมั่ว ให้รับมือด้วย else".format(show(bad[0]), bad[1]) if bad else "")
    c.check(len(endings) >= 4, "มีตอนจบไม่ซ้ำกันอย่างน้อย 4 แบบ (ตอนนี้ {})".format(len(endings)))
    last = {r.lines[-1].strip() if r.lines else "" for _, r in ok_paths}
    c.check(len(last) == 1 and not any(ln.startswith("ENDING:") or not ln for ln in last),
            "บรรทัดสุดท้ายเหมือนกันทุกเส้นทาง", "พิมพ์ปิดท้ายนอก if ทั้งหมด โดยไม่เยื้อง")
    return c


# --------------------------------------------------------------------------
EASY, MID, HARD = "🟢", "🟡", "🔴"
LABS = {
    1: (EASY, "if ทำหรือข้าม ทายผล", "lab01_predict_if.py", lab01),
    2: (EASY, "ค่าปรับกระเป๋า if ทางเดียว", "lab02_luggage_fee.py", lab02),
    3: (EASY, "คู่คี่และราคาตั๋ว if-else", "lab03_even_ticket.py", lab03),
    4: (EASY, "ไฟแบตเตอรี่ if-elif-else", "lab04_battery_light.py", lab04),
    5: (EASY, "if แยกกัน กับ elif", "lab05_one_answer_only.py", lab05),
    6: (MID, "ตัดเกรด ลำดับเงื่อนไข", "lab06_grade_order.py", lab06),
    7: (MID, "รวมเงื่อนไขด้วย and / or", "lab07_and_or_trap.py", lab07),
    8: (MID, "if ซ้อน if และการคลี่ออก", "lab08_nested_if.py", lab08),
    9: (MID, "ย่อเงื่อนไขให้สั้น", "lab09_simplify.py", lab09),
    10: (MID, "แปลงอุณหภูมิ C / F", "lab10_temperature_menu.py", lab10),
    11: (HARD, "ไล่โค้ด แนวข้อสอบ", "lab11_trace_quiz.py", lab11),
    12: (HARD, "เครื่องคิดเลขที่ไม่พัง", "lab12_calculator.py", lab12),
    13: (HARD, "ล่าบั๊กเงื่อนไข 7 ตัว", "lab13_debug_hunt.py", lab13),
    14: (HARD, "ค่าไฟขั้นบันได", "lab14_electric_tiers.py", lab14),
    15: (HARD, "เกมผจญภัย", "lab15_adventure_game.py", lab15),
}


# ชุดฝึกเพิ่มเติม (ไม่นับใน all) อยู่ในโฟลเดอร์ย่อยตามวันที่
EXTRA = {
    # ชุดวันที่ 19 ธ.ค. 2026 อยู่ในโฟลเดอร์ labs/lab_19_12_2026/ (if ทางเดียว ต่อจาก LAB 02)
    "2b": (EASY, "if ทางเดียว ชุดเพิ่มเติม 1 ค่าส่งของออนไลน์", "lab_19_12_2026/lab02b_shipping_fee.py",
           lambda path: check_one_way(path, LAB02_SPECS["2b"])),
    "2c": (EASY, "if ทางเดียว ชุดเพิ่มเติม 2 จอดรถเกินเวลา", "lab_19_12_2026/lab02c_parking_fine.py",
           lambda path: check_one_way(path, LAB02_SPECS["2c"])),
    "2d": (EASY, "if ทางเดียว ชุดเพิ่มเติม 3 ส่วนลดสมาชิก", "lab_19_12_2026/lab02d_member_discount.py",
           lambda path: check_one_way(path, LAB02_SPECS["2d"])),
    "2e": (EASY, "if ทางเดียว ชุดเพิ่มเติม 4 วัดไข้ก่อนเข้าคลินิก", "lab_19_12_2026/lab02e_fever_check.py",
           lambda path: check_one_way(path, LAB02_SPECS["2e"])),
    "2f": (EASY, "if ทางเดียว ชุดเพิ่มเติม 5 ค่าน้ำขั้นต่ำ", "lab_19_12_2026/lab02f_water_bill.py",
           lambda path: check_one_way(path, LAB02_SPECS["2f"])),
    # ชุดวันที่ 21 ธ.ค. 2026 อยู่ในโฟลเดอร์ labs/lab_21_12_2026/ (ต่อจาก LAB 02, 03, 04)
    "2g": (EASY, "if ทางเดียว ชุดเพิ่มเติม 6 ใส่รหัส ATM", "lab_21_12_2026/lab02g_atm_pin.py",
           lambda path: check_one_way(path, LAB02_SPECS["2g"])),
    "3b": (EASY, "if-else ชุดเพิ่มเติม 1 หาร 5 ลงตัว และตั๋วสวนสัตว์", "lab_21_12_2026/lab03b_zoo_ticket.py",
           lambda path: check_two_way(path, LAB03_SPECS["3b"])),
    "3c": (EASY, "if-else ชุดเพิ่มเติม 2 เลขลงท้ายด้วย 0 และผลสอบ", "lab_21_12_2026/lab03c_round_pass.py",
           lambda path: check_two_way(path, LAB03_SPECS["3c"])),
    "4b": (EASY, "if-elif-else ชุดเพิ่มเติม 1 ค่าฝุ่น PM2.5", "lab_21_12_2026/lab04b_air_quality.py",
           lambda path: check_multi_way(path, LAB04_SPECS["4b"])),
    "4c": (EASY, "if-elif-else ชุดเพิ่มเติม 2 ค่าส่งพัสดุตามน้ำหนัก", "lab_21_12_2026/lab04c_parcel_rate.py",
           lambda path: check_multi_way(path, LAB04_SPECS["4c"])),
    # ชุดวันที่ 25 ธ.ค. 2026 อยู่ในโฟลเดอร์ labs/lab_25_12_2026/ (if ซ้อน if ต่อจาก LAB 08 ไล่ง่าย → ยาก)
    "8b": (EASY, "if ซ้อน if ⭐ เครื่องเล่นรถไฟเหาะ", "lab_25_12_2026/lab08b_ride_height.py",
           lambda path: check_nested(path, LAB08_SPECS["8b"])),
    "8c": (EASY, "if ซ้อน if ⭐⭐ ตู้กดเครื่องดื่ม", "lab_25_12_2026/lab08c_drink_menu.py",
           lambda path: check_nested(path, LAB08_SPECS["8c"])),
    "8d": (MID, "if ซ้อน if ⭐⭐⭐ สิทธิ์สอบและเกรด", "lab_25_12_2026/lab08d_exam_grade.py",
           lambda path: check_nested(path, LAB08_SPECS["8d"])),
    "8e": (MID, "if ซ้อน if ⭐⭐⭐⭐ ถอนเงินตู้ ATM", "lab_25_12_2026/lab08e_atm_withdraw.py",
           lambda path: check_nested(path, LAB08_SPECS["8e"])),
    "8f": (HARD, "if ซ้อน if ⭐⭐⭐⭐⭐ ค่าจอดรถห้าง", "lab_25_12_2026/lab08f_parking_fee.py", lab08f),
    # ชุดวันที่ 27 ธ.ค. 2026 อยู่ในโฟลเดอร์ labs/lab_27_12_2026/ (and / or ต่อจาก LAB 07 ไล่ง่าย → ยาก)
    "7b": (EASY, "and / or ⭐ บริจาคเลือด", "lab_27_12_2026/lab07b_blood_donor.py",
           lambda path: check_and_or(path, LAB07_SPECS["7b"])),
    "7c": (EASY, "and / or ⭐⭐ ส่งฟรีไหม", "lab_27_12_2026/lab07c_free_delivery.py",
           lambda path: check_and_or(path, LAB07_SPECS["7c"])),
    "7d": (MID, "and / or ⭐⭐⭐ ตู้ปลา ในช่วงหรือนอกช่วง", "lab_27_12_2026/lab07d_fish_tank.py",
           lambda path: check_and_or(path, LAB07_SPECS["7d"])),
    "7e": (MID, "and / or ⭐⭐⭐⭐ ตั๋วหนัง", "lab_27_12_2026/lab07e_movie_ticket.py",
           lambda path: check_and_or(path, LAB07_SPECS["7e"])),
    "7f": (HARD, "and / or ⭐⭐⭐⭐⭐ ยืมโน้ตบุ๊กห้องสมุด", "lab_27_12_2026/lab07f_borrow_laptop.py", lab07f),
    "7g": (HARD, "and / or ⭐⭐⭐⭐⭐⭐ ทุนการศึกษา", "lab_27_12_2026/lab07g_scholarship.py", lab07g),
}


# --------------------------------------------------------------------------
# LAB รวม บท 01 + 02 · โฟลเดอร์ labs/review_01_02/ · รหัส r01–r10
# ทุกข้อ: รับค่าเก็บในตัวแปร → เรียกฟังก์ชันพร้อมส่งค่า → ในฟังก์ชันตัดสินด้วย if → return → ส่วนหลัก print
# --------------------------------------------------------------------------
def module_calls(tree, name):
    """จำนวนครั้งที่เรียก name ในส่วนหลัก (นอกฟังก์ชันทุกตัว)"""
    count = 0
    for stmt in tree.body:
        if not isinstance(stmt, ast.FunctionDef):
            count += sum(1 for n in ast.walk(stmt) if isinstance(n, ast.Call) and getattr(n.func, "id", "") == name)
    return count


def if_shape(func, kind):
    """kind: one = มี if ที่ไม่มี else · else = มี if-else · elif = มี if-elif-else"""
    ifs = all_ifs(func)
    if kind == "one":
        return any(not n.orelse for n in ifs)
    if kind == "else":
        return any(n.orelse for n in ifs)
    return has_elif(func) and has_else(func)


SHAPE_TEXT = {"one": "if ทางเดียว (ไม่มี else)", "else": "if-else", "elif": "if-elif-else"}


def check_review(path, spec):
    """ตรวจ LAB รวม: ผลจากการรันจริง + ผลของฟังก์ชัน + โครงสร้าง (ฟังก์ชัน พารามิเตอร์ if and/or การเรียกใช้)"""
    c = Checker()
    if not must_run(c, run_file(path, spec["cases"][0][0])):
        return c
    check_io(c, path, spec["cases"], spec["hint"])
    run = run_file(path, spec["cases"][0][0])
    for name, cases in spec["calls"].items():
        check_calls(c, run.ns, name, cases, spec.get("call_hint", ""))
    tree = tree_of(path)
    for name, (params, shape) in spec["funcs"].items():
        f = find_func(tree, name)
        if f is None:
            c.fail("มีฟังก์ชัน {}()".format(name), "ตั้งชื่อฟังก์ชันให้ตรงกับโจทย์ทุกตัวอักษร")
            continue
        got = len(f.args.args)
        c.check(got == params, "{}() รับพารามิเตอร์ {} ตัว".format(name, params),
                "ตอนนี้รับ {} ตัว · ค่าที่ฟังก์ชันต้องใช้ ต้องส่งเข้ามาทางพารามิเตอร์".format(got))
        inside = called_names(f) & {"input", "print"}
        c.check(not inside, "{}() ไม่ใช้ input/print ข้างใน (รับค่าทางพารามิเตอร์ ส่งผลด้วย return)".format(name),
                "ย้าย {} ไปไว้ในส่วนหลัก".format(" และ ".join(sorted(inside))))
        if shape:
            c.check(if_shape(f, shape), "{}() ใช้ {}".format(name, SHAPE_TEXT[shape]), spec.get("shape_hint", ""))
    for kind, where in spec.get("ops", ()):
        word = "and" if kind is ast.And else "or"
        node = find_func(tree, where) if where else tree
        c.check(bool_ops(node, kind) >= 1, "ใช้ {} {}".format(word, "ใน {}()".format(where) if where else "ในโปรแกรม"),
                "เขียนสองคำถามเต็มแล้วเชื่อมด้วย {}".format(word))
    for caller, callees in spec.get("uses", {}).items():
        f = find_func(tree, caller)
        for callee in callees:
            c.check(f is not None and callee in called_names(f), "{}() เรียกใช้ {}()".format(caller, callee),
                    "ไม่ต้องเขียนเงื่อนไขซ้ำ ให้เรียกฟังก์ชันที่เขียนไว้แล้ว")
    for name, times in spec["main"].items():
        n = module_calls(tree, name)
        c.check(n >= times, "ส่วนหลักเรียก {}() {}".format(name, "อย่างน้อย {} ครั้ง".format(times) if times > 1 else ""),
                "ตอนนี้เรียก {} ครั้ง · รับค่าใส่ตัวแปรก่อน แล้วส่งตัวแปรเข้าฟังก์ชัน".format(n))
    inputs = module_calls(tree, "input")
    c.check(inputs == spec["inputs"], "ส่วนหลักรับค่าด้วย input() {} ครั้ง".format(spec["inputs"]),
            "ตอนนี้มี {} ครั้ง".format(inputs))
    check_full_sides(c, tree)
    return c


def r_grade(s):
    return "A" if s >= 80 else "B" if s >= 70 else "C" if s >= 60 else "D" if s >= 50 else "F"


def r_ticket(a):
    return 0 if a < 3 or a >= 65 else 100 if a < 12 else 200


def r_bmi(w, h):
    return w / (h / 100) ** 2


def r_level(v):
    return "Underweight" if v < 18.5 else "Normal" if v < 23 else "Overweight" if v < 25 else "Obese"


def r_leap(y):
    return (y % 4 == 0 and y % 100 != 0) or y % 400 == 0


def r_days(m, y):
    if m < 1 or m > 12:
        return 0
    if m == 2:
        return 29 if r_leap(y) else 28
    return 30 if m in (4, 6, 9, 11) else 31


def r_result(s, att, proj):
    if s < 0 or s > 100:
        return "Invalid score"
    if s >= 80 and att >= 80:
        return "Pass with honors"
    if s >= 50 and (att >= 80 or proj):
        return "Pass"
    return "Fail"


R_SIZES = {"S": 45, "M": 55, "L": 65}


def r_percent(mem, cou):
    return 20 if mem and cou else 10 if mem or cou else 0


def r_coffee(size, mem, cou):
    p = R_SIZES.get(size, 0)
    return p - p * r_percent(mem, cou) // 100 if p else 0


def r_base(st):
    return 0 if st < 1 else 16 if st <= 3 else 23 if st <= 6 else 30 if st <= 10 else 42


def r_rate(age, stu):
    return 50 if age < 14 or age >= 60 else 20 if stu and age <= 23 else 0


def r_fare(st, age, stu):
    b = r_base(st)
    return b - b * r_rate(age, stu) // 100 if b else 0


def r_fare_lines(st, age, stu):
    if r_fare(st, age, stu) == 0:
        return ["Invalid number of stations"]
    return ["Base fare: {} baht".format(r_base(st)), "Discount: {}%".format(r_rate(age, stu)),
            "Pay: {} baht".format(r_fare(st, age, stu))]


YN = {True: "yes", False: "no"}
REVIEW_SPECS = {
    "r01": dict(funcs={"even_or_odd": (1, "else")}, main={"even_or_odd": 1}, inputs=1,
                hint="หาร 2 ลงตัวคือ n % 2 == 0 · พิมพ์ด้วย print(num, \"is\", result)",
                cases=[([n], ["{} is {}".format(n, "even" if n % 2 == 0 else "odd")]) for n in (7, 10, 0, -3)],
                calls={"even_or_odd": [((4,), "even"), ((7,), "odd"), ((0,), "even"), ((-3,), "odd")]}),
    "r02": dict(funcs={"final_price": (1, "one")}, main={"final_price": 1}, inputs=1,
                hint="\"ตั้งแต่ 1000\" รวม 1000",
                cases=[([p], ["Pay: {} baht".format(p - 100 if p >= 1000 else p)]) for p in (1500, 1000, 999, 0)],
                calls={"final_price": [((p,), p - 100 if p >= 1000 else p) for p in (2000, 1000, 999)]}),
    "r03": dict(funcs={"grade": (1, "elif")}, main={"grade": 1}, inputs=1,
                hint="เรียงจากเกรดสูงไปต่ำ · ค่าตรงขอบ 80 70 60 50 ได้เกรดที่สูงกว่า",
                cases=[([s], ["Grade: " + r_grade(s)]) for s in (85, 80, 79.5, 70, 65, 50, 49, 0)],
                calls={"grade": [((s,), r_grade(s)) for s in (100, 80, 79.9, 60, 50, 49.9)]}),
    "r04": dict(funcs={"can_apply": (2, "else")}, main={"can_apply": 1}, inputs=2, ops=((ast.And, "can_apply"),),
                hint="ต้องจริงทั้งสองข้อ · \"ตั้งแต่ 18\" รวม 18 · trained = answer == \"yes\"",
                cases=[([a, t], ["Can apply" if a >= 18 and t == "yes" else "Cannot apply"])
                       for a, t in ((20, "yes"), (18, "yes"), (17, "yes"), (30, "no"), (16, "no"))],
                calls={"can_apply": [((a, t), "Can apply" if a >= 18 and t else "Cannot apply")
                                     for a, t in ((18, True), (17, True), (40, False))]}),
    "r05": dict(funcs={"ticket_price": (1, "elif")}, main={"ticket_price": 2}, inputs=2, ops=((ast.Or, "ticket_price"),),
                hint="ข้อฟรีต้องตรวจก่อน · ต่ำกว่า 3 ไม่รวม 3 · ตั้งแต่ 65 รวม 65 · ต่ำกว่า 12 ไม่รวม 12",
                cases=[([a, b], ["Person 1: {} baht".format(r_ticket(a)), "Person 2: {} baht".format(r_ticket(b)),
                                 "Total: {} baht".format(r_ticket(a) + r_ticket(b))])
                       for a, b in ((2, 30), (65, 11), (12, 3), (64, 1))],
                calls={"ticket_price": [((a,), r_ticket(a)) for a in (2, 3, 11, 12, 64, 65, 90)]}),
    "r06": dict(funcs={"bmi": (2, None), "bmi_level": (1, "elif")}, main={"bmi": 1, "bmi_level": 1}, inputs=2,
                hint="ส่วนสูงเป็นซม. ต้องหาร 100 ก่อน · พิมพ์ BMI ด้วย round(value, 1)",
                cases=[([w, h], ["BMI: {}".format(round(r_bmi(w, h), 1)), "Level: " + r_level(r_bmi(w, h))])
                       for w, h in ((70, 175), (50, 170), (80, 175), (75, 175))],
                calls={"bmi": [((70, 175), r_bmi(70, 175)), ((60, 150), r_bmi(60, 150))],
                       "bmi_level": [((v,), r_level(v)) for v in (18.4, 18.5, 22.9, 23, 24.9, 25, 40)]}),
    "r07": dict(funcs={"is_leap": (1, None), "days_in_month": (2, "elif")}, main={"days_in_month": 1}, inputs=2,
                ops=((ast.And, "is_leap"), (ast.Or, "is_leap"), (ast.Or, "days_in_month")),
                uses={"days_in_month": ["is_leap"]},
                hint="ตรวจเดือนผิดก่อน · เดือน 2 ดูปีอธิกสุรทิน · เดือน 4 6 9 11 มี 30 วัน",
                cases=[([m, y], ["Invalid month"] if r_days(m, y) == 0 else ["Days: {}".format(r_days(m, y))])
                       for m, y in ((2, 2024), (2, 2023), (2, 1900), (2, 2000), (4, 2023), (11, 2023), (1, 2023),
                                    (13, 2023), (0, 2023))],
                calls={"is_leap": [((y,), r_leap(y)) for y in (2024, 2023, 1900, 2000)],
                       "days_in_month": [((m, 2023), r_days(m, 2023)) for m in (6, 9, 7, 12, -1)]}),
    "r08": dict(funcs={"final_result": (3, "elif")}, main={"final_result": 1}, inputs=3,
                ops=((ast.And, "final_result"), (ast.Or, "final_result")),
                hint="ตรวจตามลำดับในตาราง · ข้อ 3 ต้องใส่วงเล็บรอบเรื่องเข้าเรียนหรือโปรเจกต์",
                cases=[([s, a, p], ["Result: " + r_result(s, a, p == "yes")])
                       for s, a, p in ((85, 90, "no"), (85, 70, "no"), (85, 70, "yes"), (60, 85, "no"), (49, 100, "yes"),
                                       (101, 90, "yes"), (80, 80, "no"), (50, 79, "yes"), (-1, 90, "no"))],
                calls={"final_result": [((s, a, p), r_result(s, a, p))
                                        for s, a, p in ((90, 79, True), (90, 79, False), (50, 80, False), (100, 100, True))]}),
    "r09": dict(funcs={"base_price": (1, "elif"), "discount_percent": (2, "elif"), "final_price": (3, None)},
                main={"final_price": 1}, inputs=3,
                ops=((ast.And, "discount_percent"), (ast.Or, "discount_percent")),
                uses={"final_price": ["base_price", "discount_percent"]},
                hint="ตรวจ and ก่อน or · ขนาดต้องเป็นตัวใหญ่ S M L เท่านั้น · ราคาจ่าย = price - price * percent // 100",
                cases=[([s, YN[m], YN[c]], ["Unknown size"] if r_coffee(s, m, c) == 0 else
                        ["Price: {} baht".format(r_coffee(s, m, c))])
                       for s, m, c in (("L", True, True), ("M", True, False), ("M", False, True), ("S", False, False),
                                       ("S", True, True), ("L", False, True), ("XL", True, True), ("s", False, False))],
                calls={"base_price": [(("S",), 45), (("M",), 55), (("L",), 65), (("XL",), 0)],
                       "discount_percent": [((True, True), 20), ((True, False), 10), ((False, True), 10), ((False, False), 0)],
                       "final_price": [(("L", True, True), 52), (("S", False, False), 45), (("Z", True, True), 0)]}),
    "r10": dict(funcs={"base_fare": (1, "elif"), "discount_rate": (2, "elif"), "final_fare": (3, None)},
                main={"final_fare": 1}, inputs=3,
                ops=((ast.And, "discount_rate"), (ast.Or, "discount_rate")),
                uses={"final_fare": ["base_fare", "discount_rate"]},
                hint="ค่าตรงขอบสถานี 3 6 10 · ตรวจส่วนลด 50% ก่อน 20% · พิมพ์ Discount: 50% (ไม่มีช่องว่างหน้า %)",
                cases=[([st, a, YN[s]], r_fare_lines(st, a, s))
                       for st, a, s in ((5, 10, False), (8, 20, True), (12, 30, False), (3, 60, False), (6, 24, True),
                                        (0, 20, False), (10, 13, True), (1, 23, True), (11, 59, True))],
                calls={"base_fare": [((n,), r_base(n)) for n in (0, 1, 3, 4, 6, 7, 10, 11, -2)],
                       "discount_rate": [((a, s), r_rate(a, s)) for a, s in ((13, False), (14, False), (60, True),
                                                                             (23, True), (24, True), (20, False))],
                       "final_fare": [((st, a, s), r_fare(st, a, s)) for st, a, s in ((5, 10, False), (0, 30, True),
                                                                                       (12, 70, True))]}),
}
REVIEW_TITLES = {
    "r01": (EASY, "LAB รวม ⭐ เลขคู่หรือเลขคี่", "r01_even_or_odd.py"),
    "r02": (EASY, "LAB รวม ⭐ ราคาหลังลดสมาชิก", "r02_member_discount.py"),
    "r03": (EASY, "LAB รวม ⭐ ตัดเกรด", "r03_grade.py"),
    "r04": (EASY, "LAB รวม ⭐⭐ สมัครสอบใบขับขี่", "r04_driving_license.py"),
    "r05": (MID, "LAB รวม ⭐⭐ ตั๋วสวนสนุก 2 คน", "r05_park_tickets.py"),
    "r06": (MID, "LAB รวม ⭐⭐⭐ BMI", "r06_bmi.py"),
    "r07": (MID, "LAB รวม ⭐⭐⭐ จำนวนวันในเดือน", "r07_days_in_month.py"),
    "r08": (MID, "LAB รวม ⭐⭐⭐⭐ ผลการเรียน", "r08_course_result.py"),
    "r09": (HARD, "LAB รวม ⭐⭐⭐⭐ ร้านกาแฟ", "r09_coffee_shop.py"),
    "r10": (HARD, "LAB รวม ⭐⭐⭐⭐⭐ ตู้ตั๋วรถไฟฟ้า", "r10_train_ticket.py"),
}
for _key, (_level, _title, _file) in REVIEW_TITLES.items():
    EXTRA[_key] = (_level, _title, "review_01_02/" + _file,
                   (lambda spec: (lambda path: check_review(path, spec)))(REVIEW_SPECS[_key]))


def run_lab(n, folder):
    level, title, fname, fn = LABS[n] if n in LABS else EXTRA[n]
    path = folder / fname
    label = n.zfill(3) if isinstance(n, str) else "{:02d}".format(n)
    print("\n{} LAB {} · {}  ({})".format(level, label, title, path.relative_to(HERE.parent)))
    if not path.exists():
        print("  ❌ ไม่พบไฟล์")
        return False
    c = fn(path)
    for ok, msg, hint in c.items:
        print("  {} {}".format("✅" if ok else "❌", msg))
        if not ok and hint:
            print("      💡 " + hint)
    done = sum(ok for ok, _, _ in c.items)
    print("  ผล: {}/{} ข้อย่อย → {}".format(done, len(c.items), "ผ่าน 🎉" if c.passed else "ยังไม่ผ่าน"))
    return c.passed


def main(argv):
    folder = SOL_DIR if "--solution" in argv else LAB_DIR
    args = [a for a in argv if not a.startswith("--")]
    if not args:
        print(__doc__)
        return 0
    if args == ["all"]:
        nums = list(LABS)
    elif args == ["review"]:
        nums = list(REVIEW_TITLES)
    else:
        unknown = [a for a in args if a.lower() not in EXTRA and not (a.isdigit() and int(a) in LABS)]
        if unknown:
            print("❌ ไม่มี LAB {} · บทนี้มี LAB 1–{} และชุดเพิ่มเติม {}".format(
                ", ".join(unknown), len(LABS), " ".join(EXTRA)))
            return 2
        nums = [a.lower() if a.lower() in EXTRA else int(a) for a in args]
    results = {n: run_lab(n, folder) for n in nums}
    if len(nums) > 1:
        print("\n" + "=" * 46)
        print("สรุปคะแนน")
        for level, name in ((EASY, "ง่าย  LAB 01–05"), (MID, "กลาง LAB 06–10"), (HARD, "ยาก  LAB 11–15")):
            ns = [n for n in results if n in LABS and LABS[n][0] == level]
            if ns:
                marks = " ".join("{:02d}{}".format(n, "✅" if results[n] else "·") for n in ns)
                print("{} {}  {}/{}   {}".format(level, name, sum(results[n] for n in ns), len(ns), marks))
        extra = [n for n in results if n in EXTRA]
        if extra:
            marks = " ".join("{}{}".format(n, "✅" if results[n] else "·") for n in extra)
            print("➕ ชุดเพิ่มเติม       {}/{}   {}".format(sum(results[n] for n in extra), len(extra), marks))
        print("รวม {}/{} LAB".format(sum(results.values()), len(results)))
    return 0 if all(results.values()) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
