import re
from dataclasses import dataclass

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
