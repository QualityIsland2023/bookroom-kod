"""Testy zespołu BookRoom: logowanie (US-101)."""
from datetime import datetime, timedelta

from bookroom.logowanie import Konto

TERAZ = datetime(2026, 10, 12, 9, 0)


def test_poprawne_haslo():
    assert Konto("anna", "Tajne123").zaloguj("Tajne123", TERAZ) == "OK"


def test_bledne_haslo():
    assert Konto("anna", "Tajne123").zaloguj("zle", TERAZ) == "BLEDNE_HASLO"


def test_blokada_po_trzech_probach():
    konto = Konto("anna", "Tajne123")
    konto.zaloguj("zle", TERAZ)
    konto.zaloguj("zle", TERAZ)
    assert konto.zaloguj("zle", TERAZ) == "ZABLOKOWANE"
    assert konto.zaloguj("Tajne123", TERAZ + timedelta(minutes=1)) == "ZABLOKOWANE"


def test_po_15_minutach_mozna_sie_zalogowac():
    konto = Konto("anna", "Tajne123")
    for _ in range(3):
        konto.zaloguj("zle", TERAZ)
    assert konto.zaloguj("Tajne123", TERAZ + timedelta(minutes=16)) == "OK"
