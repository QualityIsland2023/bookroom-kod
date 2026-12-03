"""Sprawdza plik JSON z listą gości walidatorem z tego repozytorium.

Użycie (z katalogu głównego repozytorium):
    python narzedzia/sprawdz_gosci.py narzedzia/przyklad-gosci.json
    python narzedzia/sprawdz_gosci.py moje-dane.json 2026-12-11

Drugi argument to dzień dodania gości (domyślnie dzisiejsza data).
Plik zawiera listę słowników z polami opisanymi w bookroom/goscie/formularz.py, funkcja waliduj_goscia.
"""
import json
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from bookroom.goscie.formularz import waliduj_goscia  # noqa: E402


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    goscie = json.loads(Path(argv[1]).read_text(encoding="utf-8"))
    dzis = date.fromisoformat(argv[2]) if len(argv) > 2 else date.today()
    przyjete = 0
    for nr, gosc in enumerate(goscie, start=1):
        opis = f"{nr}. {gosc.get('imie', '?')} {gosc.get('nazwisko', '?')}, PESEL {gosc.get('pesel', '?')}"
        try:
            bledy = waliduj_goscia(gosc, dzis)
        except Exception as wyjatek:  # walidator nie powinien rzucać wyjątków, więc pokazujemy każdy
            print(f"{opis}: WYJĄTEK {type(wyjatek).__name__}: {wyjatek}")
            continue
        if bledy:
            print(f"{opis}: ODRZUCONY")
            for blad in bledy:
                print(f"     {blad}")
        else:
            przyjete += 1
            print(f"{opis}: PRZYJĘTY")
    print(f"Przyjęte: {przyjete} z {len(goscie)}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
