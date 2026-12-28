from censor.nip import is_valid_nip


def test_invalid_control_number() -> None:
    assert is_valid_nip("0000000030") is False

def test_valid_nip() -> None:
    assert is_valid_nip("1234563218") is True

def test_only_0s_nip() -> None:
    assert is_valid_nip("0000000000") is True

def test_invalid_nip() -> None:
    assert is_valid_nip("1234563219") is False

def test_too_long_valid_nip() -> None:
    assert is_valid_nip("12345632189") is False

def test_too_short_valid_nip() -> None:
    assert is_valid_nip("123456321") is False
    assert is_valid_nip("000000000") is False
    assert is_valid_nip("") is False


def test_nip_with_letters() -> None:
    assert is_valid_nip("1234563asd") is False
