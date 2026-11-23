n = int(input())
m = list(map(int, input().split()))

# cách không dùng hàm có sẵn
for i in range(n-1):
    for j in range(i+1,n):
        if m[i] > m [j]:
            m[i], m[j] = m[j], m[i]

print(*m)

# cách dùng hàm sẵn
m.sort()
print(*m)
    