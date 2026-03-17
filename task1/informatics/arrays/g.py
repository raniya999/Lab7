n = int(input())

a = list(map(int, input().split()))

reversed_a = a[::-1]

for x in reversed_a:
    print(x, end=' ')