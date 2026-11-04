# US-501: Rejestracja gościa

**Jako** pracownik, który zaprasza osobę spoza firmy,
**chcę** zapisać jej dane w BookRoom,
**żeby** recepcja mogła wydać przepustkę bez przepisywania danych z e-maila.

Wersja aplikacji: 2.1. Dokumentacja produktowa: `dokumentacja/goscie-dokumentacja-produktowa.md`, sekcje 5 do 7.

## Kryteria akceptacji

1. Formularz „Nowy gość” ma sekcje: Dane osobowe, Kontakt, Adres, Firma gościa oraz, dla niepełnoletnich, Opiekun.
2. Wymagane są: imię, nazwisko, data urodzenia, płeć, typ i numer dokumentu oraz co najmniej jeden sposób kontaktu (telefon albo e-mail).
3. Numer PESEL jest sprawdzany pod kątem długości, cyfry kontrolnej, zgodności z datą urodzenia i zgodności z płcią.
4. Gdy dokumentem nie jest PESEL, wymagane jest obywatelstwo.
5. Gdy gość nie ukończył 18 lat, formularz wymaga danych opiekuna: imienia, nazwiska i telefonu. Dla gościa pełnoletniego sekcja „Opiekun” nie jest widoczna.
6. Nazwisko dwuczłonowe i nazwisko z apostrofem są przyjmowane.
7. Kod pocztowy w formacie 00-000 jest wymagany tylko dla adresu w Polsce.
8. Nie można zapisać drugiego gościa z tym samym dokumentem.
9. Błędy walidacji są pokazane nad formularzem jako lista, a pola z błędem są oznaczone.
10. Po zapisie użytkownik widzi szczegóły gościa.
11. Lista gości pozwala szukać po imieniu i po nazwisku oraz filtrować po statusie.
12. Gościa dezaktywuje osoba, która go dodała, albo administrator.
