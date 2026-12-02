
s = ''

k = 'roygbvr'

with open('input.txt') as f:
    s = f.read().strip()

s = sorted(s, key=lambda x: -k.index(x, 1))

ret = 0
for c in s:
    if k[ret % 6] == c: ret += 6
    ret += (k.index(c) - k.index(k[ret % 6]) + 6) % 6

print(ret)


