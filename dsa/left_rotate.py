l = [10, 20, 30, 40, 50, 60]


#direct Method

rotated = l[1:]+l[0:1]
# rotated1 = l
# rotated1.append(l.pop(0))


# print(rotated)
# print(rotated1)



def rotate_list(l):
    x = l[0]
    
    for i in range(1, len(l)):
        l[i-1] = l[i]
    l[len(l)-1] = x
    return l

print(rotate_list(l))