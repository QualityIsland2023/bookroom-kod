# Zadanie 2. Testy jednostkowe walidatora PESEL

## Cel

Dostaniecie od modelu zestaw testów pytest napisanych od dokumentacji, z wartościami brzegowymi. Potem sprawdzicie dane w tych testach i zapiszecie, co model zmyślił.

## Czas

30 minut: 5 minut na prompt, 25 minut na sprawdzenie danych testowych.

## Potrzebne pliki

1. `docs/goscie-reguly.md`, sekcje 2, 3 i 4
2. `bookroom/goscie/pesel.py` (tylko nagłówki funkcji, żeby testy wołały właściwe nazwy)

## Kroki

1. Skopiujcie prompt i wklejcie sekcję 2 dokumentu. Kodu funkcji nie wklejajcie: testy mają powstać od wymagań, a nie od tego, co kod robi dzisiaj.
2. Przeczytajcie testy. Dla każdego numeru PESEL użytego w testach zapiszcie, co model o nim twierdzi (poprawny albo niepoprawny, jaka data, jaka płeć).
3. Wybierzcie co najmniej 4 numery, w tym 2, które model nazwał poprawnymi. Przeliczcie cyfrę kontrolną ręcznie według sekcji 3 dokumentu. Sprawdźcie też datę (cyfry 1 do 6) i płeć (cyfra 10).
4. Sprawdźcie wartości brzegowe z listy niżej. Zaznaczcie, które są w testach, a których brakuje.
5. Wypełnijcie tabelę „co AI zmyśliło”.

Wartości brzegowe, których szukacie w testach:

1. długość 10, 11 i 12 cyfr, pusty tekst, litera w numerze,
2. miesiąc 00, 01, 12, 13, 20, 21, 32, 33,
3. 29 lutego w roku przestępnym i nieprzestępnym, 31 kwietnia,
4. cyfra kontrolna 0 (suma kończy się na 0) oraz cyfra kontrolna różna od wyliczonej o 1,
5. data w polu różna od daty w numerze osobno o rok, o miesiąc i o dzień,
6. płeć niezgodna w obie strony: numer kobiety z płcią M i numer mężczyzny z płcią K.

## Prompt

```text
Jesteś inżynierem testów. Piszesz testy jednostkowe w pytest od wymagań, nie od kodu.

Funkcje do przetestowania (moduł bookroom.goscie.pesel):
- waliduj_pesel(pesel, data_urodzenia=None, plec=None): zwraca listę komunikatów o błędach, pusta lista oznacza poprawny numer; data_urodzenia to datetime.date, plec to "K" albo "M"
- data_z_pesel(pesel): zwraca datetime.date albo None
- plec_z_pesel(pesel): zwraca "K" albo "M"

Wymagania są niżej. Napisz plik tests/test_pesel_od_wymagan.py.

Zasady:
1. Każdy test sprawdza jedną regułę i ma w komentarzu numer punktu dokumentacji.
2. Uwzględnij wartości brzegowe: długość numeru, miesiące na granicach zakresów, daty nieistniejące w kalendarzu, cyfrę kontrolną równą 0, niezgodność daty osobno o rok, miesiąc i dzień, niezgodność płci w obie strony.
3. Asercje pisz tak: numer poprawny daje pustą listę, numer niepoprawny daje listę niepustą. Nie zgaduj treści komunikatów.
4. Po kodzie testów dodaj tabelę wszystkich numerów PESEL użytych w testach: numer, data urodzenia, płeć, suma iloczynów cyfr i wag, wyliczona cyfra kontrolna, czy numer jest poprawny. Pokaż rachunek sumy dla każdego numeru.
5. Jeśli wymaganie jest niejednoznaczne, nie rozstrzygaj go sam. Dopisz je na końcu jako pytanie do właściciela produktu.

WYMAGANIA:
[WKLEJCIE TUTAJ sekcję 2 z pliku docs/goscie-reguly.md]
```

## Tabela „co AI zmyśliło”

| Numer PESEL z testu | Co twierdzi model | Mój rachunek (suma, cyfra kontrolna, data, płeć) | Werdykt |
|---|---|---|---|
| | | | |

Werdykt wpisujcie jednym z trzech słów: zgodne, zmyślone (model podał wynik, który nie wynika z rachunku), nie da się sprawdzić.

## Zaliczone, jeśli

1. Macie plik testów i tabelę z co najmniej 4 przeliczonymi numerami.
2. Dla każdej grupy wartości brzegowych z listy wiecie, czy jest w testach.
3. Wiecie, które testy z zestawu modelu trzeba poprawić, zanim w ogóle warto je uruchomić, i dlaczego.

## Weryfikacja: model nie jest wyrocznią

1. Model nie liczy niezawodnie. Suma iloczynów w jego tabeli bywa inna niż suma z Waszego rachunku, a numer opisany jako poprawny bywa niepoprawny.
2. Test z błędnymi danymi jest gorszy niż brak testu: będzie czerwony albo zielony z niewłaściwego powodu.
3. Czerwony test nie oznacza jeszcze błędu w kodzie. Najpierw sprawdzacie dane testu, potem dokument, na końcu kod.
4. Zielony test też niczego nie dowodzi, jeśli jego dane przypadkiem omijają sprawdzaną regułę.

## Dla chętnych: uruchomcie testy

1. W GitHub Codespaces albo lokalnie zapiszcie testy modelu jako `tests/test_pesel_od_wymagan.py`.
2. Uruchomcie:

```bash
python -m pytest tests/test_pesel_od_wymagan.py -v
```

3. Każdy czerwony test przypiszcie do jednej z trzech przyczyn: błąd w danych testu, błąd w kodzie, niejasne wymaganie. Porównajcie wynik z testami zespołu w `tests/test_pesel.py`, które są zielone.
