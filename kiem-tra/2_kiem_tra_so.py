import math
def la_so_chinh_phuong(n):
    if n==math.sqrt(n):
        return True
    else:
        return False
def la_so_nguyen_to(n):
    if n<2 and n>100:
        return False
    elif n%2==0:
        return True
    elif n%3==0:
        return True
    elif n%5==0:
        return True
    elif n%7==0:
        return True
    else:
        return False
n=int(input("Nhap so nguyen:"))
la_cp=la_so_chinh_phuong(n)
la_nt=la_so_nguyen_to(n)

    