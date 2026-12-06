# Usługi klubu fitness (12 usług)

Pewność wszystkich liczb w tym pliku: **pewne** (ekran Oferta → „Więcej szczegółów” z gry eliminacyjnej; ta sama gra co na finale).
Liczby maszynowo: `liczby.json` → `uslugi`.

## 1. Podstawowe dane

| Usługa | Rodzaj | Prowadzący | Popyt roczny | Cena pref. | Godz./zajęcia | Osób w grupie | Godz. na klienta | Sprzęt prowadzącego 1★ / 2★ / 3★ |
|---|---|---|---|---|---|---|---|---|
| Joga | zajęcia grupowe | Instruktor | 4560 | 60 | 1,5 | 10 | 0,150 | 1900 / 2625 / 3350 |
| Pilates | zajęcia grupowe | Instruktor | 5520 | 50 | 1,25 | 10 | 0,125 | 900 / 1125 / 1350 |
| TBC | zajęcia grupowe | Instruktor | 5640 | 50 | 1,5 | 10 | 0,150 | 3700 / 5325 / 6950 |
| Step | zajęcia grupowe | Instruktor | 4920 | 40 | 1,25 | 10 | 0,125 | 3400 / 4125 / 4850 |
| TRX | zajęcia grupowe | Instruktor | 4080 | 50 | 1,25 | 10 | 0,125 | 1800 / 2300 / 2800 |
| Zumba | zajęcia grupowe | Instruktor | 3840 | 45 | 1,25 | 10 | 0,125 | 800 / 1000 / 1200 |
| Zdrowy kręgosłup | trening personalny | Trener personalny | 492 | 150 | 1,25 | 1 | 1,250 | 830 / 1060 / 1290 |
| Kobiety po ciąży | trening personalny | Trener personalny | 456 | 130 | 1,25 | 1 | 1,250 | 1630 / 2260 / 2890 |
| Trening wzmacniający | trening personalny | Trener personalny | 540 | 170 | 1,5 | 1 | 1,500 | 6130 / 8260 / 10390 |
| Bodybuilding | trening siłowy | Instruktor | 5400 | 155 | 1 | 15 | 0,067 | 4750 / 7740 / 10730 |
| Crossfit | trening siłowy | Instruktor | 4560 | 160 | 1,5 | 15 | 0,100 | 1120 / 1660 / 2200 |
| Kettlebell trening | trening siłowy | Instruktor | 4920 | 145 | 1 | 15 | 0,067 | 650 / 800 / 950 |

- **Godz./zajęcia**: tyle godzin prowadzącego zajmuje jedna grupa. **Godz. na klienta** = godz./zajęcia ÷ osób w grupie (przy pełnej grupie).
- Trening personalny to zawsze 1 osoba na zajęcia (w grze pole grupy jest puste).
- **Recepcja: 0,08 godz. na każdego klienta**, w każdej usłudze.
- Ostatnia kolumna: koszt sprzętu samego prowadzącego dla jednej usługi (suma pozycji z tabeli w p. 3), bez sprzętu recepcji.
- Rodzaj sprzedaży: „wejście jednorazowe”. Cena wpisywana jest za 1 wejście, rabat odejmuje się od ceny.

## 2. Sezonowość (mnożnik popytu w miesiącu)

| Usługa | sty | lut | mar | kwi | maj | cze | lip | sie | wrz | paz | lis | gru |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Joga | 1,3 | 1,3 | 1,2 | 1 | 1 | 0,9 | 0,7 | 0,7 | 0,8 | 0,9 | 1,1 | 1,1 |
| Pilates | 1,2 | 1,2 | 1,1 | 1 | 1 | 0,9 | 0,8 | 0,7 | 0,8 | 0,9 | 1,2 | 1,2 |
| TBC | 1,2 | 1,2 | 1,2 | 1 | 1 | 0,9 | 0,7 | 0,7 | 0,8 | 0,9 | 1,2 | 1,2 |
| Step | 1,3 | 1,3 | 1,2 | 1 | 1 | 0,9 | 0,7 | 0,7 | 0,8 | 0,9 | 1,1 | 1,1 |
| TRX | 1,2 | 1,2 | 1,2 | 1 | 1 | 1 | 0,7 | 0,7 | 0,8 | 1 | 1,1 | 1,1 |
| Zumba | 1,3 | 1,3 | 1,2 | 1,1 | 1 | 0,9 | 0,7 | 0,7 | 0,8 | 0,9 | 1,1 | 1 |
| Zdrowy kręgosłup | 1,3 | 1,3 | 1,2 | 1,1 | 1 | 0,9 | 0,7 | 0,7 | 0,7 | 0,8 | 1,1 | 1,2 |
| Kobiety po ciąży | 1,1 | 1 | 0,9 | 1,1 | 1 | 1 | 0,9 | 0,9 | 0,9 | 0,9 | 1,1 | 1,1 |
| Trening wzmacniający | 1,3 | 1,3 | 1,2 | 1,1 | 1 | 0,9 | 0,7 | 0,7 | 0,8 | 0,9 | 1,1 | 1 |
| Bodybuilding | 1,1 | 1,1 | 1,2 | 1 | 1 | 0,9 | 0,7 | 0,7 | 0,9 | 1 | 1,2 | 1,2 |
| Crossfit | 1,1 | 1,1 | 1,2 | 1 | 1 | 0,9 | 0,7 | 0,7 | 0,9 | 1 | 1,2 | 1,2 |
| Kettlebell trening | 1,1 | 1,1 | 1,2 | 1 | 1 | 0,9 | 0,7 | 0,7 | 0,9 | 1 | 1,2 | 1,2 |

Miesiące rund w grze: R1 = styczeń, R2 = luty, R3 = marzec, R4 = kwiecień, R5 = maj, R6 = czerwiec (jeśli finał zaczyna się w styczniu; **sprawdź w grze, jaki jest miesiąc rundy 1**).
W eliminacjach realny popyt latem bywał nieco inny niż wynika z mnożnika (korekta 0,90–1,00; niepewne).

## 3. Sprzęt prowadzącego (ceny zestawu: 1★ / 2★ / 3★)

| Usługa | Sprzęt prowadzącego (cena 1★ / 2★ / 3★) |
|---|---|
| Joga | Zestaw do nagłośnienia 800/1000/1200; Zestaw kocy do jogi dla grupy 500/700/900; Zestaw kostek do jogi dla grupy 200/300/400; Zestaw mat dla grupy 100/125/150; Zestaw pasków do jogi dla grupy 300/500/700 |
| Pilates | Zestaw do nagłośnienia 800/1000/1200; Zestaw mat dla grupy 100/125/150 |
| TBC | Zestaw ciężarków dla grupy 2000/3000/4000; Zestaw do nagłośnienia 800/1000/1200; Zestaw mat dla grupy 100/125/150; Zestaw piłek gimnastycznych dla grupy 800/1200/1600 |
| Step | Zestaw do nagłośnienia 800/1000/1200; Zestaw mat dla grupy 100/125/150; Zestaw stepów dla grupy 2500/3000/3500 |
| TRX | Zestaw do nagłośnienia 800/1000/1200; Zestaw taśm TRX dla grupy 1000/1300/1600 |
| Zumba | Zestaw do nagłośnienia 800/1000/1200 |
| Zdrowy kręgosłup | Wałki i piłki do rolowania 30/60/90; Zestaw do nagłośnienia 800/1000/1200 |
| Kobiety po ciąży | Wałki i piłki do rolowania 30/60/90; Zestaw do nagłośnienia 800/1000/1200; Zestaw piłek gimnastycznych dla grupy 800/1200/1600 |
| Trening wzmacniający | Wałki i piłki do rolowania 30/60/90; Zestaw ciężarków dla grupy 2000/3000/4000; Zestaw do nagłośnienia 800/1000/1200; Zestaw piłek gimnastycznych dla grupy 800/1200/1600; Zestaw stepów dla grupy 2500/3000/3500 |
| Bodybuilding | Atlas 1500/2500/3500; Pomost do podnoszenia ciężarów 2500/4000/5500; Zestaw gum Power Band 150/190/230; Zestaw ławek do ćwiczeń 300/450/600; Zestaw sztang 300/600/900 |
| Crossfit | Box do skoków - zestaw 150/250/350; Skakanki 100/200/300; Zestaw drabinek i płotków 150/250/350; Zestaw lin treningowych 120/160/200; Zestaw worków treningowych 600/800/1000 |
| Kettlebell trening | Kettlebell - zestaw 16-24 kg 500/600/700; Kettlebell - zestaw 8-12 kg 150/200/250 |

- Wszystkie pozycje mają zapotrzebowanie 100% (sprzęt jest zajęty przez cały czas zajęć).
- Sprzęt kupuje się **na stanowisko**, ale **godziny sprzętu są wspólne dla całego klubu**: jeden zestaw obsłuży wszystkie grupy, dopóki łączne godziny zajęć nie przekroczą 160 na miesiąc (źródło: WIEDZA ✔ online).
- Ten sam rodzaj sprzętu w kilku usługach (np. zestaw do nagłośnienia, zestaw mat) kupujesz raz; godziny wszystkich usług się sumują.
- Sprzęt recepcji (biurko, drukarka, fotel, telefon, zestaw komputerowy): patrz `sprzet_i_wyposazenie.md`.

## 4. Zasoby na klienta

- Napój izotoniczny 1 szt. (opakowanie 24), płyn do dezynfekcji 5 ml (pojemnik 5 l), ręcznik papierowy 5 szt. (opakowanie 1000).
- **Kobiety po ciąży:** zamiast napoju 1 butelka wody (opakowanie 20 szt.); płyn i ręczniki jak wszędzie.
- Koszt zasobów na klienta przy jakości 2★: ok. 1,41 zł (napój 1,17 + płyn 0,05 + ręczniki 0,19). Źródło: obliczenie z cen średnich.

## 5. Opłacalność usług (obliczenie na liczbach powyżej)

Marża na 1 klienta = cena preferowana − zasoby (2★) − praca prowadzącego i recepcji (pensja rynkowa 2★ × 1,19 ÷ 160 godz.). Bez sprzętu i stałych kosztów.
Pewność: **obliczenie** z pewnych liczb; nie uwzględnia wpływu ceny na popyt.

| Usługa | Cena pref. | Praca na klienta | Marża na klienta | Popyt bazowy w lutym | Sprzęt 2★ |
|---|---|---|---|---|---|
| Crossfit | 160 | 6,80 | 151,79 | 418 | 1660 |
| Bodybuilding | 155 | 5,52 | 148,06 | 495 | 7740 |
| Kettlebell trening | 145 | 5,52 | 138,06 | 451 | 800 |
| Trening wzmacniający | 170 | 59,23 | 109,36 | 58 | 8260 |
| Zdrowy kręgosłup | 150 | 49,85 | 98,74 | 53 | 1060 |
| Kobiety po ciąży | 130 | 49,85 | 78,74 | 38 | 2260 |
| Joga | 60 | 8,70 | 49,88 | 494 | 2625 |
| Pilates | 50 | 7,75 | 40,84 | 552 | 1125 |
| TRX | 50 | 7,75 | 40,84 | 408 | 2300 |
| TBC | 50 | 8,70 | 39,88 | 564 | 5325 |
| Zumba | 45 | 7,75 | 35,84 | 416 | 1000 |
| Step | 40 | 7,75 | 30,84 | 533 | 4125 |

Wnioski:
- Usługi **siłowe** (Crossfit, Kettlebell, Bodybuilding) mają kilkukrotnie większą marżę niż zajęcia grupowe, bo cena jest 3× wyższa, a grupa 15 osób. Kettlebell i Crossfit mają tani sprzęt (800 / 1660 przy 2★).
- Treningi **personalne** mają małą liczbę klientów (ok. 40–60 miesięcznie) i zjadają dużo godzin: 1 klient = 1,25–1,5 godz. trenera. Opłaca się je dołożyć dopiero na dalszych rundach.
- W rundach 1–2 w eliminacjach można było wybrać tylko **Step, TBC i Zumba** (podręcznik: „3 podane usługi”); pozostałe usługi odblokowują się od rundy 3 (limit usług rośnie o 3 na rundę). Sprawdź, które 3 są dostępne w finale.
- Z tej trójki: **TBC** ma największy popyt i najwyższą cenę, ale najdroższy sprzęt; **Zumba** ma najtańszy sprzęt (zestaw do nagłośnienia); **Step** ma najniższą marżę.
- Źródło ogólne: WIEDZA ✔ §3 i dane usług; marże: obliczenie własne.
