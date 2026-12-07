# from collections import Counter



# with open('input', 'r') as f:
#     data = f.read()

# data = [int(x) for x in data.split('\n')]


# c = Counter(data)

# c = [x[0] for x in c.most_common(3)]

# print(c[0] * c[1] * c[2])



from collections import Counter



with open('input', 'r') as f:
    data = f.read()

data = [int(x) for x in data.split('\n')]


c = Counter(data)

c = [x[0] for x in c.most_common()[:-4:-1]]

print(c[0] * c[1] * c[2])







