"""Walidacja numeru PESEL (moduł Goście, BookRoom 2.1).

Reguły opisuje docs/goscie-reguly.md, sekcja 2 „Numer PESEL”.
"""
import re
from datetime import date

WAGI = (1, 3, 7, 9, 1, 3, 7, 9, 1, 3)


def cyfra_kontrolna(pesel):
    """Cyfra kontrolna liczona z pierwszych 10 cyfr numeru."""
    suma = sum(int(c) * w for c, w in zip(pesel, WAGI))
    return 10 - suma % 10          # wynik 10 oznacza cyfrę kontrolną 0


def data_z_pesel(pesel):
    """Data urodzenia zapisana w numerze albo None, gdy cyfry nie tworzą daty.
    Miesiąc 01 do 12 to lata 1900 do 1999, miesiąc 21 do 32 to lata 2000 do 2099."""
    rr, mm, dd = int(pesel[0:2]), int(pesel[2:4]), int(pesel[4:6])
    if 1 <= mm <= 12:
        rok = 1900 + rr
    elif 21 <= mm <= 32:
        rok, mm = 2000 + rr, mm - 20
    else:
        return None
    try:
        return date(rok, mm, dd)
    except ValueError:
        return None


def plec_z_pesel(pesel):
    """Dziesiąta cyfra: parzysta oznacza kobietę, nieparzysta mężczyznę."""
    return "K" if int(pesel[9]) % 2 == 0 else "M"


def waliduj_pesel(pesel, data_urodzenia=None, plec=None):
    """Zwraca listę komunikatów o błędach. Pusta lista oznacza poprawny numer."""
    if not re.fullmatch(r"\d{11}", pesel or ""):
        return ["Numer PESEL musi mieć dokładnie 11 cyfr"]
    bledy = []
    z_numeru = data_z_pesel(pesel)
    if z_numeru is None:
        bledy.append("Numer PESEL zawiera niepoprawną datę urodzenia")
    kontrolna = cyfra_kontrolna(pesel)
    if kontrolna == 10 and pesel[10] != "0":
        bledy.append("Niepoprawna cyfra kontrolna numeru PESEL")
    if data_urodzenia and z_numeru and data_urodzenia.year != z_numeru.year:
        bledy.append("Data urodzenia nie zgadza się z numerem PESEL")
    if plec == "K" and plec_z_pesel(pesel) != "K":
        bledy.append("Płeć nie zgadza się z numerem PESEL")
    return bledy
