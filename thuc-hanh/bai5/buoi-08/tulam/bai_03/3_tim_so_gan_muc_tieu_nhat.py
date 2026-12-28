m = int(input())
n = int(input())
gan_nhat = int(input())
khoang_cach = abs(gan_nhat - m)

for i in range(n - 1):
    x = int(input())
    if abs(x - m) < khoang_cach:
        gan_nhat = x
        khoang_cach = abs(x - m)

print(gan_nhat)
print(khoang_cach)
