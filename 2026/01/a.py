import operator
from collections import Counter
from functools import reduce

def mul(items):
    return reduce(operator.mul, [i[0] for i in items])

with open("input") as fd:
    ids = tuple(map(int, fd.readlines()))

counter = Counter(ids)

part_1 = mul(counter.most_common(3))
print(part_1)

part_2 = mul(sorted(counter.items(), key=operator.itemgetter(1))[:3])
print(part_2)
