n = int(input())
m = list(map(int, input().split()))

a = []
for i in m:
    if i % 5 == 0:
        a.append(i)

if len(a) == 0:
    print('-')
else:
    print(*a,'\n',sum(a))

