from censor.find import (
    Found,
    find_emails,
    find_ibans,
    find_nips,
    find_pesels,
    find_phones,
)


#PESEL
def test_find_single_pesel_correct() -> None:
    assert find_pesels("44051401359") == [Found(kind='PESEL', start=0, end=11, value='44051401359')]

def test_find_multiple_pesels_correct() -> None:
    assert find_pesels("44051401359 and 02070803628") == [Found(kind='PESEL', start=0, end=11, value='44051401359'), Found(kind='PESEL', start=16, end=27, value='02070803628')]

def test_find_correct_and_incorrect_pesels() -> None:
    assert find_pesels("44051401358 and 44051401359") == [Found(kind='PESEL', start=16, end=27, value='44051401359')]

def test_find_pesel_in_text() -> None:
    assert find_pesels("Klient Jan Kowalski, PESEL 44051401359, zamówienie nr 20261119001, telefon 600123456.") == [Found(kind='PESEL', start=27, end=38, value='44051401359')]

def test_not_find_pesel_in_text() -> None:
    assert find_pesels("Faktura dla NIP 123-456-32-18, poprzednio 1234563218.") == []

def test_longer_pesel() -> None:
    assert find_pesels("zam. 440514013590") == []

#NIP
def test_find_single_nip_correct() -> None:
    assert find_nips("1234563218") == [Found(kind='NIP', start=0, end=10, value='1234563218')]

def test_find_multiple_nips_correct() -> None:
    assert find_nips("1234563218 and 0000000000") == [Found(kind='NIP', start=0, end=10, value='1234563218'), Found(kind='NIP', start=15, end=25, value='0000000000')]

def test_find_correct_and_incorrect_nips() -> None:
    assert find_nips("0000000000 and 0000000030") == [Found(kind='NIP', start=0, end=10, value='0000000000')]

def test_find_nips_in_text() -> None:
    assert find_nips("Faktura dla NIP 123-456-32-18, poprzednio 1234563218.") == [Found(kind='NIP', start=16, end=29, value='123-456-32-18'), Found(kind='NIP', start=42, end=52, value='1234563218')]

def test_not_find_nip_in_text() -> None:
    assert find_nips("Klient Jan Kowalski, PESEL 44051401359, zamówienie nr 20261119001, telefon 600123456.") == []

def test_longer_nip() -> None:
    assert find_nips("nr 12345632180") == []

#EMAIL

def test_find_single_email_correct() -> None:
    assert find_emails("jan@firma.pl") == [Found(kind='EMAIL', start=0, end=12, value='jan@firma.pl')]

def test_find_multiple_email_correct() -> None:
    assert find_emails("jan@firma.pl and biuro@sklep.com.pl") == [Found(kind='EMAIL', start=0, end=12, value='jan@firma.pl'), Found(kind='EMAIL', start=17, end=35, value='biuro@sklep.com.pl')]

def test_find_correct_and_incorrect_email() -> None:
    assert find_emails("jan@firma.pl and jan@firmapl") == [Found(kind='EMAIL', start=0, end=12, value='jan@firma.pl')]

def test_find_email_in_text() -> None:
    assert find_emails("Kontakt: jan@firma.pl. Stary: jan@firma, biuro@sklep.com.pl!") == [Found(kind='EMAIL', start=9, end=21, value='jan@firma.pl'), Found(kind='EMAIL', start=41, end=59, value='biuro@sklep.com.pl')]

def test_not_find_email_in_text() -> None:
    assert find_emails("Klient Jan Kowalski, PESEL 44051401359, zamówienie nr 20261119001, telefon 600123456.") == []

def test_shorter_email() -> None:
    assert find_emails("jan@firma.p") == []

def test_nothing_before_at_ignored() -> None:
    assert find_emails("@firma.pl") == []

#PHONE

def test_find_phone_correct() -> None:
    assert find_phones("600123456") == [Found(kind='PHONE', start=0, end=9, value='600123456')]

def test_phone_inside_longer_number_ignored() -> None:
    assert find_phones("60012345652") == []

def test_phone_with_spaces() -> None:
    assert find_phones("600 123 456") == [Found(kind='PHONE', start=0, end=11, value='600 123 456')]

def test_phone_with_dots() -> None:
    assert find_phones("600.123.456") == [Found(kind='PHONE', start=0, end=11, value='600.123.456')]

def test_phone_with_pauses() -> None:
    assert find_phones("600-123-456") == [Found(kind='PHONE', start=0, end=11, value='600-123-456')]

def test_phone_with_prefix() -> None:
    assert find_phones("+48 600 123 456") == [Found(kind='PHONE', start=0, end=15, value='+48 600 123 456')]


#IBAN

def test_find_iban_correct_with_spaces() -> None:
    assert find_ibans("PL61 1090 1014 0000 0712 1981 2874") == [Found(kind='IBAN', start=0, end=34, value='PL61 1090 1014 0000 0712 1981 2874')]

def test_find_iban_correct_without_spaces() -> None:
    assert find_ibans("PL61109010140000071219812874") == [Found(kind='IBAN', start=0, end=28, value='PL61109010140000071219812874')]

def test_iban_with_numbers_after() -> None:
    assert find_ibans("PL611090101400000712198128749876543") == []

def test_iban_with_numbers_before() -> None:
    assert find_ibans("232PL61109010140000071219812874") == []

def test_iban_with_wrong_checksum() -> None:
    assert find_ibans("PL61109010140000071219812875") == []

def test_iban_without_prefix() -> None:
    assert find_ibans("61109010140000071219812874") == []