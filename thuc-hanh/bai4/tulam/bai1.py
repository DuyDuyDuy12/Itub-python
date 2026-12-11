try:
    n = int(input("Hãy nhập số nguyên:"))
except ValueError:
    print("Cần nhập số nguyên")
else:
    if n%2==0:
        print("La so chan!")
    else:
        print("La so le")