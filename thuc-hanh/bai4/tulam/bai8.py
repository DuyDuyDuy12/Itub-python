try:
    a = float(input("Nhập số A: "))
    b = float(input("Nhập số B: "))
    c = float(input("Nhập số C: "))

    trung_binh = (a + b + c) / 3

except:
    print("Dữ liệu không hợp lệ")

else:
    print(trung_binh)