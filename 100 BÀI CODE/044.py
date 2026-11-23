n = int(input())
m = list(map(int, input().split()))
a = []

for i in range(len(m)):
    if i % 2 == 0:
       a.append(m[i])

print(sum(a))