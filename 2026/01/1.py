n = []

with open('input.txt') as f:
    for l in f:
        n.append(int(l.strip()))

nn = list(set(n))

x = sorted(nn, key=lambda x: -n.count(x))


print(x[0]*x[1]*x[2])


