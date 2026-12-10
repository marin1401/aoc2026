# Day 04

from collections import defaultdict

with open('./04.txt') as my_input:
    input_data = my_input.read()

def required_instructions(instructions, barcode):
    colors = defaultdict(set)
    for position, color in enumerate(barcode):
        if color != '?':
            colors[color].add(position % instructions)
    positions = set()
    for values in colors.values():
        for value in values:
            if value in positions:
                return False
            positions.add(value)
    return True

def get_instructions_number(barcode):
    instructions = 1
    while not required_instructions(instructions, barcode):
        instructions += 1
    return instructions

# Part 1

print(sum(get_instructions_number(barcode) for barcode in input_data.splitlines()))

# Part 2

print(get_instructions_number(input_data.replace('\n', '')))
