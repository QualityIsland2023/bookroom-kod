# Zadanie 6. Luki w testach zespołu

## Cel

Testy zespołu BookRoom przechodzą. Ustalicie, czego nie sprawdzają: które punkty wymagań nie mają żadnego testu, a które mają test tylko z nazwy.

## Czas

15 minut.

## Potrzebne pliki

1. `docs/cennik.md`
2. `tests/test_cennik.py`
3. `bookroom/cennik.py` (tylko do kroku 4)

## Kroki

1. Przeczytajcie cennik (7 punktów) i testy (3 testy). Zapiszcie swoją pierwszą ocenę: ile punktów cennika ma test?
2. Skopiujcie prompt, wklejcie cennik i testy. Kodu funkcji nie wklejajcie.
3. Sprawdźcie macierz pokrycia z odpowiedzi: otwórzcie każdy test, na który model się powołuje, i zobaczcie, czy jego dane naprawdę sprawdzają ten punkt.
4. Wybierzcie 3 brakujące przypadki z listy modelu. Policzcie oczekiwaną cenę na kartce według cennika, a potem przejdźcie z tymi danymi przez `bookroom/cennik.py` linia po linii. Zapiszcie oba wyniki.
5. Jeśli przy liczeniu oczekiwanej ceny cennik pozwala na dwie interpretacje, zapiszcie to jako pytanie, a nie jako błąd.

## Prompt

```text
Jesteś testerem. Oceniasz, czy istniejące testy pokrywają wymagania.

Dostajesz cennik (7 punktów) i plik z testami jednostkowymi. Kodu aplikacji nie dostajesz celowo.

Zadanie:
1. Zrób macierz pokrycia: dla każdego punktu cennika podaj, który test go sprawdza, jakimi danymi i czy dane obejmują wartość graniczną z tego punktu. Jeśli żaden test nie sprawdza punktu, napisz „brak testu”.
2. Wypisz przypadki, których brakuje, od najważniejszego. Dla każdego podaj dane wejściowe i oczekiwany wynik z rachunkiem według cennika.
3. Jeśli oczekiwany wynik zależy od interpretacji cennika, nie wybieraj interpretacji. Podaj oba wyniki i sformułuj pytanie do właściciela produktu.
4. Nie pisz kodu testów. Nie zakładaj nic o implementacji.
5. Na końcu odpowiedz jednym zdaniem: czy zielony wynik tych testów pozwala powiedzieć, że cennik działa?

CENNIK:
[WKLEJCIE TUTAJ całą treść pliku docs/cennik.md]

TESTY (plik tests/test_cennik.py):
[WKLEJCIE TUTAJ całą treść pliku tests/test_cennik.py]
```

## Tabela wyników

| Punkt cennika | Test zespołu (nazwa albo „brak”) | Brakujący przypadek | Cena według cennika | Cena według kodu | Wniosek |
|---|---|---|---|---|---|
| | | | | | |

We wniosku wpisujcie: zgodne, niezgodne z cennikiem albo pytanie do właściciela produktu.

## Zaliczone, jeśli

1. Macie macierz pokrycia dla 7 punktów cennika, sprawdzoną w pliku testów.
2. Macie 3 brakujące przypadki z ceną policzoną ręcznie i ceną z kodu.
3. Macie co najmniej jedno pytanie do właściciela produktu, na które cennik nie odpowiada.

## Weryfikacja: model nie jest wyrocznią

1. Model liczy ceny w pamięci i myli się w rachunkach z rabatem i dopłatą. Każdą kwotę z jego listy przeliczcie.
2. Model potrafi uznać punkt za pokryty, bo nazwa testu brzmi podobnie do punktu cennika. Liczą się dane w teście, nie nazwa.
3. Model chętnie sam rozstrzyga niejasności cennika, choć prompt tego zabrania. Rozstrzygnięcie bez odpowiedzi właściciela produktu to założenie.

## Dla chętnych: to samo dla innego modułu

Powtórzcie zadanie dla pary `docs/US-101-blokada-konta.md` i `tests/test_logowanie.py` albo dla pary `docs/goscie-reguly.md` (sekcja 2) i `tests/test_pesel.py`. W drugim przypadku zwróćcie uwagę na dane użyte w teście cyfry kontrolnej.

Jeśli macie uruchomione środowisko, dopiszcie 3 brakujące testy i uruchomcie `python -m pytest -q`.
