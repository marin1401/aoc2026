# Day 05

with open('./05.txt') as my_input:
    buttons = my_input.read().split()

def get_next_values(value, buttons):
    next_values = set()
    for button in buttons:
        if len(button) == 3:
            next_values.add(int(str(value)+button[1]) if value else int(button[1]))
        elif '*' in button:
            next_values.add(value*int(button[2]))
        elif '/' in button:
            next_values.add(value//int(button[2]))
        elif '->' in button:
            next_values.add(int(str(value).replace(button[1], button[4])))
        elif 'oct' in button:
            next_values.add(int(oct(value)[2:]))
        elif 'bksp' in button:
            next_values.add(int(str(value)[:-1]) if value >= 10 else 0)
    return next_values

# Part 1

def max_3_button_presses(value, press_number, achieved_values, buttons):
    if press_number > 0:
        next_values = get_next_values(value, buttons)
        for next_value in next_values:
            achieved_values.add(next_value)
            max_3_button_presses(next_value, press_number-1, achieved_values, buttons)

achieved_values = set()
max_3_button_presses(0, 3, achieved_values, buttons)
print(sum(achieved_values))

# Part 2

def button_press(value, achieved_values, buttons):
    next_values = get_next_values(value, buttons)
    for next_value in next_values:
        if next_value not in achieved_values:
            if next_value < 10000:
                achieved_values.add(next_value)
                button_press(next_value, achieved_values, buttons)

achieved_values = set()
button_values = (int(button[1]) for button in buttons if len(button) == 3)
for value in button_values:
    button_press(value, achieved_values, buttons)
print(sum(achieved_values))