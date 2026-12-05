import hashlib


s = 'bgvyzdsv'

c = 0
while True:
    if hashlib.md5((s + str(c)).encode("utf-8")).hexdigest()[:6] == '000000': break
    c += 1


print(c)


