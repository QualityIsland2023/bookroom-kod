"""BookRoom: logowanie z blokadą konta po nieudanych próbach.

Wymagania: docs/US-101-blokada-konta.md
"""
from datetime import timedelta


class Konto:
    def __init__(self, login, haslo):
        self.login = login
        self._haslo = haslo
        self.nieudane_proby = 0
        self.zablokowane_do = None

    def zaloguj(self, haslo, teraz):
        if self.zablokowane_do and teraz < self.zablokowane_do:
            return "ZABLOKOWANE"
        if haslo == self._haslo:
            self.nieudane_proby = 0
            return "OK"
        self.nieudane_proby += 1
        if self.nieudane_proby >= 3:
            self.zablokowane_do = teraz + timedelta(minutes=15)
            return "ZABLOKOWANE"
        return "BLEDNE_HASLO"
