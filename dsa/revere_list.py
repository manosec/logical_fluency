l = [10,20,30,40,50]


def check_reverse(l):
    rev_l = []
    i = len(l)-1
    while i >= 0:
        rev_l.append(l[i])
        i -= 1
    return rev_l

print(check_reverse(l))