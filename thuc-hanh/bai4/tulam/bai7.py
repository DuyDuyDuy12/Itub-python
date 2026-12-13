try:
    thanh_vien = input()
    tra_phi = input()
    quan_tri_vien = input()

    if (thanh_vien not in ["True", "False"] or
        tra_phi not in ["True", "False"] or
        quan_tri_vien not in ["True", "False"]):
        raise ValueError

except:
    print("Dữ liệu không hợp lệ")

else:
    if (thanh_vien == "True" and tra_phi == "True") or quan_tri_vien == "True":
        print("Truy cập được phép")
    else:
        print("Không được phép truy cập")