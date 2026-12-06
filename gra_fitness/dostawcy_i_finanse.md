# Dostawcy, bank, lokaty, biuro rachunkowe

Maszynowo: `liczby.json` → `zasoby`, `dostawcy`, `bank`, `lokaty`, `biura_rachunkowe`.

## Zasoby i ceny opakowań (średnie z gier; pewność: z danych)
| Zasób | Zużycie na klienta | Opakowanie | Cena opakowania 1★ / 2★ / 3★ (zł, średnia) |
|---|---|---|---|
| Napój izotoniczny | 1 szt. | 24 szt. | 25 / 28 / 31 |
| Woda (tylko Kobiety po ciąży) | 1 szt. | 20 szt. | 20 / 22 / 26 (przykład) |
| Płyn do dezynfekcji | 5 ml | 5 l | 50 / 54 / 60 |
| Ręcznik papierowy | 5 szt. | 1000 szt. | 34 / 38 / 40 |

- Ceny wahają się o kilka % z miesiąca na miesiąc (mediana zmiany 2,7%).
- W eliminacjach do R2 dostępni: FullService, InterShop, OfficeShop; od kwietnia także Bis, DealTag, Traftixx.
- **Pułapka**: u Bis napój i woda w jakości 2★ i 3★ kosztowały 1,8–2,4× średniej; reszta Bis normalna. Porównuj każdą pozycję osobno.
- Magazynowanie 50 zł miesięcznie. Zwrot całych opakowań kosztuje 10% wartości. Rozchód FIFO.
- Zamawiasz w rundzie N na prognozę, zasoby przychodzą na N+1. Opakowania są ułamkowe w zużyciu, kupujesz całe.

## Bank (oferty z eliminacji; oprocentowanie roczne; pewność: z danych, w finale sprawdź ekran)
| Bank | Konto zł/mies. | Karta zł | Lokata | Kredyt odnawialny | Kredyt |
|---|---|---|---|---|---|
| MBP Bank | 10 | 5 | 2% | 7% | 5% |
| Beauty Bank | 5 | 5 | 3% | 6% | 7% |
| Euro Biznes Bank | 15 | 0 | 5% | 5% | 5% |
| Gaz Bank | 20 | 0 | 7% | 12% | 10% |
| IT Bank | 5 | 15 | 1% | 12% | 12% |
| Brand Bank | 10 | 2 | 1% | 10% | 11% |

- W rundzie 1 dostępne były MBP, Beauty i Euro Biznes; pozostałe od R4.
- Wybór banku w R1: dobry jest taki z niskim oprocentowaniem kredytu odnawialnego (gdyby gotówka spadła poniżej zera) i wysokim na lokaty. Euro Biznes łączy 5% lokaty i 5% kredytu odnawialnego.

## Lokaty: reguła `7 − numer rundy`
- Odsetki **proste**, naliczane miesięcznie: kwota × oprocentowanie roczne × liczba miesięcy ÷ 12. (pewne)
- Lokata założona w rundzie m na n miesięcy **kończy się z końcem miesiąca m+n−1**. (pewne)
- Cel: żeby wszystkie lokaty skończyły się tak, by odsetki trafiły do wyników rundy 6. Okres = **7 − numer rundy**:

| Runda | R1 | R2 | R3 | R4 | R5 | R6 |
|---|---|---|---|---|---|---|
| Okres lokaty (miesiące) | 6 | brak lokaty | 4 | 3 | 2 | 1 |

- Przykład: 80 000 zł w R3 na 4 miesiące przy 5% daje 80 000 × 0,05 × 4 ÷ 12 = 1333,33 zł.
- Zerwanie lokaty = utrata odsetek, pieniądze wracają dopiero w następnej rundzie.
- Zakładaj tylko z **wolnej** gotówki: po zapłaceniu pensji, zakupów i sprzętu, z zapasem. Gotówka musi zostać > 0.

## Biuro rachunkowe (w R1 mogą być widoczne tylko niektóre; pewność: z danych)
| Biuro | Księgowanie (zł za dokument) | Opłata za pracownika na etacie | Za pracownika na zleceniu |
|---|---|---|---|
| Prefix | 1,20 | 33 | 10 |
| Plus | 1,20 | 32 | 11 |
| Seven | 1,10 | 37 | 14 |
| Rachmistrz | 1,30 | 29 | 9 |
| Krak | 1,00 | 32 | 12 |
| Petra | 1,50 | 28 | 5 |

- Koszt = stawka za dokument × liczba dokumentów (pozycji księgowych) + opłata kadrowa × liczba pracowników. Premia to osobny dokument.
- Małe firmy (mało dokumentów, kilku pracowników) wybierają po opłacie kadrowej; duże po stawce za dokument.

## Podatki i inne koszty
- CIT 19% od dodatniego dochodu miesiąca (Raport + dziennik księgowy). Strat nie rozlicza się na przyszłość.
- ZUS pracodawcy 19% od pensji (umowa o pracę).
- Stały koszt utrzymania klubu: 2000 zł miesięcznie.
