n = int(input())
day = []
for i in range(3, n + 1, 3):
    day.append(str(i))
if day:
    print(" ".join(day))
else:
    print("Khong co")
