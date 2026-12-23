n = int(input())
dem = 0
if n == 0:
    dem = 1
while n > 0:
    dem += 1
    n //= 10
print(dem)
