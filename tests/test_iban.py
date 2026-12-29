from censor.iban import is_valid_iban


def test_valid_iban() -> None:
    assert is_valid_iban("GB82WEST12345698765432")

def test_short_iban() -> None:
    assert not is_valid_iban("PL611090101454")

def test_long_iban() -> None:
    assert not  is_valid_iban("PL611090101400000712198128749876543")

def test_no_iban() -> None:
    assert not is_valid_iban("")

def test_is_ascii_upper_iban() -> None:
    assert not is_valid_iban("Gb82WEST12345698765432")

def test_is_ascii_digit_iban() -> None:
    assert not is_valid_iban("GBa2WEST12345698765432")

def test_is_ascii_digit_square_number_iban() -> None:
    assert not is_valid_iban("GB²2WEST12345698765432")

def test_all_ascii_upper_iban() -> None:
    assert not is_valid_iban("GB82west12345698765432")

def test_base36_letter_change_invalidates_checksum() -> None:
    assert not is_valid_iban("GB82XEST12345698765432")

def test_checksum_mod97_not_one() -> None:
    assert not is_valid_iban("GB82WEST12345698765433")