from hoc_tap.tinh_diem import tinh_trung_binh
from hoc_tap.xep_loai import xep_loai

diem_1 = float(input())
diem_2 = float(input())
diem_3 = float(input())

diem_trung_binh = tinh_trung_binh(diem_1, diem_2, diem_3)
print(f"{diem_trung_binh:.2f}")
print(xep_loai(diem_trung_binh))
