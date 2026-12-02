def get_step(pattern, current, objective):
    step = (pattern.index(objective) - pattern.index(current)) % len(pattern)
    return len(pattern) if step == 0 else step

def get_total_steps(program, pattern, current):
    total_steps = 0
    for objective in program:
        total_steps += get_step(pattern, current, objective)
        current = objective
    return total_steps

def get_max_steps(program, pattern, current):
    total_steps = 0
    while program:
        best_instruction = get_best_instruction(program, pattern, current)
        total_steps += get_step(pattern, current, best_instruction) + (program.count(best_instruction) - 1) * len(pattern)
        current = best_instruction
        program = program.replace(best_instruction, "")
    return total_steps

def get_best_instruction(program, pattern, current):
    distance_per_waypoint = {}
    for waypoint in pattern:
        if waypoint in program:
            distance_per_waypoint[waypoint] = get_step(pattern, current, waypoint)
    return (sorted(distance_per_waypoint.items(), key=lambda x: x[1])[-1][0])

with open("2/input") as file:
    program = file.read().strip("\n")

print(get_total_steps(program, "roygbv", "r")) # Part 1
print(get_max_steps(program, "roygbv", "r"))   # Part 2