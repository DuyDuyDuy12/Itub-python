import random


def may_chon():
    return random.choice(["keo", "bua", "bao"])


def xac_dinh_ket_qua(nguoi, may):
    if nguoi == may:
        return "Hoa"
    elif (
        (nguoi == "keo" and may == "bao")
        or (nguoi == "bao" and may == "bua")
        or (nguoi == "bua" and may == "keo")
    ):
        return "Thang"
    else:
        return "Thua"


nguoi = input().strip().lower()

if nguoi not in ["keo", "bua", "bao"]:
    print("Khong hop le")
else:
    may = may_chon()
    ket_qua = xac_dinh_ket_qua(nguoi, may)
    print(f"May chon: {may}")
    print(ket_qua)
