s = input().strip()

colors = "roygbv"
pos = 0
dist = 0

for c in s:
    nxt = colors.index(c)
    step = (nxt - pos) % 6

    if step == 0:
        step = 6

    dist += step
    pos = nxt

print(dist)
