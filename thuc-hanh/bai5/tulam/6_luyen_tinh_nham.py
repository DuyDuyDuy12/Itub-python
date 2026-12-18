import random


def tao_cau_hoi(can_duoi=1, can_tren=20):
    a = random.randint(can_duoi, can_tren)
    b = random.randint(can_duoi, can_tren)
    return a, b, a + b


def cham_cau_tra_loi(tra_loi, dap_an, diem_dung=10):
    if tra_loi == dap_an:
        return diem_dung
    return 0


a, b, dap_an = tao_cau_hoi()
print(f"Tinh: {a} + {b} = ?")
tra_loi = int(input())

diem = cham_cau_tra_loi(tra_loi, dap_an)

if diem == 10:
    print("Chinh xac!")
else:
    print(f"Chua dung. Dap an la {dap_an}")

print(f"Diem: {diem}")
