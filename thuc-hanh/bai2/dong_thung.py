so_vo = int(input("so vo:"))
so_thug = int(input("so suc chua:"))
so_thug_day=so_vo//so_thug
so_vo_le=so_vo%so_thug
thug_them=so_vo_le>0
print("So thug day",so_thug)
print("So vo le:",so_vo_le)
print("Can them thug",thug_them)