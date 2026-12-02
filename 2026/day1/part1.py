from functions import *
import math

lines = read_lines()

# Put IDs in List
id_list = []
for line in lines:
    id_list.append(int(line))

# Put Count in List
count_list = []
for id in id_list:
    count = id_list.count(id)
    count_list.append(count)

top_ids = []

for i in range(3):
    highest_id = 0
    highest_count = count_list[0]
    for each in range(len(id_list)):
        if count_list[each] > highest_count:
            highest_id = id_list[each]
            highest_count = count_list[each]

    new_id_list = []
    new_count_list = []
    for each in range(len(id_list)):
        if id_list[each] != highest_id:
            new_id_list.append(id_list[each])
            new_count_list.append(count_list[each])

    id_list = new_id_list
    count_list = new_count_list
    top_ids.append(highest_id)
    print(f"ID: {highest_id} | Count: {highest_count}")

print(top_ids[0] * top_ids[1] * top_ids[2])  # 239018234