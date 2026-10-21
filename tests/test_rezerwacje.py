"""Testy zespołu BookRoom: terminy spotkań cyklicznych (US-204)."""
from datetime import date

import pytest

from bookroom.rezerwacje import terminy_serii


def test_seria_tygodniowa():
    wynik = terminy_serii(date(2026, 10, 5), "co_tydzien", date(2026, 10, 26))
    assert wynik == [date(2026, 10, 5), date(2026, 10, 12), date(2026, 10, 19), date(2026, 10, 26)]


def test_seria_dzienna():
    assert len(terminy_serii(date(2026, 10, 5), "codziennie", date(2026, 10, 9))) == 5


def test_seria_miesieczna():
    wynik = terminy_serii(date(2026, 10, 15), "co_miesiac", date(2026, 12, 31))
    assert wynik == [date(2026, 10, 15), date(2026, 11, 15), date(2026, 12, 15)]


def test_seria_dluzsza_niz_6_miesiecy():
    with pytest.raises(ValueError):
        terminy_serii(date(2026, 1, 1), "co_tydzien", date(2026, 12, 31))


def test_nieznany_cykl():
    with pytest.raises(ValueError):
        terminy_serii(date(2026, 10, 5), "co_kwartal", date(2026, 12, 31))
