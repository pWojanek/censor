from censor.pesel import is_valid_pesel


def test_valid_pesel() -> None:
    assert is_valid_pesel("44051401359") is True

def test_valid_pesel_2() -> None:
    assert is_valid_pesel("02070803628") is True

def test_wrong_check_digit() -> None:
    assert is_valid_pesel("20261119001") is False

def test_wrong_check_digit_2() -> None:
    assert is_valid_pesel("44051401358") is False

def test_sum_ending_in_zero() -> None:
    assert is_valid_pesel("00000000000") is True

def test_too_short() -> None:
    assert is_valid_pesel("4445142135") is False

def test_too_long_valid_prefix() -> None:
    assert is_valid_pesel("440514013590") is False

def test_not_digits() -> None:
    assert is_valid_pesel("4405140135a") is False
