def tinh_diem_trung_binh(diem_1, diem_2, diem_3):
    return (diem_1 + diem_2 + diem_3) / 3


def du_dieu_kien(diem_1, diem_2, diem_3):
    diem_trung_binh = tinh_diem_trung_binh(diem_1, diem_2, diem_3)
    return diem_trung_binh >= 5 and diem_1 >= 3 and diem_2 >= 3 and diem_3 >= 3


diem_1 = float(input())
diem_2 = float(input())
diem_3 = float(input())

diem_trung_binh = tinh_diem_trung_binh(diem_1, diem_2, diem_3)
print(f"{diem_trung_binh:.2f}")

if du_dieu_kien(diem_1, diem_2, diem_3):
    print("Dat")
else:
    print("Chua dat")
