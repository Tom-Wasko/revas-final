# Zasady gry: klub fitness

Pewność: **pewne** = podręcznik lub dane z gry; **z danych** = wzór dopasowany do wielu gier (błąd kilka %); **niepewne ?** = założenie.
Liczby maszynowo: `liczby.json`. Opis własnymi słowami, na podstawie podręcznika klubu fitness i gier eliminacyjnych.

## 1. Jak działa gra
- Każda **runda = miesiąc**. Decyzje z rundy N dają wyniki widoczne dopiero w rundzie N+1. (pewne)
- Finał ma **6 rund**. Runda 1 to start (nazwa, misja, bank, biuro, stanowiska); sprzedaży jeszcze nie ma. (pewne)
- Kapitał startowy: **40 000 zł**. (pewne, podręcznik, runda 1)
- Ocenia **karta wyników** (patrz `karta_wynikow.md`): iloczyn 5 wskaźników. Liczy się karta skumulowana. (pewne)
- Gdy brakuje gotówki, gra sama bierze **kredyt odnawialny**: drogi i psuje wskaźnik zadłużenia. Pilnuj, żeby gotówka była > 0. (pewne)

## 2. Co odblokowuje się kiedy
| Runda | Nowe możliwości | Pewność |
|---|---|---|
| 1 | nazwa, misja, oferta (3 usługi), stanowiska, bank, biuro rachunkowe | pewne |
| 2 | sprzęt, zatrudnienie, dostawcy, sprzedaż 3 usług | pewne |
| 3 | karta wyników, udogodnienia dla pracowników, limit 6 usług | pewne (udogodnienia: z danych, patrz `rundy.md`) |
| 4 | wyposażenie dla klientów, karta skumulowana, kolejne banki i dostawcy | z danych |
| 5 | marketing tradycyjny (ulotki, billboardy, prasa) | z danych |
| 6 | marketing internetowy, radio | z danych |

W finale sprawdź w grze, co faktycznie jest dostępne w danej rundzie: plan szefa zakłada udogodnienia w R3 i R5 oraz wyposażenie w R4 i R5.

## 3. Moce: ludzie, stanowiska, sprzęt
- Pracownik i sprzęt mają po **160 godzin na miesiąc**. Liczba pracowników = roboczogodziny ÷ 160, w górę. (pewne)
- **Godziny prowadzących i sprzętu są wspólne dla całego klubu** (jedna pula), nie osobno dla usługi. (pewne)
- Kolejność ograniczeń popytu: godziny prowadzących i sprzętu → zasoby → recepcja. Najsłabsze ogniwo ogranicza sprzedaż. (pewne)
- **Stanowisko** potrzebne każdemu zatrudnionemu, osobno dla prowadzących i recepcji; 1 pracownik = 1 stanowisko. Kupuj stanowisko **rundę wcześniej** niż zatrudniasz. (pewne; w niektórych grach działały od razu, planuj ostrożnie)
- Klient, którego nie obsłużysz (brak godzin, sprzętu, zasobów, recepcji), to **utracona sprzedaż**; obniża zadowolenie klientów w następnym miesiącu. (pewne)

## 4. Popyt i cena
- **Prognoza (to wpisujesz)** = popyt roczny ÷ 12 × sezonowość miesiąca (`uslugi.md`). (pewne)
- Prognoza nie zmienia popytu; służy tylko do planowania. Gdy prognoza jest za niska, tracisz klientów; za wysoka, płacisz za nieużytą moc. (pewne)
- **Cena**: niższa niż preferowana zwiększa popyt, wyższa zmniejsza. Wzór: popyt ∝ r^−1,1, gdzie r = cena ÷ cena preferowana. (z danych)
- Więcej firm oferujących tę samą usługę = mniej klientów dla Ciebie: mnożnik n^−0,25, n = liczba firm. (z danych)
- Jakość: sprzęt 3★ i zasoby 3★ dają największy popyt; 1★ około 38% mniej na jakości. (z danych, `karta_wynikow.md` §Popyt)
- Gwiazdki pracowników **nie** zwiększają popytu. (z danych)
- Szczegółowy model: `liczby.json` → `popyt`.

## 5. Zasoby i dostawcy
- Zasoby zużywają się per klient (napój, płyn, ręczniki, patrz `uslugi.md`). Zużycie liczone w ułamkach opakowań, rozchód FIFO (najstarsze pierwsze). (pewne)
- Zwrot tylko całych opakowań, koszt 10% wartości. Magazynowanie: 50 zł miesięcznie. (pewne)
- Ceny u dostawców różnią się nawet 2–3× dla tej samej jakości. Zawsze porównaj cenniki. (z danych)
- Szczegóły: `dostawcy_i_finanse.md`.

## 6. Pieniądze
- Płaca minimalna brutto: **4806 zł**. Pensje rynkowe 2★ ok. 5000–5130 zł. (pewne)
- ZUS pracodawcy przy umowie o pracę ok. **19%**. Umowa zlecenie jest tańsza w opłacie biura, ale obniża zadowolenie pracownika. (pewne)
- **CIT 19%** od dodatniego dochodu miesiąca; strat się nie rozlicza. (pewne)
- Koszt utrzymania klubu: 2000 zł miesięcznie. (pewne)
- Sprzęt do 10 000 zł idzie w koszty w miesiącu zakupu (amortyzacja jednorazowa). Sprzedaż sprzętu zwraca 50% ceny. (pewne)
- Lokata: odsetki proste, patrz `dostawcy_i_finanse.md` i regułę `7 − numer rundy`.

## 7. Pułapki
- Za niska prognoza → utracona sprzedaż → niższe zadowolenie klientów w następnym miesiącu.
- Zbyt dużo stanowisk i pracowników na początku: dochód ujemny zeruje wynik działalności.
- Tani dostawca w jednej kategorii bywa drogi w innej; sprawdzaj każdą pozycję.
- Lokata na zbyt długi okres: pieniądze zamrożone, a trzeba płacić pensje. Zerwanie = utrata odsetek.
- Sprzęt ma godziny wspólne dla klubu: dołożenie usługi używającej tego samego sprzętu zużywa te same 160 godzin.
