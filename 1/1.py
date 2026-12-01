counts = {}

with open("1/input") as file:
    for line in file.readlines():
        stuff_id = int(line.replace("\n",""))
        if stuff_id in counts.keys():
            counts[stuff_id] += 1
        else:
            counts[stuff_id] = 1

sorted_ids = sorted(counts.items(), key=lambda x: x[1])

print(sorted_ids[-1][0] * sorted_ids[-2][0] * sorted_ids[-3][0]) # Part 1
print(sorted_ids[0][0] * sorted_ids[1][0] * sorted_ids[2][0])    # Part 2