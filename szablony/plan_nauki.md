# Plan nauki i mapa postępów — PTC część 2

**Cel:** Zaliczenie kolokwium **15.01.2027 (pt, 13:30 / 15:10)** — start nauki **30.12.2026 (śr)** (16 dni, łącznie ~24–30 h).
**Budżet czasu:** 2–3 h w dni wolne/weekendy, 1–1,5 h w dni z zajęciami, 30–45 min w Sylwestra (31.12), wolny Nowy Rok (01.01).

## Aktualny status (szybki start nowej sesji)
- **Ostatnio ukończone:** brak (świeży start — wpisz `/plan` + `start` w pierwszym czacie).
- **Gotowość (szacunek):** `0/30 pkt` (Blok 1: 0/7 | Blok 2: 0/9 | Blok 3: 0/8 | Blok 4: 0/6).
- **Następny krok:** Onboarding + personalizacja planu (`/start`), potem Faza 1 (Blok 1 lub Blok 4).
- **Aktywne pułapki do pilnowania:** do uzupełnienia po onboardingu.

---

## Harmonogram dzień po dniu (30.12.2026 – 15.01.2027)

### Faza 1: Szybkie, pewne punkty (30.12 – 02.01) — Blok 1 + Blok 4 (~13/30 pkt)
- [ ] **30.12 (śr, wolne, 2,5–3 h) — Blok 1: Liczniki i zegary (synch. vs asynch., NKB vs BCD)**
  - Przerobić `notatki/01_liczniki_i_zegary.md` i schematy prowadzącego (`liczniki.pdf` `s47–50`, `PTCw3_25.pdf` `s41–43`).
  - Narysować na kartce zegar Ziemi BCD (synchroniczny i asynchroniczny — Zad. 1.2 z `zadania/01_zestaw_startowy.md`) → `/sprawdz-kartke`.
- [ ] **31.12 (czw, Sylwester, 30–45 min) — Blok 1: Zegar obcej planety (domknięcie bloku)**
  - Rozwiązać na kartce Zad. 1.1 (`zadania/01_zestaw_startowy.md`: Kepler-PTC w NKB i BCD) → `/sprawdz-kartke`.
- [ ] **01.01 (pt, Nowy Rok) — WOLNE** (0 min nauki).
- [ ] **02.01 (sob, weekend, 2,5–3 h) — Blok 4: Pamięci statyczne SRAM (całość)**
  - Przerobić `notatki/04_pamieci_statyczne_SRAM.md`, slajdy `PTCw_pamiec_25.pdf` `s2–6, 14–19` i przeklikać `narzedzia/kalkulator_sram.html`.
  - Rozwiązać na kartce Zad. 4.1 (8 KiB z modułów 1Ki×8b) i Zad. 4.2 (przeplot adresów + `GCS'`) → `/sprawdz-kartke`.

### Faza 2: Automaty synchroniczne (03.01 – 05.01) — Blok 2
- [ ] **03.01 (nd, weekend, 2,5–3 h) — Blok 2 (cz. 1): Grafy Mealy vs Moore**
  - Przerobić `notatki/02_automaty_synchroniczne.md` (sek. 1–2) i przeklikać wszystkie przykłady w `narzedzia/symulator_automatow.html`.
  - Narysować samodzielnie grafy: detektor sekwencji (z nakładaniem i bez), komparator szeregowy, szeregowe `+2` (Zad. 2.1a).
- [ ] **04.01 (pon, zajęcia, 1–1,5 h) — Blok 2 (cz. 2): Redukcja stanów (tablica równoważności)**
  - Przerobić `notatki/02_automaty_synchroniczne.md` (sek. 3) + slajdy `PTCW4_26.pdf` `s16–22`, `automaty.pdf` `s25–28` + `narzedzia/trener_redukcji.html`.
  - Rozwiązać na kartce Zad. 2.2 + 2 dodatkowe redukcje (1 Moore, 1 Mealy z kaskadową propagacją `X`).
- [ ] **05.01 (wt, zajęcia, 1–1,5 h) — Blok 2 (cz. 3): Kodowanie, wzbudzenia D/JK/T, wielowejściowe i ROM**
  - Przerobić `notatki/02_automaty_synchroniczne.md` (sek. 4–5) + `automaty.pdf` `s36–40`.
  - Rozwiązać Zad. 2.1b (ROM) i Zad. 2.3 (automat wielowejściowy + Gray + JK z jawnymi wagami) → `/sprawdz-kartke`.

### Faza 3: Synteza wyższego rzędu RTL / ASM (06.01 – 09.01) — Blok 3
- [ ] **06.01 (śr, Trzech Króli — wolne, 2,5–3 h) — Blok 3 (cz. 1): Ścieżka danych (BO) i diagram ASM**
  - Przerobić `notatki/03_synteza_wyzszego_rzedu_ASM_RTL.md` (sek. 1–3, 5).
  - Przeanalizować wzorcowe BO + ASM: NKB→BCD (`ptc_w5_26swp.pdf` `s22–28`), test liczby pierwszej (`ptc_cw5-6_26.pdf` `s15–26`), NWD (`ptc_w5_26swp.pdf` `s50–52`).
- [ ] **07.01 (czw, zajęcia, 1–1,5 h) — Blok 3 (cz. 2): Stany ASM + BS w kodzie `1 z N`**
  - Przerobić `notatki/03_synteza_wyzszego_rzedu_ASM_RTL.md` (sek. 4A) + `ptc_cw5-6_26.pdf` `s36–37`.
  - Rozwiązać na kartce Zad. 3.1 (Suma N liczb: diagram ASM + elipsy stanów + równania `1 z N`) → `/sprawdz-kartke`.
- [ ] **08.01 (pt, zajęcia, 1–1,5 h) — Blok 3 (cz. 3): BS w pamięci ROM + NKB/Gray**
  - Przerobić `notatki/03_synteza_wyzszego_rzedu_ASM_RTL.md` (sek. 4B) + `ptc_w5_26swp.pdf` `s35–38`.
  - Rozwiązać na kartce Zad. 3.2 (ROM dla NWD: rozmiar + wybrane wiersze BIN/HEX) → `/sprawdz-kartke`.
- [ ] **09.01 (sob, weekend, 2,5–3 h) — Blok 3 (cz. 4): Warianty BO/ASM + Kolokwium próbne #1**
  - 1 h: przejrzeć układ z SRAM (`ptc_cw5-6_26.pdf` `s68–73`), dzielenie (`s75–77`), mnożenie (`ptcw_14_25v.pdf` `s19–22`).
  - 2 h: **Kolokwium próbne #1** (`/sprawdz-kolokwium`, **1,5 h = 90 min** długopisem na kartce) + surowa ocena + wpis do `postep/bledy_do_powtorki.md`.

### Faza 4: Egzaminy próbne, bufory i łatanie dziur (10.01 – 15.01)
- [ ] **10.01 (nd, weekend — bufor, 2,5–3 h) — Łatanie dziur po #1 + trening pułapek**
  - Poprawić wszystkie błędne zadania z #1 na czysto bez podglądu.
  - Przećwiczyć 4 klasyczne pułapki: reset godzin o `23:59:59`, automat wielowejściowy (`PTCW4_26.pdf` `s24–28`), konflikt zapisu i testu w tym samym stanie ASM, nietypowy przeplot SRAM.
- [ ] **11.01 (pon, 2 h) — Kolokwium próbne #2**
  - `/sprawdz-kolokwium` (**1,5 h = 90 min** na kartce, warianty przeciwne do #1) + ocena + aktualizacja `postep/bledy_do_powtorki.md`.
- [ ] **12.01 (wt, zajęcia — bufor, 1–1,5 h) — Dogrywka po #2 + sesja `/grill-me`**
  - Krótkie zadania z 1–2 najsłabszych podtematów + szybki wywiad `/grill-me` z pułapek egzaminacyjnych.
- [ ] **13.01 (śr, 2 h) — Kolokwium próbne #3 (próba generalna)**
  - `/sprawdz-kolokwium` w pełnych warunkach egzaminacyjnych (**1,5 h = 90 min**, zero notatek). Cel: ≥ 24/30 pkt w czasie.
- [ ] **14.01 (czw, 45–60 min) — Lekka powtórka (BEZ nowego materiału)**
  - Wpisz `ściąga` (wygeneruje `postep/sciaga_przed_kolokwium.md`), przejrzyj `postep/bledy_do_powtorki.md` + checklistę; 15 min rozgrzewki z pamięci.
- [ ] **15.01 (pt, 13:30 / 15:10) — KOLOKWIUM PTC część 2** (rano maks. 15 min rzutu oka na `postep/bledy_do_powtorki.md`).

> **Plan awaryjny przy poślizgu:** Dni **10.01** i **12.01** to wbudowane bufory. Jeśli wypadnie dzień w tygodniu roboczym (`04–08.01`), przesuwasz temat o 1 dzień i nadrabiasz w niedzielę `10.01`. Minimalny pakiet na pewne zaliczenie (~20–22/30 pkt): Blok 1 + Blok 4 + redukcja/ROM z Bloku 2 + kodowanie `1 z N` z Bloku 3.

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
