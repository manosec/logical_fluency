l = [10, 20, 4, 5, 20, 100]


def largeElem(l):
    init_element = l[0]
    for i in l:
        if init_element < i:
            init_element = i
    return init_element

print(largeElem(l))


def secLargElem(l):
    lar = largeElem(l)
    slar = None
    
    for i in l:
        if i != lar:
            if slar is None or i > slar:
                slar = i
    return slar

print(secLargElem(l))



def secLargeElemt(l):
    """
    Single Traverse
    """
    
    lar = l[0]
    slar = None
    
    for x in l:
        if lar < x:
            slar = lar
            lar = x
        elif lar == x: pass
        elif lar > x:
            if slar == None or slar < x:
                slar = x
            else:
                pass
    return slar


print(secLargeElemt(l))