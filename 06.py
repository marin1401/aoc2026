# Day 06

from collections import defaultdict

with open('./06.txt') as my_input:
    input_lines = my_input.read().splitlines()

def get_connections(input_lines):
    connections = defaultdict(set)
    for line in input_lines:
        main, all_secondary = line.split('-')
        for secondary in all_secondary.split(','):
            connections[main].add(secondary)
            connections[secondary].add(main)
    return connections

# Part 1

connections = get_connections(input_lines)
square = []
corners = []
squares = []
middle_node = None
while not middle_node:
    for node in square:
        for neighbor in connections[node]:
            connections[neighbor].discard(node)
        del connections[node]
    square = [node for node in connections if len(connections[node]) < 4]
    corner = [node for node in square if len(connections[node]) < 3]
    if len(square) == 1:
        middle_node = square[0]
    squares.append(square)
    corners.append(corner)

print(middle_node)

# Part 2

def translate(goals, coordinates):
    dx = coordinates['1'][0] - goals['1'][0]
    dy = coordinates['1'][1] - goals['1'][1]
    return {node: (coords[0] - dx, coords[1] - dy) for node, coords in coordinates.items()}

def rotate_90(coordinates):
    return {node: (coords[1], -coords[0]) for node, coords in coordinates.items()}

def flip(coordinates):
    return {node: (coords[1], coords[0]) for node, coords in coordinates.items()}

def check_match(goals, coordinates):
    return all(goals[node] == coordinates[node] for node in ('1', '2', '3'))

coords = {}
connections = get_connections(input_lines)
first_node = corners[0][0]
second_node = next(node for node in connections[first_node] if node in squares[0])
coords[first_node] = (0, 0)
coords[second_node] = (1, 0)
coord_changes = [(1, 0), (0, 1), (-1, 0), (0, -1)]
square_pass = 0
direction = 0
last_node = second_node
while len(coords) < len(connections):
    square = squares[square_pass]
    for candidate in connections[last_node]:
        if candidate in coords or candidate not in square:
            continue
        dx, dy = coord_changes[direction]
        x, y = coords[last_node]
        coords[candidate] = (x + dx, y + dy)
        last_node = candidate
        square_nodes_in_coords = sum(node in coords for node in square)
        square_passed = square_nodes_in_coords == len(square)
        if last_node in corners[square_pass] or square_passed:
            if square_nodes_in_coords > 1:
                direction = (direction + 1) % 4
        if square_passed:
            square_pass += 1
        break

goals = {'1': (47, 30), '2': (29, 59), '3': (56, 35)}

while True:
    coords = translate(goals, coords)
    if check_match(goals, coords):
        break
    coords = flip(coords)
    coords = translate(goals, coords)
    if check_match(goals, coords):
        break
    coords = flip(coords)
    coords = rotate_90(coords)

print(','.join(str(coord) for coord in coords['2026']))