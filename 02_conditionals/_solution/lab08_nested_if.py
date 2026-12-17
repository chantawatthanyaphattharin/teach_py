# เฉลย LAB 08 · if ซ้อน if และการคลี่ออก
def battery_light(level, low_power_mode):
    if level > 20:
        return "Green"
    elif level > 10:
        return "Yellow"
    else:
        if low_power_mode:
            return "Red"
        else:
            return "Blinking red"


def go_out(raining, has_umbrella):
    if raining and has_umbrella:
        return "take umbrella"
    elif raining:                 # ฝนตก แต่ไม่มีร่ม (ถ้ามีร่ม จบไปตั้งแต่ข้อแรกแล้ว)
        return "wear raincoat"
    else:
        return "enjoy sunny day"
