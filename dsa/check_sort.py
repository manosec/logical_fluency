l = [10,20,20,30,22,50]


def check_sort(l):
    first = l[0]
    for point in l[1:]:
        if first < point or first == point:
            first = point
        else:
            print("Not sorted")
    return True

check_sort(l)