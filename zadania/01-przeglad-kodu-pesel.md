# Zadanie 1. Przegląd kodu walidatora PESEL

## Cel

Porównacie kod walidatora z regułami numeru PESEL i ustalicie, które reguły kod sprawdza w całości, które częściowo, a których wcale. Każdą niezgodność wskazaną przez model potwierdzicie na przykładzie.

## Czas

25 minut: 5 minut na prompt, 20 minut na sprawdzenie.

## Potrzebne pliki

1. `bookroom/goscie/pesel.py`
2. `docs/goscie-reguly.md`, sekcje 2, 3 i 4

## Kroki

1. Otwórzcie oba pliki na github.com. Przeczytajcie sekcję 2 dokumentu, zanim zapytacie model.
2. Skopiujcie prompt, wklejcie w oznaczone miejsca treść sekcji 2 i treść pliku `pesel.py`. Wyślijcie.
3. Dla każdego wiersza, w którym model napisał „niezgodne” albo „częściowo”:
   1. otwórzcie plik na github.com i sprawdźcie, czy pod podanym numerem linii jest cytowany kod,
   2. weźcie numer z sekcji 4 dokumentu, zmieńcie go tak, żeby złamał tę jedną regułę, i przejdźcie kod linia po linii z tym numerem,
   3. zapiszcie, co kod zwróci, i czy zgadza się to z przewidywaniem modelu.
4. Wypełnijcie tabelę wyników.

## Prompt

```text
Jesteś testerem oprogramowania. Robisz przegląd kodu względem wymagań.

Poniżej są dwie rzeczy: reguły numeru PESEL z dokumentacji aplikacji oraz kod walidatora w Pythonie.
Dokumentacja jest źródłem prawdy. Kod może być z nią niezgodny.

Zadanie:
1. Dla każdej reguły z punktów 1 do 5 dokumentacji (punkt 5 rozbij na 5.1, 5.2, 5.3, 5.4) oceń, czy kod ją spełnia: zgodne, częściowo, niezgodne.
2. Wynik podaj w tabeli o kolumnach: reguła, ocena, numer linii kodu, cytat tej linii, dane wejściowe, które pokazują niezgodność (numer PESEL, data urodzenia, płeć), co zwróci kod dla tych danych, co powinien zwrócić według dokumentacji.
3. Jeśli podajesz numer PESEL jako przykład, pokaż rachunek cyfry kontrolnej krok po kroku. Nie podawaj numeru, którego nie przeliczyłeś.
4. Jeśli czegoś nie da się ocenić na podstawie dostarczonych materiałów, napisz „nie da się ustalić” i podaj, czego brakuje.
5. Nie poprawiaj kodu i nie proponuj refaktoryzacji. Interesują mnie tylko niezgodności z dokumentacją.

REGUŁY Z DOKUMENTACJI:
[WKLEJCIE TUTAJ sekcję 2 z pliku docs/goscie-reguly.md]

KOD (plik bookroom/goscie/pesel.py):
[WKLEJCIE TUTAJ całą treść pliku bookroom/goscie/pesel.py]
```

## Tabela wyników

| Reguła | Co twierdzi model | Linia w kodzie (sprawdzona na github.com) | Mój przykład | Co zwraca kod | Potwierdzone? |
|---|---|---|---|---|---|
| | | | | | |

## Zaliczone, jeśli

1. Macie listę niezgodności kodu z dokumentacją i każda pozycja ma przykład danych, który sami przeszliście przez kod.
2. Przy każdej pozycji jest numer linii sprawdzony na github.com, a nie przepisany z odpowiedzi modelu.
3. Zapisaliście co najmniej jedną rzecz, w której model się pomylił, albo napisaliście wprost, że takiej nie znaleźliście i jak to sprawdziliście.

## Weryfikacja: model nie jest wyrocznią

1. Numery linii: model liczy linie we wklejonym tekście i często myli się o jedną albo dwie. Liczy się to, co widzicie na github.com.
2. Numery PESEL w przykładach: przeliczcie cyfrę kontrolną sami według sekcji 3 dokumentu. Model potrafi podać numer „poprawny”, który poprawny nie jest.
3. Ocena „zgodne”: wybierzcie jedną regułę, którą model uznał za zgodną, i spróbujcie ją obalić własnym przykładem.
4. Zwróćcie uwagę na warunki, które działają tylko w jedną stronę albo tylko dla części danych. Takie miejsca model najczęściej ocenia zbyt łagodnie.

## Dla chętnych: uruchomcie kod

W GitHub Codespaces albo lokalnie (opis w głównym README):

```bash
python -c "from datetime import date; from bookroom.goscie.pesel import waliduj_pesel; print(waliduj_pesel('79113008753', date(1979, 11, 30), 'M'))"
```

Podmieńcie numer, datę i płeć na swoje przykłady z tabeli. Pusta lista oznacza, że kod uznał numer za poprawny.
