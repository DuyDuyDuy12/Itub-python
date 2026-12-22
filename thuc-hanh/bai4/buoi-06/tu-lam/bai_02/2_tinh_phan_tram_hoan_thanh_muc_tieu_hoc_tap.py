phan_tram_hoan_thanh = lambda so_phut_hoc, so_phut_muc_tieu: min(
    so_phut_hoc / so_phut_muc_tieu * 100, 100
)

so_phut_hoc = int(input())
so_phut_muc_tieu = int(input())
print(f"{phan_tram_hoan_thanh(so_phut_hoc, so_phut_muc_tieu):.2f}%")
