n = int(input())
m = list(map(int, input().split()))

a = []
b = []

for i in m:
    if i > 0:
        a.append(i)
    elif i< 0 :
        b.append(i)

print(len(a), len(b))

if len(a) == 0:
    print('0')
else:
    print(*a)

if len(b) == 0:
    print('0')
else:
    print(*b)
