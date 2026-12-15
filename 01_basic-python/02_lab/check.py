#!/usr/bin/env python3
"""ตัวตรวจ LAB อัตโนมัติ · บท 01 Basic Python (Lecture 2)

วิธีใช้ (เปิด terminal ในโฟลเดอร์ 02_lab)
    python check.py 1            ตรวจ LAB 1
    python check.py 1 2 3        ตรวจหลาย LAB
    python check.py all          ตรวจทั้ง 21 LAB + สรุปคะแนน
    python check.py 1b 1c 2b 2c 2d 2e 2f  ตรวจชุดฝึกเพิ่มเติม (labs/lab01_เพิ่มเติม/ และ lab02_เพิ่มเติม/)
    python check.py 2g 2h 2i 4b 4c 4d     ตรวจชุดฝึกวันที่ 9 ธ.ค. 2026 (labs/lab_09_12_2026/)
    python check.py 2j 2k 2l              ตรวจชุดฝึกวันที่ 11 ธ.ค. 2026 (labs/lab_11_12_2026/)
    python check.py 2m 2n 2o              ตรวจชุดฝึกวันที่ 14 ธ.ค. 2026 (labs/lab_14_12_2026/)
    python check.py 13b 13c 13d 13e 13f   ตรวจชุดฝึกวันที่ 15 ธ.ค. 2026 ฟังก์ชันและพารามิเตอร์ (labs/lab_15_12_2026/)
    python check.py all --solution   (สำหรับผู้สอน) ตรวจไฟล์เฉลยใน ../_solution

ใช้แค่ Python 3.8+ ไม่ต้องติดตั้งอะไรเพิ่ม
"""
import ast
import builtins
import contextlib
import inspect
import io
import keyword
import math
import re
import runpy
import sys
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:  # pragma: no cover
    pass

HERE = Path(__file__).resolve().parent
LAB_DIR = HERE / "labs"
SOL_DIR = HERE.parent / "_solution"


# --------------------------------------------------------------------------
# เครื่องมือช่วยรันไฟล์ของนักศึกษา
# --------------------------------------------------------------------------
class Run:
    def __init__(self, ns, out, error, prompts):
        self.ns, self.out, self.error, self.prompts = ns, out, error, prompts

    @property
    def lines(self):
        return [ln.rstrip() for ln in self.out.replace("\r\n", "\n").split("\n") if ln.strip() != ""]


def run_file(path, inputs=()):
    """รันไฟล์ .py โดยป้อนค่า input() ให้อัตโนมัติ แล้วเก็บสิ่งที่ print ออกมา"""
    feed = [str(x) for x in inputs]
    prompts = []

    def fake_input(prompt=""):
        prompts.append(prompt)
        if not feed:
            raise EOFError("โปรแกรมเรียก input() มากกว่าที่โจทย์กำหนด")
        return feed.pop(0)

    buf = io.StringIO()
    old_input = builtins.input
    builtins.input = fake_input
    ns, err = {}, None
    try:
        with contextlib.redirect_stdout(buf):
            ns = runpy.run_path(str(path), run_name="__lab__")
    except BaseException as e:  # noqa: BLE001 - อยากจับทุกอย่างเพื่อรายงาน
        err = e
    finally:
        builtins.input = old_input
    return Run(ns, buf.getvalue(), err, prompts)


def call(fn, *args, **kwargs):
    """เรียกฟังก์ชันของนักศึกษา คืน (ผลลัพธ์, ข้อความที่ print)"""
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        result = fn(*args, **kwargs)
    return result, buf.getvalue().replace("\r\n", "\n")


def describe_error(e):
    if isinstance(e, SyntaxError):
        return "SyntaxError บรรทัด {}: {}".format(e.lineno, (e.text or "").strip())
    return "{}: {}".format(type(e).__name__, e)


def tree_of(path):
    try:
        return ast.parse(Path(path).read_text(encoding="utf-8"))
    except SyntaxError:
        return None


def find_func(tree, name):
    if tree is None:
        return None
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef) and node.name == name:
            return node
    return None


def called_names(node):
    names = set()
    if node is None:
        return names
    for n in ast.walk(node):
        if isinstance(n, ast.Call):
            if isinstance(n.func, ast.Name):
                names.add(n.func.id)
            elif isinstance(n.func, ast.Attribute):
                names.add(n.func.attr)
    return names


def has_node(node, kind):
    return node is not None and any(isinstance(n, kind) for n in ast.walk(node))


def aug_ops(tree):
    return {type(n.op).__name__ for n in ast.walk(tree) if isinstance(n, ast.AugAssign)} if tree is not None else set()


def bin_ops(tree):
    return {type(n.op).__name__ for n in ast.walk(tree) if isinstance(n, ast.BinOp)} if tree is not None else set()


def keyword_names(tree):
    return {k.arg for n in ast.walk(tree) if isinstance(n, ast.Call) for k in n.keywords} if tree is not None else set()


def answers_are_literals(tree, var="ANSWERS"):
    """ANSWERS ต้องเป็นค่าที่พิมพ์เอง (ห้ามให้โค้ดคำนวณแทน)"""
    if tree is None:
        return False
    for node in ast.walk(tree):
        if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == var for t in node.targets):
            if not isinstance(node.value, ast.Dict):
                return False
            for v in node.value.values:
                if isinstance(v, ast.Constant):
                    continue
                if isinstance(v, ast.UnaryOp) and isinstance(v.op, ast.USub) and isinstance(v.operand, ast.Constant):
                    continue
                return False
            return True
    return False


def close(a, b, tol=1e-6):
    return isinstance(a, (int, float)) and not isinstance(a, bool) and abs(a - b) < tol


# --------------------------------------------------------------------------
# ตัวเก็บผลตรวจ
# --------------------------------------------------------------------------
class Checker:
    def __init__(self):
        self.items = []  # (ok, msg, hint)

    def check(self, test, msg, hint=""):
        try:
            ok = bool(test() if callable(test) else test)
            extra = ""
        except Exception as e:  # noqa: BLE001
            ok, extra = False, "  (เกิด {})".format(describe_error(e))
        self.items.append((ok, msg + extra, hint))
        return ok

    def fail(self, msg, hint=""):
        self.items.append((False, msg, hint))

    @property
    def passed(self):
        return bool(self.items) and all(ok for ok, _, _ in self.items)


def must_run(c, run, hint="แก้ error ให้โปรแกรมรันจบก่อน แล้วตรวจใหม่"):
    if run.error is not None:
        c.fail("โปรแกรมรันไม่จบ → " + describe_error(run.error), hint)
        return False
    c.check(True, "รันได้ ไม่มี error")
    return True


def check_answers(c, ns, tree, expected, hint, compare=None):
    if not c.check(lambda: answers_are_literals(tree), "ANSWERS เป็นค่าที่พิมพ์เอง (ไม่ใช้โค้ดคำนวณ)",
                   "พิมพ์คำตอบเป็นค่าตรง ๆ เช่น \"int\" หรือ True ห้ามเขียน type(2).__name__"):
        return
    ans = ns.get("ANSWERS", {})
    for key, exp in expected.items():
        got = ans.get(key)
        if got is None and exp is not None:
            c.fail("ANSWERS[{!r}] ยังไม่ได้ตอบ".format(key), hint)
            continue
        ok = compare(got, exp) if compare else (got == exp and type(got) is type(exp))
        c.check(ok, "ANSWERS[{!r}]".format(key), hint)


# --------------------------------------------------------------------------
# LAB 01–07 · 🟢 ง่าย
# --------------------------------------------------------------------------
LAB01_SPECS = {
    # ชุดหลัก: ชื่อที่ต้องตอบ, ค่าของตัวที่ผิดกฎ (ค่า, ชื่อเดิม), ตัวที่ถูกอยู่แล้ว, คู่ตัวเล็ก-ใหญ่
    "1": dict(reasons={"123MyID": "digit", "mylife@CMU": "symbol", "Pin number": "space",
                       "class": "keyword", "_ThinkBig": "ok", "Dorm_number": "ok"},
              values=[(650510123, "123MyID"), ("fun", "mylife@CMU"), (4321, "Pin number"), ("204217", "class")],
              keep={"_ThinkBig": True, "Dorm_number": 7}, pair=("dorm_number", 8, "Dorm_number")),
    "1b": dict(reasons={"first-name": "symbol", "2nd_year_gpa": "digit", "student age": "space",
                        "pass": "keyword", "nickname2": "ok", "Major": "ok"},
               values=[("Somchai", "first-name"), (3.25, "2nd_year_gpa"), (19, "student age"), (50, "pass")],
               keep={"nickname2": "Bank", "Major": "CPE"}, pair=("major", "ISNE", "Major")),
    "1c": dict(reasons={"price$": "symbol", "1st_order": "digit", "cup size": "space",
                        "from": "keyword", "cafeName": "ok", "Menu_count": "ok"},
               values=[(45, "price$"), ("latte", "1st_order"), ("L", "cup size"), ("CNX", "from")],
               keep={"cafeName": "Brew", "Menu_count": 12}, pair=("menu_count", 15, "Menu_count")),
}


def check_names(path, spec):
    c = Checker()
    run = run_file(path)
    if not must_run(c, run, "Python ชี้บรรทัดที่ชื่อผิดกฎให้แล้ว ทบทวนกฎตั้งชื่อในทฤษฎี T2 แล้วตั้งชื่อใหม่ทีละบรรทัด"):
        return c
    ns = run.ns
    check_answers(c, ns, tree_of(path), spec["reasons"],
                  "ดูตัวอักษรแรก · มีเครื่องหมายแปลก ๆ ไหม · มีช่องว่างไหม · เป็นคำที่ Python ใช้เองไหม",
                  compare=lambda got, exp: isinstance(got, str) and got.strip().lower() == exp)
    user_vars = {k: v for k, v in ns.items() if not k.startswith("__") and k != "ANSWERS"}
    for value, old in spec["values"]:
        names = [k for k, v in user_vars.items() if v == value and type(v) is type(value)]
        good = [k for k in names if re.fullmatch(r"[a-z][a-z0-9_]{2,}", k) and not keyword.iskeyword(k)]
        c.check(bool(good), "ตั้งชื่อใหม่ให้ {} (เก็บ {!r}) เป็น snake_case{}".format(
                    old, value, " → " + good[0] if good else ""),
                "ชื่อใหม่ต้องเป็นตัวเล็ก คั่นคำด้วย _ ยาว 3 ตัวขึ้นไป และค่าต้องเท่าเดิม" if not names
                else "เจอชื่อ {} แต่ยังไม่ใช่ snake_case ตัวเล็กยาว 3 ตัวขึ้นไป".format(", ".join(names)))
    keep = spec["keep"]
    c.check(lambda: all(ns[k] == v and type(ns[k]) is type(v) for k, v in keep.items()),
            "{} ยังอยู่ครบ (ห้ามลบ ห้ามแก้)".format(" และ ".join(keep)))
    new, new_value, base = spec["pair"]
    c.check(lambda: ns[new] == new_value and ns[base] == keep[base],
            "{} = {!r} แยกจาก {} = {!r} (case sensitive)".format(new, new_value, base, keep[base]),
            "สร้างตัวแปร {} (ตัวเล็กทั้งหมด) = {!r} เพิ่มอีกตัว".format(new, new_value))
    shown = run.out.split()
    every = [v for v, _ in spec["values"]] + list(keep.values()) + [new_value]
    c.check(all(str(v) in shown for v in every),
            "print ค่าของตัวแปรทั้ง {} ตัวออกมา".format(len(every)), "ใส่ชื่อตัวแปรทั้งหมดใน print(...) คั่นด้วย ,")
    return c


def lab01(path):
    return check_names(path, LAB01_SPECS["1"])


def lab02(path):
    c = Checker()
    run = run_file(path)
    if not must_run(c, run):
        return c
    ns, tree = run.ns, tree_of(path)
    c.check(lambda: not any(n in ns for n in ("a", "b", "c")), "ไม่มีตัวแปรชื่อ a, b, c แล้ว", "เปลี่ยนชื่อให้สื่อความหมาย")
    c.check(lambda: ns["pi"] == 3.14159 and ns["radius"] == 11.2, "pi = 3.14159 และ radius = 11.2")
    c.check(lambda: close(ns["area"], 3.14159 * 11.2 * 11.2), "area ≈ 394.0812 (พื้นที่วงกลม)", "พื้นที่วงกลม = π × รัศมี²")
    c.check(lambda: close(ns["circumference"], 2 * 3.14159 * 11.2), "circumference ≈ 70.3716 (เส้นรอบวง)", "เส้นรอบวง = 2 × π × รัศมี")
    c.check(lambda: ns["area_rounded"] == 394.08, "area_rounded = 394.08", "ใช้ round(area, 2)")

    def area_uses_names():
        for node in ast.walk(tree):
            if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == "area" for t in node.targets):
                used = {n.id for n in ast.walk(node.value) if isinstance(n, ast.Name)}
                return {"pi", "radius"} <= used
        return False
    c.check(area_uses_names, "area คำนวณจากตัวแปร pi และ radius (ไม่พิมพ์ตัวเลขตรง ๆ)")
    return c


LAB02_SPECS = {
    # old: ชื่อเดิมที่ต้องหายไป · given: ค่าตั้งต้น · calc: ชื่อ → (ค่าที่ควรได้, ตัวแปรที่สูตรต้องใช้, คำอธิบาย, คำใบ้)
    # rounded: (ชื่อ, ตัวแปรที่ถูกปัด, ค่าที่ควรได้, คำอธิบาย)
    "2b": dict(old=("x", "y", "z"), given={"distance": 157, "hours": 2.4},
               calc={"speed": (157 / 2.4, {"distance", "hours"}, "speed ≈ 65.4167 (ความเร็วเฉลี่ย กม./ชม.)",
                               "ความเร็ว = ระยะทาง ÷ เวลา ดูว่าในสูตรเดิมตัวไหนเป็นตัวตั้ง ตัวไหนเป็นตัวหาร"),
                     "minutes": (144.0, {"hours"}, "minutes ≈ 144 (เวลาเป็นนาที)",
                                 "1 ชั่วโมงมีกี่นาที แล้วคูณกับตัวแปรเวลา")},
               rounded=("speed_rounded", "speed", 65.42, "ปัดทศนิยม 2 ตำแหน่ง")),
    "2c": dict(old=("m", "n", "k"), given={"price": 1249, "discount_rate": 0.13},
               calc={"final_price": (1249 - 1249 * 0.13, {"price", "discount_rate"},
                                     "final_price ≈ 1086.63 (ราคาหลังลด)",
                                     "ราคาหลังลด = ราคาเต็ม − ราคาเต็ม × อัตราส่วนลด"),
                     "saving": (1249 * 0.13, {"price"}, "saving ≈ 162.37 (เงินที่ประหยัดได้)",
                                "เงินที่ประหยัด = ราคาเต็ม − ราคาหลังลด (หรือคิดจากอัตราส่วนลด)")},
               rounded=("final_rounded", "final_price", 1087, "ปัดเป็นจำนวนเต็ม")),
    "2d": dict(old=("p", "q", "r"), given={"units": 245, "rate_per_unit": 4.18},
               calc={"bill": (245 * 4.18, {"units", "rate_per_unit"}, "bill ≈ 1024.1 (ค่าไฟทั้งเดือน)",
                              "ค่าไฟ = จำนวนหน่วย × ราคาต่อหน่วย อ่านโจทย์ว่า 245 กับ 4.18 คืออะไร"),
                     "daily_bill": (245 * 4.18 / 30, {"bill"}, "daily_bill ≈ 34.1367 (ค่าไฟเฉลี่ยต่อวัน)",
                                    "เอาค่าไฟทั้งเดือนหารด้วยจำนวนวันในเดือน")},
               rounded=("daily_rounded", "daily_bill", 34.14, "ปัดทศนิยม 2 ตำแหน่ง")),
    "2e": dict(old=("s", "t", "u"), given={"total_bill": 1847, "people": 6},
               calc={"per_person": (1847 / 6, {"total_bill", "people"}, "per_person ≈ 307.8333 (จ่ายคนละ)",
                                    "จ่ายคนละ = ค่าอาหารรวม ÷ จำนวนคน ดูว่าในสูตรเดิมตัวไหนเป็นตัวตั้ง"),
                     "service_charge": (1847 * 0.1, {"total_bill"}, "service_charge ≈ 184.7 (ค่าบริการ 10%)",
                                        "10% = 0.1 แล้วคูณกับค่าอาหารรวม")},
               rounded=("per_person_rounded", "per_person", 307.83, "ปัดทศนิยม 2 ตำแหน่ง")),
    "2f": dict(old=("g", "h", "i"), given={"deposit": 25000, "interest_rate": 0.0185},
               calc={"interest": (25000 * 0.0185, {"deposit", "interest_rate"}, "interest ≈ 462.5 (ดอกเบี้ย 1 ปี)",
                                  "ดอกเบี้ย = เงินฝาก × อัตราดอกเบี้ย อ่านโจทย์ว่า 25000 กับ 0.0185 คืออะไร"),
                     "total": (25000 + 25000 * 0.0185, {"deposit", "interest"}, "total ≈ 25462.5 (เงินรวมเมื่อครบปี)",
                               "เงินรวม = เงินฝาก + ดอกเบี้ย")},
               rounded=("interest_rounded", "interest", round(25000 * 0.0185), "ปัดเป็นจำนวนเต็ม")),
    "2g": dict(old=("j", "k", "l"), given={"trip_km": 420, "fuel_liters": 28.5},
               calc={"km_per_liter": (420 / 28.5, {"trip_km", "fuel_liters"}, "km_per_liter ≈ 14.7368 (กิโลเมตรต่อลิตร)",
                                      "กิโลเมตรต่อลิตร = ระยะทาง ÷ น้ำมันที่ใช้ ดูว่าในสูตรเดิมตัวไหนเป็นตัวตั้ง"),
                     "fuel_cost": (28.5 * 33.5, {"fuel_liters"}, "fuel_cost ≈ 954.75 (ค่าน้ำมันทั้งหมด)",
                                   "ค่าน้ำมัน = จำนวนลิตร × ราคาต่อลิตร")},
               rounded=("km_per_liter_rounded", "km_per_liter", 14.74, "ปัดทศนิยม 2 ตำแหน่ง")),
    "2h": dict(old=("d", "e", "f"), given={"score": 83, "full_score": 120},
               calc={"percent": (83 / 120 * 100, {"score", "full_score"}, "percent ≈ 69.1667 (เปอร์เซ็นต์ที่ได้)",
                                 "เปอร์เซ็นต์ = คะแนนที่ได้ ÷ คะแนนเต็ม × 100 ดูว่าในสูตรเดิมตัวไหนเป็นตัวตั้ง"),
                     "missed": (37, {"score", "full_score"}, "missed = 37 (คะแนนที่ขาดไป)",
                                "คะแนนที่ขาด = คะแนนเต็ม − คะแนนที่ได้")},
               rounded=("percent_rounded", "percent", 69.2, "ปัดทศนิยม 1 ตำแหน่ง")),
    "2i": dict(old=("v", "w", "y"), given={"goal": 15000, "monthly_saving": 1750},
               calc={"months": (15000 / 1750, {"goal", "monthly_saving"}, "months ≈ 8.5714 (จำนวนเดือนที่ต้องเก็บ)",
                                "จำนวนเดือน = ราคาที่อยากได้ ÷ เงินที่เก็บได้ต่อเดือน"),
                     "daily_saving": (1750 / 30, {"monthly_saving"}, "daily_saving ≈ 58.3333 (เก็บได้ต่อวัน)",
                                      "เอาเงินที่เก็บได้ต่อเดือนหารด้วยจำนวนวันในเดือน")},
               rounded=("months_rounded", "months", 9, "ปัดเป็นจำนวนเต็ม")),
    "2j": dict(old=("n1", "n2", "n3"), given={"file_mb": 1536, "mb_per_sec": 12.5},
               calc={"seconds": (1536 / 12.5, {"file_mb", "mb_per_sec"}, "seconds ≈ 122.88 (เวลาดาวน์โหลดเป็นวินาที)",
                                 "เวลา = ขนาดไฟล์ ÷ ความเร็ว ดูว่าในสูตรเดิมตัวไหนเป็นตัวตั้ง"),
                     "minutes": (1536 / 12.5 / 60, {"seconds"}, "minutes ≈ 2.048 (เวลาเป็นนาที)",
                                 "1 นาทีมี 60 วินาที เอาตัวแปรวินาทีมาแปลง")},
               rounded=("seconds_rounded", "seconds", 123, "ปัดเป็นจำนวนเต็ม"),
               # ⌨️ รับค่าทางแป้นพิมพ์: ค่าชุดแรกคือค่าเดิม ชุดที่สองกันการพิมพ์ค่าตายตัว
               keyboard=((1536, 12.5), (2048, 16),
                         lambda a, b: {"seconds": a / b, "minutes": a / b / 60, "seconds_rounded": round(a / b)})),
    "2k": dict(old=("v1", "v2", "v3"), given={"total_price": 189, "weight_kg": 2.35},
               calc={"price_per_kg": (189 / 2.35, {"total_price", "weight_kg"}, "price_per_kg ≈ 80.4255 (บาทต่อกิโลกรัม)",
                                      "ราคาต่อกิโลกรัม = เงินที่จ่าย ÷ น้ำหนัก ดูว่าในสูตรเดิมตัวไหนเป็นตัวตั้ง"),
                     "price_per_100g": (189 / 2.35 / 10, {"price_per_kg"}, "price_per_100g ≈ 8.0426 (บาทต่อ 100 กรัม)",
                                        "1 กิโลกรัม = 1000 กรัม ราคา 100 กรัมจึงเป็นกี่ส่วนของราคา 1 กิโลกรัม")},
               rounded=("price_per_kg_rounded", "price_per_kg", 80.43, "ปัดทศนิยม 2 ตำแหน่ง"),
               keyboard=((189, 2.35), (250, 3.4),
                         lambda a, b: {"price_per_kg": a / b, "price_per_100g": a / b / 10,
                                       "price_per_kg_rounded": round(a / b, 2)})),
    "2l": dict(old=("x1", "x2", "x3"), given={"usd": 245, "baht_per_usd": 35.87},
               calc={"baht": (245 * 35.87, {"usd", "baht_per_usd"}, "baht ≈ 8788.15 (เงินบาทที่แลกได้)",
                              "เงินบาท = จำนวนดอลลาร์ × อัตราแลกเปลี่ยน อ่านโจทย์ว่า 245 กับ 35.87 คืออะไร"),
                     "after_fee": (245 * 35.87 - 150, {"baht"}, "after_fee ≈ 8638.15 (หลังหักค่าธรรมเนียม)",
                                   "เอาเงินบาทที่แลกได้ลบค่าธรรมเนียม")},
               rounded=("after_fee_rounded", "after_fee", 8638, "ปัดเป็นจำนวนเต็ม"),
               keyboard=((245, 35.87), (180, 36.12),
                         lambda a, b: {"baht": a * b, "after_fee": a * b - 150, "after_fee_rounded": round(a * b - 150)})),
    "2m": dict(old=("a1", "a2", "a3"), given={"run_minutes": 68, "run_km": 10.5},
               calc={"pace": (68 / 10.5, {"run_minutes", "run_km"}, "pace ≈ 6.4762 (นาทีต่อกิโลเมตร)",
                              "นาทีต่อกิโลเมตร = นาที ÷ กิโลเมตร ดูว่าในสูตรเดิมตัวไหนเป็นตัวตั้ง"),
                     "speed_kmh": (10.5 / (68 / 60), {"run_km", "run_minutes"}, "speed_kmh ≈ 9.2647 (กม./ชม.)",
                                   "แปลงนาทีเป็นชั่วโมงก่อน (หาร 60) แล้วเอาระยะทางหารด้วยชั่วโมง")},
               rounded=("pace_rounded", "pace", 6.48, "ปัดทศนิยม 2 ตำแหน่ง")),
    "2n": dict(old=("c1", "c2", "c3"), given={"price_before_vat": 879, "vat_rate": 0.07},
               calc={"vat": (879 * 0.07, {"price_before_vat", "vat_rate"}, "vat ≈ 61.53 (ค่า VAT)",
                             "VAT = ราคาก่อน VAT × อัตรา VAT อ่านโจทย์ว่า 879 กับ 0.07 คืออะไร"),
                     "total_price": (879 * 1.07, {"price_before_vat"}, "total_price ≈ 940.53 (ราคารวม VAT)",
                                     "ราคารวม = ราคาก่อน VAT + ค่า VAT")},
               rounded=("total_rounded", "total_price", 941, "ปัดเป็นจำนวนเต็ม")),
    "2o": dict(old=("t1", "t2", "t3"), given={"earned": 3420, "work_hours": 36.5},
               calc={"wage_per_hour": (3420 / 36.5, {"earned", "work_hours"}, "wage_per_hour ≈ 93.6986 (บาทต่อชั่วโมง)",
                                       "ค่าแรงต่อชั่วโมง = เงินที่ได้ ÷ ชั่วโมงทำงาน ดูว่าในสูตรเดิมตัวไหนเป็นตัวตั้ง"),
                     "daily_wage": (3420 / 36.5 * 8, {"wage_per_hour"}, "daily_wage ≈ 749.589 (ค่าแรงวันละ 8 ชั่วโมง)",
                                    "เอาค่าแรงต่อชั่วโมงคูณจำนวนชั่วโมงต่อวัน")},
               rounded=("wage_rounded", "wage_per_hour", 93.7, "ปัดทศนิยม 2 ตำแหน่ง")),
}


def check_rename(path, spec):
    c = Checker()
    keyboard = spec.get("keyboard")
    run = run_file(path, keyboard[0] if keyboard else ())
    if not must_run(c, run, "input() ให้ str เสมอ · ค่าที่มีทศนิยมแปลงด้วย int() ไม่ได้" if keyboard
                    else "แก้ error ให้โปรแกรมรันจบก่อน แล้วตรวจใหม่"):
        return c
    ns, tree = run.ns, tree_of(path)
    old = spec["old"]
    c.check(lambda: not any(n in ns for n in old), "ไม่มีตัวแปรชื่อ {} แล้ว".format(", ".join(old)),
            "เปลี่ยนชื่อให้สื่อความหมาย")
    given = spec["given"]
    c.check(lambda: all(ns[k] == v for k, v in given.items()),
            " และ ".join("{} = {}".format(k, v) for k, v in given.items()),
            "จับคู่ชื่อใหม่กับค่าเดิมให้ถูก ค่าห้ามเปลี่ยน")

    def value_of(name):
        for node in ast.walk(tree):
            if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == name for t in node.targets):
                return node.value
        return None

    def uses(name, needed):
        value = value_of(name)
        return value is not None and needed <= {n.id for n in ast.walk(value) if isinstance(n, ast.Name)}

    for name, (exp, needed, msg, hint) in spec["calc"].items():
        c.check(lambda: close(ns[name], exp, 1e-4), msg, hint)
        c.check(lambda: uses(name, needed), "{} คำนวณจากตัวแปร {} (ไม่พิมพ์ตัวเลขตรง ๆ)".format(
            name, " และ ".join(sorted(needed))))
    rname, base, rexp, how = spec["rounded"]
    c.check(lambda: ns[rname] == rexp and type(ns[rname]) is type(rexp),
            "{} = {!r} ({})".format(rname, rexp, how), "ใช้ round กับ {} · ลองดูว่าใส่ตัวเลขตัวที่สองหรือไม่".format(base))
    c.check(lambda: uses(rname, {base}) and "round" in called_names(value_of(rname)),
            "{} ได้จาก round({} ...)".format(rname, base))
    if keyboard:
        check_keyboard(c, path, list(given), keyboard)
    return c


def check_keyboard(c, path, given_names, keyboard):
    """⌨️ ตรวจว่าค่าตั้งต้นรับจาก input() จริง โดยลองป้อนค่าชุดที่สอง"""
    first, second, compute = keyboard
    run = run_file(path, first)
    c.check(len(run.prompts) == len(given_names),
            "⌨️ รับค่า {} ค่าด้วย input() ({})".format(len(given_names), " แล้ว ".join(given_names)),
            "เปลี่ยน 2 บรรทัดแรกจากค่าตายตัวเป็น input() ตามลำดับเดิม" if len(run.prompts) < len(given_names)
            else "เรียก input() เกินจำนวนที่โจทย์ให้ป้อน")
    run = run_file(path, second)
    if run.error is not None:
        c.fail("⌨️ ป้อน {} แล้วโปรแกรมรันไม่จบ → {}".format(second, describe_error(run.error)),
               "input() ให้ str เสมอ ต้องแปลงชนิดก่อนคำนวณ · ค่าที่มีทศนิยมใช้ float()")
        return
    ns = run.ns
    c.check(lambda: all(close(ns[k], v) for k, v in zip(given_names, second)),
            "⌨️ ป้อน {} → {}".format(second, " และ ".join("{} = {}".format(k, v) for k, v in zip(given_names, second))),
            "ค่าตั้งต้นต้องมาจาก input() ไม่ใช่พิมพ์ตัวเลขตายตัว และแปลงเป็นตัวเลขแล้ว")
    exp = compute(*second)
    c.check(lambda: all(close(ns[k], v, 1e-4) for k, v in exp.items()),
            "⌨️ ป้อน {} → ผลคำนวณเปลี่ยนตามค่าที่ป้อน ({})".format(second, ", ".join(exp)),
            "ทุกค่าต้องคำนวณจากตัวแปร ถ้าพิมพ์ผลลัพธ์ตรง ๆ ค่าจะไม่เปลี่ยนตาม input")


LAB03_EXPRS = ["2", "2 ** 500", "2.2", "'2.2'", "2 < 2.2", "[1, 2, 3]", "(1, 2, 3)", "{1, 2}",
               "{1: 42}", "None", "10 / 2", "10 // 2", "True + 1", "'3' * 2", "len('hello')"]


def lab03(path):
    c = Checker()
    run = run_file(path)
    if not must_run(c, run):
        return c
    expected = {e: type(eval(e)).__name__ for e in LAB03_EXPRS}
    check_answers(c, run.ns, tree_of(path), expected,
                  "ตอบชื่อชนิดแบบที่ Python ใช้ เช่น \"int\" \"float\" \"str\" \"bool\" \"list\" \"NoneType\"",
                  compare=lambda got, exp: isinstance(got, str) and got.strip() == exp)
    return c


def lab04(path):
    c = Checker()
    cases = [((2566, 5, 2, 15.5), ["Gregorian year is 2023", "a + b = 7", "double price = 31.0"]),
             ((2500, 40, 2, 0.25), ["Gregorian year is 1957", "a + b = 42", "double price = 0.5"])]
    for inputs, exp in cases:
        run = run_file(path, inputs)
        if not must_run(c, run, "input() คืนค่าเป็น str เสมอ ต้องแปลงด้วย int() หรือ float() ก่อนคำนวณ"):
            return c
        for line in exp:
            c.check(line in run.lines, "ป้อน {} → เห็นบรรทัด \"{}\"".format(inputs, line),
                    "ถ้าได้ 52 แทน 7 แปลว่ายังเอา str มาต่อกัน")
    return c


LAB04_SPECS = {
    # (ค่าที่ป้อน, บรรทัดที่ต้องเห็น) 2 ชุด ชุดที่สองกันการพิมพ์คำตอบตรง ๆ
    "4b": [((2549, 35, 42, 1.72), ["Age in 2569 is 20", "total = 77", "height in cm = 172.0"]),
           ((2550, 18, 25, 1.6), ["Age in 2569 is 19", "total = 43", "height in cm = 160.0"])],
    "4c": [((3, 500, 0.25), ["total price = 135", "change = 365", "beans in grams = 250.0"]),
           ((2, 100, 1.5), ["total price = 90", "change = 10", "beans in grams = 1500.0"])],
    "4d": [((10, 9, 36.6), ["a > b is True", "max = 10", "fever is False"]),
           ((25, 100, 38.2), ["a > b is False", "max = 100", "fever is True"])],
}


def check_inputs(path, cases):
    c = Checker()
    for inputs, exp in cases:
        run = run_file(path, inputs)
        if not must_run(c, run, "input() คืนค่าเป็น str เสมอ · ตัวเลขที่มีทศนิยมแปลงด้วย int() ไม่ได้"):
            return c
        for line in exp:
            c.check(line in run.lines, "ป้อน {} → เห็นบรรทัด \"{}\"".format(inputs, line),
                    "ผลแปลก ๆ แบบต่อข้อความ ทำซ้ำข้อความ หรือเทียบผิด แปลว่ายังเป็น str · "
                    "ถ้าได้ .0 เกินมา แปลว่าเลือกชนิดผิด (จำนวนเต็มใช้ int)")
    return c


def lab05(path):
    c = Checker()
    for sec in (9876, 3600, 59, 86399):
        h, m, s = sec // 3600, sec % 3600 // 60, sec % 60
        run = run_file(path, [sec])
        if not must_run(c, run):
            return c
        line = "{} seconds = {} h {} m {} s".format(sec, h, m, s)
        c.check(line in run.lines, "ป้อน {} → \"{}\"".format(sec, line), "ใช้ // หาจำนวนชั่วโมงเต็ม แล้วใช้ % หาวินาทีที่เหลือ")
    tree = tree_of(path)
    c.check(lambda: {"FloorDiv", "Mod"} <= bin_ops(tree), "ใช้ทั้ง // และ %")
    expected = {"7 / 2": 3.5, "7 // 2": 3, "-7 // 2": -4, "7 % 3": 1, "-7 % 3": 2, "2 ** 10": 1024}
    check_answers(c, run.ns, tree, expected, "/ ได้ float เสมอ · // ปัดลง (ไปทางลบ) · ระวังชนิด 3 กับ 3.0")
    return c


def lab06(path):
    c = Checker()
    for name, times in (("Andy", 3), ("Python", 2)):
        run = run_file(path, [name, times])
        if not must_run(c, run, "str + int ทำไม่ได้ ต้องทำให้สองข้างเป็นชนิดเดียวกันก่อน"):
            return c
        border = "*" * (len(name) + 4)
        exp = [border, "* " + name + " *", border, (name + "!") * times, "Length: " + str(len(name))]
        c.check(run.lines == exp, "ป้อน {!r}, {} → ผลลัพธ์ 5 บรรทัดตรงตัวอย่าง".format(name, times),
                "ได้จริง: {}".format(run.lines))
    return c


LAB07_EXPRS = ["2 + 3 * 4", "(2 + 3) * 4", "2 ** 3 ** 2", "10 - 4 - 3", "-2 ** 2", "17 % 5 * 2",
               "7 // 2 * 2", "1 + 2 * 3 ** 2 / 9"]


def lab07(path):
    c = Checker()
    run = run_file(path)
    if not must_run(c, run):
        return c
    tree = tree_of(path)
    check_answers(c, run.ns, tree, {e: eval(e) for e in LAB07_EXPRS},
                  "ลำดับ: () → ** (ขวาไปซ้าย) → * / // % → + - · ตัวที่มี / ได้ float")
    c.check(lambda: run.ns["money"] == 90, "money สุดท้าย = 90", "100 → +50 → ×2 → −30 → //3")
    c.check(lambda: {"Add", "Mult", "Sub", "FloorDiv"} <= aug_ops(tree), "ใช้ += *= -= //= ครบ 4 แบบ",
            "เขียนแบบ money += 50 ไม่ใช่ money = money + 50")
    return c


# --------------------------------------------------------------------------
# LAB 08–14 · 🟡 กลาง
# --------------------------------------------------------------------------
def lab08(path):
    c = Checker()
    run = run_file(path)
    if not must_run(c, run):
        return c
    ns, tree = run.ns, tree_of(path)
    x = 5
    expected = {"a": (x < 6 and not (x > 4)), "b": (not (-x < 0 or x > 10)), "c": (x != 5 and x < 6),
                "d": (not (x == 5) or x <= 5), "odd_one": "d"}
    check_answers(c, ns, tree, expected, "แทน x = 5 ทีละส่วน แล้วคิด and/or/not ทีหลัง")
    c.check(lambda: ns["same"] is False, "same ได้ False (เทียบ d1 กับ d2 ตรง ๆ)", "0.1 + 0.1 + 0.1 ไม่เท่ากับ 0.3 พอดี")
    c.check(lambda: ns["epsilon"] == 10 ** -10, "epsilon = 10 ยกกำลัง -10")
    c.check(lambda: ns["close"] is True, "close ได้ True (ห่างกันน้อยกว่า epsilon)", "ระยะห่างแบบไม่คิดเครื่องหมาย ทบทวนสไลด์หน้า 29")
    c.check(lambda: "abs" in called_names(tree), "ใช้ฟังก์ชันค่าสัมบูรณ์ (ไม่คิดเครื่องหมาย)")
    return c


def lab09(path):
    c = Checker()
    for year in (2024, 2023, 1900, 2000, 2100, 2400):
        leap = (year % 4 == 0 and year % 100 != 0) or year % 400 == 0
        run = run_file(path, [year])
        if not must_run(c, run):
            return c
        line = "{} leap? {}".format(year, leap)
        c.check(line in run.lines, "ป้อน {} → \"{}\"".format(year, line), "หาร 4 ลงตัว และ ไม่ลงตัว 100 · หรือ ลงตัว 400")
    tree = tree_of(path)
    c.check(lambda: not has_node(tree, ast.If), "ไม่ใช้ if (บทนี้ยังไม่เรียน)", "เขียนเป็น Boolean expression บรรทัดเดียว")
    ops = {type(n.op).__name__ for n in ast.walk(tree) if isinstance(n, ast.BoolOp)} if tree else set()
    c.check({"And", "Or"} <= ops, "ใช้ทั้ง and และ or")
    return c


def lab10(path):
    c = Checker()
    for x, y in ((10, 2), (10, 0), (1, 4), (0, 5)):
        safe = (y != 0) and (x / y > 1)
        safe_or = (y == 0) or (x / y == 0)
        run = run_file(path, [x, y])
        if not must_run(c, run, "ZeroDivisionError? ทำให้ Python ไม่ต้องหารเลยเมื่อ y เป็น 0 (ทบทวน short-circuit ใน T6)"):
            return c
        c.check(run.lines[-2:] == ["safe: {}".format(safe), "safe_or: {}".format(safe_or)],
                "ป้อน x={}, y={} → safe: {} / safe_or: {}".format(x, y, safe, safe_or), "ได้จริง: {}".format(run.lines))
    run = run_file(path, [1, 1])
    expected = {"calls_test1": 2, "calls_test2": 1, "result_test1": False, "result_test2": False,
                "false_and_2_or_3": (False and 2 or 3)}
    check_answers(c, run.ns, tree_of(path), expected, "and หยุดทันทีที่เจอ False · or หยุดทันทีที่เจอ True")
    return c


LAB11_EXPRS = ["None", "0", "0.0", "-1", "''", "' '", "'0'", "'False'", "[]", "[0]", "{}", "()", "0j"]


def lab11(path):
    c = Checker()
    run = run_file(path)
    if not must_run(c, run):
        return c
    check_answers(c, run.ns, tree_of(path), {e: bool(eval(e)) for e in LAB11_EXPRS},
                  "ทบทวนสไลด์หน้า 34 (ทฤษฎี T6) แล้วลอง bool(ค่า) ใน Python เฉพาะข้อที่ทายผิด")
    return c


def receipt12(item, price, qty):
    return ["{:*^30}".format(" RECEIPT "),
            "{:<14}{:>5}{:>11}".format("Item", "Qty", "Price"),
            "-" * 30,
            "{:<14}{:>5}{:>11.2f}".format(item, qty, price),
            "-" * 30,
            "{:<19}{:>11.2f}".format("Total", price * qty),
            "=" * 30,
            "Thank-you-for-coming",
            "Paid in full"]


def lab12(path):
    c = Checker()
    for item, price, qty in (("Latte", 65, 2), ("Thai Tea", 45.5, 3)):
        run = run_file(path, [item, price, qty])
        if not must_run(c, run):
            return c
        exp = receipt12(item, float(price), qty)
        c.check(run.lines == exp, "ป้อน {!r}, {}, {} → ใบเสร็จตรงทุกบรรทัด".format(item, price, qty),
                "เทียบทีละบรรทัด:\n      ต้องได้ {}\n      ได้จริง {}".format(exp, run.lines))
    tree = tree_of(path)
    c.check(lambda: {"sep", "end"} <= keyword_names(tree), "ใช้ print(..., sep=...) และ print(..., end=...)")
    c.check(lambda: "format" in called_names(tree), "ใช้ .format()")
    c.check(lambda: run.ns.get("score_text") == "Correct answers: 86.36%",
            "ส่วน B: score_text = 'Correct answers: 86.36%'",
            "ใช้ {:.2%} กับ points / total · % คูณ 100 และเติมเครื่องหมาย % ให้เอง")
    c.check(lambda: any(isinstance(n, ast.Constant) and isinstance(n.value, str) and "%}" in n.value
                        for n in ast.walk(tree)) and "86.36" not in path.read_text(encoding="utf-8").split('"""')[-1],
            "ส่วน B: ใช้รูปแบบเปอร์เซ็นต์ใน format (ไม่พิมพ์ 86.36 เอง)",
            "แม่แบบต้องมีรูปแบบ % อยู่ใน {} เช่น {:.1%}")
    return c


def lab13(path):
    c = Checker()
    run = run_file(path)
    if not must_run(c, run):
        return c
    ns, tree = run.ns, tree_of(path)
    c.check(lambda: call(ns["square"], 4)[0] == 16 and call(ns["square"], -3)[0] == 9
            and call(ns["square"], 1.5)[0] == 2.25, "square(4)=16, square(-3)=9, square(1.5)=2.25",
            "ต้อง return ไม่ใช่ print")
    c.check(lambda: call(ns["hypotenuse"], 3, 4)[0] == 5.0 and call(ns["hypotenuse"], 5, 12)[0] == 13.0,
            "hypotenuse(3, 4)=5.0, hypotenuse(5, 12)=13.0", "รากที่สองของ a² + b² (ยกกำลัง 0.5 คือรากที่สอง)")
    c.check(lambda: call(ns["average3"], 1, 2, 3)[0] == 2.0 and close(call(ns["average3"], 70, 85, 90)[0], 245 / 3),
            "average3(1, 2, 3) = 2.0", "ระวังลำดับการคำนวณ ต้องบวกให้ครบก่อนแล้วค่อยหาร")

    def greet_ok():
        res, out = call(ns["greet"], "Andy")
        return res is None and out.strip() == "Hello, Andy!"
    c.check(greet_ok, "greet(\"Andy\") พิมพ์ Hello, Andy! และคืนค่า None (void function)")
    c.check(lambda: not call(ns["square"], 2)[1], "square() ไม่ print อะไร (fruitful function คืนค่าอย่างเดียว)")
    c.check(lambda: ns["result"] == 25, "result = square(5) ได้ 25", "เรียกใช้ฟังก์ชันแล้วเก็บค่าในตัวแปร")
    return c


# --------------------------------------------------------------------------
# ชุดวันที่ 15 ธ.ค. 2026 · ประกาศฟังก์ชัน + พารามิเตอร์ แล้วเรียกใช้โดยส่งค่า/ตัวแปรให้ถูก (LAB 13b–13f)
# --------------------------------------------------------------------------
def param_names(tree, name):
    fn = find_func(tree, name)
    return [a.arg for a in fn.args.args] if fn else None


def call_assigned_to(tree, var):
    """Call ตัวสุดท้ายที่ใช้กำหนดค่าให้ตัวแปร var ในระดับบนสุดของไฟล์"""
    found = None
    for node in tree.body:
        if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == var for t in node.targets):
            found = node.value if isinstance(node.value, ast.Call) else None
    return found


def arg_is(node, want):
    """want เป็น str = ต้องส่งตัวแปรชื่อนั้น · want เป็นค่าอื่น = ต้องส่งค่านั้นตรง ๆ"""
    if isinstance(want, str):
        return isinstance(node, ast.Name) and node.id == want
    return isinstance(node, ast.Constant) and node.value == want and type(node.value) is type(want)


def call_ok(node, fname, want_args):
    return (node is not None and isinstance(node.func, ast.Name) and node.func.id == fname and not node.keywords
            and len(node.args) == len(want_args) and all(arg_is(n, w) for n, w in zip(node.args, want_args)))


def check_defs(c, ns, tree, defs):
    """ฟังก์ชันต้องมีอยู่ และประกาศพารามิเตอร์ตามชื่อและลำดับที่โจทย์กำหนด"""
    for name, params in defs.items():
        got = param_names(tree, name)
        c.check(callable(ns.get(name)) and got == params,
                "def {}({}) ประกาศพารามิเตอร์ {} ตัว ชื่อและลำดับถูก".format(name, ", ".join(params), len(params)),
                "ยังไม่มีฟังก์ชัน {}".format(name) if got is None
                else "ตอนนี้ประกาศไว้ ({}) โจทย์ให้ประกาศ ({})".format(", ".join(got), ", ".join(params)))


def check_defs_unchanged(c, tree, defs):
    c.check(all(param_names(tree, k) == v for k, v in defs.items()),
            "def ทุกตัวไม่ถูกแก้", "โจทย์ให้แก้ตรงที่เรียกฟังก์ชัน ไม่ใช่แก้พารามิเตอร์ใน def")


def check_vars(c, ns, values):
    c.check(lambda: all(ns[k] == v and type(ns[k]) is type(v) for k, v in values.items()),
            "ประกาศตัวแปร " + " · ".join("{} = {!r}".format(k, v) for k, v in values.items()),
            "ประกาศตัวแปรตามชื่อและค่าที่โจทย์บอก ก่อนบรรทัดที่เรียกฟังก์ชัน")


def check_call(c, ns, tree, var, fname, want_args, exp, how, hint):
    """var ต้องได้จากการเรียก fname โดยส่งค่า/ตัวแปรตาม want_args (ครบและเรียงถูก) และได้ค่า exp"""
    c.check(call_ok(call_assigned_to(tree, var), fname, want_args),
            "{} = {}(...) {} ครบ {} ตัว".format(var, fname, how, len(want_args)), hint)
    same = (lambda v: close(v, exp)) if isinstance(exp, float) else (lambda v: v == exp)
    c.check(lambda: same(ns[var]), "{} ได้ {!r}".format(var, exp), hint)


def check_no_print(c, ns, cases):
    """fruitful function คืนค่าอย่างเดียว ไม่ print"""
    c.check(lambda: all(not call(ns[name], *args)[1] for name, args in cases),
            "ฟังก์ชันใช้ return ไม่ print ข้างใน", "ย้าย print ออกมาไว้ในโปรแกรมหลัก ในฟังก์ชันใช้ return")


def exact(got, exp):
    return type(got) is type(exp) and (close(got, exp) if isinstance(exp, float) else got == exp)


LAB13B_ANSWERS = {"square(side) → n ได้ค่า": 12, "make_tag(subject) → word ได้ค่า": "Python"}


def lab13b(path):
    c = Checker()
    run = run_file(path)
    if not must_run(c, run):
        return c
    ns, tree = run.ns, tree_of(path)
    check_defs(c, ns, tree, {"square": ["n"], "make_tag": ["word"]})
    c.check(lambda: call(ns["square"], 4)[0] == 16 and call(ns["square"], -3)[0] == 9,
            "square(4) → 16", "คืนค่า n คูณ n ด้วย return")
    c.check(lambda: call(ns["make_tag"], "python")[0] == "#python", "make_tag(\"python\") → \"#python\"",
            "ต่อข้อความด้วย + เอา \"#\" ไว้ข้างหน้า")
    check_no_print(c, ns, [("square", (2,)), ("make_tag", ("x",))])
    check_call(c, ns, tree, "a", "square", [7], 49, "ส่งค่า", "ส่งเลข 7 เข้าไปในวงเล็บตรง ๆ")
    check_vars(c, ns, {"side": 12, "subject": "Python"})
    check_call(c, ns, tree, "b", "square", ["side"], 144, "ส่งตัวแปร", "ส่งชื่อตัวแปร side เข้าไป ไม่ใช่พิมพ์ 12")
    check_call(c, ns, tree, "tag", "make_tag", ["subject"], "#Python", "ส่งตัวแปร",
               "ส่งชื่อตัวแปร subject เข้าไป ไม่ใช่พิมพ์ \"Python\"")
    c.check(all(s in run.out.split() for s in ("49", "144", "#Python")), "print a, b, tag ออกมา")
    check_answers(c, ns, tree, LAB13B_ANSWERS, "ตอนเรียก ค่าในตัวแปรที่ส่งเข้าไปจะถูกใส่ลงในพารามิเตอร์",
                  compare=exact)
    return c


LAB13C_ANSWERS = {"rectangle_area(room_width, room_length) → width ได้ค่า": 5,
                  "rectangle_area(room_width, room_length) → height ได้ค่า": 3.2,
                  "full_name(first_name, last_name) → last ได้ค่า": "Suksai",
                  "total_price(book_price, books, 35) → shipping ได้ค่า": 35}


def lab13c(path):
    c = Checker()
    run = run_file(path)
    if not must_run(c, run):
        return c
    ns, tree = run.ns, tree_of(path)
    check_defs(c, ns, tree, {"rectangle_area": ["width", "height"], "full_name": ["first", "last"],
                             "total_price": ["price", "qty", "shipping"]})
    c.check(lambda: call(ns["rectangle_area"], 4, 2.5)[0] == 10.0, "rectangle_area(4, 2.5) → 10.0")
    c.check(lambda: call(ns["full_name"], "Somchai", "Jaidee")[0] == "Somchai Jaidee",
            "full_name(\"Somchai\", \"Jaidee\") → \"Somchai Jaidee\"", "อย่าลืมเว้นวรรค 1 ช่องระหว่างชื่อกับนามสกุล")
    c.check(lambda: call(ns["total_price"], 120, 3, 40)[0] == 400, "total_price(120, 3, 40) → 400",
            "ราคา × จำนวน แล้วค่อยบวกค่าส่ง")
    check_no_print(c, ns, [("rectangle_area", (1, 1)), ("full_name", ("a", "b")), ("total_price", (1, 1, 1))])
    check_vars(c, ns, {"room_width": 5, "room_length": 3.2, "first_name": "Malee", "last_name": "Suksai",
                       "book_price": 89, "books": 4})
    check_call(c, ns, tree, "area", "rectangle_area", ["room_width", "room_length"], 16.0, "ส่งตัวแปร",
               "ส่งตัวแปร room_width และ room_length ตามลำดับพารามิเตอร์ width, height")
    check_call(c, ns, tree, "name", "full_name", ["first_name", "last_name"], "Malee Suksai", "ส่งตัวแปร",
               "ส่งตัวแปร first_name และ last_name ตามลำดับพารามิเตอร์ first, last")
    check_call(c, ns, tree, "bill", "total_price", ["book_price", "books", 35], 391, "ส่งตัวแปร 2 ตัว + ค่า 1 ค่า",
               "ส่ง book_price, books แล้วตามด้วยค่าส่งเป็นตัวเลข")
    c.check(all(s in run.out for s in ("16.0", "Malee Suksai", "391")), "print area, name, bill ออกมา")
    check_answers(c, ns, tree, LAB13C_ANSWERS, "ตัวที่ 1 ที่ส่ง → พารามิเตอร์ตัวที่ 1 ตัวที่ 2 → ตัวที่ 2 ...",
                  compare=exact)
    return c


LAB13D_ANSWERS = {"total_price(item_price, amount, fee)": "ok", "total_price(item_price, amount)": "missing",
                  "total_price(item_price, amount, fee, 20)": "too_many", "greet(customer)": "missing",
                  "greet(customer, word)": "ok", "greet()": "missing"}
LAB13D_DEFS = {"total_price": ["price", "qty", "shipping"], "greet": ["name", "greeting"]}
LAB13D_VARS = {"item_price": 150, "amount": 2, "fee": 40, "customer": "Somsri", "word": "Sawasdee"}


def lab13d(path):
    c = Checker()
    run = run_file(path)
    if not must_run(c, run, "อ่าน TypeError ว่าฟังก์ชันไหน ขาดหรือเกิน แล้วแก้ตรงที่เรียก (ห้ามแก้ def)"):
        return c
    ns, tree = run.ns, tree_of(path)
    check_answers(c, ns, tree, LAB13D_ANSWERS,
                  "นับพารามิเตอร์ใน def แล้วเทียบกับจำนวนค่าที่ส่ง: เท่ากัน น้อยกว่า หรือมากกว่า",
                  compare=lambda got, exp: isinstance(got, str) and got.strip().lower() == exp)
    check_defs_unchanged(c, tree, LAB13D_DEFS)
    check_vars(c, ns, LAB13D_VARS)
    check_call(c, ns, tree, "bill", "total_price", ["item_price", "amount", "fee"], 340, "ส่งตัวแปร",
               "total_price ประกาศพารามิเตอร์ไว้ 3 ตัว ตอนนี้ส่งไปกี่ตัว ใช้ตัวแปรที่ประกาศไว้")
    check_call(c, ns, tree, "message", "greet", ["customer", "word"], "Sawasdee, Somsri!", "ส่งตัวแปร",
               "greet ประกาศพารามิเตอร์ไว้ 2 ตัว ดูลำดับใน def ว่าตัวไหนมาก่อน")
    check_call(c, ns, tree, "bill2", "total_price", ["item_price", 3, "fee"], 490, "ส่งตัวแปรกับค่า",
               "ส่งเกินมา 1 ตัว · ราคา จำนวน 3 ชิ้น ค่าส่ง")
    return c


LAB13E_ANSWERS = {"divide(friends, food_bill) → total ได้ค่า": 5, "divide(friends, food_bill) → people ได้ค่า": 1200,
                  "power(times, number) → base ได้ค่า": 4, "power(times, number) → exponent ได้ค่า": 3}
LAB13E_DEFS = {"divide": ["total", "people"], "power": ["base", "exponent"], "introduce": ["name", "faculty"]}
LAB13E_VARS = {"food_bill": 1200, "friends": 5, "number": 3, "times": 4, "student": "Nok", "major": "Engineering"}


def lab13e(path):
    c = Checker()
    run = run_file(path)
    if not must_run(c, run):
        return c
    ns, tree = run.ns, tree_of(path)
    check_answers(c, ns, tree, LAB13E_ANSWERS,
                  "จับคู่ทีละตำแหน่ง: ตัวแรกในวงเล็บตอนเรียก → พารามิเตอร์ตัวแรกใน def",
                  compare=exact)
    check_defs_unchanged(c, tree, LAB13E_DEFS)
    check_vars(c, ns, LAB13E_VARS)
    check_call(c, ns, tree, "share", "divide", ["food_bill", "friends"], 240.0, "ส่งตัวแปรตรงลำดับ",
               "ดูใน def divide ว่าพารามิเตอร์ตัวแรกคือ total หรือ people")
    check_call(c, ns, tree, "big", "power", ["number", "times"], 81, "ส่งตัวแปรตรงลำดับ",
               "ดูใน def power ว่าตัวแรกคือฐานหรือเลขชี้กำลัง")
    check_call(c, ns, tree, "intro", "introduce", ["student", "major"], "Nok studies in Engineering",
               "ส่งตัวแปรตรงลำดับ", "ดูใน def introduce ว่าตัวแรกคือ name หรือ faculty")
    return c


LAB13F_ANSWERS = {"km_per_liter ได้ค่าจากตัวแปร": "efficiency", "people ได้ค่าจากตัวแปร": "friends"}


def lab13f(path):
    c = Checker()
    cases = [((420, 14, 33.5, 3), 335.0), ((150, 12.5, 35, 2), 210.0)]
    run = run_file(path, cases[0][0])
    if not must_run(c, run, "input() ให้ str เสมอ · ค่าที่มีทศนิยมแปลงด้วย int() ไม่ได้"):
        return c
    ns, tree = run.ns, tree_of(path)
    check_defs(c, ns, tree, {"fuel_needed": ["distance_km", "km_per_liter"],
                             "trip_cost_per_person": ["distance_km", "km_per_liter", "fuel_price", "people"]})
    c.check(lambda: close(call(ns["fuel_needed"], 420, 14)[0], 30.0) and close(call(ns["fuel_needed"], 100, 8)[0], 12.5),
            "fuel_needed(420, 14) → 30.0", "จำนวนลิตร = ระยะทาง ÷ กม.ต่อลิตร")
    c.check(lambda: close(call(ns["trip_cost_per_person"], 420, 14, 33.5, 3)[0], 335.0)
            and close(call(ns["trip_cost_per_person"], 100, 8, 40, 4)[0], 125.0),
            "trip_cost_per_person(420, 14, 33.5, 3) → 335.0", "ลิตร × ราคาต่อลิตร แล้วหารจำนวนคน")
    check_no_print(c, ns, [("fuel_needed", (10, 2)), ("trip_cost_per_person", (10, 2, 3, 1))])
    c.check(lambda: any(isinstance(n, ast.Call) and call_ok(n, "fuel_needed", ["distance_km", "km_per_liter"])
                        for n in ast.walk(find_func(tree, "trip_cost_per_person"))),
            "trip_cost_per_person เรียก fuel_needed ข้างใน ส่งพารามิเตอร์ต่อครบ 2 ตัว",
            "ส่งพารามิเตอร์ distance_km และ km_per_liter ของตัวเองต่อให้ fuel_needed")
    c.check(len(run.prompts) == 4, "⌨️ รับค่า 4 ค่าด้วย input()", "ระยะทาง กม./ลิตร ราคาน้ำมัน จำนวนคน")
    check_vars(c, ns, {"distance": 420.0, "efficiency": 14.0, "price": 33.5, "friends": 3})
    c.check(call_ok(call_assigned_to(tree, "cost"), "trip_cost_per_person", ["distance", "efficiency", "price", "friends"]),
            "cost = trip_cost_per_person(...) ส่งตัวแปรครบ 4 ตัว ตรงลำดับพารามิเตอร์",
            "ส่งตัวแปรที่เก็บค่าจาก input() เรียงให้ตรงกับพารามิเตอร์ใน def")
    for inputs, exp in cases:
        r = run if inputs == cases[0][0] else run_file(path, inputs)
        if r.error is not None:
            c.fail("⌨️ ป้อน {} แล้วโปรแกรมรันไม่จบ → {}".format(inputs, describe_error(r.error)))
            continue
        line = "Cost per person: {}".format(round(exp, 2))
        c.check(line in r.lines, "⌨️ ป้อน {} → เห็นบรรทัด \"{}\"".format(inputs, line),
                "print(\"Cost per person:\", round(cost, 2))")
    check_answers(c, ns, tree, LAB13F_ANSWERS, "ดูว่าตัวแปรที่ส่งอยู่ตำแหน่งเดียวกับพารามิเตอร์ตัวนั้น",
                  compare=lambda got, exp: isinstance(got, str) and got.strip() == exp)
    return c


def lab14(path):
    c = Checker()
    run = run_file(path)
    if not must_run(c, run):
        return c
    ns = run.ns
    c.check(lambda: ns["c_to_f"](100) == 212 and ns["c_to_f"](0) == 32, "c_to_f(100)=212, c_to_f(0)=32",
            "F = 9 / 5 * C + 32")
    c.check(lambda: close(ns["f_to_c"](212), 100) and close(ns["f_to_c"](98.6), 37), "f_to_c(212)=100, f_to_c(98.6)≈37",
            "C = (F - 32) * 5 / 9")
    ae = lambda *a, **k: ns["almost_equal"](*a, **k)  # noqa: E731
    c.check(lambda: ae(0.1 + 0.1 + 0.1, 0.3) is True and ae(1, 1.001) is False, "almost_equal(0.1*3, 0.3)=True, (1, 1.001)=False")
    c.check(lambda: ae(1, 1.001, epsilon=0.01) is True, "almost_equal(1, 1.001, epsilon=0.01) = True")
    c.check(lambda: inspect.signature(ns["almost_equal"]).parameters["epsilon"].default == 10 ** -10,
            "epsilon มีค่าเริ่มต้น 10 ** -10", "ค่าเริ่มต้นเขียนในวงเล็บของ def แบบ ชื่อ=ค่า")
    c.check(lambda: ae(ns["f_to_c"](ns["c_to_f"](37.5)), 37.5), "แปลงไปแล้วกลับมาได้ค่าเดิม (37.5)")
    c.check(lambda: ns["describe"](37) == "37.0C = 98.6F" and ns["describe"](-40) == "-40.0C = -40.0F",
            "describe(37) = \"37.0C = 98.6F\"", "ทศนิยม 1 ตำแหน่งทั้งสองค่า และต้องเรียก c_to_f")
    return c


# --------------------------------------------------------------------------
# LAB 15–20 · 🔴 ยาก
# --------------------------------------------------------------------------
PARROT_DEF = ("def parrot(voltage, state='a stiff', action='voom', type='Norwegian Blue'):\n"
              "    return voltage\n")
PARROT_CALLS = ["parrot(1000)", "parrot(voltage=1000)", "parrot(voltage=1000000, action='VOOOOOM')",
                "parrot(action='VOOOOOM', voltage=1000000)", "parrot('a million', 'bereft of life', 'jump')",
                "parrot()", "parrot(voltage=5.0, 'dead')", "parrot(110, voltage=220)", "parrot(actor='John Cleese')"]


def parrot_expected(call_src):
    env = {}
    exec(PARROT_DEF, env)
    try:
        exec(compile(call_src, "<call>", "exec"), env)
        return "ok"
    except (SyntaxError, TypeError):
        return "error"


def lab15(path):
    c = Checker()
    run = run_file(path)
    if not must_run(c, run):
        return c
    ns = run.ns
    tp = lambda *a, **k: ns["total_price"](*a, **k)  # noqa: E731
    c.check(lambda: tp(100) == 107.0, "total_price(100) = 107.0", "qty=1, vat=7, discount=0 เป็นค่าเริ่มต้น")
    c.check(lambda: tp(100, 3) == 321.0, "total_price(100, 3) = 321.0")
    c.check(lambda: tp(100, discount=10) == 96.3, "total_price(100, discount=10) = 96.3", "ลดก่อน แล้วค่อยบวก VAT · round(..., 2)")
    c.check(lambda: tp(price=50, qty=2, vat=0) == 100.0, "total_price(price=50, qty=2, vat=0) = 100.0")
    c.check(lambda: tp(200, 2, discount=50, vat=10) == 220.0, "total_price(200, 2, discount=50, vat=10) = 220.0")
    c.check(lambda: [p.default for p in inspect.signature(ns["total_price"]).parameters.values()]
            == [inspect.Parameter.empty, 1, 7, 0], "ลำดับพารามิเตอร์ (price, qty=1, vat=7, discount=0)")
    check_answers(c, ns, tree_of(path), {k: parrot_expected(k) for k in PARROT_CALLS},
                  "ทบทวนกฎการส่งอาร์กิวเมนต์ใน T9 แล้วไล่ทีละการเรียกว่าแต่ละค่าไปผูกกับพารามิเตอร์ไหน",
                  compare=lambda got, exp: isinstance(got, str) and got.strip().lower() == exp)
    return c


LAB16_SNIPPETS = {
    "s1": "x = 8\ndef f():\n    x = 5\nf()\nprint(x)\n",
    "s2": "def f(value):\n    value += 20\nvalue = 10\nf(value)\nprint(value)\n",
    "s3": ("def f(x):\n    y = 1\n    x = x + y\n    print(\"x =\", x)\n    return x\n"
           "x = 3\ny = 2\nz = f(x)\nprint(\"z =\", z)\nprint(\"x =\", x)\nprint(\"y =\", y)\n"),
    "s4": "i = 5\ndef f(arg=i):\n    print(arg)\ni = 6\nf()\n",
    "s5": "def mystery():\n    x = 2\n    y = \"101\"\n    print(y * x)\nmystery()\n",
    "s6": "x = \"CS\"\ny = 101\nprint(\"a {1}, b {0}\".format(x, y))\n",
    "s7": "def inc(n):\n    return n + 1\ncount = 0\ncount = inc(count)\ninc(count)\ncount = inc(count)\nprint(count)\n",
}


def snippet_output(src):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        exec(src, {})
    return buf.getvalue().strip()


def lab16(path):
    c = Checker()
    run = run_file(path)
    if not must_run(c, run):
        return c
    ns = run.ns
    norm = lambda s: "\n".join(ln.rstrip() for ln in s.replace("\r\n", "\n").strip().split("\n"))  # noqa: E731
    check_answers(c, ns, tree_of(path), {k: snippet_output(v) for k, v in LAB16_SNIPPETS.items()},
                  "ไล่โค้ดทีละบรรทัดในกระดาษ จดค่าของทุกตัวแปรไว้ข้าง ๆ (ทบทวน T9)",
                  compare=lambda got, exp: isinstance(got, str) and norm(got) == exp)
    c.check(lambda: ns["apply_bonus"](70) == 90 and ns["apply_bonus"](70, bonus=5) == 75,
            "apply_bonus(70)=90, apply_bonus(70, bonus=5)=75", "ฟังก์ชันต้อง return ค่าใหม่")
    c.check(lambda: ns["final_score"] == 90, "final_score = 90", "เรียก apply_bonus แล้วเก็บค่าที่มันคืนกลับมา")
    return c


def lab17(path):
    c = Checker()
    run = run_file(path)
    if not must_run(c, run):
        return c
    ns, tree = run.ns, tree_of(path)
    c.check(lambda: ns["min_max"](3, 9, 1) == (1, 9) and ns["min_max"](5, 5, 5) == (5, 5), "min_max(3, 9, 1) = (1, 9)",
            "return ค่าน้อยสุด, ค่ามากสุด")
    c.check(lambda: ns["split_time"](3725) == (1, 2, 5) and ns["split_time"](59) == (0, 0, 59), "split_time(3725) = (1, 2, 5)")
    c.check(lambda: ns["total_seconds"](1, 2, 5) == 3725, "total_seconds(1, 2, 5) = 3725")
    c.check(lambda: all(ns["total_seconds"](*ns["split_time"](n)) == n for n in (0, 59, 3725, 86399)),
            "total_seconds(*split_time(n)) == n")
    c.check(lambda: ns["swap"](1, "a") == ("a", 1), "swap(1, \"a\") = (\"a\", 1)")
    c.check(lambda: (ns["h"], ns["m"], ns["s"]) == (1, 2, 5), "h, m, s = split_time(3725) ได้ 1, 2, 5",
            "unpack ค่าที่ return ออกมาใส่ 3 ตัวแปรในบรรทัดเดียว")
    c.check(lambda: ns["hyp_from_pair"]((3, 4)) == 5.0, "hyp_from_pair((3, 4)) = 5.0")
    c.check(lambda: has_node(find_func(tree, "hyp_from_pair"), ast.Starred), "hyp_from_pair แกะ pair ด้วย * ส่งให้ hypotenuse", "ห้ามเขียน pair[0], pair[1] ให้ใช้เครื่องหมาย * แกะ tuple")
    c.check(lambda: ns["area_from_dict"]({"width": 3, "height": 4}) == 12, "area_from_dict({'width': 3, 'height': 4}) = 12")
    c.check(lambda: any(isinstance(n, ast.Call) and any(k.arg is None for k in n.keywords)
                        for n in ast.walk(find_func(tree, "area_from_dict"))), "area_from_dict ใช้ area_rect(**d)")
    return c


def lab18(path):
    c = Checker()
    run = run_file(path)
    if not must_run(c, run, "บั๊กแรกคือ SyntaxError อ่านเลขบรรทัดจาก error แล้วแก้"):
        return c
    ns = run.ns
    c.check(lambda: close(ns["circle_area"](2), 3.14159 * 4), "บั๊ก 1 · circle_area(2) ≈ 12.566", "ฟังก์ชันนี้คืนค่าอะไรออกมา? ลอง print(circle_area(2))")
    c.check(lambda: ns["to_int_sum"]("5", "2") == 7, "บั๊ก 2 · to_int_sum(\"5\", \"2\") = 7", "a_text เป็นชนิดอะไร? แล้ว + ของชนิดนั้นทำอะไร")
    c.check(lambda: ns["average"](4, 6) == 5.0, "บั๊ก 3 · average(4, 6) = 5.0", "ลองคิด 4 + 6 / 2 ด้วยมือตามลำดับการคำนวณ")
    c.check(lambda: [ns["is_teen"](a) for a in (12, 13, 19, 20)] == [False, True, True, False],
            "บั๊ก 4 · is_teen: 13 และ 19 เป็นวัยรุ่น, 12 และ 20 ไม่ใช่", "ลองแทน 13 และ 19 ลงในเงื่อนไข")
    c.check(lambda: ns["full_name"]("Jon", "Snow") == "Jon Snow", "บั๊ก 5 · full_name(\"Jon\", \"Snow\") = \"Jon Snow\"")
    c.check(lambda: ns["is_same"](0.1 * 3, 0.3) is True and ns["is_same"](1, 1.1) is False,
            "บั๊ก 6 · is_same(0.1 * 3, 0.3) = True", "0.1 * 3 กับ 0.3 เท่ากันพอดีไหม? ทบทวน LAB 08")
    return c


def lab19(path):
    c = Checker()
    run = run_file(path)
    if not must_run(c, run):
        return c
    ns, tree = run.ns, tree_of(path)
    c.check(lambda: close(ns["bmi"](70, 175), 70 / 1.75 ** 2), "bmi(70, 175) ≈ 22.857", "ส่วนสูงเป็น cm ต้องหาร 100 ก่อน")
    c.check(lambda: ns["bmi_rounded"](70, 175) == 22.9 and ns["bmi_rounded"](90, 170) == 31.1, "bmi_rounded(70, 175) = 22.9")
    c.check(lambda: ns["is_normal"](22.9) is True and ns["is_normal"](23) is False and ns["is_normal"](18.5) is True,
            "is_normal: 18.5 ≤ bmi < 23", "18.5 <= b < 23")
    c.check(lambda: [ns["days_in_february"](y) for y in (2024, 2023, 1900, 2000)] == [29, 28, 28, 29],
            "days_in_february(2024)=29, 2023=28, 1900=28, 2000=29", "True มีค่าเท่ากับ 1 · เอาผลของ is_leap ไปคำนวณ")
    c.check(lambda: ns["report"]("Andy", 70, 175) == "Andy: BMI 22.9 normal=True"
            and ns["report"]("Bo", 90, 170) == "Bo: BMI 31.1 normal=False", "report(\"Andy\", 70, 175)")
    c.check(lambda: not has_node(tree, ast.If) and not has_node(tree, ast.IfExp), "ไม่ใช้ if เลยทั้งไฟล์")
    c.check(lambda: "bmi" in called_names(find_func(tree, "bmi_rounded"))
            and "is_leap" in called_names(find_func(tree, "days_in_february"))
            and {"bmi_rounded", "is_normal"} <= called_names(find_func(tree, "report")),
            "ฟังก์ชันเรียกใช้ฟังก์ชันอื่น (ไม่เขียนสูตรซ้ำ)", "bmi_rounded→bmi · days_in_february→is_leap · report→bmi_rounded, is_normal")
    return c


def receipt20(item, price, qty=1, member_rate=0, vat=7):
    subtotal = price * qty
    after = subtotal * (1 - member_rate / 100)
    total = after * (1 + vat / 100)
    line = lambda label, amount: "{:<18}{:>12.2f}".format(label, amount)  # noqa: E731
    return "\n".join(["{:*^30}".format(" CAFE CMU "),
                      line("{} x{}".format(item, qty), subtotal),
                      line("Discount {}%".format(member_rate), subtotal - after),
                      line("VAT {}%".format(vat), total - after),
                      line("Total", total),
                      "*" * 30])


def lab20(path):
    c = Checker()
    run = run_file(path, ["Latte", "65", "2", "10"])
    if not must_run(c, run):
        return c
    ns, tree = run.ns, tree_of(path)
    c.check(lambda: ns["line_total"](65, 2) == 130 and ns["line_total"](50) == 50, "line_total(65, 2)=130, line_total(50)=50")
    c.check(lambda: close(ns["apply_discount"](200, 10), 180) and ns["apply_discount"](200) == 200,
            "apply_discount(200, 10)=180, apply_discount(200)=200")
    c.check(lambda: close(ns["add_vat"](100), 107) and close(ns["add_vat"](100, vat=10), 110), "add_vat(100)=107, add_vat(100, vat=10)=110")
    c.check(lambda: ns["format_line"]("Total", 125.19) == "{:<18}{:>12.2f}".format("Total", 125.19),
            "format_line(\"Total\", 125.19) กว้าง 30 ตัวอักษร", "\"{:<18}{:>12.2f}\".format(label, amount)")
    c.check(lambda: ns["make_receipt"]("Latte", 65, 2, member_rate=10) == receipt20("Latte", 65, 2, 10),
            "make_receipt(\"Latte\", 65, 2, member_rate=10) ตรงทุกบรรทัด")
    c.check(lambda: ns["make_receipt"]("Mocha", 70.5) == receipt20("Mocha", 70.5),
            "make_receipt(\"Mocha\", 70.5) ใช้ค่าเริ่มต้น qty=1, member_rate=0, vat=7")
    c.check(lambda: {"line_total", "apply_discount", "add_vat", "format_line"} <= called_names(find_func(tree, "make_receipt")),
            "make_receipt เรียกใช้ 4 ฟังก์ชันย่อย (divide and conquer)")
    c.check(lambda: run.out.strip() == receipt20("Latte", 65.0, 2, 10),
            "รันทั้งไฟล์ ป้อน Latte / 65 / 2 / 10 → พิมพ์ใบเสร็จถูกต้อง",
            "ต้องได้:\n{}\n      ได้จริง:\n{}".format(receipt20("Latte", 65.0, 2, 10), run.out.strip()))
    run2 = run_file(path, ["Thai Tea", "45.5", "3", "0"])
    c.check(lambda: run2.error is None and run2.out.strip() == receipt20("Thai Tea", 45.5, 3, 0),
            "ป้อน Thai Tea / 45.5 / 3 / 0 → ใบเสร็จถูกต้อง")
    return c


# --------------------------------------------------------------------------
# LAB 21 · 🟡 เสริม (ทำต่อจาก LAB 14)
# --------------------------------------------------------------------------
LAB21_KINDS = ["x = 5", "x + 2", "x == 10", "y = x + 2", "x += 1", "len('hello') + 1", "'CS' * 2"]

LAB21_SNIPPETS = {
    "p1": "x = 10\nx * 2\nx + 1\nprint(x)\n",
    "p2": "r = print(\"hi\")\nprint(r)\n",
    "p3": "def double(n):\n    return n * 2\nn = 3\ndouble(n)\nprint(n)\n",
    "p4": "def double(n):\n    return n * 2\nprint(double(3) + double(4))\n",
    "p5": "def show(n):\n    print(n * 2)\ntotal = show(5)\nprint(total)\n",
}


def kind_of(code):
    """expression = เอาไปไว้ขวามือของ = ได้"""
    try:
        compile("_v = ({})".format(code), "<kind>", "exec")
        return "expression"
    except SyntaxError:
        return "statement"


def discarded_exprs(tree):
    """บรรทัดที่คำนวณค่าแล้วไม่ได้เก็บ (ไม่นับการเรียกฟังก์ชันและ docstring)"""
    return [n.lineno for n in ast.walk(tree)
            if isinstance(n, ast.Expr) and not isinstance(n.value, (ast.Call, ast.Constant))]


def lab21(path):
    c = Checker()
    run = run_file(path)
    if not must_run(c, run):
        return c
    ns, tree = run.ns, tree_of(path)
    expected = {k: kind_of(k) for k in LAB21_KINDS}
    expected.update({k: snippet_output(src) for k, src in LAB21_SNIPPETS.items()})
    norm = lambda v: v.strip().lower() if isinstance(v, str) else v  # noqa: E731
    check_answers(c, ns, tree, expected,
                  "ส่วน A: ลองนึกว่าเอาไปไว้หลัง y = ได้ไหม · ส่วน B: ไล่ทีละบรรทัดว่าค่าไหนถูกเก็บ และ print คืนค่าอะไร",
                  compare=lambda got, exp: isinstance(got, str) and
                  (norm(got) == exp if exp in ("statement", "expression") else got.strip() == exp))
    c.check(lambda: abs(ns["final_price"] - 120.0) < 1e-9, "ส่วน C: final_price = 120.0",
            "ผลของแต่ละบรรทัดหายไป ต้องเก็บไว้ก่อนคำนวณขั้นถัดไป")
    c.check(lambda: sum(isinstance(n, (ast.Assign, ast.AugAssign)) and any(
                isinstance(t, ast.Name) and t.id == "price"
                for t in (n.targets if isinstance(n, ast.Assign) else [n.target]))
                for n in tree.body) >= 3,
            "ส่วน C: price ถูกเปลี่ยนค่าทีละขั้น (ลดราคา แล้วบวกค่าส่ง)",
            "เก็บผลกลับเข้าตัวแปรเดิมทีละขั้น ห้ามพิมพ์ 120.0 ตรง ๆ")
    c.check(lambda: abs(ns["add_vat"](100) - 107.0) < 1e-9 and abs(ns["add_vat"](200) - 214.0) < 1e-9,
            "ส่วน C: add_vat(100) ≈ 107.0 และ add_vat(200) ≈ 214.0", "ฟังก์ชันต้อง return ค่าที่คำนวณ")
    left = discarded_exprs(tree)
    c.check(not left, "ไม่มีบรรทัดที่คำนวณแล้วทิ้งค่า",
            "บรรทัด {} ยังคำนวณแล้วไม่ได้เก็บหรือ return".format(", ".join(map(str, left))))
    return c


# --------------------------------------------------------------------------
# ทะเบียน LAB
# --------------------------------------------------------------------------
EASY, MID, HARD = "🟢", "🟡", "🔴"
LABS = {
    1: (EASY, "ตั้งชื่อตัวแปรให้ถูกกฎ", "lab01_variable_names.py", lab01),
    2: (EASY, "พื้นที่วงกลม ตั้งชื่อให้สื่อความหมาย", "lab02_circle_area.py", lab02),
    3: (EASY, "นักสืบ type()", "lab03_type_detective.py", lab03),
    4: (EASY, "input() ให้ str เสมอ", "lab04_input_convert.py", lab04),
    5: (EASY, "/ // % แปลงวินาที", "lab05_time_convert.py", lab05),
    6: (EASY, "ตัวดำเนินการกับ str ป้ายชื่อ", "lab06_name_banner.py", lab06),
    7: (EASY, "ลำดับการคำนวณ + กระปุกออมสิน", "lab07_precedence.py", lab07),
    8: (MID, "Boolean และกับดัก float", "lab08_compare_float.py", lab08),
    9: (MID, "and / or / not ปีอธิกสุรทิน", "lab09_leap_year.py", lab09),
    10: (MID, "Short-circuit หารอย่างปลอดภัย", "lab10_short_circuit.py", lab10),
    11: (MID, "ค่าความจริงของทุกอย่าง", "lab11_truthiness.py", lab11),
    12: (MID, "print + format ใบเสร็จ", "lab12_receipt_format.py", lab12),
    13: (MID, "ฟังก์ชันแรก def / return", "lab13_first_functions.py", lab13),
    14: (MID, "ฟังก์ชันแปลงอุณหภูมิ", "lab14_temperature.py", lab14),
    15: (HARD, "Keyword argument + ค่าเริ่มต้น", "lab15_keyword_default.py", lab15),
    16: (HARD, "Scope ทายผลลัพธ์", "lab16_scope_predict.py", lab16),
    17: (HARD, "Unpacking อาร์กิวเมนต์และค่าคืน", "lab17_unpacking.py", lab17),
    18: (HARD, "ล่าบั๊ก 7 ตัว", "lab18_debug_hunt.py", lab18),
    19: (HARD, "แบ่งงานเป็นฟังก์ชัน BMI", "lab19_bmi_divide_conquer.py", lab19),
    20: (HARD, "Capstone ใบเสร็จร้านกาแฟ", "lab20_capstone_cafe.py", lab20),
    21: (MID, "Statement กับ Expression", "lab21_statement_expression.py", lab21),
}

# ชุดฝึกเพิ่มเติม (ไม่นับใน all) อยู่ในโฟลเดอร์ย่อย labs/labNN_เพิ่มเติม/
EXTRA = {
    "1b": (EASY, "ตั้งชื่อตัวแปร ชุดเพิ่มเติม 1 ประวัตินักศึกษา", "lab01_เพิ่มเติม/lab01b_student_profile.py",
           lambda path: check_names(path, LAB01_SPECS["1b"])),
    "1c": (EASY, "ตั้งชื่อตัวแปร ชุดเพิ่มเติม 2 ร้านกาแฟ", "lab01_เพิ่มเติม/lab01c_cafe_order.py",
           lambda path: check_names(path, LAB01_SPECS["1c"])),
    "2b": (EASY, "ตั้งชื่อให้สื่อความหมาย ชุดเพิ่มเติม 1 ขับรถไปเที่ยว", "lab02_เพิ่มเติม/lab02b_road_trip.py",
           lambda path: check_rename(path, LAB02_SPECS["2b"])),
    "2c": (EASY, "ตั้งชื่อให้สื่อความหมาย ชุดเพิ่มเติม 2 ลดราคาเสื้อ", "lab02_เพิ่มเติม/lab02c_discount.py",
           lambda path: check_rename(path, LAB02_SPECS["2c"])),
    "2d": (EASY, "ตั้งชื่อให้สื่อความหมาย ชุดเพิ่มเติม 3 ค่าไฟฟ้า", "lab02_เพิ่มเติม/lab02d_electric_bill.py",
           lambda path: check_rename(path, LAB02_SPECS["2d"])),
    "2e": (EASY, "ตั้งชื่อให้สื่อความหมาย ชุดเพิ่มเติม 4 หารค่าอาหาร", "lab02_เพิ่มเติม/lab02e_split_bill.py",
           lambda path: check_rename(path, LAB02_SPECS["2e"])),
    "2f": (EASY, "ตั้งชื่อให้สื่อความหมาย ชุดเพิ่มเติม 5 ดอกเบี้ยเงินฝาก", "lab02_เพิ่มเติม/lab02f_interest.py",
           lambda path: check_rename(path, LAB02_SPECS["2f"])),
    # ชุดวันที่ 9 ธ.ค. 2026 อยู่ในโฟลเดอร์ labs/lab_09_12_2026/
    "2g": (EASY, "ตั้งชื่อให้สื่อความหมาย ชุดเพิ่มเติม 6 น้ำมันรถ", "lab_09_12_2026/lab02g_fuel.py",
           lambda path: check_rename(path, LAB02_SPECS["2g"])),
    "2h": (EASY, "ตั้งชื่อให้สื่อความหมาย ชุดเพิ่มเติม 7 คะแนนสอบ", "lab_09_12_2026/lab02h_exam_percent.py",
           lambda path: check_rename(path, LAB02_SPECS["2h"])),
    "2i": (EASY, "ตั้งชื่อให้สื่อความหมาย ชุดเพิ่มเติม 8 เก็บเงินซื้อโทรศัพท์", "lab_09_12_2026/lab02i_saving_goal.py",
           lambda path: check_rename(path, LAB02_SPECS["2i"])),
    "4b": (EASY, "input() ให้ str เสมอ ชุดเพิ่มเติม 1 อายุและคะแนน", "lab_09_12_2026/lab04b_age_score.py",
           lambda path: check_inputs(path, LAB04_SPECS["4b"])),
    "4c": (EASY, "input() ให้ str เสมอ ชุดเพิ่มเติม 2 ร้านกาแฟ", "lab_09_12_2026/lab04c_coffee_shop.py",
           lambda path: check_inputs(path, LAB04_SPECS["4c"])),
    "4d": (EASY, "input() ให้ str เสมอ ชุดเพิ่มเติม 3 เปรียบเทียบตัวเลข", "lab_09_12_2026/lab04d_compare_numbers.py",
           lambda path: check_inputs(path, LAB04_SPECS["4d"])),
    # ชุดวันที่ 11 ธ.ค. 2026 อยู่ในโฟลเดอร์ labs/lab_11_12_2026/
    "2j": (EASY, "ตั้งชื่อให้สื่อความหมาย ชุดเพิ่มเติม 9 ดาวน์โหลดเกม", "lab_11_12_2026/lab02j_download.py",
           lambda path: check_rename(path, LAB02_SPECS["2j"])),
    "2k": (EASY, "ตั้งชื่อให้สื่อความหมาย ชุดเพิ่มเติม 10 ราคามังคุด", "lab_11_12_2026/lab02k_fruit_price.py",
           lambda path: check_rename(path, LAB02_SPECS["2k"])),
    "2l": (EASY, "ตั้งชื่อให้สื่อความหมาย ชุดเพิ่มเติม 11 แลกเงินกลับบ้าน", "lab_11_12_2026/lab02l_exchange.py",
           lambda path: check_rename(path, LAB02_SPECS["2l"])),
    # ชุดวันที่ 14 ธ.ค. 2026 อยู่ในโฟลเดอร์ labs/lab_14_12_2026/
    "2m": (EASY, "ตั้งชื่อให้สื่อความหมาย ชุดเพิ่มเติม 12 วิ่งมินิมาราธอน", "lab_14_12_2026/lab02m_running_pace.py",
           lambda path: check_rename(path, LAB02_SPECS["2m"])),
    "2n": (EASY, "ตั้งชื่อให้สื่อความหมาย ชุดเพิ่มเติม 13 ภาษีมูลค่าเพิ่ม", "lab_14_12_2026/lab02n_vat.py",
           lambda path: check_rename(path, LAB02_SPECS["2n"])),
    "2o": (EASY, "ตั้งชื่อให้สื่อความหมาย ชุดเพิ่มเติม 14 งาน part-time", "lab_14_12_2026/lab02o_part_time.py",
           lambda path: check_rename(path, LAB02_SPECS["2o"])),
    # ชุดวันที่ 15 ธ.ค. 2026 อยู่ในโฟลเดอร์ labs/lab_15_12_2026/ (ประกาศพารามิเตอร์ + เรียกใช้โดยส่งค่า/ตัวแปรให้ถูก)
    "13b": (MID, "ส่งค่า หรือส่งตัวแปร เข้าไปในฟังก์ชัน", "lab_15_12_2026/lab13b_value_or_variable.py", lab13b),
    "13c": (MID, "หลายพารามิเตอร์ ส่งหลายตัวแปร", "lab_15_12_2026/lab13c_many_variables.py", lab13c),
    "13d": (MID, "ส่งให้ครบตามพารามิเตอร์ ไม่ขาด ไม่เกิน", "lab_15_12_2026/lab13d_count_arguments.py", lab13d),
    "13e": (MID, "ส่งตัวแปรให้ตรงลำดับพารามิเตอร์", "lab_15_12_2026/lab13e_argument_order.py", lab13e),
    "13f": (MID, "รวมทุกอย่าง รับค่า เก็บตัวแปร ส่งเข้าฟังก์ชัน", "lab_15_12_2026/lab13f_trip_cost.py", lab13f),
}


def run_lab(n, folder, verbose=True):
    level, title, fname, fn = LABS[n] if n in LABS else EXTRA[n]
    path = folder / fname
    if verbose:
        label = n.zfill(3) if isinstance(n, str) else "{:02d}".format(n)
        print("\n{} LAB {} · {}  ({})".format(level, label, title, path.relative_to(HERE.parent)))
    if not path.exists():
        if verbose:
            print("  ❌ ไม่พบไฟล์")
        return False
    c = fn(path)
    if verbose:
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
    nums = list(LABS) if args == ["all"] else [a.lower() if a.lower() in EXTRA else int(a) for a in args]
    results = {n: run_lab(n, folder) for n in nums}
    if len(nums) > 1:
        print("\n" + "=" * 46)
        print("สรุปคะแนน")
        for level, name in ((EASY, "ง่าย  LAB 01–07     "), (MID, "กลาง LAB 08–14 · 21"), (HARD, "ยาก  LAB 15–20     ")):
            ns = [n for n in nums if n in LABS and LABS[n][0] == level]
            if ns:
                marks = " ".join("{:02d}{}".format(n, "✅" if results[n] else "·") for n in ns)
                print("{} {}  {}/{}   {}".format(level, name, sum(results[n] for n in ns), len(ns), marks))
        extra = [n for n in nums if n in EXTRA]
        if extra:
            marks = " ".join("{}{}".format(n, "✅" if results[n] else "·") for n in extra)
            print("➕ ชุดเพิ่มเติม            {}/{}   {}".format(sum(results[n] for n in extra), len(extra), marks))
        total = sum(results.values())
        print("รวม {}/{} LAB".format(total, len(nums)))
    return 0 if all(results.values()) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
