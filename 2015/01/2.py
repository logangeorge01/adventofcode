


with open('input.txt') as f:
    s = f.read().strip()

c = 0

for ind, i in enumerate(s):
    if i=='(':c += 1
    elif i==')':c -= 1
    if c == -1: break

print(ind + 1)


