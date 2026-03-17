n = int(input())

a = list(map(int, input().split()))

positive_count = 0

for x in a:

    if x > 0:

        positive_count += 1

print(positive_count)