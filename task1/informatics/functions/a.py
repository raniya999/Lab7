def min4(a, b, c, d):

    m = a

    if b < m:
        m = b
    if c < m:
        m = c
    if d < m:
        m = d
        
    return m

vals = list(map(int, input().split()))

print(min4(*vals))