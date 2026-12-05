import sys


sys.setrecursionlimit(80000)

with open('input.txt') as f:
    s = [x[1:-1] for x in f.read().strip().split(' ')]

se = set()
been = set()
maxd = 0

def p(c, op, d=0):
    global se
    global been
    global maxd

    if (c, op) in been: return
    been.add((c, op))
    maxd = max(maxd, d)
 
    # [A]
    if op.isnumeric(): t = c * 10 + int(op)

    # [*A]
    elif op[0] == '*': t = c * int(op[1:])

    # [/A]
    elif op[0] == '/': t = c // int(op[1:])

    # [A->B]
    elif '->' in op: te = op.split('->'); t = int(str(c).replace(te[0], te[1]))

    # [oct]
    elif op == 'oct': t = int(oct(c)[2:])

    # [bksp]
    elif op == 'bksp': t = c // 10

    if t >= 10000: return
    se.add(t)
    for opp in s: 
        p(t, opp, d + 1)


for op in s:
    p(0, op)

print('max recur depth =', maxd)
print(sum(se))

