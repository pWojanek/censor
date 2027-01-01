from censor.find import Found

text_1 = "klient zgłasza problem z zamówieniem o id 239459166, numer telefonu kontrahenta to 595233145. jak będziesz miał jakiś problem to pisz na maila: Tomek@pomoc.com"
text_2 = "klient zgłasza problem z zamówieniem o id 23945916625, numer telefonu kontrahenta to 302.205.130. Może jego PESEL jest fałszywy? sprawdź to 44051401359"
text_3 = "klient z nipem 123-456-32-18 zgłasza że ma problem i nie może wysłać przelewu na iban PL61 1090 1014 0000 0712 1981 2874, sprawdź najpierw czy nip 1234563218 jest poprawny i czy iban PL61109010140000071219812874 istnieje"
text_4 = "proszę o kontakt telefonicznie 595233145 lub na mail: Piotr@pomoc.com." 
text_5 = "w sprawie zamówienia 533134632 proszę zadzownić na numer 533134632."
text_6 = "dziękuję za pomoc!"
text_7 = "faktura na kwotę 123.456.789 zł"
text_8 = "zadzwoń 0048 600 123 456 albo napisz: łukasz@firma.pl"

def label(text: str, kind: str, value: str, nth: int = 1) -> Found:
    start = -1
    for _ in range(nth):
        start = text.index(value, start + 1)
    return Found(kind, start, start + len(value), value)

EXAMPLES: list[tuple[str, list[Found]]] = [
    (
        text_1,
        [
            label(text_1, "PHONE", "595233145"),
            label(text_1, "EMAIL", "Tomek@pomoc.com")
        ]
    ),
    (
        text_2,
        [
            label(text_2, "PHONE", "302.205.130"),
            label(text_2, "PESEL", "44051401359")
        ]
    ),
    (
        text_3,
        [
            label(text_3, "NIP", "123-456-32-18"),
            label(text_3, "IBAN", "PL61 1090 1014 0000 0712 1981 2874"),
            label(text_3, "NIP", "1234563218"),
            label(text_3, "IBAN", "PL61109010140000071219812874"),
        ]
    ),
    (
        text_4,
        [
            label(text_4, "PHONE", "595233145"),
            label(text_4, "EMAIL", "Piotr@pomoc.com")
        ]
    ),
    (
        text_5,
        [
            label(text_5, "PHONE", "533134632", nth = 2)
        ]
    ),
    (
        text_6,
        []
    ),
    (
        text_7,
        []
    ),
    (
        text_8,
        [
            label(text_8, "PHONE", "0048 600 123 456"),
            label(text_8, "EMAIL", "łukasz@firma.pl")
        ]
    )
]