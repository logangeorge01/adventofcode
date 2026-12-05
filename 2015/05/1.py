

n = []

with open('input.txt') as f:
    for l in f:
        n.append(l.strip())


bad = ['ab', 'cd', 'pq', 'xy']
al = 'qwertyuioplkjhgfdsazxcvbnm'

s = 0
for nn in n:
    good = True
    for b in bad:
        if b in nn: good=False; break
    if not good: continue
    if sum([nn.count(x) for x in 'aeiou']) < 3: continue
    for aa in al:
        if aa+aa in nn: s += 1; break
    

print(s)

