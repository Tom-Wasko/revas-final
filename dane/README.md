# Baza danych z gier „Klub fitness” (REVAS)

Wszystkie dane z dwóch gier tej samej symulacji, w jednej bazie SQLite: `fitness.sqlite` (to samo jako CSV w `csv/`, jedna tabela = jeden plik).
Finał (8.12) to ta sama gra, więc to jest nasza „historia rynku”: jakie ceny, popyt, obsadę i koszty miały inne zespoły. **To dane z innych gier: wniosek, nie pewnik.**

Odbudowa od zera (tylko biblioteka standardowa Pythona, ścieżka do materiałów źródłowych jako argument):

```
python -X utf8 final/dane/buduj_baze.py <ścieżka do revas_online>
```

Skrypt wypisuje liczbę wierszy każdej tabeli. Surowych plików źródłowych (HTML, Excel) tu nie ma; w repo jest tylko baza i CSV.

## Skąd dane

| gra | co to | zespoły | rundy |
|---|---|---|---|
| `MDEM` | MDEM_2026_BFC_Alty1, gra pięciu zespołów | a, B, SEXY Boiler (do rundy 4 firma nazywała się „c”), Apex Fitness, vela studio | gra miała 10 rund; **w bazie tylko rundy 1–7** (finał ma 6 rund, runda 7 = wyniki po rundzie 6, czyli miesiące 1–6) |
| `ATH` | gra naszego konta (jeden zespół) | ATH | rundy 1–12 + podsumowanie (r99 = wyniki miesiąca 12) |

Imiona i loginy graczy nie są w bazie (usunięte). Pracownicy i kandydaci w grze są fikcyjni.

## Konwencje (ważne)

- **runda N** pokazuje wyniki miesiąca N−1 i decyzje miesiąca N. Kolumna `miesiac` = miesiąc, którego dotyczą dane (wyniki). Kolumna `runda` = numer rundy, w której dane widać (decyzje, stan).
- ATH: podsumowanie po ostatniej rundzie (r99) jest wpisane jako miesiąc 12.
- Pieniądze w **PLN**, ilości w **sztukach** (usługi = sprzedane wejścia/zajęcia), `%` w kolumnach `*_proc` i `oblozenie_%` (np. 7,0 = 7%), wskaźniki karty wyników bezwymiarowe (1,0 = poziom odniesienia).
- `gra` = `MDEM` albo `ATH`; `zespol`/`firma` = nazwa zespołu (jedna pisownia we wszystkich tabelach). Nazwa firmy wpisana przez zespół jest w tabeli `zespoly`.

## Tabele

**Wyniki i pieniądze**
- `finanse` (gra, zespol, miesiac): przychody, koszty, dochod_netto, saldo, zadluzenie, wartosc_magazynu (PLN); utracona_sprzedaz_pln; miejsce; nowozatrudnieni, zwolnieni (osoby); zadowolenie_pracownikow, zadowolenie_klientow (wskaźnik); nowe_uslugi; koszty_wynagrodzen/zasobow/marketingu/pozostale (PLN); `*_skum` = narastająco od początku gry; liczba_pracownikow, liczba_uslug.
- `karta_wynikow` (gra, miesiac, rodzaj = miesięczna/skumulowana, firma): wynik_dzialalnosci (iloczyn wskaźników), wynik_ekonomiczny, zadowolenie_pracownikow, zadowolenie_klientow, rozwoj_firmy, wskaznik_zadluzenia. `karta_wynikow_panel`: to samo z panelu instruktora (MDEM, tylko runda panelu 4).
- `kpir` (gra, miesiac, zespol, lp, opis): księga przychodów i rozchodów: przychod_sprzedaz, przychod_pozostale, towary, koszty_uboczne, wynagrodzenia, pozostale (PLN).
- `bank_historia`, `bank_lokaty_kredyty`, `wybor_banku`: operacje na koncie (kwota, saldo_po), lokaty i kredyty (miesiac_zalozenia, okres w miesiącach, kwota, oprocentowanie_proc rocznie, odsetki, rata, do_splaty) i wybrany bank.

**Usługi, ceny, popyt**
- `uslugi` (gra, zespol, miesiac, usluga): prognoza, popyt, sprzedaz, utracona (sztuki), cena, rabat, cena_po_rabacie, cena_rynkowa (= cena własna, brak osobnej ceny rynkowej w źródle), cena_min, cena_max (PLN), w_ofercie.
- `rynek_uslugi` (gra, miesiac, usluga, firma): popyt i cena_po_rabacie każdej firmy na rynku, oferuje (tak/nie).
- `utracona_sprzedaz_uslugi`: wartość utraconej sprzedaży (PLN) wg usługi.
- `uslugi_wymagania`: czego wymaga usługa (sprzęt, godziny, zasoby): wykorzystanie, zapotrzebowanie, jakość niska/średnia/wysoka, minimalne.

**Ludzie i sprzęt**
- `pracownicy_obsada` (gra, miesiac, firma, miara, zawod): liczba / godziny itd. wg zawodu. `stanowiska`: liczba stanowisk instruktorskich i recepcji.
- `pracownicy_zatrudnieni`, `kandydaci`: wiek, pensja, premia (PLN), umowa, pref_pensja, koszt_rekrutacji, koszt_odprawy, ryzyko_reklamacji, zadowolenie_klientow (wskaźnik).
- `sprzet_na_stanowiskach`: sprzęt, jakość, cena_sprzedazy, utrzymanie (PLN). `sprzet_oblozenie`: oblozenie_% sprzętu u każdej firmy. `udogodnienia`: udogodnienia firm.

**Zakupy i marketing**
- `ceny_dostawcow` (runda, dostawca, zasob, jakosc, cena), `magazyn` (stan początkowy, zamówione, wykorzystane, zwroty, stan końcowy, wartość), `zamowienia`.
- `marketing_media`, `marketing_wydatki` (PLN), `marketing_wzrost_popytu` (wzrost_proc = o ile % wzrósł popyt na usługę).

**Decyzje**
- `decyzje`: wszystkie pola formularzy decyzji, spłaszczone: formularz, pole, indeks, wartosc, zaznaczone, atrybuty (szkolenia, ceny, zamówienia itd., nawet gdy nie ma osobnej tabeli).
- `zespoly`: lista zespołów, nazwa firmy, pierwsza/ostatnia runda.

## Luki (czego nie ma)

- **MDEM: tylko rundy 1–7** (decyzja szefa: finał ma 6 rund). Rundy 8–10 tej gry są na dysku, ale nie ma ich w bazie; skrypt je pomija (`MAX_RUNDA` w `buduj_baze.py`).
- MDEM: zespół c zapisał się w trakcie gry w nowym folderze jako SEXY Boiler; stary folder `c` (rundy 1–4) to duplikat i nie jest liczony drugi raz. W starych tabelach firm „c” = SEXY Boiler.
- MDEM: sprzęt na stanowiskach tylko z rundy 4; `karta_wynikow_panel` tylko z panelu rundy 4 (pełna karta jest w `karta_wynikow`).
- ATH: podsumowanie r99 ma tylko wyniki (bez decyzji).
- Brak danych o szczegółach banku i biura poza tym, co jest w `wybor_banku`/`bank_*`; szkolenia są tylko w `decyzje`.
- `cena_rynkowa` = cena własna firmy (źródło nie podaje ceny rynkowej).
- **Szkibidibi (nasza drużyna)** z poprzednich gier: brak danych na dysku.

## Sprawdzenia

Zgodność z KPiR (ATH, miesiąc 3): przychody 472 114 PLN i koszty 95 882 PLN w `finanse` są równe sumom z `kpir`. **`dochod_netto` jest po podatku 19%**: (472 114 − 95 882) × 0,81 = 304 748 PLN (= `finanse.dochod_netto`). Szczegóły w raporcie wątku `dokumentacja/podroze/02-final/watek-baza.md`.

## 10 przykładowych zapytań z wynikami

Uruchamiaj: `sqlite3 final/dane/fitness.sqlite "<zapytanie>"` albo Python `sqlite3`. Tylko do odczytu.

### 1. Zysk (dochód netto) każdego zespołu w każdym miesiącu, MDEM

```sql
SELECT miesiac, zespol, ROUND(dochod_netto) AS dochod FROM finanse WHERE gra='MDEM' AND miesiac>=3 ORDER BY miesiac, dochod DESC;
```

| miesiac | zespol | dochod |
|---|---|---|
| 3 | B | 211263.0 |
| 3 | SEXY Boiler | 210059.0 |
| 3 | a | 203434.0 |
| 3 | Apex Fitness | 72986.0 |
| 3 | vela studio | 41270.0 |
| 4 | a | 276101.0 |
| 4 | B | 264084.0 |
| 4 | SEXY Boiler | 225333.0 |
| 4 | vela studio | 106922.0 |
| 4 | Apex Fitness | 37999.0 |
| 5 | B | 287515.0 |
| 5 | a | 277717.0 |
| 5 | SEXY Boiler | 229904.0 |
| 5 | vela studio | 47472.0 |
| 5 | Apex Fitness | -13751.0 |
| 6 | a | 276364.0 |
| 6 | B | 272543.0 |
| 6 | SEXY Boiler | 226898.0 |
| 6 | vela studio | 96337.0 |
| 6 | Apex Fitness | 13197.0 |


### 2. Łączny dochód i marża zespołów MDEM (miesiące 1–6)

```sql
SELECT zespol, ROUND(SUM(dochod_netto)) AS dochod_razem, ROUND(SUM(przychody)) AS przychody, ROUND(SUM(dochod_netto)*100.0/SUM(przychody),1) AS marza_proc FROM finanse WHERE gra='MDEM' GROUP BY zespol ORDER BY dochod_razem DESC;
```

| zespol | dochod_razem | przychody | marza_proc |
|---|---|---|---|
| a | 1050235.0 | 1906484.0 | 55.1 |
| B | 1045426.0 | 2009614.0 | 52.0 |
| SEXY Boiler | 894855.0 | 1501042.0 | 59.6 |
| vela studio | 254823.0 | 583094.0 | 43.7 |
| Apex Fitness | 86591.0 | 346685.0 | 25.0 |


### 3. Karta wyników skumulowana (MDEM, ostatni miesiąc)

```sql
SELECT firma, wynik_dzialalnosci, wynik_ekonomiczny, zadowolenie_pracownikow, zadowolenie_klientow, rozwoj_firmy FROM karta_wynikow WHERE gra='MDEM' AND rodzaj='skumulowana' AND miesiac=(SELECT MAX(miesiac) FROM karta_wynikow WHERE gra='MDEM') ORDER BY wynik_dzialalnosci DESC;
```

| firma | wynik_dzialalnosci | wynik_ekonomiczny | zadowolenie_pracownikow | zadowolenie_klientow | rozwoj_firmy |
|---|---|---|---|---|---|
| B | 14.875 | 10.534 | 0.965 | 1.2 | 1.219 |
| a | 13.552 | 10.585 | 0.968 | 1.184 | 1.118 |
| SEXY Boiler | 9.534 | 9.049 | 0.947 | 1.141 | 0.975 |
| vela studio | 2.432 | 2.596 | 0.919 | 1.079 | 0.944 |
| Apex Fitness | 0.835 | 0.93 | 0.923 | 1.049 | 0.928 |


### 4. Cena a sprzedaż usług: jaka cena dawała największy popyt (ATH, Bodybuilding)

```sql
SELECT miesiac, cena, popyt, sprzedaz, utracona FROM uslugi WHERE gra='ATH' AND usluga='Bodybuilding' ORDER BY miesiac;
```

| miesiac | cena | popyt | sprzedaz | utracona |
|---|---|---|---|---|
| 3 | 110.5 | 1157.0 | 1157.0 | 0.0 |
| 4 | 108.5 | 1148.0 | 900.0 | 248.0 |
| 5 | 108.55 | 1458.0 | 1110.0 | 348.0 |
| 6 | 108.55 | 1296.0 | 1296.0 | 0.0 |
| 7 | 155.0 | 715.0 | 715.0 | 0.0 |
| 8 | 108.5 | 1088.0 | 1088.0 | 0.0 |
| 9 | 108.5 | 710.0 | 710.0 | 0.0 |
| 10 | 108.5 | 709.0 | 709.0 | 0.0 |
| 11 | 108.5 | 810.0 | 810.0 | 0.0 |
| 12 | 108.5 | 871.0 | 600.0 | 271.0 |


### 5. Utracona sprzedaż: kto tracił klientów (MDEM, suma sztuk)

```sql
SELECT zespol, SUM(utracona) AS utracone_sztuki, SUM(sprzedaz) AS sprzedane, ROUND(SUM(utracona)*100.0/SUM(popyt),1) AS proc_popytu FROM uslugi WHERE gra='MDEM' GROUP BY zespol ORDER BY utracone_sztuki DESC;
```

| zespol | utracone_sztuki | sprzedane | proc_popytu |
|---|---|---|---|
| Apex Fitness | 5265.0 | 3860.0 | 57.7 |
| vela studio | 2644.0 | 4521.0 | 36.9 |
| SEXY Boiler | 885.0 | 20269.0 | 4.2 |
| a | 55.0 | 30602.0 | 0.2 |
| B | 33.0 | 34966.0 | 0.1 |


### 6. Ilu pracowników na ile sprzedanych usług (ATH po miesiącach)

```sql
SELECT f.miesiac, f.liczba_pracownikow AS pracownicy, (SELECT SUM(sprzedaz) FROM uslugi u WHERE u.gra='ATH' AND u.miesiac=f.miesiac) AS sprzedaz, ROUND((SELECT SUM(sprzedaz) FROM uslugi u WHERE u.gra='ATH' AND u.miesiac=f.miesiac)*1.0/f.liczba_pracownikow) AS sprzedaz_na_pracownika FROM finanse f WHERE gra='ATH' AND liczba_pracownikow IS NOT NULL ORDER BY miesiac;
```

| miesiac | pracownicy | sprzedaz | sprzedaz_na_pracownika |
|---|---|---|---|
| 2 | 3.0 | 1999.0 | 666.0 |
| 3 | 7.0 | 5740.0 | 820.0 |
| 4 | 10.0 | 5085.0 | 509.0 |
| 5 | 15.0 | 7999.0 | 533.0 |
| 6 | 18.0 | 9326.0 | 518.0 |
| 7 | 18.0 | 6071.0 | 337.0 |
| 8 | 18.0 | 8868.0 | 493.0 |
| 9 | 19.0 | 3020.0 | 159.0 |
| 10 | 19.0 | 5504.0 | 290.0 |
| 11 | 19.0 | 6936.0 | 365.0 |
| 12 | 19.0 | 2856.0 | 150.0 |


### 7. Zatrudnienie wg zawodów w miesiącu 3 (MDEM) i stanowiska

```sql
SELECT o.firma, SUM(CASE WHEN zawod='Instruktor' THEN wartosc END) instruktorzy, SUM(CASE WHEN zawod='Recepcjonista' THEN wartosc END) recepcja, SUM(CASE WHEN zawod='Trener personalny' THEN wartosc END) trenerzy, s.instruktorskie AS stan_instr, s.recepcji AS stan_recepcji FROM pracownicy_obsada o JOIN stanowiska s ON s.gra=o.gra AND s.firma=o.firma AND s.miesiac=o.miesiac WHERE o.gra='MDEM' AND o.miara='liczba' AND o.miesiac=3 GROUP BY o.firma;
```

| firma | instruktorzy | recepcja | trenerzy | stan_instr | stan_recepcji |
|---|---|---|---|---|---|
| Apex Fitness | 1.0 | 2.0 | 1.0 | 8.0 | 6.0 |
| B | 6.0 | 4.0 | 0.0 | 12.0 | 12.0 |
| SEXY Boiler | 6.0 | 4.0 | 0.0 | 10.0 | 5.0 |
| a | 5.0 | 4.0 | 0.0 | 11.0 | 9.0 |
| vela studio | 2.0 | 2.0 | 0.0 | 5.0 | 4.0 |


### 8. Marketing a popyt (ATH): wydatki na reklamę i wzrost popytu w Bodybuilding

```sql
SELECT w.miesiac, w.wydatki, z.wzrost_proc FROM marketing_wydatki w JOIN marketing_wzrost_popytu z ON z.gra=w.gra AND z.miesiac=w.miesiac AND z.usluga='Bodybuilding' WHERE w.gra='ATH' AND w.firma='ATH' ORDER BY w.miesiac;
```

| miesiac | wydatki | wzrost_proc |
|---|---|---|
| 5 | 35245.0 | 27.55 |
| 6 | 46375.0 | 49.36 |
| 7 | 215825.0 | 65.04 |
| 8 | 48875.0 | 28.66 |
| 9 | 0.0 | 0.0 |
| 10 | 9240.0 | 4.18 |
| 11 | 3080.0 | 3.48 |
| 12 | 60000.0 | 6.82 |


### 9. Koszty ATH po rodzajach (struktura kosztów)

```sql
SELECT miesiac, ROUND(koszty_wynagrodzen) wynagrodzenia, ROUND(koszty_zasobow) zasoby, ROUND(koszty_marketingu) marketing, ROUND(koszty_pozostale) pozostale, ROUND(koszty) razem FROM finanse WHERE gra='ATH' ORDER BY miesiac;
```

| miesiac | wynagrodzenia | zasoby | marketing | pozostale | razem |
|---|---|---|---|---|---|
| 1 | 0.0 | 0.0 | 0.0 | 6421.0 | 6421.0 |
| 2 | 20440.0 | 20323.0 | 0.0 | 4297.0 | 45156.0 |
| 3 | 45681.0 | 39852.0 | 0.0 | 10125.0 | 95882.0 |
| 4 | 63357.0 | 27982.0 | 0.0 | 2099.0 | 93758.0 |
| 5 | 91766.0 | 36492.0 | 35245.0 | 6120.0 | 170003.0 |
| 6 | 95810.0 | 40516.0 | 57875.0 | 6533.0 | 200950.0 |
| 7 | 99810.0 | 19779.0 | 218975.0 | 2109.0 | 340889.0 |
| 8 | 98310.0 | 2275.0 | 52975.0 | 2102.0 | 155878.0 |
| 9 | 102117.0 | 6685.0 | 0.0 | 2122.0 | 111152.0 |
| 10 | 98822.0 | 49565.0 | 11440.0 | 2175.0 | 162230.0 |
| 11 | 119771.0 | 36342.0 | 4080.0 | 3791.0 | 164592.0 |
| 12 | 140685.0 | 10010.0 | 63200.0 | 2123.0 | 216626.0 |


### 10. Lokaty ATH: kwota i oprocentowanie lokat założonych w danym miesiącu

```sql
SELECT miesiac_zalozenia, kwota, oprocentowanie_proc, okres FROM bank_lokaty_kredyty WHERE gra='ATH' AND runda=(SELECT MAX(runda) FROM bank_lokaty_kredyty WHERE gra='ATH' AND rodzaj='lokata') AND rodzaj='lokata' ORDER BY okres DESC;
```

| miesiac_zalozenia | kwota | oprocentowanie_proc | okres |
|---|---|---|---|
| Luty | 30000.0 | 5.0 | 10.0 |
| Marzec | 30500.0 | 5.0 | 9.0 |
| Kwiecień | 300000.0 | 5.0 | 8.0 |
| Maj | 215600.0 | 7.0 | 7.0 |
| Czerwiec | 275572.0 | 7.0 | 6.0 |
| Sierpień | 500000.0 | 7.0 | 4.0 |
| Listopad | 841638.0 | 7.0 | 1.0 |

