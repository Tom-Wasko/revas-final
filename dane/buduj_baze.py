"""Buduje bazę SQLite z danych gier „Klub fitness” REVAS (MDEM_2026_BFC_Alty1 + ATH).

Użycie:  python -X utf8 final/dane/buduj_baze.py [M]
  M = folder revas_online (domyślnie ścieżka u nas). Baza budowana od zera: final/dane/fitness.sqlite + csv/<tabela>.csv.

Źródła (tylko odczyt):
  <gra>/zestawienie/*.csv    tabele z zestawienie.py (sprzedaż, ceny, KPiR, bank, dostawcy, pracownicy, sprzęt…)
  <gra>/zespoly/*/rNN_*/runda.json  finanse z raportu (szeregi po miesiącach), stanowiska, decyzje (pola formularzy)
  <gra>/instruktor/runda_NN/dane.json  raport finansowy wszystkich zespołów (gdy jest; MDEM)
Po dogranie nowych rund: najpierw `python zestawienie.py MDEM_2026_BFC_Alty1` (w narzedzia/revas_online archiwum),
potem ten skrypt jeszcze raz.
Konwencje: miesiac = miesiąc, którego dotyczą dane (wyniki w rundzie N → miesiąc N-1, decyzje w rundzie N → miesiąc N).
ATH: miesiąc 98 (podsumowanie) zapisujemy jako 12 w tabelach wyników.
Tylko biblioteka standardowa.
"""
import csv
import json
import re
import sqlite3
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
M = Path(sys.argv[1] if len(sys.argv) > 1 else "C:/Users/PC/Pulpit/Levas/_archiwum/revas_26/materialy/revas_online")
OUT = Path(__file__).resolve().parent
GRY = {"MDEM": "MDEM_2026_BFC_Alty1", "ATH": "ATH"}
MIESIACE = ["styczeń", "luty", "marzec", "kwiecień", "maj", "czerwiec", "lipiec", "sierpień", "wrzesień", "październik",
            "listopad", "grudzień"]

# tabele zestawienia, w których miesiac to miesiąc wyników (98 = podsumowanie = 12)
WYNIKI = {"popyt_firm", "ceny_firm", "oferta_firm", "sprzedaz_zespolu", "karta_wynikow", "pracownicy_firm",
          "reklama_media_firm", "reklama_wydatki_firm", "reklama_wzrost_zespolu", "sprzet_firm", "udogodnienia_firm",
          "bank_firm", "magazyn_zespolu"}


def liczba(s):
    if s is None:
        return None
    if isinstance(s, (int, float)):
        return s
    t = s.strip()
    if t == "":
        return None
    if re.fullmatch(r"-?\d+(,\d+)?", t):
        x = float(t.replace(",", "."))
        return int(x) if x == int(x) and "," not in t else x
    return t


def pl(s):
    """liczba w zapisie '1 250,00' → float"""
    t = re.sub(r"[\s\xa0]", "", str(s)).replace(",", ".").replace("%", "").replace("PLN", "")
    try:
        return float(t)
    except ValueError:
        return None


def czytaj_csv(gra, nazwa):
    f = M / GRY[gra] / "zestawienie" / f"{nazwa}.csv"
    if not f.exists():
        return []
    with open(f, encoding="utf-8-sig", newline="") as fh:
        w = [{k: liczba(v) for k, v in r.items()} for r in csv.DictReader(fh, delimiter=";")]
    # limit rund (MDEM 1–7) i duplikat folderu zespołu (c = SEXY Boiler: bierzemy tylko nowy folder)
    dec = nazwa in {"decyzje_oferta", "decyzje_sprzedaz", "zamowienia_zespolu"}   # miesiac = miesiąc decyzji (= runda)
    lim = MAX_RUNDA[gra]
    w = [r for r in w
         if (gra, r.get("zespol", "").replace(" ", "_") if isinstance(r.get("zespol"), str) else None) not in DUPLIKAT
         and w_zakresie(gra, runda=r.get("runda"), miesiac=r.get("miesiac") if not dec else None)
         and (not dec or not isinstance(r.get("miesiac"), (int, float)) or r["miesiac"] <= lim)]
    if nazwa in WYNIKI:
        for r in w:
            if r.get("miesiac") == 98:
                r["miesiac"] = 12
    return w


def nrundy(p: Path):
    return int(p.name[1:3])


# Decyzja szefa: finał ma 6 rund (runda 7 = wyniki po rundzie 6), więc z MDEM bierzemy rundy 1–7 (miesiące wyników 1–6).
# Rundy 8–10 zostają na dysku, ale nie trafiają do bazy. ATH: wszystko.
MAX_RUNDA = {"MDEM": 7, "ATH": 99}
# Zespół c zapisał się później w nowym folderze SEXY_Boiler (ten sam zespół, teamID 3981): stary folder to duplikat.
DUPLIKAT = {("MDEM", "c"): "SEXY Boiler"}


def katalogi_rund(gra, z):
    return [r for r in sorted(z.glob("r[0-9][0-9]_*")) if nrundy(r) <= MAX_RUNDA[gra]]


def w_zakresie(gra, runda=None, miesiac=None):
    """czy wiersz mieści się w limicie rund (runda oglądania ≤ limit, miesiąc wyników ≤ limit−1)"""
    lim = MAX_RUNDA[gra]
    if lim >= 99:
        return True
    if isinstance(runda, (int, float)) and runda > lim:
        return False
    if isinstance(miesiac, (int, float)) and miesiac > lim - 1:
        return False
    return True


class Baza:
    def __init__(self):
        self.t = {}

    def dodaj(self, tab, kolumny, wiersze):
        self.t[tab] = (kolumny, [[w.get(k) for k in kolumny] for w in wiersze])


B = Baza()

# ---------- zespoły ----------
zespoly = []        # (gra, katalog, zespol, nazwa_firmy, rundy)
for gra, kat in GRY.items():
    for z in sorted((M / kat / "zespoly").iterdir()):
        if (gra, z.name) in DUPLIKAT:
            continue
        rundy = sorted(nrundy(r) for r in katalogi_rund(gra, z))
        nazwa = None
        for r in reversed(katalogi_rund(gra, z)):
            try:
                d = json.load(open(r / "runda.json", encoding="utf-8"))
                nazwa = d["fragmenty"]["company_name__decisions"]["pola"]["teamName"]["value"]
                break
            except (OSError, KeyError):
                continue
        zespoly.append((gra, z, z.name.replace("_", " "), nazwa, rundy))
KLUCZ = {(g, z.name.casefold()): n for g, z, n, _, _ in zespoly}
NAZWA = {}
for g, z, n, nz, _ in zespoly:
    NAZWA[(g, n.casefold())] = n
    if nz:
        NAZWA[(g, nz.casefold())] = n
for (g, stary), nowy in DUPLIKAT.items():
    NAZWA[(g, stary.casefold())] = nowy


def kanon(gra, nazwa):
    """nazwa firmy/zespołu z różnych źródeł → kanoniczna nazwa zespołu (ATH, a, B, Apex Fitness…)"""
    if nazwa is None:
        return None
    return NAZWA.get((gra, str(nazwa).replace("_", " ").casefold()), str(nazwa))


B.dodaj("zespoly", ["gra", "zespol", "nazwa_firmy", "typ", "pierwsza_runda", "ostatnia_runda", "liczba_rund"],
        [dict(gra=g, zespol=n, nazwa_firmy=nz, typ="zespol",
              pierwsza_runda=min(r) if r else None, ostatnia_runda=max(r) if r else None, liczba_rund=len(r))
         for g, _, n, nz, r in zespoly])


# ---------- zwykłe tabele z zestawienia ----------
def zestaw(nazwa_wyj, zrodlo, kolumny, przerob=None):
    wiersze = []
    for gra in GRY:
        for r in czytaj_csv(gra, zrodlo):
            r = dict(r, gra=gra)
            for k in ("zespol", "firma"):
                if k in r:
                    r[k] = kanon(gra, r[k])
            if przerob:
                r = przerob(r)
            if r is not None:
                wiersze.append(r)
    B.dodaj(nazwa_wyj, kolumny, wiersze)
    return wiersze


karta = zestaw("karta_wynikow", "karta_wynikow",
               ["gra", "miesiac", "rodzaj", "firma", "wynik_dzialalnosci", "wynik_ekonomiczny",
                "zadowolenie_pracownikow", "zadowolenie_klientow", "rozwoj_firmy", "wskaznik_zadluzenia"])
zestaw("kpir", "kpir", ["gra", "miesiac", "zespol", "lp", "opis", "przychod_sprzedaz", "przychod_pozostale", "towary",
                        "koszty_uboczne", "wynagrodzenia", "pozostale"])
zestaw("pracownicy_zatrudnieni", "pracownicy_zespolu",
       ["gra", "zespol", "runda", "teamEmploeeID", "zawod", "wiek", "pensja", "premia", "umowa", "pref_pensja",
        "koszt_rekrutacji", "koszt_odprawy", "zatrudniony_od", "ryzyko_reklamacji", "zadowolenie_klientow"])
zestaw("pracownicy_obsada", "pracownicy_firm", ["gra", "miesiac", "firma", "miara", "zawod", "wartosc"])
zestaw("kandydaci", "kandydaci", ["gra", "runda", "zespol", "doswiadczenie", "zawod", "pref_pensja", "koszt_rekrutacji",
                                   "koszt_odprawy", "zadowolenie_klientow", "ryzyko_reklamacji"])
zestaw("sprzet_oblozenie", "sprzet_firm", ["gra", "miesiac", "sprzet", "firma", "oblozenie_%"])
zestaw("sprzet_na_stanowiskach", "sprzet_zespolu",
       ["gra", "runda", "zespol", "positionID", "typ_stanowiska", "stanowisko", "sprzet", "jakosc", "cena_sprzedazy",
        "utrzymanie"])
zestaw("udogodnienia", "udogodnienia_firm", ["gra", "miesiac", "udogodnienie", "firma", "wartosc"])
zestaw("ceny_dostawcow", "ceny_dostawcow", ["gra", "runda", "dostawca", "zasob", "jakosc", "cena"])
zestaw("magazyn", "magazyn_zespolu", ["gra", "miesiac", "zespol", "zasob", "jakosc", "magazyn_pocz", "zamowione",
                                       "wykorzystane", "zwroty", "magazyn_kon", "wartosc"])
zestaw("zamowienia", "zamowienia_zespolu", ["gra", "miesiac", "zespol", "dostawca", "zasob", "jakosc", "cena",
                                             "zamowienie", "wartosc"])
zestaw("marketing_media", "reklama_media_firm", ["gra", "miesiac", "medium", "firma", "wartosc"])
zestaw("marketing_wydatki", "reklama_wydatki_firm", ["gra", "miesiac", "firma", "wydatki"])
zestaw("marketing_wzrost_popytu", "reklama_wzrost_zespolu", ["gra", "miesiac", "zespol", "usluga", "popyt", "wzrost_proc"])
zestaw("bank_historia", "historia_banku", ["gra", "runda", "zespol", "lp", "miesiac_nazwa", "transakcja", "kwota",
                                            "saldo_po"])
zestaw("uslugi_wymagania", "uslugi_wymagania", ["gra", "serviceID", "usluga", "rodzaj", "nazwa", "wykorzystanie",
                                                  "zapotrzebowanie", "niska", "srednia", "wysoka", "minimalne"])
zestaw("wybor_banku", "bank_firm", ["gra", "miesiac", "firma", "bank", "wartosc"],
       lambda r: r if r.get("wartosc") is not None else None)


# lokaty i kredyty: pole "dane" rozbite na kolumny
def lk(r):
    p = dict(x.split("=", 1) for x in str(r["dane"]).split(" | "))
    if r["rodzaj"] == "investments_tab":
        return dict(gra=r["gra"], zespol=r["zespol"], runda=r["runda"], rodzaj="lokata", nazwa=p.get("Nazwa"),
                    miesiac_zalozenia=p.get("Miesiąc założenia"), okres=pl(p.get("Okres lokaty")),
                    kwota=pl(p.get("Lokata")), oprocentowanie_proc=pl(p.get("Oprocentowanie lokaty (w skali roku)")),
                    odsetki=pl(p.get("Kwota odsetek")), rata=None, do_splaty=None)
    return dict(gra=r["gra"], zespol=r["zespol"], runda=r["runda"], rodzaj="kredyt" if r["rodzaj"] == "credits_tab" else r["rodzaj"],
                nazwa=p.get("Nazwa"), miesiac_zalozenia=p.get("Miesiąc zaciągnięcia kredytu"), okres=pl(p.get("Okres")),
                kwota=pl(p.get("Kwota kredytu")), oprocentowanie_proc=None, odsetki=pl(p.get("Miesięczne odsetki")),
                rata=pl(p.get("Miesięczna rata")), do_splaty=pl(p.get("Kwota do spłaty")))


zestaw("bank_lokaty_kredyty", "lokaty_kredyty",
       ["gra", "zespol", "runda", "rodzaj", "nazwa", "miesiac_zalozenia", "okres", "kwota", "oprocentowanie_proc",
        "odsetki", "rata", "do_splaty"], lk)

# ---------- rynek: popyt + ceny + oferta każdej firmy ----------
rynek = {}
for gra in GRY:
    for tab, kol in (("popyt_firm", "popyt"), ("ceny_firm", "cena_po_rabacie"), ("oferta_firm", "oferuje")):
        for r in czytaj_csv(gra, tab):
            k = (gra, r["miesiac"], r["usluga"], kanon(gra, r["firma"]))
            rynek.setdefault(k, {})[kol] = r[kol]
B.dodaj("rynek_uslugi", ["gra", "miesiac", "usluga", "firma", "popyt", "cena_po_rabacie", "oferuje"],
        [dict(gra=k[0], miesiac=k[1], usluga=k[2], firma=k[3], **v) for k, v in sorted(rynek.items(), key=str)])

# ---------- uslugi: decyzje cenowe + sprzedaż własna ----------
dec = {}
for gra in GRY:
    for r in czytaj_csv(gra, "decyzje_sprzedaz"):
        dec[(gra, kanon(gra, r["zespol"]), r["miesiac"], r["usluga"])] = r
    for r in czytaj_csv(gra, "decyzje_oferta"):
        dec.setdefault((gra, kanon(gra, r["zespol"]), r["miesiac"], r["usluga"]), {})["prognoza_popytu"] = r["prognoza_popytu"]
uslugi = []
widziane = set()
for gra in GRY:
    for r in czytaj_csv(gra, "sprzedaz_zespolu"):
        z = kanon(gra, r["zespol"])
        d = dec.get((gra, z, r["miesiac"], r["usluga"]), {})
        rr = rynek.get((gra, r["miesiac"], r["usluga"], z), {})
        widziane.add((gra, z, r["miesiac"], r["usluga"]))
        uslugi.append(dict(gra=gra, zespol=z, miesiac=r["miesiac"], usluga=r["usluga"], prognoza=r["prognoza"],
                           popyt=r["popyt"], sprzedaz=r["sprzedaz"], utracona=r["utracona"], cena=d.get("cena"),
                           rabat=d.get("rabat"), cena_po_rabacie=rr.get("cena_po_rabacie"),
                           cena_rynkowa=d.get("properPrice"), cena_min=d.get("cena_min"), cena_max=d.get("cena_max"),
                           w_ofercie=d.get("w_ofercie")))
B.dodaj("uslugi", ["gra", "zespol", "miesiac", "usluga", "prognoza", "popyt", "sprzedaz", "utracona", "cena", "rabat",
                   "cena_po_rabacie", "cena_rynkowa", "cena_min", "cena_max", "w_ofercie"], uslugi)

# ---------- z runda.json: finanse, stanowiska, decyzje ----------
FIN = {"Przychody": "przychody", "Koszty": "koszty", "Dochód netto": "dochod_netto", "Saldo konta": "saldo",
       "Zadłużenie": "zadluzenie", "Wartość zasobów na magazynie": "wartosc_magazynu",
       "Wartość utraconej sprzedaży": "utracona_sprzedaz_pln", "Miejsce w rankingu": "miejsce",
       "Liczba nowozatrudnionych pracowników": "nowozatrudnieni", "Liczba zwolnionych pracowników": "zwolnieni",
       "Zadowolenie pracowników": "zadowolenie_pracownikow", "Zadowolenie klientów": "zadowolenie_klientow",
       "Liczba nowych usług": "nowe_uslugi", "Koszty wynagrodzeń": "koszty_wynagrodzen", "Koszty zasobów": "koszty_zasobow",
       "Koszty marketingu": "koszty_marketingu", "Pozostałe koszty": "koszty_pozostale"}
SKUM = {"Przychody": "przychody_skum", "Koszty": "koszty_skum", "Dochód netto": "dochod_skum",
        "Miejsce w rankingu": "miejsce_skum", "Liczba pracowników": "liczba_pracownikow", "Liczba usług": "liczba_uslug",
        "Wartość utraconej sprzedaży": "utracona_sprzedaz_skum"}
fin, fin_usl, stan, decyzje = {}, [], {}, []
for gra, z, nazwa, _, rundy in zespoly:
    for r in katalogi_rund(gra, z):
        try:
            fr = json.load(open(r / "runda.json", encoding="utf-8"))["fragmenty"]
        except OSError:
            continue
        nr = nrundy(r)
        mw = 12 if nr == 99 else nr - 1
        # --- finanse
        for frag, mapa in (("financial_report__results", FIN), ("financial_report__cumulated-results", SKUM)):
            for seria, kol in mapa.items():
                s = fr.get(frag, {}).get("wykresy", {}).get(seria)
                if not s:
                    continue
                for kat, v in zip(s["kategorie"], s["wartosci"]):
                    m = re.fullmatch(r"Runda (\d+)", kat)
                    if m:
                        fin.setdefault((gra, nazwa, int(m.group(1))), {})[kol] = v
                    elif frag == "financial_report__results" and seria == "Wartość utraconej sprzedaży":
                        fin_usl.append(dict(gra=gra, zespol=nazwa, miesiac=mw, usluga=re.sub(r" \(wejście jednorazowe\)", "", kat), wartosc=v))
        # --- stanowiska (liczba stanowisk wszystkich firm, wykresy)
        for seria, kol in (("Liczba posiadanych stanowisk dla trenera/instruktora", "instruktorskie"),
                           ("Liczba posiadanych stanowisk recepcjonisty", "recepcji")):
            s = fr.get("investments_positions__results", {}).get("wykresy", {}).get(seria)
            if s:
                for f, v in zip(s["kategorie"], s["wartosci"]):
                    stan.setdefault((gra, mw, kanon(gra, f)), {})[kol] = v
        # --- decyzje (pola formularzy)
        for frag, v in fr.items():
            if not frag.endswith("__decisions"):
                continue
            for pole, p in v.get("pola", {}).items():
                for i, x in enumerate(p if isinstance(p, list) else [p]):
                    wart = x.get("value")
                    ost = {k: y for k, y in x.items() if k not in ("value", "type", "class", "id", "name", "checked", "placeholder")}
                    decyzje.append(dict(gra=gra, zespol=nazwa, runda=nr, formularz=frag.replace("__decisions", ""),
                                        pole=re.sub(r"'+$", "", pole), indeks=i, wartosc=wart,
                                        zaznaczone=(1 if x.get("checked") else 0) if x.get("type") in ("checkbox", "radio") else None,
                                        atrybuty=json.dumps(ost, ensure_ascii=False) if ost else None))
# dane instruktora (MDEM): uzupełnienie finansów zespołów, których nie ma w widoku zespołu
karta_instr = []
ALIAS = {}   # nazwa firmy w panelu → nazwa zespołu (gdy zespół zmienił nazwę firmy w trakcie gry, np. c → SEXY Boiler)


def alias(gra, fir, blok):
    z = kanon(gra, fir)
    if (gra, z.casefold()) in NAZWA:
        return z
    if fir in ALIAS:
        return ALIAS[fir]
    ser = blok["wyniki"]["wykresy"].get("Przychody")
    if ser:
        mine = {int(re.search(r"\d+", k).group()): v for k, v in zip(ser["kategorie"], ser["wartosci"])}
        for (g, zz, m), v in fin.items():
            if g == gra and m in (2, 3) and mine.get(m) not in (None, 0) and v.get("przychody") == mine[m]:
                cand = [x for x in (2, 3) if fin.get((gra, zz, x), {}).get("przychody") == mine.get(x)]
                if len(cand) == 2:
                    ALIAS[fir] = zz
                    return zz
    return z


for f in sorted((M / GRY["MDEM"] / "instruktor").glob("runda_*/dane.json")):
    d = json.load(open(f, encoding="utf-8"))
    for k in d.get("karta", []) if d["biezaca_runda"] <= MAX_RUNDA["MDEM"] else []:   # bez pola „gracze” (prawdziwe nazwiska)
        kk = {a: liczba(str(b).replace(".", ",")) for a, b in k.items() if a != "gracze"}
        kk.update(gra="MDEM", runda_panelu=d["biezaca_runda"], firma=alias("MDEM", k["firma"], d["raport"].get(k["firma"], {"wyniki": {"wykresy": {}}})))
        karta_instr.append(kk)
    for fir, blok in d["raport"].items():
        z = alias("MDEM", fir, blok)
        for sek, mapa, klucz in (("wyniki", FIN, "wykresy"), ("skumulowane", SKUM, "wykresy")):
            for seria, kol in mapa.items():
                s = blok.get(sek, {}).get(klucz, {}).get(seria)
                if s:
                    for kat, v in zip(s["kategorie"], s["wartosci"]):
                        m = re.fullmatch(r"Runda (\d+)", kat)
                        if m and int(m.group(1)) <= MAX_RUNDA["MDEM"] - 1:
                            fin.setdefault(("MDEM", z, int(m.group(1))), {}).setdefault(kol, v)
for nazwa_panel, zz in ALIAS.items():          # zespół zmienił nazwę firmy w trakcie gry
    for w in B.t["zespoly"][1]:
        if w[0] == "MDEM" and w[1] == zz:
            w[2] = f"{w[2]} → {nazwa_panel}"
B.dodaj("finanse", ["gra", "zespol", "miesiac"] + list(FIN.values()) + list(SKUM.values()),
        [dict(gra=k[0], zespol=k[1], miesiac=k[2], **v) for k, v in sorted(fin.items())])
B.dodaj("karta_wynikow_panel", ["gra", "runda_panelu", "firma", "wynik_dzialalnosci", "wynik_ekonomiczny",
                                 "zadowolenie_pracownikow", "zadowolenie_klientow", "rozwoj_firmy", "wskaznik_zadluzenia"],
        karta_instr)
B.dodaj("utracona_sprzedaz_uslugi", ["gra", "zespol", "miesiac", "usluga", "wartosc"], fin_usl)
# stanowiska: z wykresów; zespoły MDEM mają wszystkie firmy w widoku
B.dodaj("stanowiska", ["gra", "miesiac", "firma", "instruktorskie", "recepcji"],
        [dict(gra=k[0], miesiac=k[1], firma=k[2], **v) for k, v in sorted(stan.items(), key=str)])
B.dodaj("decyzje", ["gra", "zespol", "runda", "formularz", "pole", "indeks", "wartosc", "zaznaczone", "atrybuty"], decyzje)

# ---------- sprawdzenie świeżości zestawienia ----------
for gra, kat in GRY.items():
    runy = [rr for g, _, _, _, rr in zespoly if g == gra and rr]
    maks = max((max(x) for x in runy), default=0)
    ks = [r["miesiac"] for r in czytaj_csv(gra, "karta_wynikow") if r["miesiac"]]
    if maks and maks != 99 and (max(ks, default=0) < maks - 1):
        print(f"UWAGA {gra}: zestawienie/*.csv jest starsze niż rundy na dysku (r{maks:02d}) – uruchom zestawienie.py")

# ---------- zapis ----------
db = OUT / "fitness.sqlite"
if db.exists():
    db.unlink()
con = sqlite3.connect(db)
csvdir = OUT / "csv"
csvdir.mkdir(exist_ok=True)
for f in csvdir.glob("*.csv"):
    f.unlink()
for tab, (kol, wiersze) in B.t.items():
    nazwy = ", ".join(f'"{k}"' for k in kol)
    con.execute(f'CREATE TABLE "{tab}" ({nazwy})')
    con.executemany(f'INSERT INTO "{tab}" VALUES ({",".join("?" * len(kol))})', wiersze)
    with open(csvdir / f"{tab}.csv", "w", encoding="utf-8-sig", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(kol)
        w.writerows(wiersze)
    print(f"{tab:28s}{len(wiersze):7d} wierszy")
con.commit()
for idx in ("finanse(gra,zespol,miesiac)", "uslugi(gra,zespol,miesiac)", "kpir(gra,zespol,miesiac)",
            "karta_wynikow(gra,firma,miesiac)", "rynek_uslugi(gra,miesiac,usluga)", "decyzje(gra,zespol,runda)"):
    con.execute(f"CREATE INDEX idx_{idx.split('(')[0]} ON {idx}")
con.commit()
con.close()
print("OK:", db, f"{db.stat().st_size/1e6:.1f} MB")
