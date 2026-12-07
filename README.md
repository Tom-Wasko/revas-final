> **Repo zarchiwizowane (2026-12-07).** Aktualna wersja pakietu jest w repo drużyny (folder `final/`).

# revas-final: pakiet na finał REVAS (klub fitness)

Zasady, liczby i pomocnik Claude na finał symulacji REVAS (8.12, branża klub fitness, 6 rund).

## Jak zacząć (3 kroki)
1. Sklonuj repo: `git clone <adres repo> revas-final` i wejdź do folderu: `cd revas-final`.
2. Uruchom Claude Code w tym folderze: `claude`. Sam przeczyta `CLAUDE.md` i wie, co robić.
3. W rundzie wklej do czatu zrzuty ekranu, Excele („Pobierz Excela”) albo tabele z gry. Dostaniesz tabelę liczb do wpisania.

## Co jest w repo
| Plik / folder | Do czego |
|---|---|
| `CLAUDE.md` | instrukcja dla Claude (nie musisz jej czytać) |
| `sciagawka_fitness.md` / `.html` | ściągawka na 1 stronę A4 |
| `role_w_druzynie.md` | kto za co w drużynie |
| `gra_fitness/` | zasady i liczby gry; `liczby.json` to te same liczby maszynowo |
| `dane/` | baza SQLite z wcześniejszych gier + opis (`dane/README.md`) |
| `wiedza/gry_fitness.md` | wnioski z wcześniejszych gier |
| `karta/` | kartki A4 na każdą rundę |

(Foldery `dane/`, `wiedza/` i `karta/` mogą pojawić się trochę później niż reszta.)

## Jak wydrukować
- **Ściągawka:** otwórz `sciagawka_fitness.html` w przeglądarce (Chrome/Edge), Ctrl+P, papier A4, marginesy „Brak” lub „Domyślne”, skala 100%: powinna wyjść 1 strona.
- **Kartki na rundę:** pliki z folderu `karta/` drukuj tak samo, po jednej na rundę.

## Uwaga o liczbach
Liczby pochodzą z podręcznika gry i z gier eliminacyjnych. Każda ma oznaczoną pewność: **pewne**, **z danych**, **niepewne ?**. Gdy ekran gry pokazuje coś innego, wierz grze.
