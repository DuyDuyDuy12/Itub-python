try:
    a = float(input("Nhập cạnh A: "))
    b = float(input("Nhập cạnh B: "))
    c = float(input("Nhập cạnh C: "))
    
except ValueError:
    print("Cần nhập số!!!!!")
else:
    
    if a <= 0 or b <= 0 or c <= 0:
        print("Không được âm!!!!!")
    elif a + b > c and b + c > a and c + a > b :
        print("Hợp lệ!!!!!")
    else:
        print("Không hợp lệ!!!!!")