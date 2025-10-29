l = [1, 2, 3, 4, 5]


diction = {index:x for index, x in enumerate(l)}

print(diction)

rev_diction = {v:k for k,v in diction.items()}

print(rev_diction)