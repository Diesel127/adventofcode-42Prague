def press_button(value: int, button: str) -> int:
    if button == "[oct]":
        return int(format(value, "o"))

    if button == "[bksp]":
        return int(str(value)[:-1] or "0")

    operation = button[1:-1]

    if operation.startswith("*"):
        return value * int(operation[1:])

    if operation.startswith("/"):
        return value // int(operation[1:])

    if "->" in operation:
        a, b = operation.split("->")
        return int(str(value).replace(a, b))

    if value == 0:
        return int(operation)

    return int(str(value) + operation)


def calculate(buttons: list[str]) -> int:
    reachable = {0}
    current = {0}

    for _ in range(3):
        next_values = set()

        for value in current:
            for button in buttons:
                next_values.add(press_button(value, button))

        reachable.update(next_values)
        current = next_values

    return sum(reachable)

buttons = [
    "[1]", "[*6]", "[8]", "[0->5]", "[/3]",
    "[oct]", "[bksp]", "[1->9]", "[*7]"
]

print(calculate(buttons))
