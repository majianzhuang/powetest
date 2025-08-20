import hashlib
def md5(c):
    a = hashlib.md5()
    a.update(c.encode('utf-8'))
    b=a.hexdigest()
    return b

