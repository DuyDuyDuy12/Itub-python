try:
    n =int(input("Nhap 1 so nguyen duong n dung ba chu do:"))
    if(n<0):
        print("Nhap so nguyen duong!")
    else:
        tam=n
        don_vi=n%10
        n=n//10
        so_dao=don_vi
        chuc=n%10
        n=n//10
        so_dao=so_dao*10+chuc
        tram=n%10
        so_dao=so_dao*10+tram
        print(f"So dao nguoc:{so_dao}")
        tong=don_vi+chuc+tram
        print(f"tong 3 so:{tong}")
        if(tam==so_dao):
            print("true")
        else:
            print("false")
        so_amtron=don_vi*don_vi*don_vi+chuc*chuc*chuc+tram*tram*tram
        if(tam==so_amtron):
            print("True!")
        else:
            print("false!")
except ValueError: print("Du lieu khong hop le!")