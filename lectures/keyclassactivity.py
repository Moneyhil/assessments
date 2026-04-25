data = ["a.b", "b..a", ".abc", "a..b", "a.b.", "..ab", "a.b.c", "ab"]

def mask(x):
    r = []
    for c in x:
        n = ord(c)
        r.append((n == 46) * 9999 + n)  # big number if it's a dot
    return tuple(r[::-1])  # reverse for added confusion

result = sorted(data, key=mask)
 
print(result)