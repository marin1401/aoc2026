# Day 02

from collections import Counter

with open('./02.txt') as my_input:
    input_string = my_input.read()

# Part 1

waypoints_1 = 'roygbv'

position = 0
distance = 0
for waypoint in input_string:
    next_position = waypoints_1.index(waypoint)
    distance += next_position - position
    if next_position <= position:
        distance += len(waypoints_1)
    position = next_position

print(distance)

# Part 2

waypoints_2 = 'rvbgyo'
counter = Counter(input_string)

furthest_distance = -len(waypoints_2)
previous_position = 0
for waypoint in waypoints_2:
    if counter[waypoint]:
        current_position = waypoints_1.index(waypoint)
        furthest_distance += current_position - previous_position
        furthest_distance += counter[waypoint] * len(waypoints_2)
        previous_position = current_position

print(furthest_distance)
