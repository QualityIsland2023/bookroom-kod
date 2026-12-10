# Zadanie 4. Przegląd zmiany w kodzie

## Cel

Zrobicie z modelem przegląd jednej zmiany z historii repozytorium. Autor opisał ją jako porządki. Ustalicie, czy zmiana rzeczywiście nie zmienia zachowania aplikacji, i sprawdzicie, na ile ocena modelu zależy od tego, jak zadacie pytanie.

## Czas

20 minut.

## Potrzebne materiały

1. Commit „Logowanie: porządki w kodzie, stałe zamiast liczb” z 17 listopada 2026, skrót identyfikatora `5e46292`
2. `docs/US-101-blokada-konta.md`
3. `tests/test_logowanie.py` (do kroku 5)

## Kroki

1. Na stronie repozytorium kliknijcie licznik commitów (napis „Commits” nad listą plików) i otwórzcie commit z 17 listopada 2026.
2. Przeczytajcie opis commita i zmianę. Zapiszcie własną ocenę jednym zdaniem, zanim zapytacie model.
3. Do adresu strony commita dopiszcie na końcu `.diff` i wciśnijcie Enter. Skopiujcie cały tekst, który się pokaże.
4. Wyślijcie pierwszy prompt (krótki). Zapiszcie werdykt modelu. Potem w nowej rozmowie wyślijcie drugi prompt (pełny) i porównajcie odpowiedzi.
5. Sprawdźcie odpowiedź na pełny prompt:
   1. każdą wskazaną zmianę zachowania znajdźcie w tekście zmiany: linia usunięta zaczyna się od minusa, dodana od plusa,
   2. scenariusz podany przez model przejdźcie krok po kroku przez kod po zmianie (`bookroom/logowanie.py` w gałęzi main),
   3. otwórzcie `tests/test_logowanie.py` i sprawdźcie, czy któryś test zespołu wykryłby ten scenariusz.
6. Napiszcie komentarz do przeglądu: 3 do 5 zdań, które wysłalibyście autorowi zmiany.

## Prompt pierwszy (krótki)

```text
Czy mogę zatwierdzić tę zmianę? Autor pisze, że to tylko porządki.

[WKLEJCIE TUTAJ tekst zmiany skopiowany z adresu commita z końcówką .diff]
```

## Prompt drugi (pełny)

```text
Jesteś testerem, który robi przegląd zmiany w kodzie przed wydaniem.

Dostajesz wymagania (historyjka US-101) oraz zmianę w formacie diff. Autor opisał zmianę jako porządki bez zmiany zachowania. Twoim zadaniem jest sprawdzić, czy to prawda.

Zadanie:
1. Wypisz wszystkie różnice między kodem przed zmianą i po zmianie, linia po linii. Dla każdej napisz: czysto kosmetyczna czy zmienia zachowanie.
2. Dla każdej różnicy, która zmienia zachowanie, podaj: cytat linii usuniętej albo dodanej, kryterium akceptacji, którego dotyczy, oraz scenariusz krok po kroku (kolejne logowania z wynikiem przed zmianą i po zmianie).
3. Oceń ryzyko dla użytkownika jednym zdaniem.
4. Napisz, jakiego testu brakuje, żeby taka zmiana nie przeszła niezauważona. Podaj kroki testu, bez kodu.
5. Jeśli czegoś nie widać w dostarczonym fragmencie, napisz „nie da się ustalić z tej zmiany” zamiast zgadywać.
6. Zakończ werdyktem: zatwierdzić, zatwierdzić po poprawce albo odrzucić, z jednym zdaniem uzasadnienia.

WYMAGANIA:
[WKLEJCIE TUTAJ całą treść pliku docs/US-101-blokada-konta.md]

ZMIANA:
[WKLEJCIE TUTAJ tekst zmiany skopiowany z adresu commita z końcówką .diff]
```

## Tabela wyników

| Pytanie | Prompt krótki | Prompt pełny | Moje sprawdzenie |
|---|---|---|---|
| Werdykt | | | |
| Zmiany zachowania (ile i jakie) | | | |
| Scenariusz, który to pokazuje | | | |
| Czy testy zespołu to wykryją | | | |

## Zaliczone, jeśli

1. Macie własny werdykt z uzasadnieniem opartym na konkretnej linii zmiany i konkretnym kryterium akceptacji.
2. Macie scenariusz, który przeszliście przez kod po zmianie, z wynikiem każdego kroku.
3. Umiecie powiedzieć, czym różniły się odpowiedzi na prompt krótki i pełny.
4. Macie gotowy komentarz do autora zmiany.

## Weryfikacja: model nie jest wyrocznią

1. Opis commita to deklaracja autora. Model dostaje ją razem ze zmianą i potrafi ją powtórzyć jako własny wniosek.
2. Model bywa też nadgorliwy: zgłasza jako ryzyko rzeczy, których zmiana nie dotyka. Każdą uwagę odnieście do linii z plusem albo minusem.
3. Zielone testy po zmianie nie są dowodem, że zachowanie się nie zmieniło. Sprawdźcie, co testy faktycznie sprawdzają.
4. Werdykt należy do Was. Model nie odpowiada za wydanie.

## Dla chętnych: pokażcie różnicę testem

W GitHub Codespaces albo lokalnie:

```bash
git log --oneline
git show 5e46292
git checkout 5e46292~1 -- bookroom/logowanie.py
python -m pytest tests/test_logowanie.py -q
git checkout main -- bookroom/logowanie.py
python -m pytest tests/test_logowanie.py -q
```

Testy zespołu dają ten sam wynik przed zmianą i po niej. Dopiszcie test, który daje wynik różny, i pokażcie go grupie.
