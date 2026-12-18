# Plan nauki i mapa postępów — PTC część 2

**Cel:** Zaliczenie kolokwium **15.01.2027 (pt, 13:30 / 15:10)** — start nauki **30.12.2026 (śr)** (16 dni, łącznie ~24–30 h).
**Budżet czasu:** 2–3 h w dni wolne/weekendy, 1–1,5 h w dni z zajęciami, 30–45 min w Sylwestra (31.12), wolny Nowy Rok (01.01).

## Aktualny status (szybki start nowej sesji)
- **Ostatnio ukończone:** brak (świeży start — wpisz `/plan` + `start` w pierwszym czacie).
- **Gotowość (szacunek):** `0/70 pkt` (Blok 1: 0/15 | Blok 2: 0/20 | Blok 3: 0/20 | Blok 4: 0/15).
- **Następny krok:** Onboarding + personalizacja planu (`/start`), potem Faza 1 (Blok 1 lub Blok 4).
- **Plan na kolejny dzień:** uzupełni się po onboardingu (przy szybszym tempie kolejne dni robocze przesuwają się w górę, a zyskany dzień staje się buforem).
- **Aktywne pułapki do pilnowania:** do uzupełnienia po onboardingu.

---

## Harmonogram dzień po dniu (30.12.2026 – 15.01.2027)

### Faza 1: Szybkie, pewne punkty (30.12 – 02.01) — Blok 1 + Blok 4 (~30/70 pkt)
- [ ] **30.12 (śr, wolne, 2,5–3 h) — Blok 1: Liczniki i zegary (synch. vs asynch., NKB vs BCD)**
  - Przerobić `notatki/01_liczniki_i_zegary.md` i schematy prowadzącego (`liczniki.pdf` `s47–50`, `PTCw3_25.pdf` `s41–43`).
  - Narysować na kartce zegar Ziemi BCD (synchroniczny i asynchroniczny — Zad. 1.2 z `zadania/01_zestaw_startowy.md`) → `/sprawdz-kartke`.
- [ ] **31.12 (czw, Sylwester, 30–45 min) — Blok 1: Zegar obcej planety + zadania z kolokwiów (domknięcie bloku)**
  - Rozwiązać na kartce Zad. 1.1 (Kepler-PTC) + Zad. K1.1–K1.4 z `zadania/02_zadania_z_kolokwiow.md` (sekwencja `0,4,2,3,5` na T, mod-20 + RS + `Globalny_ENABLE`, test 3 przerzutników, zegar `24:60` w NKB) → `/sprawdz-kartke`.
- [ ] **01.01 (pt, Nowy Rok) — WOLNE** (0 min nauki).
- [ ] **02.01 (sob, weekend, 2,5–3 h) — Blok 4: Pamięci statyczne SRAM (całość)**
  - Przerobić `notatki/04_pamieci_statyczne_SRAM.md`, slajdy `PTCw_pamiec_25.pdf` `s2–6, 14–19` i przeklikać `narzedzia/kalkulator_sram.html`.
  - Rozwiązać na kartce Zad. 4.1–4.2 oraz Zad. K4.1–K4.3 z `zadania/02_zadania_z_kolokwiow.md` (`512×8b` z `16 B × 1 bit`, adres `300` znakiem `X`, czasy dostępu z `zadania_graficzne.html#K4.2` oraz przeplot parzyste/nieparzyste) → `/sprawdz-kartke`.

### Faza 2: Automaty synchroniczne (03.01 – 05.01) — Blok 2
- [ ] **03.01 (nd, weekend, 2,5–3 h) — Blok 2 (cz. 1): Grafy Mealy vs Moore + komparator UZ i ramkowanie**
  - Przerobić `notatki/02_automaty_synchroniczne.md` (sek. 1–2, 6) i przeklikać przykłady w `narzedzia/symulator_automatow.html`.
  - Rozwiązać na kartce Zad. 2.1a (`+2`) oraz autentyczne zadania K2.1–K2.3 (`16.01.2026`: komparator UZ od LSB/MSB z `C=1`, `×5` Mealy, `×4` Moore) → `/sprawdz-kartke`.
- [ ] **04.01 (pon, zajęcia, 1–1,5 h) — Blok 2 (cz. 2): Redukcja stanów + ramkowanie i błąd**
  - Przerobić `notatki/02_automaty_synchroniczne.md` (sek. 3) + slajdy `PTCW4_26.pdf` `s16–22`, `automaty.pdf` `s25–28` + `narzedzia/trener_redukcji.html`.
  - Rozwiązać na kartce Zad. 2.2 + Zad. K2.5 (`10.02.2026`: `+2` z bitem stopu i błędem `C=1`) lub K2.6 (`×2` w ZM, 9 stanów).
- [ ] **05.01 (wt, zajęcia, 1–1,5 h) — Blok 2 (cz. 3): Kodowanie, wzbudzenia D/JK/T, wielowejściowe i ROM**
  - Przerobić `notatki/02_automaty_synchroniczne.md` (sek. 4–5) + `automaty.pdf` `s36–40`.
  - Rozwiązać Zad. 2.1b (ROM), Zad. 2.3 (Gray + JK) oraz Zad. K2.4 (`26.02.2026`: parzystość + Gray + D z malejącymi wagami) i ROM dla `1 z N` (K2.3) → `/sprawdz-kartke`.

### Faza 3: Synteza wyższego rzędu RTL / ASM (06.01 – 09.01) — Blok 3 (50–64% kolokwium!)
- [ ] **06.01 (śr, Trzech Króli — wolne, 2,5–3 h) — Blok 3 (cz. 1): Uniwersalny BO z `M0` i diagram ASM**
  - Przerobić `notatki/03_synteza_wyzszego_rzedu_ASM_RTL.md` (całość, szczególnie sek. 6!) + wzorce (`NKB→BCD`, `NWD`, `liczba pierwsza`).
  - Rozwiązać na kartce **Zad. K3.1** (`16.01.2026`, 35 pkt: $Z^Z$ lub $2^Z$ na BO z `M0 -> {R1,R2,L,NOR}` + test dla `Z=0` i `Z=3`) → `/sprawdz-kartke`.
- [ ] **07.01 (czw, zajęcia, 1–1,5 h) — Blok 3 (cz. 2): Wyodrębnianie stanów ASM + BS w `1 z N` + ROM**
  - Przerobić `notatki/03_synteza_wyzszego_rzedu_ASM_RTL.md` (sek. 4A) + `ptc_cw5-6_26.pdf` `s23, s36–37`.
  - Rozwiązać na kartce **Zad. K3.2** (`16.01.2026`, 10 pkt: gotowy ASM na 3 i 5 stanów + `1 z N` + ROM), **K3.6–K3.7** (schematy 1:1 w `zadania_graficzne.html`) oraz Zad. K3.3 (`10.02.2026`: suma $N$ liczb z `READY`/`END`) → `/sprawdz-kartke`.
- [ ] **08.01 (pt, zajęcia, 1–1,5 h) — Blok 3 (cz. 3): BS w ROM + BO ze `SHR` / `U2/NKB`**
  - Przerobić `notatki/03_synteza_wyzszego_rzedu_ASM_RTL.md` (sek. 4B) + `ptc_w5_26swp.pdf` `s35–38`.
  - Rozwiązać na kartce Zad. 3.2 (ROM dla NWD) + Zad. K3.4 (średnia 4 liczb ze `SHR` i czas w taktach) i K3.5 (NWD z `U2/NKB`) → `/sprawdz-kartke`.
- [ ] **09.01 (sob, weekend, 2,5–3 h) — Blok 3 (cz. 4): Warianty z SRAM + Kolokwium próbne #1 (Wariant A: 4 bloki, 70 pkt)**
  - 1 h: przejrzeć układ z SRAM (`ptc_cw5-6_26.pdf` `s68–73`), dzielenie (`s75–77`), mnożenie (`ptcw_14_25v.pdf` `s19–22`) oraz Zad. K3.8 (filtr 3-próbkowy z SRAM).
  - 2 h: **Kolokwium próbne #1** (`egzamin` / `/sprawdz-kolokwium`, Wariant A — 4 bloki / 70 pkt, **1,5 h = 90 min** długopisem na kartce) + surowa ocena + wpis do `postep/bledy_do_powtorki.md`.

### Faza 4: Egzaminy próbne, bufory i łatanie dziur (10.01 – 15.01)
- [ ] **10.01 (nd, weekend — bufor, 2,5–3 h) — Łatanie dziur po #1 + trening pułapek**
  - Poprawić wszystkie błędne zadania z #1 na czysto bez podglądu.
  - Przećwiczyć 5 kluczowych pułapek: bit znaku MSB w komparatorze UZ, `NOR` na magistrali `M0` + generowanie stałych `1, 2` licznikiem `L`, `k=N` w ROM przy `1 z N`, `16 B × 1 bit` + zaznaczanie `X` wszystkich układów banku SRAM, reset godzin o `23:59:59`.
- [ ] **11.01 (pon, 2 h) — Kolokwium próbne #2 (Wariant B — Format 16.01.2026!)**
  - `/sprawdz-kolokwium` (Wariant B: 35 pkt uniwersalny BO/ASM + 10 pkt gotowy ASM + 25/15 pkt 3A/3B, **1,5 h = 90 min** na kartce) + ocena + aktualizacja `postep/bledy_do_powtorki.md`.
- [ ] **12.01 (wt, zajęcia — bufor, 1–1,5 h) — Dogrywka po #2 + sesja `/grill-me`**
  - Krótkie zadania z 1–2 najsłabszych podtematów + szybki wywiad `/grill-me` z pułapek egzaminacyjnych.
- [ ] **13.01 (śr, 2 h) — Kolokwium próbne #3 (próba generalna, 70 pkt)**
  - `egzamin` / `/sprawdz-kolokwium` w pełnych warunkach egzaminacyjnych (**1,5 h = 90 min**, zero notatek). Cel: ≥ 56/70 pkt w czasie.
- [ ] **14.01 (czw, 45–60 min) — Lekka powtórka (BEZ nowego materiału)**
  - Wpisz `ściąga` (wygeneruje `postep/sciaga_przed_kolokwium.md`), przejrzyj `postep/bledy_do_powtorki.md` + checklistę; szybki `quiz` na rozgrzewkę z pamięci.
- [ ] **15.01 (pt, 13:30 / 15:10) — KOLOKWIUM PTC część 2** (rano maks. 15 min rzutu oka na `postep/bledy_do_powtorki.md`).

> **Plan awaryjny przy poślizgu:** Dni **10.01** i **12.01** to wbudowane bufory. Jeśli wypadnie dzień w tygodniu roboczym (`04–08.01`), przesuwasz temat o 1 dzień i nadrabiasz w niedzielę `10.01`. Minimalny pakiet na pewne zaliczenie (~42–48/70 pkt): Blok 1 + Blok 4 + redukcja/ROM z Bloku 2 + kodowanie `1 z N` z Bloku 3.

---

## Checklista umiejętności egzaminacyjnych

- [ ] **(Blok 1)** Odróżniam i rysuję kaskadę liczników **synchronicznych** (`CLK` + `CE` przez AND) vs **asynchronicznych** (zbocza opadające).
- [ ] **(Blok 1)** Projektuję zegar w **BCD** (osobno jedności i dziesiątki, reset o `23:59:59`) oraz w **NKB** (jeden licznik modulo).
- [ ] **(Blok 2)** Rozróżniam graf i schemat automatu **Mealy'ego** od **Moore'a** (1- i wielowejściowe, arytmetyka szeregowa, komparator).
- [ ] **(Blok 2)** Bezbłędnie redukuję automat tablicą równoważności (z propagacją kaskadową `X`).
- [ ] **(Blok 2 & 3)** Wyznaczam rozmiar, schemat i zawartość (BIN/HEX) pamięci **ROM** dla automatu oraz dla układu sterowania (BS) z ASM.
- [ ] **(Blok 3)** Projektuję blok operacyjny (BO) z rejestrów, liczników, MUX/DEMUX, sumatora, komparatora i SRAM/ROM.
- [ ] **(Blok 3)** Tworzę diagram ASM (prostokąt/romb/owal bez konfliktu zapisu i testu), wyodrębniam stany i zapisuję równania **1 z N**.
- [ ] **(Blok 4)** Obliczam liczbę modułów SRAM (`K_szer × K_gl`), rysuję wydłużenie słowa + rozszerzenie przestrzeni z dekoderem i `GCS'` oraz wyznaczam bank i adres wewnętrzny przy adresowaniu blokowym i przeplocie.
