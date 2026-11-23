n , x = map(int,input().split())
m = list(map(int, input().split()))

if x in m:
    print('Yes' f'\n{m.index(x)}')
else:
    print('No')
