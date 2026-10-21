"""BookRoom: terminy spotkań cyklicznych.

Wymagania: docs/US-204-rezerwacja-cykliczna.md i docs/ustalenia-z-wlascicielem-produktu.md
"""
from datetime import date, timedelta

CYKLE = ("codziennie", "co_tydzien", "co_miesiac")
MAKS_DNI_SERII = 183  # około 6 miesięcy


def terminy_serii(start, cykl, koniec):
    """Lista dat kolejnych spotkań serii od start do koniec włącznie."""
    if cykl not in CYKLE:
        raise ValueError("Nieznany cykl")
    if (koniec - start).days > MAKS_DNI_SERII:
        raise ValueError("Seria może trwać maksymalnie 6 miesięcy")
    wynik, n, d = [], 0, start
    while d <= koniec:
        wynik.append(d)
        n += 1
        if cykl == "codziennie":
            d = start + timedelta(days=n)
        elif cykl == "co_tydzien":
            d = start + timedelta(weeks=n)
        else:
            m = start.month - 1 + n
            d = date(start.year + m // 12, m % 12 + 1, min(start.day, 28))
    return wynik
