# Day 03

with open('./03.txt') as my_input:
    input_lines = my_input.read().splitlines()

# Part 1

trees = set()
for y, line in enumerate(input_lines):
    for x, position in enumerate(line):
        if position == '#':
            trees.add((y, x))

width = len(input_lines)
squares = 0
for y, x in trees:
    for distance in range(1, width - y):
        if (y+distance, x) in trees:
            if (y, x+distance) in trees:
                if (y+distance, x+distance) in trees:
                    squares += 1

print(squares)

# Part 2

for y, x in trees:
    for distance in range(1, width - y):
        for rotation in range(1, width - y):
            if (y+distance, x-rotation) in trees:
                if (y+rotation, x+distance) in trees:
                    if (y+distance+rotation, x+distance-rotation) in trees:
                        squares += 1

print(squares)
