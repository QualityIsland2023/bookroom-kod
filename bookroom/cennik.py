"""BookRoom: naliczanie ceny rezerwacji sali.

Wymagania: docs/cennik.md
"""

STAWKA_ZA_GODZINE = 50.00
VAT = 0.23


def cena_rezerwacji(godziny, premium=False, weekend=False):
    """Cena netto rezerwacji sali według cennika."""
    if godziny < 1 or godziny > 8:
        raise ValueError("Rezerwacja trwa od 1 do 8 godzin")
    cena = godziny * STAWKA_ZA_GODZINE
    rabat = 0.0
    if godziny > 4:
        rabat = 0.10
    if premium:
        rabat = 0.15
    cena = cena * (1 - rabat)
    if weekend:
        cena = cena * 1.2
    return round(cena, 2)


def cena_brutto(netto, rabat_zl, vat=VAT):
    """Cena brutto po rabacie kwotowym z kodu promocyjnego."""
    brutto = netto * (1 + vat)
    return round(brutto - rabat_zl, 2)
