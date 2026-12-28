n = int(input())
dem = 0

for a in range(1, n):
    for b in range(a + 1, n):
        if a + b == n:
            print(a, b)
            dem += 1

if dem == 0:
    print("Khong co")
