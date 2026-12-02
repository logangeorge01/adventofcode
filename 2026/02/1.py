
s = ''

k = 'roygbv'

with open('input.txt') as f:
    s = f.read().strip()

ret = 0
for c in s:
    if k[ret % 6] == c: ret += 6
    ret += (k.index(c) - k.index(k[ret % 6]) + 6) % 6

print(ret)


