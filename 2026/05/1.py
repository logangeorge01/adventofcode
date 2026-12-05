

with open('input.txt') as f:
    s = [x[1:-1] for x in f.read().strip().split(' ')]



def p(c, op):
    # [A]
    if op.isnumeric(): return c * 10 + int(op)

    # [*A]
    if op[0] == '*': return c * int(op[1:])

    # [/A]
    if op[0] == '/': return c // int(op[1:])

    # [A->B]
    if '->' in op: t = op.split('->'); return int(str(c).replace(t[0], t[1]))

    # [oct]
    if op == 'oct': return int(oct(c)[2:])

    # [bksp]
    if op == 'bksp': return c // 10


se = set()

for i in range(len(s)):
    for j in range(len(s)):
        for k in range(len(s)):
            se.add(p(p(p(0, s[i]), s[j]), s[k]))

print(sum(se))

