
a = []

with open('input.txt') as f:
    for l in f:
        a.append([int(i) for i in l.strip().split(',')])

maxs = 0

for i in range(len(a)-1):
    for j in range(i+1, len(a)):
        maxs = max(maxs, (abs(a[i][0] - a[j][0]) + 1) * (abs(a[i][1] - a[j][1]) + 1))

print(maxs)

