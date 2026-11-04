"""Testy zespołu BookRoom: numer PESEL (docs/goscie-reguly.md, sekcja 2)."""
from datetime import date

from bookroom.goscie.pesel import data_z_pesel, plec_z_pesel, waliduj_pesel

POPRAWNY = "90051703120"   # kobieta, 17.05.1990


def test_poprawny_numer():
    assert waliduj_pesel(POPRAWNY, date(1990, 5, 17), "K") == []


def test_za_krotki_numer():
    assert waliduj_pesel("9005170312") == ["Numer PESEL musi mieć dokładnie 11 cyfr"]


def test_litery_w_numerze():
    assert waliduj_pesel("9005170312A") != []


def test_bledna_cyfra_kontrolna():
    assert "Niepoprawna cyfra kontrolna numeru PESEL" in waliduj_pesel("90051703127")


def test_niepoprawna_data_w_numerze():
    assert "Numer PESEL zawiera niepoprawną datę urodzenia" in waliduj_pesel("90133103120")


def test_data_urodzenia_inna_niz_w_numerze():
    assert "Data urodzenia nie zgadza się z numerem PESEL" in waliduj_pesel(POPRAWNY, date(1991, 5, 17), "K")


def test_plec_inna_niz_w_numerze():
    assert "Płeć nie zgadza się z numerem PESEL" in waliduj_pesel("79113008753", date(1979, 11, 30), "K")


def test_data_z_numeru_po_2000_roku():
    assert data_z_pesel("10231520497") == date(2010, 3, 15)


def test_plec_z_numeru():
    assert plec_z_pesel(POPRAWNY) == "K"
    assert plec_z_pesel("79113008753") == "M"
