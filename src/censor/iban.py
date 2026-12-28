def _is_ascii_upper(c: str) -> bool:
    return "A" <= c <= "Z"

def _is_ascii_digit(c: str) -> bool:
    return "0" <= c <= "9"

def is_valid_iban(s: str) -> bool:

    if not 15 <= len(s) <= 34:
        return False
    if not (_is_ascii_upper(s[0]) and _is_ascii_upper(s[1])):
        return False
    if not (_is_ascii_digit(s[2]) and _is_ascii_digit(s[3])):
        return False
    if not all(_is_ascii_upper(c) or _is_ascii_digit(c) for c in s):
        return False

    digits: str = ""
    s = s[4:] + s[:4]
    for c in s:
        digits += str(int(c,36))
    
    return int(digits) % 97 == 1