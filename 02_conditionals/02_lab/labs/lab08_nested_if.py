"""
🟡 LAB 08 · if ซ้อน if และการคลี่ออก                           (PDF หน้า 27–30)

ส่วน A · ✍️ เขียน battery_light(level, low_power_mode) โดยใช้ if ซ้อน if
             level มากกว่า 20                         → "Green"
             level มากกว่า 10                         → "Yellow"
             นอกนั้น ดู low_power_mode อีกชั้น
                 เปิดอยู่ (True)                       → "Red"
                 ปิดอยู่ (False)                       → "Blinking red"

ส่วน B · ✍️ go_out ข้างล่างเขียนแบบซ้อนและทำงานถูกแล้ว
         เขียนใหม่ให้เหลือชั้นเดียว (if-elif-else ไม่มี if ซ้อนข้างใน) โดยผลต้องเหมือนเดิม
         ใช้ and ช่วยรวมเงื่อนไข

ตรวจ:  python check.py 8
"""


def battery_light(level, low_power_mode):
    pass  # TODO


def go_out(raining, has_umbrella):
    # TODO: เขียนใหม่ให้เหลือชั้นเดียว
    if raining:
        if has_umbrella:
            return "take umbrella"
        else:
            return "wear raincoat"
    else:
        return "enjoy sunny day"
