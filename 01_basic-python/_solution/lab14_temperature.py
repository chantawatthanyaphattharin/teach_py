# เฉลย LAB 14 · ฟังก์ชันแปลงอุณหภูมิ
def c_to_f(c):
    return 9 / 5 * c + 32


def f_to_c(f):
    return (f - 32) * 5 / 9


def almost_equal(d1, d2, epsilon=10 ** -10):
    return abs(d2 - d1) < epsilon


def describe(c):
    return "{:.1f}C = {:.1f}F".format(c, c_to_f(c))


print(describe(37))
