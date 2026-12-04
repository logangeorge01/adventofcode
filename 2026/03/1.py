from collections import defaultdict

d = defaultdict(set)


c = 0
with open('input.txt') as f:
    for l in f:
        ll = l.strip()
        for i, v in enumerate(ll):
            if v == '#':
                d[c].add(i)
        c += 1

#print(d)
#print()

ret = 0

for k in d:
    line = sorted(d[k])
    for i in range(len(line)):
        for j in range(i + 1, len(line)):
            #p1 = (k, line[i])
            #p2 = (k, line[j])
            #print(p1, p2)
            if k+line[j]-line[i] in d and line[i] in d[k+line[j]-line[i]] and line[j] in d[k+line[j]-line[i]]: ret += 1 
            #p3 = (k+j-i, i)
            #p4 = (k+j-i, j)

print(ret)
            
