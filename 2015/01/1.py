


with open('input.txt') as f:
    s = f.read().strip()

c = 0

for i in s:
    if i=='(':c += 1
    elif i==')':c -= 1

print(c)

