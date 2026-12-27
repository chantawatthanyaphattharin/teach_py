#!/usr/bin/env python3
"""ตัวตรวจ LAB อัตโนมัติ · บท 03 Iterations (Lecture 4 + Iteration with Prime Number)

วิธีใช้ (เปิด terminal ในโฟลเดอร์ 03_iterations/02_lab)
    python check.py 1            ตรวจ LAB 1
    python check.py 1 2 3        ตรวจหลาย LAB
    python check.py all          ตรวจทั้ง 15 LAB + สรุปคะแนน
    python check.py all --solution   (สำหรับผู้สอน) ตรวจไฟล์เฉลยใน ../_solution

ใช้แค่ Python 3.8+ ไม่ต้องติดตั้งอะไรเพิ่ม
ไฟล์นี้ใช้เครื่องมือร่วมกับตัวตรวจของบท 01 จึงต้องมีโฟลเดอร์ 01_basic-python อยู่ข้างกัน

บทนี้มีการวนซ้ำ ถ้าโปรแกรมวนไม่จบ (infinite loop) ตัวตรวจจะหยุดให้เองภายในไม่กี่วินาที
"""
import ast
import contextlib
import importlib.util
import os
import sys
import time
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
        sys.exit("❌ ไม่พบ {}\n   ตัวตรวจบทนี้ใช้เครื่องมือร่วมกับบท 01 ต้องดาวน์โหลดทั้งโปรเจกต์ ไม่ใช่เฉพาะโฟลเดอร์ 03".format(path))
    spec = importlib.util.spec_from_file_location(name, str(path))
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


_base = load_ch01("check.py", "check_ch01")
Checker, describe_error, must_run, check_answers = _base.Checker, _base.describe_error, _base.must_run, _base.check_answers
tree_of, find_func, called_names, has_node, close = (
    _base.tree_of, _base.find_func, _base.called_names, _base.has_node, _base.close)


# --------------------------------------------------------------------------
# กันโปรแกรมวนไม่จบ: นับบรรทัดที่โค้ดของนักศึกษาทำ ถ้าเกินกำหนดให้หยุด
# --------------------------------------------------------------------------
MAX_LINES = 3_000_000
MAX_SECONDS = 8


class TooLong(Exception):
    """โปรแกรมทำงานนานเกินไป (น่าจะวนไม่จบ)"""


def _norm(p):
    return os.path.normcase(os.path.abspath(p))


@contextlib.contextmanager
def step_limit(filename):
    target = _norm(filename)
    count, start = [0], time.perf_counter()

    def local(frame, event, arg):
        if event == "line":
            count[0] += 1
            if count[0] > MAX_LINES or (count[0] % 50000 == 0 and time.perf_counter() - start > MAX_SECONDS):
                raise TooLong("โปรแกรมทำงานไม่จบ (เกิน {:,} บรรทัด หรือ {} วินาที) น่าจะวนไม่รู้จบ "
                              "เช็กว่าตัวแปรในเงื่อนไขของ while เปลี่ยนค่าทุกรอบไหม".format(MAX_LINES, MAX_SECONDS))
        return local

    def global_trace(frame, event, arg):
        return local if _norm(frame.f_code.co_filename) == target else None

    old = sys.gettrace()
    sys.settrace(global_trace)
    try:
        yield
    finally:
        sys.settrace(old)


MAX_OUTPUT_LINES = 200


def run_file(path, inputs=()):
    """รันไฟล์ของนักศึกษา (ป้อน input ให้) โดยมีเพดานกันวนไม่จบ และตัดผลลัพธ์ที่ยาวเกินไป"""
    with step_limit(str(path)):
        run = _base.run_file(path, inputs)
    out_lines = run.out.splitlines()
    if len(out_lines) > MAX_OUTPUT_LINES:
        run.out = "\n".join(out_lines[:MAX_OUTPUT_LINES] +
                            ["... (พิมพ์ออกมา {:,} บรรทัด แสดงแค่ {} บรรทัดแรก)".format(len(out_lines), MAX_OUTPUT_LINES)])
    return run


def call(fn, *args, **kwargs):
    code = getattr(fn, "__code__", None)
    if code is None:
        return _base.call(fn, *args, **kwargs)
    with step_limit(code.co_filename):
        return _base.call(fn, *args, **kwargs)


# --------------------------------------------------------------------------
# เครื่องมือตรวจ
# --------------------------------------------------------------------------
LOOPS = (ast.For, ast.While)


def loops_in(node):
    return [n for n in ast.walk(node) if isinstance(n, LOOPS)] if node is not None else []


def has_nested_loop(node):
    for n in loops_in(node):
        if any(loops_in(b) for b in n.body):
            return True
    return False


def same(got, exp):
    """ข้อความ bool list ต้องตรงทั้งชนิดและค่า · ตัวเลขทศนิยมยอมให้คลาดเคลื่อนเล็กน้อย"""
    if isinstance(exp, (bool, str, list)):
        return type(got) is type(exp) and got == exp
    if isinstance(exp, int):
        return type(got) is int and got == exp
    return close(got, exp)


class HintOnce:
    def __init__(self, hint):
        self.hint = hint

    def add(self, text):
        out = text + ("  · " + self.hint if self.hint else "")
        self.hint = ""
        return out


def short(lines, limit=6):
    shown = " / ".join(lines[:limit])
    return shown + (" / ... (รวม {} บรรทัด)".format(len(lines)) if len(lines) > limit else "")


def check_io(c, path, cases, hint=""):
    """รันโปรแกรมด้วย input แต่ละชุด แล้วเทียบบรรทัดที่พิมพ์ · cases = [(inputs, [บรรทัดที่ต้องได้])]"""
    once = HintOnce(hint)
    for inputs, expected in cases:
        run = run_file(path, inputs)
        label = "ป้อน {} → {}".format(", ".join(str(x) or "(ว่าง)" for x in inputs) or "(ไม่มี)", short(expected))
        if run.error is not None:
            extra = " (โปรแกรมถาม input() มากกว่าที่ป้อนให้ ถามจนครบแล้วควรหยุด)" if isinstance(run.error, EOFError) else ""
            c.fail(label, once.add("เกิด " + describe_error(run.error) + extra))
        elif run.lines == expected:
            c.check(True, label)
        else:
            c.fail(label, once.add("ได้จริง: " + (short(run.lines) or "(ไม่มีอะไรพิมพ์ออกมา)")))


def check_calls(c, ns, name, cases, hint=""):
    """เรียกฟังก์ชันด้วยข้อมูลหลายชุด · cases = [(args, ค่าที่ต้องได้)]"""
    fn = ns.get(name)
    if not callable(fn):
        c.fail("ไม่พบฟังก์ชัน {}()".format(name), "ห้ามเปลี่ยนชื่อฟังก์ชันในไฟล์โจทย์")
        return
    once, printed = HintOnce(hint), False
    for args, exp in cases:
        shown = repr(exp) if not (isinstance(exp, list) and len(exp) > 12) else "[{} ตัว: {} ... {}]".format(len(exp), exp[0], exp[-1])
        label = "{}({}) → {}".format(name, ", ".join(map(repr, args)), shown)
        try:
            got, out = call(fn, *args)
        except Exception as e:  # noqa: BLE001 - รายงานทุก error ให้นักศึกษา
            c.fail(label, once.add("เกิด " + describe_error(e)))
            continue
        printed = printed or bool(out)
        if same(got, exp):
            c.check(True, label)
        else:
            got_txt = repr(got) if not (isinstance(got, list) and len(got) > 12) else "list {} ตัว".format(len(got))
            c.fail(label, once.add("ได้จริง: {}{}".format(got_txt, " (ยังไม่ได้ return ในกรณีนี้)" if got is None else "")))
    if printed:
        c.fail("{}() ต้อง return ไม่ใช่ print".format(name), "ฟังก์ชันส่งค่ากลับด้วย return แล้วให้คนเรียกเป็นคน print")


def answers_once(c, *args, **kwargs):
    """check_answers ของบท 01 แต่แสดงคำใบ้แค่ข้อแรกที่ผิด จะได้ไม่ซ้ำทุกบรรทัด"""
    start = len(c.items)
    check_answers(c, *args, **kwargs)
    seen = False
    for i in range(start, len(c.items)):
        ok, msg, hint = c.items[i]
        if not ok and hint:
            if seen:
                c.items[i] = (ok, msg, "")
            seen = True


def tokens(s):
    return " ".join(str(s).split())


def compare_output(got, exp):
    """คำตอบทายผล: ตัวเลขต้องเป็น int · ข้อความเทียบแบบไม่สนช่องว่างและการขึ้นบรรทัด"""
    if isinstance(exp, int):
        return type(got) is int and got == exp
    return isinstance(got, str) and tokens(got) == tokens(exp)


def snippet_output(src):
    import io
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        exec(src, {})
    return buf.getvalue()


def check_snippets(c, path, snippets, hint, counts=()):
    """LAB ทายผล: ANSWERS[key] = สิ่งที่โปรแกรม key พิมพ์ (หรือจำนวนบรรทัด ถ้า key อยู่ใน counts)"""
    run = run_file(path)
    if not must_run(c, run):
        return
    expected = {}
    for key, src in snippets.items():
        out = snippet_output(src)
        expected[key] = len([ln for ln in out.splitlines() if ln.strip()]) if key in counts else out.strip()
    answers_once(c, run.ns, tree_of(path), expected, hint, compare=compare_output)


def uses(tree, kind):
    return has_node(tree, kind)


# --------------------------------------------------------------------------
# LAB 01–05 · 🟢 ง่าย
# --------------------------------------------------------------------------
LAB01_KEYS = ["list(range(5))", "list(range(1, 10))", "list(range(1, 10, 2))", "list(range(10, 1, -2))",
              "list(range(3, 8))", "list(range(5, 0, -1))", "list(range(0, 20, 5))", "list(range(4, 4))"]


def lab01(path):
    c = Checker()
    run = run_file(path)
    if not must_run(c, run):
        return c
    expected = {k: " ".join(map(str, eval(k))) for k in LAB01_KEYS}
    expected["len(range(2, 20, 3))"] = len(range(2, 20, 3))
    answers_once(c, run.ns, tree_of(path), expected,
                  "range(start, stop, step): เริ่มที่ start · หยุดก่อนถึง stop (ไม่รวม stop) · ถ้าไม่มีตัวเลขเลยตอบ \"\"",
                  compare=compare_output)
    return c


def lab02(path):
    c = Checker()
    if not must_run(c, run_file(path, [3])):
        return c
    check_io(c, path, [([n], ["{} x {} = {}".format(n, i, n * i) for i in range(1, 13)]) for n in (3, 7, 12, 0, -2)],
             "range(1, 13) ให้เลข 1 ถึง 12 · ช่องว่างรอบ x และ = ต้องตรงตัวอย่าง")
    tree = tree_of(path)
    c.check(uses(tree, ast.For), "ใช้ for วนซ้ำ (ไม่ได้ print 12 บรรทัดเอง)", "for i in range(1, 13):")
    prints = sum(1 for n in ast.walk(tree) if isinstance(n, ast.Call) and getattr(n.func, "id", "") == "print")
    c.check(prints <= 2, "เขียน print ในโค้ดไม่เกิน 2 ที่", "ให้ลูปทำซ้ำแทนการพิมพ์ print หลายบรรทัด")
    return c


def lab03(path):
    c = Checker()
    if not must_run(c, run_file(path, [10])):
        return c

    def lines(n):
        return ["Sum 1 to {} = {}".format(n, sum(range(1, n + 1))),
                "Even sum = {}".format(sum(range(2, n + 1, 2))),
                "Multiples of 3 = {}".format(len(range(3, n + 1, 3)))]
    check_io(c, path, [([n], lines(n)) for n in (10, 100, 1, 2, 0)],
             "ตั้งตัวสะสมเป็น 0 ก่อนลูป แล้วบวก/นับในลูป · พิมพ์หลังลูปจบ (ไม่เยื้อง)")
    tree = tree_of(path)
    c.check(bool(loops_in(tree)), "ใช้ลูปสะสมค่า")
    c.check(not ({"sum", "len"} & called_names(tree)), "ไม่ใช้ sum() หรือ len() ช่วย", "ฝึกสะสมค่าเองด้วย total = total + i")
    return c


def lab04(path):
    c = Checker()
    if not must_run(c, run_file(path, [200, 50])):
        return c

    def lines(goal, per_day):
        out, total, day = [], 0, 0
        while total < goal:
            day += 1
            total += per_day
            out.append("Day {}: {} baht".format(day, total))
        return out + ["Reached {} baht in {} days".format(goal, day)]
    check_io(c, path, [([g, d], lines(g, d)) for g, d in ((200, 50), (210, 50), (100, 100), (35, 10), (0, 50))],
             "วนต่อเมื่อเงินยังไม่ถึงเป้า (total < goal) · ในลูปต้องเพิ่มทั้ง day และ total")
    tree = tree_of(path)
    c.check(uses(tree, ast.While), "ใช้ while (ไม่รู้ล่วงหน้าว่าต้องกี่วัน)", "while total < goal:")
    return c


LAB05_SNIPPETS = {
    "b1": "for i in range(5):\n    if i == 3:\n        break\n    print(i)\n",
    "b2": "for i in range(5):\n    if i == 3:\n        continue\n    print(i)\n",
    "b3": "for i in range(5):\n    print(i)\n    continue\n    print(i ** 2)\n",
    "b4": "n = 0\nwhile True:\n    n = n + 2\n    if n > 7:\n        break\nprint(n)\n",
    "b5": "for i in range(1, 10):\n    if i % 2 == 0:\n        continue\n    if i > 6:\n        break\n    print(i)\n",
    "b6": "total = 0\nfor i in range(10):\n    if i % 3 == 0:\n        continue\n    total = total + i\nprint(total)\n",
}


def lab05(path):
    c = Checker()
    check_snippets(c, path, LAB05_SNIPPETS,
                   "break ออกจากลูปทันที · continue ข้ามบรรทัดที่เหลือของรอบนี้ แล้วไปรอบถัดไป · คั่นตัวเลขด้วยช่องว่าง")
    return c


# --------------------------------------------------------------------------
# LAB 06–10 · 🟡 กลาง
# --------------------------------------------------------------------------
def lab06(path):
    c = Checker()
    if not must_run(c, run_file(path, ["done"])):
        return c

    def lines(entries):
        out, total, count = [], 0, 0
        for e in entries:
            if e == "done":
                break
            if e.isdigit():
                total += int(e)
                count += 1
            else:
                out.append("Invalid input")
        return out + (["{} {} {}".format(total, count, total / count)] if count else ["No numbers entered"])
    cases = [["4", "5", "bad data", "7", "done"], ["done"], ["10", "done"], ["x", "-3", "20", "done"], ["0", "0", "done"]]
    check_io(c, path, [(e, lines(e)) for e in cases],
             "เช็ก done ก่อนแปลงเป็นตัวเลข · ใช้ .isdigit() แยกข้อความที่ไม่ใช่ตัวเลข · ไม่มีตัวเลขเลยห้ามหาร")
    tree = tree_of(path)
    c.check(uses(tree, ast.While) and uses(tree, ast.Break), "ใช้ while True คู่กับ break", "วนรับไปเรื่อย ๆ แล้ว break เมื่อเจอ done")
    return c


def lab07(path):
    c = Checker()
    if not must_run(c, run_file(path, ["python"])):
        return c

    def lines(entries):
        out = []
        for i, e in enumerate(entries[:3]):
            if e == "python":
                return out + ["Welcome!"]
            out.append("Wrong password. {} tries left.".format(2 - i))
        return out + ["Account locked."]
    cases = [["python"], ["a", "python"], ["a", "b", "python"], ["a", "b", "c"], ["Python", "PYTHON", "python"]]
    check_io(c, path, [(e, lines(e)) for e in cases],
             "ถูกแล้วต้อง break ทันที (ไม่ถามต่อ) · ผิดครบ 3 ครั้งค่อยพิมพ์ Account locked. ครั้งเดียว")
    tree = tree_of(path)
    c.check(uses(tree, ast.Break), "ใช้ break ออกจากลูปเมื่อรหัสถูก")
    return c


def lab08(path):
    c = Checker()
    if not must_run(c, run_file(path, [4321])):
        return c

    def lines(n):
        digits = len(str(n))
        return ["Digits: {}".format(digits), "Sum of digits: {}".format(sum(map(int, str(n)))),
                "Reversed: {}".format(int(str(n)[::-1]))]
    check_io(c, path, [([n], lines(n)) for n in (4321, 7, 1200, 90817, 0)],
             "n % 10 คือหลักสุดท้าย · n // 10 ตัดหลักสุดท้ายทิ้ง · 0 มี 1 หลัก")
    tree = tree_of(path)
    c.check(uses(tree, ast.While), "ใช้ while ตัดหลักทีละหลัก")
    c.check(not ({"str", "len"} & called_names(tree)), "ไม่แปลงเป็นข้อความ (ไม่ใช้ str() หรือ len())",
            "ฝึกใช้ // และ % กับตัวเลขตรง ๆ")
    return c


def lab09(path):
    c = Checker()
    if not must_run(c, run_file(path, [5])):
        return c

    def lines(n):
        return [str(i) * i for i in range(1, n + 1)] + ["*" * k for k in range(n, 0, -1)]
    check_io(c, path, [([n], lines(n)) for n in (5, 1, 3, 9)],
             "ลูปนอกนับบรรทัด ลูปในพิมพ์ทีละตัวด้วย end=\"\" แล้ว print() ขึ้นบรรทัดใหม่หลังลูปใน")
    tree = tree_of(path)
    c.check(has_nested_loop(tree), "ใช้ลูปซ้อนลูป")

    def no_string_repeat():
        for n in ast.walk(tree):
            if isinstance(n, ast.BinOp) and isinstance(n.op, ast.Mult):
                for side in (n.left, n.right):
                    if (isinstance(side, ast.Constant) and isinstance(side.value, str)) or \
                            (isinstance(side, ast.Call) and getattr(side.func, "id", "") == "str"):
                        return False
        return True
    c.check(no_string_repeat, "ไม่ใช้ข้อความคูณจำนวน (เช่น \"*\" * 5)", "ฝึกให้ลูปในพิมพ์ทีละตัวแทน")
    return c


LAB10_SNIPPETS = {
    "n1": "for i in range(4):\n    for j in range(i):\n        print(\"hi\")\n",
    "n2": "for i in range(2, 5):\n    for j in range(3):\n        print(\"*\")\n",
    "n3": "for i in range(3):\n    for j in range(3):\n        if j == i:\n            break\n        print(i, j)\n",
    "n4": "for i in range(3):\n    for j in range(3):\n        if j == i:\n            continue\n        print(i, j)\n",
    "n5": "for i in range(3):\n    for i in range(2):\n        pass\n    print(i)\n",
    "n6": "total = 0\nfor i in range(1, 4):\n    for j in range(1, 4):\n        total = total + i * j\nprint(total)\n",
}


def lab10(path):
    c = Checker()
    check_snippets(c, path, LAB10_SNIPPETS,
                   "ลูปในวิ่งครบทุกรอบ ต่อ 1 รอบของลูปนอก · break/continue มีผลแค่ลูปที่อยู่ใกล้ที่สุด",
                   counts=("n1", "n2"))
    return c


# --------------------------------------------------------------------------
# LAB 11–15 · 🔴 ยาก
# --------------------------------------------------------------------------
def lab11(path):
    c = Checker()
    run = run_file(path)
    if not must_run(c, run, "บั๊กแรกคือ SyntaxError อ่านเลขบรรทัดจาก error แล้วแก้ก่อน"):
        return c
    ns = run.ns
    for name, cases, hint in (
            ("count_down_sum", [((3,), 6), ((1,), 1), ((0,), 0), ((10,), 55)], "ในลูป while ต้องลด n ทุกรอบ"),
            ("sum_to", [((5,), 15), ((1,), 1), ((0,), 0)], "range ไม่รวมตัวท้าย"),
            ("factorial", [((5,), 120), ((1,), 1), ((0,), 1)], "ตัวคูณสะสมเริ่มที่เท่าไหร่"),
            ("first_multiple", [((10, 3), 12), ((12, 3), 12), ((1, 7), 7), ((20, 5), 20)], "วนต่อเมื่อยังหารไม่ลงตัว"),
            ("average_of_evens", [((4,), 3.0), ((10,), 6.0), ((1,), 0)], "นับเฉพาะเลขคู่ ดูการเยื้อง"),
            ("has_digit_seven", [((172,), True), ((7,), True), ((123,), False), ((70,), True), ((0,), False)],
             "ตอบ False ได้ก็ต่อเมื่อดูครบทุกหลักแล้ว")):
        check_calls(c, ns, name, cases, hint)
    return c


def lab12(path):
    c = Checker()
    if not must_run(c, run_file(path, ["3", "0"])):
        return c

    def lines(entries):
        out, bal, it = [], 1000, iter(entries)
        for ch in it:
            if ch == "1":
                a = int(next(it))
                if a > 0:
                    bal += a
                    out.append("Balance: {}".format(bal))
                else:
                    out.append("Invalid amount")
            elif ch == "2":
                a = int(next(it))
                if a <= 0:
                    out.append("Invalid amount")
                elif a > bal:
                    out.append("Not enough money")
                else:
                    bal -= a
                    out.append("Balance: {}".format(bal))
            elif ch == "3":
                out.append("Balance: {}".format(bal))
            elif ch == "0":
                out.append("Goodbye")
                break
            else:
                out.append("Invalid choice")
        return out
    cases = [["3", "0"], ["1", "500", "2", "200", "3", "0"], ["2", "5000", "0"], ["1", "-5", "9", "0"],
             ["2", "1000", "3", "0"], ["2", "0", "x", "1", "1", "0"]]
    check_io(c, path, [(e, lines(e)) for e in cases],
             "ถามจำนวนเงินเฉพาะเมนู 1 และ 2 · ถอนเท่ากับยอดที่มีได้ · เมนู 0 ต้อง break")
    tree = tree_of(path)
    c.check(uses(tree, ast.While) and uses(tree, ast.Break), "ใช้ while True + break")
    return c


def lab13(path):
    c = Checker()
    run = run_file(path, [10])
    if not must_run(c, run):
        return c

    def prime(n):
        return n >= 2 and all(n % d for d in range(2, int(n ** 0.5) + 1))
    check_calls(c, run.ns, "is_prime",
                [((n,), prime(n)) for n in (2, 3, 4, 9, 13, 25, 29, 1, 0, -7, 97, 100, 7919)],
                "น้อยกว่า 2 ไม่ใช่จำนวนเฉพาะ · เจอตัวหารลงตัวตัวเดียวก็ตอบ False ได้เลย")
    check_calls(c, run.ns, "is_prime", [((999983,), True)],
                "เลขใหญ่: ไม่ต้องลองหารถึง n แค่ลองตัวหาร d ที่ d * d <= n ก็พอ (ทฤษฎี T9)")
    check_calls(c, run.ns, "count_primes", [((10,), 4), ((2,), 1), ((1,), 0), ((100,), 25)],
                "นับเลขตั้งแต่ 2 ถึง n ที่ is_prime เป็น True")
    c.check(lambda: "is_prime" in called_names(find_func(tree_of(path), "count_primes")), "count_primes เรียกใช้ is_prime")

    def lines(n):
        ps = [str(k) for k in range(2, n + 1) if prime(k)]
        return ([" ".join(ps)] if ps else []) + ["Count: {}".format(len(ps))]
    check_io(c, path, [([n], lines(n)) for n in (10, 20, 2, 1)],
             "ท้ายไฟล์: วน k จาก 2 ถึง n พิมพ์ k ที่เป็นจำนวนเฉพาะด้วย end=\" \" แล้ว print() ก่อนพิมพ์ Count")
    return c


def lab14(path):
    c = Checker()
    run = run_file(path)
    if not must_run(c, run):
        return c

    def primes(n):
        return [k for k in range(2, n + 1) if all(k % d for d in range(2, int(k ** 0.5) + 1))]
    check_calls(c, run.ns, "sieve", [((n,), primes(n)) for n in (10, 49, 2, 1, 0, 30, 100, 200000)],
                "เริ่มขีดฆ่าที่ i * i ทีละ i · หยุดลูปนอกเมื่อ i * i > n")
    func = find_func(tree_of(path), "sieve")
    c.check(has_nested_loop(func), "sieve ใช้ลูปซ้อนลูป", "ลูปนอกเลือก i ลูปในขีดฆ่าพหุคูณของ i")
    c.check(lambda: not any(isinstance(n, ast.BinOp) and isinstance(n.op, ast.Mod) for n in ast.walk(func)),
            "ไม่ใช้ % (ตะแกรงไม่ต้องลองหาร)", "ตะแกรงขีดฆ่าด้วยการกระโดดทีละ i แทนการลองหาร")
    return c


def lab15(path):
    c = Checker()
    if not must_run(c, run_file(path, [37, 37])):
        return c

    def lines(secret, guesses):
        out, tries = [], 0
        for g in guesses:
            if not g.isdigit():
                out.append("Please enter a number")
                continue
            g = int(g)
            if g < 1 or g > 100:
                out.append("Out of range (1-100)")
                continue
            tries += 1
            if g < secret:
                out.append("Too low")
            elif g > secret:
                out.append("Too high")
            else:
                return out + ["Correct! Tries used: {}".format(tries)]
            if tries == 7:
                return out + ["Out of tries. The number was {}.".format(secret)]
        return out
    cases = [(37, ["50", "25", "37"]), (37, ["abc", "0", "37"]), (10, [str(k) for k in range(1, 8)]),
             (100, ["100"]), (64, ["50", "75", "62", "68", "65", "63", "64"]), (5, ["101", "-3", "5"])]
    check_io(c, path, [([s] + g, lines(s, g)) for s, g in cases],
             "ข้อความที่ไม่ใช่ตัวเลข และเลขนอก 1–100 ไม่นับเป็นการทาย · ครบ 7 ครั้งต้องหยุด · ถูกแล้วต้อง break")
    tree = tree_of(path)
    c.check(uses(tree, ast.While) and uses(tree, ast.Break), "ใช้ while + break")
    return c


# --------------------------------------------------------------------------
EASY, MID, HARD = "🟢", "🟡", "🔴"
LABS = {
    1: (EASY, "range() ทายลำดับตัวเลข", "lab01_predict_range.py", lab01),
    2: (EASY, "ตารางสูตรคูณ for + range", "lab02_times_table.py", lab02),
    3: (EASY, "สะสมผลรวมและนับ", "lab03_sum_count.py", lab03),
    4: (EASY, "ออมเงินจนถึงเป้า while", "lab04_savings_goal.py", lab04),
    5: (EASY, "break / continue ทายผล", "lab05_predict_break.py", lab05),
    6: (MID, "รับตัวเลขจนพิมพ์ done", "lab06_until_done.py", lab06),
    7: (MID, "รหัสผ่าน 3 ครั้ง", "lab07_password_tries.py", lab07),
    8: (MID, "ตัดตัวเลขทีละหลัก", "lab08_digits.py", lab08),
    9: (MID, "ลวดลายด้วยลูปซ้อน", "lab09_patterns.py", lab09),
    10: (MID, "ลูปซ้อน ทายผล", "lab10_predict_nested.py", lab10),
    11: (HARD, "ล่าบั๊กลูป 7 ตัว", "lab11_debug_hunt.py", lab11),
    12: (HARD, "เมนูธนาคาร", "lab12_bank_menu.py", lab12),
    13: (HARD, "จำนวนเฉพาะ ลองหาร", "lab13_prime_check.py", lab13),
    14: (HARD, "ตะแกรงเอราทอสเทนีส", "lab14_sieve.py", lab14),
    15: (HARD, "เกมทายตัวเลข", "lab15_guess_game.py", lab15),
}
EXTRA = {}  # ชุดฝึกเพิ่มเติม (ยังไม่มีในบทนี้)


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
    else:
        unknown = [a for a in args if a.lower() not in EXTRA and not (a.isdigit() and int(a) in LABS)]
        if unknown:
            print("❌ ไม่มี LAB {} · บทนี้มี LAB 1–{}".format(", ".join(unknown), len(LABS)))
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
        print("รวม {}/{} LAB".format(sum(results.values()), len(results)))
    return 0 if all(results.values()) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
