import re
from dataclasses import dataclass

from censor.iban import is_valid_iban
from censor.nip import is_valid_nip
from censor.pesel import is_valid_pesel


@dataclass(frozen=True)
class Found:
    kind: str
    start: int
    end: int
    value: str

PESEL_CANDIDATE = re.compile(r"(?<!\d)\d{11}(?!\d)")
NIP_CANDIDATE = re.compile(r"(?<![\d-])\d(?:-?\d){9}(?![\d-])")
EMAIL_CANDIDATE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
PHONE_CANDIDATE = re.compile(r"(?<!\d)(?:\+48[ -]?)?\d{3}[ .-]??\d{3}[ .-]??\d{3}(?!\d)")
IBAN_CANDIDATE = re.compile(r"(?<![A-Za-z0-9])PL\d{2}(?: ?\d{4}){6}(?!\d)")

def find_pesels(text: str) -> list[Found]:
    pesels: list[Found] = []
    for pesel in PESEL_CANDIDATE.finditer(text):
        if is_valid_pesel(pesel.group()):
            pesels.append(Found("PESEL", pesel.start(), pesel.end(), pesel.group()))
    return pesels

def find_nips(text: str) -> list[Found]:
    nips: list[Found] = []
    for nip in NIP_CANDIDATE.finditer(text):
        if is_valid_nip(nip.group().replace("-", "")):
            nips.append(Found("NIP", nip.start(), nip.end(), nip.group()))
    return nips

def find_emails(text: str) -> list[Found]:
    emails: list[Found] = []
    for email in EMAIL_CANDIDATE.finditer(text):
        emails.append(Found("EMAIL", email.start(), email.end(), email.group()))
    return emails

def find_phones(text: str) -> list[Found]:
    phones: list[Found] = []
    for phone in PHONE_CANDIDATE.finditer(text):
        phones.append(Found("PHONE", phone.start(), phone.end(), phone.group()))
    return phones

def find_ibans(text: str) -> list[Found]:
    ibans: list[Found] = []
    for iban in IBAN_CANDIDATE.finditer(text):
        if is_valid_iban(iban.group().replace(" ", "")):
            ibans.append(Found("IBAN", iban.start(), iban.end(), iban.group()))
    return ibans

def find_all(text: str) -> list[Found]:
    return (
    find_emails(text) +
    find_pesels(text) +
    find_ibans(text) +
    find_nips(text) +
    find_phones(text)
    )