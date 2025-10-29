def getSmaller(l, x):
    return [i for i in l if i < x]

def oddEven(x):
    even  = [i for i in x if i % 2 == 0]
    odd = [j for j in x if j % 2 != 0]
    return even, odd

