
a = []

with open('input1.txt') as f:
    for l in f:
        a.append([int(i) for i in l.strip().split(',')])

def nonein(i, j):
    for k in a:
        if i != k and j != k and min(i[0], j[0]) < k[0] < max(i[0], j[0]) and min(i[1], j[1]) < k[1] < max(i[1], j[1]): return False 
    return True

maxs = 0
asdf = None

for i in range(len(a)-1):
    for j in range(i+1, len(a)):
        s = (abs(a[i][0] - a[j][0]) + 1) * (abs(a[i][1] - a[j][1]) + 1)
        if s > maxs and nonein(a[i], a[j]):
            maxs = s
            asdf = (a[i], a[j])

print(maxs)
print(asdf)

