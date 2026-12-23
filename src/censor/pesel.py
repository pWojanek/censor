WEIGHTS = (1, 3, 7, 9, 1, 3, 7, 9, 1, 3)


def is_valid_pesel(s: str) -> bool:
    total: int = 0
    if len(s) != 11 or not s.isdigit():
        return False
    else:
        for i in range(len(s) - 1):
            total += int(s[i]) * WEIGHTS[i]

    control: int = (10 - total % 10) % 10

    return control == int(s[10])
