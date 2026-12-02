from functions import *

instructions = read()

longest_order = "rvbgyo"

new_instructions = ""
for letter in longest_order:
    count = 0
    for instruction in instructions:
        if instruction == letter:
            count += 1
    new_instructions += letter * count
    count = 0

#print(new_instructions)
#print(len(new_instructions))

default_sequence = "roygbv"
sequence = default_sequence * (len(new_instructions) * 6)

steps = 0
pos = 1
for instruction in new_instructions:
    while True:
        current_letter = sequence[pos]
        if current_letter == instruction:
            steps += 1
            pos += 1
            break 
        else:
            steps += 1
            pos += 1

print(steps)  # 5845