s = input().strip()

colors = "roygbv"
count = {c: s.count(c) for c in colors}
pos = 0
dist = 0

for _ in range(len(s)):
    best_step = 0
    best_color = None

    for c in colors:
        if count[c] == 0:
            continue

        step = (colors.index(c) - pos) % 6
        if step == 0:
            step = 6

        if step > best_step:
            best_step = step
            best_color = c

    dist += best_step
    count[best_color] -= 1
    pos = colors.index(best_color)

print(dist)
