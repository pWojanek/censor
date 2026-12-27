WEIGHTS = (6, 5, 7, 2, 3, 4, 5, 6, 7)

def is_valid_nip(s: str) -> bool:
    if len(s) != 10 or not s.isdigit():
        return False
    else:
        total: int =0
        for i in range(len(s)-1):
            total += (int(s[i])*WEIGHTS[i])

    control: int = total % 11
    if control == 10:
        return False
    else:
        return control == int(s[9])
