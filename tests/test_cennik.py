"""Testy zespołu BookRoom: cennik."""
import pytest

from bookroom.cennik import cena_rezerwacji


def test_krotka_rezerwacja_bez_rabatu():
    assert cena_rezerwacji(2) == 100.00


def test_premium_ma_rabat_15():
    assert cena_rezerwacji(2, premium=True) == 85.00


def test_za_dluga_rezerwacja():
    with pytest.raises(ValueError):
        cena_rezerwacji(9)
