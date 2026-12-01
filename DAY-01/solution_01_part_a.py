from collections import Counter

ids = open("aoc_input01.txt").read().split()
c = Counter(ids)

sorted_ids = sorted(c, key=c.get, reverse=True)
a, b, d = sorted_ids[0], sorted_ids[1], sorted_ids[2]

print(int(a) * int(b) * int(d))
