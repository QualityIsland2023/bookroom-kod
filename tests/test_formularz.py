"""Testy zespołu BookRoom: formularz „Nowy gość” (docs/goscie-reguly.md, sekcja 1)."""
from datetime import date

from bookroom.goscie.formularz import pelnoletni, waliduj_goscia

DZIS = date(2026, 11, 10)


def gosc(**zmiany):
    dane = {"imie": "Marta", "nazwisko": "Lis", "data_urodzenia": "1990-05-17", "plec": "K", "pesel": "90051703120",
            "telefon": "501200300", "email": "marta.lis@mewa-demo.example", "kod_pocztowy": "00-622", "kraj": "PL"}
    dane.update(zmiany)
    return dane


def test_poprawny_gosc():
    assert waliduj_goscia(gosc(), DZIS) == []


def test_brak_imienia():
    assert "Pole imie jest wymagane" in waliduj_goscia(gosc(imie=""), DZIS)


def test_imie_z_lacznikiem():
    assert waliduj_goscia(gosc(imie="Anna-Maria"), DZIS) == []


def test_nazwisko_z_cyfra():
    assert waliduj_goscia(gosc(nazwisko="Lis2"), DZIS) != []


def test_zly_telefon():
    assert waliduj_goscia(gosc(telefon="12345"), DZIS) != []


def test_zly_kod_pocztowy_w_polsce():
    assert "Kod pocztowy musi mieć format 00-000" in waliduj_goscia(gosc(kod_pocztowy="00622"), DZIS)


def test_dorosly_i_dziecko():
    assert pelnoletni(date(1990, 5, 17), DZIS) is True
    assert pelnoletni(date(2010, 3, 15), DZIS) is False


def test_niepelnoletni_bez_opiekuna():
    dziecko = gosc(imie="Kacper", nazwisko="Zawada", data_urodzenia="2010-03-15", plec="M", pesel="10231520497")
    assert waliduj_goscia(dziecko, DZIS) != []


def test_niepelnoletni_z_opiekunem():
    dziecko = gosc(imie="Kacper", nazwisko="Zawada", data_urodzenia="2010-03-15", plec="M", pesel="10231520497",
                   opiekun={"imie": "Iwona", "nazwisko": "Zawada", "telefon": "602111223"})
    assert waliduj_goscia(dziecko, DZIS) == []
