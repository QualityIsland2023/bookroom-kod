"""BookRoom: logowanie z blokadą konta po nieudanych próbach.

Wymagania: docs/US-101-blokada-konta.md
"""
from datetime import timedelta

MAKS_PROB = 3
CZAS_BLOKADY = timedelta(minutes=15)


class Konto:
    def __init__(self, login, haslo):
        self.login = login
        self._haslo = haslo
        self.nieudane_proby = 0
        self.zablokowane_do = None

    def zaloguj(self, haslo, teraz):
        """Zwraca "OK", "BLEDNE_HASLO" albo "ZABLOKOWANE"."""
        if self.zablokowane_do and teraz < self.zablokowane_do:
            return "ZABLOKOWANE"
        if haslo == self._haslo:
            return "OK"
        self.nieudane_proby += 1
        if self.nieudane_proby >= MAKS_PROB:
            self.zablokowane_do = teraz + CZAS_BLOKADY
            return "ZABLOKOWANE"
        return "BLEDNE_HASLO"
