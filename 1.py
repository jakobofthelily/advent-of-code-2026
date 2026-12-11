from collections import deque

def press_button(screen, button):
    if "*" in button:
        return f'{int(screen) * int(button[1])}'
    elif "/" in button:
        return f'{int(screen) // int(button[1])}'
    elif "->" in button:
        return screen.replace(button[0], button[-1])
    elif button == "oct":
        return oct(int(screen))[2:]
    elif button == "bksp":
        return "0" if len(screen) == 1 else screen[:-1]
    else:
        return button if screen == "0" else screen + button

def part_1_sum(buttons):
    button_sum, queue, visited = 0, deque([("0", 0)]), set("0")
    while queue:
        screen, buttons_pressed = queue.popleft()
        for button in buttons:
            new_screen = press_button(screen, button)
            if buttons_pressed < 3 and not new_screen in visited:
                queue.append((new_screen, buttons_pressed + 1))
                visited.add(new_screen)
                button_sum += int(new_screen)
    return button_sum

def part_2_sum(buttons):
    button_sum, queue, visited = 0, deque(["0"]), set("0")
    while queue:
        screen = queue.popleft()
        for button in buttons:
            new_screen = press_button(screen, button)
            if len(new_screen) <= 4 and not new_screen in visited:
                queue.append(new_screen)
                visited.add(new_screen)
                button_sum += int(new_screen)
    return button_sum

buttons = ["*9", "0->5", "1->9", "*6", "9", "/2", "6", "oct", "bksp"]
print(part_1_sum(buttons))
print(part_2_sum(buttons))
