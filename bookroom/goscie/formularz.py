"""Walidacja formularza „Nowy gość” (moduł Goście, BookRoom 2.1).

Reguły opisuje docs/goscie-reguly.md, sekcja 1 „Pola gościa”.
Ten plik obsługuje gości z numerem PESEL. Paszport i zagraniczny dowód tożsamości sprawdza inna część aplikacji.
"""
import re
from datetime import date

from bookroom.goscie.pesel import waliduj_pesel

LITERY = "A-Za-zĄĆĘŁŃÓŚŹŻąćęłńóśźż"
WZOR_IMIE = re.compile(rf"[{LITERY}][{LITERY} '\-]{{1,49}}")
WZOR_NAZWISKO = re.compile(rf"[{LITERY}][{LITERY} ]{{1,49}}")
WZOR_EMAIL = re.compile(r"[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}")
WZOR_TELEFON = re.compile(r"(\+\d{1,3})?\d{9,12}")
WZOR_KOD = re.compile(r"\d{2}-\d{3}")


def pelnoletni(urodzony, dzis):
    """Czy osoba urodzona w dniu `urodzony` jest pełnoletnia w dniu `dzis`."""
    osiemnaste_urodziny = urodzony.replace(year=urodzony.year + 18)
    return dzis > osiemnaste_urodziny


def _tekst(dane, pole, maks, wymagane=False):
    """Zwraca (wartość albo None, błąd albo None) dla pola tekstowego."""
    w = dane.get(pole)
    if w is None or (isinstance(w, str) and not w.strip()):
        return None, (f"Pole {pole} jest wymagane" if wymagane else None)
    if not isinstance(w, str) or len(w.strip()) > maks:
        return None, f"Pole {pole} to tekst do {maks} znaków"
    return w.strip(), None


def waliduj_opiekuna(dane):
    """Lista błędów w danych opiekuna gościa niepełnoletniego."""
    op = dane.get("opiekun")
    if not isinstance(op, dict):
        return ["Gość jest niepełnoletni. Dane opiekuna są wymagane: imię, nazwisko i telefon"]
    bledy = []
    for pole in ("imie", "nazwisko"):
        w, e = _tekst(op, pole, 50, wymagane=True)
        if e or not WZOR_IMIE.fullmatch(w or ""):
            bledy.append(f"Opiekun: pole {pole} jest wymagane i może zawierać tylko litery, spację, łącznik i apostrof")
    tel, e = _tekst(op, "telefon", 16, wymagane=True)
    if e or not WZOR_TELEFON.fullmatch((tel or "").replace(" ", "")):
        bledy.append("Opiekun: telefon jest wymagany, 9 do 12 cyfr, opcjonalnie z prefiksem kraju")
    return bledy


def waliduj_goscia(dane, dzis):
    """Zwraca listę komunikatów o błędach. Pusta lista oznacza, że gościa można zapisać.

    dane: słownik z polami imie, nazwisko, data_urodzenia (RRRR-MM-DD), plec (K albo M), pesel,
    telefon, email, kod_pocztowy, kraj, opiekun (słownik: imie, nazwisko, telefon).
    dzis: dzień dodania gościa (datetime.date).
    """
    bledy = []
    for pole, wzor in (("imie", WZOR_IMIE), ("nazwisko", WZOR_NAZWISKO)):
        w, e = _tekst(dane, pole, 50, wymagane=True)
        if e:
            bledy.append(e)
        elif not wzor.fullmatch(w):
            bledy.append(f"Pole {pole} zawiera niedozwolone znaki albo jest za krótkie")
    urodzony = None
    try:
        urodzony = date.fromisoformat(str(dane.get("data_urodzenia")))
        if urodzony > dzis or urodzony.year < 1900:
            bledy.append("Data urodzenia musi być z zakresu od 1900-01-01 do dziś")
            urodzony = None
    except ValueError:
        bledy.append("Data urodzenia jest wymagana w formacie RRRR-MM-DD")
    plec = dane.get("plec")
    if plec not in ("K", "M"):
        bledy.append("Płeć to K albo M")
    pesel = dane.get("pesel")
    if not isinstance(pesel, str):
        bledy.append("Numer PESEL jest wymagany")
    else:
        bledy += waliduj_pesel(pesel.strip(), urodzony, plec)
    telefon, e1 = _tekst(dane, "telefon", 16)
    if telefon and not WZOR_TELEFON.fullmatch(telefon.replace(" ", "")):
        bledy.append("Telefon to 9 do 12 cyfr, opcjonalnie z prefiksem kraju, np. +48501200300")
    email, e2 = _tekst(dane, "email", 100)
    if email and not WZOR_EMAIL.fullmatch(email):
        bledy.append("Niepoprawny adres e-mail")
    bledy += [e for e in (e1, e2) if e]
    kraj = dane.get("kraj") or "PL"
    if not isinstance(kraj, str) or not re.fullmatch(r"[A-Za-z]{2}", kraj):
        bledy.append("Kraj to dwuliterowy kod, np. PL")
    kod, e = _tekst(dane, "kod_pocztowy", 10)
    if e:
        bledy.append(e)
    elif kod and not WZOR_KOD.fullmatch(kod):
        bledy.append("Kod pocztowy musi mieć format 00-000")
    if urodzony and not pelnoletni(urodzony, dzis):
        bledy += waliduj_opiekuna(dane)
    return bledy
