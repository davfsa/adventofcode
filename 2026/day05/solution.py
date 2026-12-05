"""Day 5: https://adventofcode.com/2026/day/5

Paste your input into input.txt, then: uv run aoc run 5
"""

MAX_DISPLAY_NUMBER = int("9" * 4)


def perform_button_action(display: int, button: str) -> int:
    if button.isdigit():
        # [A]
        display = int(str(display) + button)
    elif button.startswith("*"):
        # [*A]
        display = display * int(button[1:])
    elif button.startswith("/"):
        # [/A]
        display = display // int(button[1:])
    elif button[1:3] == "->":
        # [A->B]
        display = int(str(display).replace(button[:1], button[3:]))
    elif button == "oct":
        # [oct]
        display = int(oct(display)[2:])
    elif button == "bksp":
        # [bksp]
        display = 0 if display < 10 else int(str(display)[:-1])

    return display


def part1(data: str) -> int | str:
    buttons = [d[1:-1] for d in data.split()]

    options = set()
    for i in range(len(buttons) + 1):
        for j in range(len(buttons) + 1):
            for k in range(len(buttons) + 1):
                actions = []
                if i:
                    actions.append(buttons[i - 1])
                if j:
                    actions.append(buttons[j - 1])
                if k:
                    actions.append(buttons[k - 1])

                display = 0
                for action in actions:
                    display = perform_button_action(display, action)

                options.add(int(display))

    return sum(options)


def part2(data: str) -> int | str:
    buttons = [d[1:-1] for d in data.split()]
    buttons_count = len(buttons)

    options = {0: 0}
    button_index = 0
    while True:
        button = buttons[button_index]

        new_options = {}
        for option, tested in options.items():
            if tested == buttons_count:
                continue

            new = perform_button_action(option, button)

            if new <= MAX_DISPLAY_NUMBER and new not in options:
                new_options[new] = 0

            new_options[option] = tested + 1

        if len(new_options) == 0:
            break

        options.update(new_options)
        button_index = (button_index + 1) % buttons_count

    return sum(options)
