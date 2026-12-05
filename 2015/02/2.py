
n = []

with open('input.txt') as f:
    for l in f:
       n.append(sorted([int(x) for x in l.strip().split('x')]))

s = 0
for nn in n:
    s += (2 * nn[0]) + (2 * nn[1]) + (nn[0]*nn[1]*nn[2])


print(s)

