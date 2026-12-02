from functions import *

instructions = read()

default_sequence = "roygbv"
sequence = default_sequence * (len(instructions) * 6)

steps = 0
pos = 1
for instruction in instructions:
    while True:
        current_letter = sequence[pos]
        if current_letter == instruction:
            steps += 1
            pos += 1
            break 
        else:
            steps += 1
            pos += 1

print(steps)  # 3568