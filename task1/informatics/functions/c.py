def xor(x, y):

    if (x == 1 or y == 1) and not (x == 1 and y == 1):
        return 1
    else:
        return 0

data = input().split()
x = int(data[0])
y = int(data[1])

print(xor(x, y))