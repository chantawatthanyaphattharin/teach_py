# เฉลย LAB 06 · ตัวดำเนินการกับ str
name = input("Name: ")
times = int(input("Times: "))

border = "*" * (len(name) + 4)
print(border)
print("* " + name + " *")
print(border)
print((name + "!") * times)
print("Length: " + str(len(name)))
