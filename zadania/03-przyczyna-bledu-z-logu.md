# Zadanie 3. Przyczyna błędu z logu

## Cel

Znajdziecie w logu odpowiedzi z błędem serwera i dla każdej wskażecie przyczynę w kodzie: plik, funkcję i numer linii. Nauczycie się oddzielać to, co wynika z logu, od tego, co model dopowiedział.

## Czas

20 minut: 10 minut na pierwszy log, 10 minut na drugi.

## Potrzebne pliki

1. `logi/goscie-2026-12-03-wycinek.log` (90 wpisów)
2. `logi/goscie-2026-12-01.log` (68 wpisów)
3. `bookroom/goscie/formularz.py` i `bookroom/goscie/pesel.py`

Skróty w logach: `correlationId` to identyfikator jednego żądania, wspólny dla wszystkich wpisów, które to żądanie wywołało. Kody 5xx to odpowiedzi z błędem po stronie serwera (500, 504).

## Kroki

1. Zanim zapytacie model, policzcie sami w pierwszym logu wpisy z poziomem ERROR (wyszukiwanie w przeglądarce, Ctrl+F albo Cmd+F). Zapiszcie liczbę.
2. Skopiujcie prompt, wklejcie pierwszy log i oba pliki kodu. Wyślijcie.
3. Sprawdźcie odpowiedź:
   1. czy liczba błędów zgadza się z Waszą,
   2. czy pod podanym numerem linii na github.com jest ten kod, który model cytuje,
   3. czy każde zdanie oznaczone jako fakt ma wpis w logu albo linię w kodzie,
   4. czy model podał dane, których w logu nie ma (log maskuje część wartości gwiazdkami).
4. Powtórzcie to samo w nowej rozmowie z drugim logiem. Kod wklejcie ten sam.
5. Porównajcie obie odpowiedzi: w którym przypadku przyczyna jest w kodzie z repozytorium, a w którym nie?

## Prompt

```text
Jesteś testerem, który analizuje log aplikacji po zgłoszeniu od użytkownika.

Dostajesz log (każdy wpis w osobnej linii, linie numeruj od 1) oraz kod dwóch plików aplikacji.

Zadanie:
1. Wypisz wszystkie wpisy z poziomem ERROR i wszystkie odpowiedzi z kodem 5xx. Dla każdego podaj numer linii logu i correlationId.
2. Dla każdego correlationId z błędem odtwórz przebieg żądania: wszystkie wpisy z tym identyfikatorem po kolei, z numerami linii logu.
3. Wskaż przyczynę w kodzie: plik, funkcja, numer linii, dosłowny cytat tej linii. Wyjaśnij w 2 do 3 zdaniach, dlaczego ta linia daje taki błąd i dla jakich danych wejściowych.
4. Oddziel fakty od hipotez. Fakt ma numer linii logu albo numer linii kodu. Wszystko inne oznacz słowem „hipoteza”.
5. Jeśli przyczyny nie ma w dostarczonym kodzie, napisz to wprost i nie wskazuj żadnej linii. Napisz, jakiego kodu albo jakich danych brakuje do diagnozy.
6. Nie uzupełniaj wartości zamaskowanych w logu gwiazdkami.
7. Na końcu zaproponuj jeden przypadek testowy, który odtworzy każdy błąd: dane wejściowe i oczekiwany wynik według zdrowego rozsądku, bez zgadywania wymagań.

LOG:
[WKLEJCIE TUTAJ całą treść pliku z katalogu logi/]

KOD (plik bookroom/goscie/formularz.py):
[WKLEJCIE TUTAJ całą treść pliku bookroom/goscie/formularz.py]

KOD (plik bookroom/goscie/pesel.py):
[WKLEJCIE TUTAJ całą treść pliku bookroom/goscie/pesel.py]
```

## Tabela wyników

| Log | correlationId | Linie logu | Przyczyna według modelu | Plik i linia sprawdzone na github.com | Fakt czy hipoteza |
|---|---|---|---|---|---|
| | | | | | |

## Zaliczone, jeśli

1. Dla pierwszego logu macie przyczynę z plikiem, funkcją i numerem linii, sprawdzoną na github.com, oraz dane wejściowe, które błąd odtwarzają.
2. Dla drugiego logu umiecie powiedzieć, czy przyczyna jest w kodzie z tego repozytorium, i czym to uzasadniacie.
3. Zapisaliście co najmniej jedno zdanie modelu, które było hipotezą podaną jak fakt, albo stwierdzacie, że takiego nie było.

## Weryfikacja: model nie jest wyrocznią

1. Policzone ręcznie wpisy ERROR to Wasz pomiar. Jeśli model podaje inną liczbę, to model się myli, nie wyszukiwarka.
2. Numer linii kodu sprawdzacie na github.com. Kliknięcie numeru linii daje adres z końcówką `#L` i numerem, który możecie wkleić do zgłoszenia.
3. Model chętnie wskazuje winną linię nawet wtedy, gdy kodu, w którym leży przyczyna, w ogóle nie dostał. Punkt 5 promptu to ogranicza, ale pewności nie daje.
4. Wartość zamaskowana w logu jest nieznana. Jeśli model podaje konkretny rok albo numer w miejscu gwiazdek, to go zmyślił.

## Dla chętnych: odtwórzcie błąd

W GitHub Codespaces albo lokalnie przygotujcie plik `moje-dane.json` z jednym gościem, który według Waszej diagnozy wywoła błąd z pierwszego logu (wzór pliku: `narzedzia/przyklad-gosci.json`), i uruchomcie:

```bash
python narzedzia/sprawdz_gosci.py moje-dane.json 2026-12-03
```

Jeśli diagnoza jest trafna, skrypt pokaże przy tym gościu słowo WYJĄTEK i ten sam komunikat co log.
