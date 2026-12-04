def load_data(path):
    tree_list, tree_set = list(), set()
    with open(path) as file:
        for y, row in enumerate(file.readlines()):
            for x, tile in enumerate(row.replace("\n","")):
                if tile == "#":
                    tree_list.append((y,x))
                    tree_set.add((y,x))
        width, height = x + 1, y + 1
    return tree_list, tree_set, width, height

def check_straight_squares(tree_list, tree_set, width, height):
    squares = 0
    for y, x in tree_list:
        max_offset = width - x
        for offset in range(1, max_offset):
            if (
                (y, x + offset) in tree_set and         # Top Right
                (y + offset, x) in tree_set and         # Bot Left
                (y + offset, x + offset) in tree_set    # Bot Right
            ):
                squares += 1
    return squares

def check_rotated_squares(tree_list, tree_set, width, height):
    squares = 0
    for y, x in tree_list:
        max_offset = max(width - x, height - y)
        for offset in range(1, max_offset):
            for rot in range(offset):
                if (
                    (y + rot, x + offset - rot) in tree_set and     # Top Right
                    (y + offset - rot, x - rot) in tree_set and     # Bot Left
                    (y + offset, x + offset - 2 * rot) in tree_set  # Bot Right
                ):
                    squares += 1
    return squares

tree_list, tree_set, width, height = load_data("3/input")
print(check_straight_squares(tree_list, tree_set, width, height)) # Part 1
print(check_rotated_squares(tree_list, tree_set, width, height))  # Part 2





