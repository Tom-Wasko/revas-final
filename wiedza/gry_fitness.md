# Wnioski z gier „Klub fitness” (MDEM i ATH)

Źródło: `final/dane/fitness.sqlite` (opis: `final/dane/README.md`). „Zapytanie N” = numer z README. To dane z **innych gier** tej symulacji: wniosek, nie pewnik. Pewność: **pewne** = wprost z liczb w bazie; **prawdopodobne** = nasz wniosek z liczb (przyczyna niepotwierdzona).

Zakres: finał ma 6 rund, więc z gry MDEM (5 zespołów) bierzemy rundy 1–7 (runda 7 = wyniki po rundzie 6, czyli miesiące 1–6). Rundy 8–10 tej gry są poza bazą. Gra ATH (nasze konto): miesiące 1–12.

## Ranking zespołów MDEM (miejsce narastająco, `finanse.miejsce_skum`; dochód narastająco w tys. PLN)

| po miesiącu | 1. | 2. | 3. | 4. | 5. |
|---|---|---|---|---|---|
| 3 | B 221 | a 220 | SEXY Boiler 213 | Apex 49 | vela 4 |
| 4 | B 485 | a 496 | SEXY Boiler 438 | vela 111 | Apex 87 |
| 5 | B 773 | a 774 | SEXY Boiler 668 | vela 158 | Apex 73 |
| 6 | B 1045 | a 1050 | SEXY Boiler 895 | vela 255 | Apex 87 |

(Miejsce nie wynika z samego dochodu: w miesiącach 4–6 B jest przed a mimo podobnym lub mniejszym dochodzie; prawdopodobnie liczy się wynik działalności z karty.) Karta wyników po miesiącu 6 (zapytanie 3): B 14,9; a 13,6; SEXY Boiler 9,5; vela 2,4; Apex 0,8. **pewne**

## Wnioski

1. **Szybki start rozstrzyga grę.** Trzy czołowe zespoły (B, a, SEXY Boiler) mają w miesiącu 3 po ok. 210 tys. PLN dochodu, a potem 225–290 tys. miesięcznie; vela i Apex od początku zostają daleko z tyłu (zapytanie 1). **pewne**
2. **Zatrudnienie rosło szybko u liderów.** B: 5 → 19 pracowników (miesiące 2–6), a: 3 → 15, SEXY Boiler: 2 → 11; vela 3 → 5, Apex 4 → 6 (`finanse.liczba_pracownikow`). **pewne**
3. **Za mało mocy = utracona sprzedaż.** Apex stracił 57,7% popytu (5265 szt.), vela 36,9% (2644 szt.), SEXY Boiler 4,2%, a i B poniżej 0,3% (zapytanie 5). Najwięcej Apex stracił w miesiącu 5 (np. Step 537, Pilates 383 szt.). Apex miał w miesiącu 3 jednego instruktora na 8 stanowisk, B sześciu na 12 (zapytanie 7). **pewne** (fakt), **prawdopodobne** (przyczyna: za mało obsady)
4. **Mało pracowników = wysoka marża, ale mały zysk.** SEXY Boiler miał marżę 59,6% (najwyższą), a i B 52–55%, Apex tylko 25% (zapytanie 2). Przy 11 pracownikach SEXY Boiler zarobił jednak ok. 895 tys. wobec ok. 1,05 mln u a i B. **pewne**
5. **Karta wyników premiuje rozwój i zadowolenie klientów, nie tylko pieniądze.** B ma najwyższy wynik (14,9) przy dochodzie niemal równym a, bo ma najwyższe zadowolenie klientów (1,200) i rozwój firmy (1,219) (zapytanie 3). **pewne**
6. **Reklama zaczęła się dopiero w miesiącu 5.** Wcześniej wszyscy mieli 0 PLN na marketing; w miesiącu 6 B wydał 63 tys., a 59 tys., SEXY Boiler 33 tys., vela 20 tys., Apex 10 tys. (`finanse.koszty_marketingu`). Im wyższe miejsce, tym większy budżet marketingu. **pewne** (fakt), przyczynowość **nieznana**
7. **ATH (nasze konto): reklama duża, ale nie zawsze się opłaca.** Miesiąc 7: 215 825 PLN reklamy dało +65% popytu na Bodybuilding, ale dochód miesiąca spadł do 140 tys. (z 372 tys. w m6); w m6 za 46 tys. było +49% (zapytanie 8, `finanse`). **pewne** (liczby), **prawdopodobne** (mniejszy budżet jest bardziej opłacalny)
8. **Cena Bodybuilding w ATH: wyższa cena = niższy popyt.** Przy 108,5–110,5 PLN popyt 700–1460 szt., przy 155 PLN (m7) tylko 715 (zapytanie 4). Ceny niemal stałe, więc elastyczności z jednej gry nie wyliczymy. **prawdopodobne**
9. **ATH: produktywność pracownika spada, gdy zatrudnienie rośnie szybciej niż popyt.** ~820 szt./pracownika (m3) i ~150 (m12) przy 19 pracownikach (zapytanie 6); koszt wynagrodzeń 45 tys. (m3) → 141 tys. (m12) (zapytanie 9). **pewne**
10. **ATH: utracona sprzedaż, gdy popyt jest wyższy od mocy** (m4, m5, m12 Bodybuilding: 248, 348, 271 szt.; zapytanie 4). **pewne**
11. **ATH: lokaty** 5% rocznie do kwietnia, 7% od maja; największa 841 638 PLN (listopad, 1 miesiąc) (zapytanie 10). **pewne**
12. **ATH w miesiącu 3 zarobił więcej (305 tys.) niż którykolwiek zespół MDEM** (najlepszy 211 tys.) (`finanse`). Różnica może wynikać z innej gry i warunków, nie tylko z decyzji. **pewne** (fakt), **prawdopodobne** (przyczyna)

## Ranking ATH (nasze konto, wynik działalności skumulowany)

ATH prowadzi wyraźnie nad „Firmą 1” i „Firmą 2” (rynek-tło) przez całą grę: 12,0 (m3), 14,8 (m6, szczyt), 10,8 (m12), firmy tła 2,1–2,4 i 1,6 na końcu (`karta_wynikow`). Wynik malał od m6: koszty rosły szybciej niż przychody. **pewne**

## Szkibidibi (nasza drużyna)

Brak danych na dysku (ani w `revas_online`, ani w repo). Wzmianki o niej są tylko w `dokumentacja/Decyzje.md` i `Zadania.md`. Gdy drużyna dostarczy pliki z poprzedniej gry, dopisać je do bazy jako osobną grę.

## Czego z tych danych nie wolno wnioskować

- Cen konkurentów w czasie rzeczywistym finału (zmieniają się z grą).
- Zależności od pór roku: za mało miesięcy w każdej grze.
- Przyczyn różnic między zespołami: to dane obserwacyjne z jednej gry.
