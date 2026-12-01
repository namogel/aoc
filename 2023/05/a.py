with open("input") as fd:
    seeds, *steps = fd.read().split("\n\n")
seeds = list(map(int, seeds.split()[1:]))


def convert(step, value):
    for inst in step.split("\n")[1:]:
        dst, src, rng = map(int, inst.split())
        if src <= value < src + rng:
            return dst + value - src
    return value


def part1():
    for step in steps:
        for i in range(len(seeds)):
            seeds[i] = convert(step, seeds[i])
    return min(seeds)


def convert_range(step, range_):
    start, stop = range_[0], range_[0] + range_[1]
    res = []
    insts = [list(map(int, inst.split())) for inst in step.split("\n")[1:]]
    insts.sort()
    for inst in insts:
        dst, src, rng = inst
        if src <= start <= src + rng or src <= stop <= src + rng:
            if src > start:
                res.append((start, src))
            if stop > src + rng:
                res.append((src + rng, stop))
            inter = max(src, start), min(src + rng, stop)
            res.append((dst + inter[0] - src, dst + inter[1] - src))
        else:
            res.append((start, stop))

    return res


def part2():
    ranges = [seeds[i:i+2] for i in range(0, len(seeds), 2)]
    for step in steps:
        ranges = [r for range_ in ranges for r in convert_range(step, range_)]
    return min(r[0] for r in ranges)


# print(part1())
print(part2())

