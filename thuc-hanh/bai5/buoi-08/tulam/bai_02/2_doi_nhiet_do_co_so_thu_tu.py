n = int(input())
do_c = range(0, n * 5, 5)
do_f = map(lambda c: c * 9 / 5 + 32, do_c)

for stt, f in enumerate(do_f, start=1):
    print(f"{stt} {f:.1f}")
