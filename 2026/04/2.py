
n = ''

with open('input.txt') as f:
    for l in f:
        n += l.strip()

m = 1
while True:
    works = True
    for i in range(m):
        if len(list(filter(lambda x:x!='?', set(n[i::m])))) > 1: works = False; break
    if works: break
    m += 1

print(m)

