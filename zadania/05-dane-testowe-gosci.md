# Zadanie 5. Dane testowe do formularza gościa

## Cel

Wygenerujecie z modelem zestaw danych testowych do formularza „Nowy gość”: rekordy poprawne i rekordy, z których każdy łamie jedną regułę. Potem sprawdzicie, czy dane są tym, czym model je nazwał.

## Czas

25 minut: 5 minut na prompt, 20 minut na sprawdzenie.

## Potrzebne pliki

1. `docs/goscie-reguly.md`, sekcje 1 i 2 (do promptu) oraz 3 (do liczenia)
2. `narzedzia/przyklad-gosci.json` (wzór formatu)
3. `narzedzia/sprawdz_gosci.py` (dla chętnych)

## Kroki

1. Skopiujcie prompt, wklejcie sekcje 1 i 2 dokumentu. Wyślijcie.
2. Dla każdego z 10 rekordów zapiszcie werdykt modelu: poprawny albo niepoprawny i którą regułę łamie.
3. Sprawdźcie ręcznie co najmniej 3 rekordy, w tym 2 opisane jako poprawne:
   1. cyfra kontrolna numeru PESEL według sekcji 3 dokumentu,
   2. cyfry 1 do 6 numeru kontra pole `data_urodzenia` (pamiętajcie o miesiącu powiększonym o 20 dla urodzonych od 2000 roku),
   3. cyfra 10 numeru kontra pole `plec`,
   4. czy rekord „niepoprawny” łamie dokładnie jedną regułę, a nie dwie albo żadną.
4. Sprawdźcie, czy dane są zmyślone: adresy e-mail w domenie `.example`, brak nazw prawdziwych firm.
5. Wypełnijcie tabelę trzech werdyktów. Kolumnę „kod” wypełnią osoby, które uruchomią skrypt, albo cała grupa na wspólnym ekranie.

## Prompt

```text
Jesteś testerem. Przygotowujesz dane testowe do formularza „Nowy gość” w aplikacji do rezerwacji sal.

Reguły formularza i numeru PESEL są niżej. Dzień dodania gości: 11 grudnia 2026.

Wygeneruj 10 rekordów w formacie JSON (jedna lista). Każdy rekord ma pola:
imie, nazwisko, data_urodzenia (RRRR-MM-DD), plec ("K" albo "M"), pesel, telefon, email, kod_pocztowy, kraj,
opiekun (null albo obiekt z polami imie, nazwisko, telefon),
oczekiwany_wynik ("przyjety" albo "odrzucony"), lamana_regula (null albo numer punktu dokumentacji), uzasadnienie.

Skład zestawu:
- 5 rekordów poprawnych, w tym: osoba urodzona po 2000 roku, osoba niepełnoletnia z opiekunem, osoba z nazwiskiem dwuczłonowym, osoba z adresem poza Polską, osoba, która kończy 18 lat dokładnie w dniu dodania.
- 5 rekordów niepoprawnych. Każdy łamie dokładnie jedną regułę, a reszta danych jest poprawna: błędna cyfra kontrolna PESEL, data urodzenia różna od daty w PESEL tylko o dzień, płeć niezgodna z PESEL, brak telefonu i e-maila jednocześnie, osoba niepełnoletnia bez opiekuna.

Zasady:
1. Dane mają być zmyślone. Adresy e-mail tylko w domenie zakończonej na .example. Nie używaj nazw istniejących firm.
2. Dla każdego numeru PESEL pokaż pod listą rachunek: cyfry, wagi, suma iloczynów, cyfra kontrolna. Jeśli rachunek nie zgadza się z numerem w rekordzie, popraw numer, a nie rachunek.
3. Nie oceniaj, czy aplikacja te dane przyjmie. Pole oczekiwany_wynik wynika wyłącznie z dokumentacji.
4. Jeśli dokumentacja nie rozstrzyga jakiegoś przypadku, napisz to pod listą zamiast zgadywać.

DOKUMENTACJA:
[WKLEJCIE TUTAJ sekcje 1 i 2 z pliku docs/goscie-reguly.md]
```

## Tabela trzech werdyktów

| Nr rekordu | Model (oczekiwany_wynik, łamana reguła) | Mój rachunek | Kod (`sprawdz_gosci.py`) | Kto ma rację i dlaczego |
|---|---|---|---|---|
| | | | | |

## Zaliczone, jeśli

1. Macie 10 rekordów i co najmniej 3 sprawdzone ręcznie, w tym 2 opisane przez model jako poprawne.
2. Dla każdego sprawdzonego rekordu wiecie, czy werdykt modelu zgadza się z Waszym rachunkiem.
3. Jeśli znacie werdykt kodu, to przy każdej różnicy między modelem, rachunkiem i kodem zapisaliście, co rozstrzyga: punkt dokumentacji.

## Weryfikacja: model nie jest wyrocznią

1. Z trzech werdyktów tylko jeden jest pomiarem względem wymagań: Wasz rachunek według dokumentu. Model przewiduje, a kod robi to, co w nim napisano.
2. Rekord „z błędną cyfrą kontrolną” bywa numerem poprawnym, a rekord „poprawny” ma czasem złą cyfrę kontrolną albo płeć niezgodną z dziesiątą cyfrą.
3. Jeśli kod przyjmuje rekord, który według dokumentu powinien odrzucić, nie poprawiajcie danych. Zapiszcie rozbieżność: to znalezisko.
4. Jeśli kod kończy się wyjątkiem zamiast werdyktem, to także jest znalezisko.

## Dla chętnych: sprawdźcie dane kodem

1. W GitHub Codespaces albo lokalnie zapiszcie listę z odpowiedzi modelu jako `moje-dane.json` w katalogu głównym repozytorium. Dodatkowe pola (`oczekiwany_wynik`, `lamana_regula`, `uzasadnienie`) mogą zostać.
2. Uruchomcie:

```bash
python narzedzia/sprawdz_gosci.py moje-dane.json 2026-12-11
```

3. Porównajcie wynik skryptu z polem `oczekiwany_wynik` w każdym rekordzie i uzupełnijcie tabelę.
