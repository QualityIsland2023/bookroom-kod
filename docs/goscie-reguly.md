# Moduł Goście: reguły formularza „Nowy gość” i numeru PESEL

Skrót dokumentacji produktowej modułu Goście (BookRoom 2.1) w zakresie, który obsługuje kod w tym repozytorium.
Pełna dokumentacja: https://qualityarena.pl/dokumenty. Historyjka: `docs/US-501-rejestracja-goscia.md`.
Aplikacja jest fikcyjna i szkoleniowa.

## 1. Pola gościa

| Pole | Wymagane | Reguły |
|---|---|---|
| Imię | tak | od 2 do 50 znaków; litery (także polskie), spacja, łącznik i apostrof |
| Nazwisko | tak | od 2 do 50 znaków; litery (także polskie), spacja, łącznik i apostrof, np. Nowak-Kowalska, O'Connor |
| Data urodzenia | tak | poprawna data kalendarzowa od 01.01.1900 do dnia dzisiejszego |
| Płeć | tak | kobieta (K) albo mężczyzna (M) |
| Numer PESEL | tak | reguły z sekcji 2 |
| Telefon | warunkowo | od 9 do 12 cyfr, opcjonalnie z prefiksem kraju, np. +48501200300. Spacje są usuwane |
| E-mail | warunkowo | poprawny adres e-mail, do 100 znaków |
| Kod pocztowy | nie | dla kraju PL format 00-000; dla innych krajów dowolny tekst do 10 znaków |
| Kraj | nie | dwuliterowy kod kraju, domyślnie PL |
| Opiekun: imię, nazwisko, telefon | warunkowo | wymagane tylko dla gościa niepełnoletniego; reguły jak dla imienia, nazwiska i telefonu gościa |

Reguły dodatkowe:

1. **Kontakt.** Wymagany jest przynajmniej jeden sposób kontaktu: telefon albo e-mail.
2. **Pełnoletność.** Gość jest pełnoletni od dnia swoich 18. urodzin włącznie. Wiek liczymy na dzień dodania gościa.
3. **Opiekun.** Dane opiekuna są wymagane tylko wtedy, gdy z daty urodzenia wynika, że gość jest niepełnoletni.

Kod walidacji: `bookroom/goscie/formularz.py`.

## 2. Numer PESEL

1. Numer ma dokładnie 11 cyfr.
2. Cyfry 1 do 6 to data urodzenia w układzie RRMMDD. Dla urodzonych w latach 1900 do 1999 miesiąc ma wartość od 01 do 12. Dla urodzonych w latach 2000 do 2099 do numeru miesiąca dodaje się 20, czyli miesiąc ma wartość od 21 do 32.
3. Cyfra 10 oznacza płeć: parzysta to kobieta, nieparzysta to mężczyzna.
4. Cyfra 11 to cyfra kontrolna. Pierwsze 10 cyfr mnoży się kolejno przez wagi 1, 3, 7, 9, 1, 3, 7, 9, 1, 3 i sumuje. Cyfra kontrolna to 10 minus ostatnia cyfra sumy, a gdy wynik wynosi 10, cyfrą kontrolną jest 0.
5. Aplikacja odrzuca numer, gdy:
   1. cyfra kontrolna jest inna niż wyliczona,
   2. data zapisana w numerze nie istnieje w kalendarzu,
   3. data zapisana w numerze różni się od pola „Data urodzenia” (rok, miesiąc albo dzień),
   4. płeć zapisana w numerze różni się od pola „Płeć”.
6. Aplikacja nie obsługuje numerów PESEL osób urodzonych przed 1900 rokiem ani po 2099 roku.

Kod walidacji: `bookroom/goscie/pesel.py`.

## 3. Przykład liczenia cyfry kontrolnej

Numer `79113008753`: mężczyzna urodzony 30.11.1979.

| Pozycja | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| Cyfra | 7 | 9 | 1 | 1 | 3 | 0 | 0 | 8 | 7 | 5 |
| Waga | 1 | 3 | 7 | 9 | 1 | 3 | 7 | 9 | 1 | 3 |
| Iloczyn | 7 | 27 | 7 | 9 | 3 | 0 | 0 | 72 | 7 | 15 |

Suma iloczynów: 147. Ostatnia cyfra sumy: 7. Cyfra kontrolna: 10 minus 7, czyli 3. Jedenasta cyfra numeru to 3, więc numer jest poprawny.

## 4. Numery do prób

Numery są wygenerowane na potrzeby ćwiczeń i nie opisują żadnej znanej nam osoby.

| Numer PESEL | Data urodzenia | Płeć | Suma iloczynów | Cyfra kontrolna |
|---|---|---|---|---|
| 79113008753 | 30.11.1979 | mężczyzna | 147 | 3 |
| 10231520497 | 15.03.2010 | mężczyzna | 103 | 7 |
| 08321105503 | 11.12.2008 | kobieta | 117 | 3 |
| 96022901861 | 29.02.1996 | kobieta | 109 | 1 |
| 90051703120 | 17.05.1990 | kobieta | 110 | 0 |

Numer niepoprawny do prób zrobicie sami: zmieńcie jedną cyfrę w numerze poprawnym i policzcie, która reguła z sekcji 2 przestała być spełniona.
