l = [10, 20, 20, 30, 40, 50, 60, 60, 70]

def remove_dup(l):
    rem = list()
    rem.append(l[0])
    res = 0
    for i in range(1, len(l)):
        if rem[res] != l[i]:
            rem.append(l[i])
            res += 1
    return res

print(remove_dup(l))