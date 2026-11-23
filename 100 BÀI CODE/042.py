n = int(input())
m = list(map(int, input().split()))
dem = 0
for i in m:
    if i > 0:
        dem += 1
print(dem)
