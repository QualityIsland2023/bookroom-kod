# BookRoom: kod do ćwiczeń z AI w testowaniu oprogramowania

Repozytorium szkoleniowe do kursu „AI w testowaniu oprogramowania” Quality Island.
BookRoom to fikcyjna aplikacja do rezerwacji sal. Działa pod adresem https://qualityarena.pl, a dokumenty i konta do prób znajdziecie na https://qualityarena.pl/dokumenty.

W tym repozytorium jest fragment jej kodu: reguły cennika, logowanie z blokadą konta, terminy spotkań cyklicznych i moduł Goście z walidacją numeru PESEL. Do tego testy zespołu, dokumenty z wymaganiami, logi i zadania, które wykonacie z pomocą czatu AI.

Kod nie jest wzorem do naśladowania. Zespół BookRoom popełnił w nim błędy, testy zespołu przechodzą, a Wasze zadanie to sprawdzić, co naprawdę działa zgodnie z dokumentami. Model AI pomaga szukać, ale o tym, czy coś jest błędem, rozstrzyga dokument i sprawdzenie na przykładzie.

## Co gdzie jest

| Katalog albo plik | Zawartość |
|---|---|
| `bookroom/cennik.py` | Cena rezerwacji sali |
| `bookroom/logowanie.py` | Logowanie z blokadą konta |
| `bookroom/rezerwacje.py` | Terminy spotkań cyklicznych |
| `bookroom/goscie/pesel.py` | Walidacja numeru PESEL |
| `bookroom/goscie/formularz.py` | Walidacja formularza „Nowy gość” |
| `tests/` | Testy zespołu BookRoom (pytest) |
| `docs/` | Wymagania: cennik, historyjki, reguły formularza i numeru PESEL |
| `logi/` | Dwa logi z modułu Goście |
| `narzedzia/` | Skrypt, który sprawdza plik z danymi gości walidatorem z repozytorium |
| `zadania/` | Sześć zadań z gotowymi promptami |

## Zadania

Każde zadanie zajmuje od 15 do 30 minut. Wystarczy przeglądarka: stronę repozytorium na github.com macie w jednej karcie, czat AI w drugiej.

| Nr | Zadanie | Czas |
|---|---|---|
| 1 | [Przegląd kodu walidatora PESEL](zadania/01-przeglad-kodu-pesel.md) | 25 minut |
| 2 | [Testy jednostkowe walidatora PESEL](zadania/02-testy-jednostkowe-pesel.md) | 30 minut |
| 3 | [Przyczyna błędu z logu](zadania/03-przyczyna-bledu-z-logu.md) | 20 minut |
| 4 | [Przegląd zmiany w kodzie](zadania/04-przeglad-zmiany.md) | 20 minut |
| 5 | [Dane testowe do formularza gościa](zadania/05-dane-testowe-gosci.md) | 25 minut |
| 6 | [Luki w testach zespołu](zadania/06-luki-w-testach-zespolu.md) | 15 minut |

Zasady pracy opisuje [zadania/README.md](zadania/README.md).

## Jak skopiować plik do czatu

1. Otwórzcie plik na github.com.
2. Kliknijcie przycisk „Copy raw file” (ikona dwóch kartek nad treścią pliku) albo przycisk „Raw” i skopiujcie całą treść.
3. Wklejcie treść w miejsce wskazane w prompcie.

Numer linii zobaczycie po lewej stronie widoku pliku. Kliknięcie numeru dopisuje go do adresu strony, np. `#L15`, i taki adres możecie wkleić do zgłoszenia.

## Uruchomienie testów (dla chętnych)

Zadania da się wykonać bez instalacji. Jeśli chcecie uruchomić kod, macie dwie drogi.

GitHub Codespaces (w przeglądarce, wymaga konta GitHub):

1. Na stronie repozytorium kliknijcie „Code”, zakładkę „Codespaces” i „Create codespace on main”.
2. W terminalu wpiszcie:

```bash
python -m pip install pytest
python -m pytest -q
```

Lokalnie (Python 3.11 albo nowszy):

```bash
git clone https://github.com/QualityIsland2023/bookroom-kod.git
cd bookroom-kod
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
python -m pip install pytest
python -m pytest -q
```

Kod używa tylko biblioteki standardowej Pythona. Jedyną zależnością testów jest pytest.

## Dane

Wszystkie dane w repozytorium są zmyślone: osoby, firmy, adresy e-mail w domenach `.example`, numery PESEL i wpisy w logach. Do czatu AI wklejajcie tylko takie dane. Nie wklejajcie danych z projektów, w których pracujecie.

## O materiale

Materiał szkoleniowy. Aplikacja BookRoom, jej zespół i wszystkie dane są fikcyjne.
© Quality Island Sp. z o.o. Kontakt w sprawie szkoleń: szkolenia@qualityisland.pl, https://qualityisland.pl
