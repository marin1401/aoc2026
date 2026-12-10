# Day 01

from collections import Counter
import math

with open('./01.txt') as my_input:
    input_lines = my_input.readlines()

most_common_ids = Counter(map(int, input_lines)).most_common()

# Part 1

print(math.prod(ids[0] for ids in most_common_ids[:3]))

# Part 2

print(math.prod(ids[0] for ids in most_common_ids[-3:]))
