# Karta wyników i model popytu

Maszynowo: `liczby.json` → `karta_wynikow`, `popyt`. Karta pojawia się od R3; od R4 jest też karta skumulowana (średnia z rund).

## Wynik działalności
**Wynik = iloczyn 5 wskaźników.** Gdy wynik ekonomiczny jest ujemny, wynik działalności = 0. Poprawiaj najpierw wskaźnik najniższy: w iloczynie to daje najwięcej. (pewne)

| Wskaźnik | Jak liczony | Pewność |
|---|---|---|
| Wynik ekonomiczny | dochód netto miesiąca ÷ 20 000 | pewne |
| Zadowolenie pracowników | patrz niżej | pewne (wzór dopasowany do wielu gier) |
| Zadowolenie klientów | patrz niżej | z danych |
| Rozwój firmy | patrz niżej | niepewne ? (±0,07) |
| Wskaźnik zadłużenia | 1 bez kredytu; inaczej 1 − dług ÷ (majątek + skumulowany dochód netto + dług) | z danych |

### Zadowolenie pracowników
`0,9464 + 0,3162·(płaca ÷ preferowana − 1) + 0,0163·(śr. ★ sprzętu − 3) − 0,0115·(udział umów zlecenie) + 0,0009·(suma % oczekujących udogodnień) + 0,0513·(suma % oczekujących szkoleń)`

Wniosek: **płaca ponad preferowaną** i umowa o pracę dają najwięcej; udogodnienia prawie nic.

### Zadowolenie klientów (≈)
`0,849 + 0,177·ln(min(liczba usług, 6)) − 0,193·(cena ÷ średnia rynku) + 0,228·jakość − 0,105·(udział utraconej sprzedaży w poprzednim miesiącu)`

Wniosek: więcej usług (do 6) pomaga; nie trać klientów przez za niską prognozę; jakość ma duży wpływ.

### Rozwój firmy (niepewne ?)
`0,535 + 0,106·ln(1 + majątek ÷ 10 000) + 0,339·(zakupy − wartość sprzedanego) ÷ max(majątek poprzedni, 10 000)`

Wniosek: inwestowanie (sprzęt, stanowiska) podnosi wskaźnik; sprzedawanie sprzętu go obniża.

## Model popytu (z danych; błąd ok. 5–6%)
`popyt ≈ prognoza bazowa × M × jakość × r^(−1,096) × e^(−1,004·(r − r̄)) × n^(−0,247) × (1 + wyposażenie) × (1 + reklama)`

- Prognoza bazowa = popyt roczny ÷ 12 × sezonowość. M = 1,498.
- r = cena po rabacie ÷ cena preferowana; r̄ = średnie r wszystkich firm; n = liczba firm oferujących usługę.
- **Jakość** = 0,41·C(★ sprzętu) + 0,59·C(★ zasobów); C(3★)=1, C(2★)=0,654, C(1★)=0,616.
- **Wyposażenie klientów**: +0,073 na każde 100% oczekujących (suma po zainstalowanym wyposażeniu).
- **Reklama**: patrz `marketing.md`.
- Gwiazdki pracowników i wpisana prognoza **nie** wpływają na popyt.
- Wynik zaokrąglany do całych klientów.
- Źródło: gry eliminacyjne i ćwiczebne (dopasowanie). Podręcznik podaje tylko jakościowo, że niższa cena zwiększa popyt.

## Jak z tego korzystać
1. Wylicz prognozę bazową (`uslugi.md`).
2. Dla kilku cen policz popyt wzorem i wybierz cenę dającą największy dochód przy dostępnych godzinach.
3. Sprawdź, czy moce (160 godz. na osobę i sprzęt) pokryją ten popyt; jeśli nie, popyt ponad moce jest stracony.
4. Wpisz **prognozę** zbliżoną do spodziewanego popytu: ona decyduje o ilości zamawianych zasobów i obsadzie, nie o sprzedaży.
