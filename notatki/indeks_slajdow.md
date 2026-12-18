# Indeks slajdów PDF — PTC część 2

**Zasada oszczędności:** NIE otwieraj całych PDF-ów przez `read_file`. Znajdź tu dokładny numer slajdu, a potem użyj:
- tekst: `swift narzedzia/pdf_slajd.swift text <plik.pdf> <strony>`
- obraz schematu (1 slajd): `swift narzedzia/pdf_slajd.swift render <plik.pdf> <strona>` → potem `read_file` na wygenerowanym PNG w `/tmp/`
- szukanie w zakresie cz. 2: `swift narzedzia/pdf_slajd.swift search "<fraza>"`

---

## Blok 1: Liczniki i łączenie (zegary)

### `materialy/liczniki.pdf` (52 str. — ćwiczenia)
- `s2–s15`: Sygnały, stany przejściowe, przerzutniki D/JK/T, zerowanie asynchroniczne/synchroniczne, symbol licznika.
- `s16–s25`: Liczniki asynchroniczne (`mod 2`, `mod 2^n`, w górę/dół, stany rzeczywiste, **szeregowe łączenie asynchroniczne s24–s25**).
- `s26–s32`: Liczniki synchroniczne (`CE`, `TC`, **łączenie synchroniczne s30–s32**).
- `s33–s38`: Synteza licznika synchronicznego (D, JK, T).
- `s39–s46, s51`: Skracanie zakresu (synchroniczne vs asynchroniczne, filtracja hazardu zatrzaskiem RS).
- **`s47–s48`**: **Asynchroniczny licznik godzin i minut doby w BCD** (schematy prowadzącego!).
- **`s49–s50`**: **Synchroniczny licznik godzin i minut doby w BCD** (schematy prowadzącego!).
- `s52`: Lista zagadnień z liczników.

### `materialy/PTCw3_25.pdf` (43 str. — wykład, **tylko wybrane slajdy**)
- `s26–s30`: Rejestry równoległe, szeregowe/przesuwające, licznik pierścieniowy (przydatne też do BO w Bloku 3).
- `s33–s40`: Liczniki asynchroniczne/synchroniczne, skracanie zakresu.
- **`s41–s43`**: **Licznik BCD godzin i minut doby** (wersja wykładowa: synchroniczna i asynchroniczna).
- ❌ **POMIJAJ:** `s1–s25` (podstawy cz. 1 / czasy `ts`/`th`), `s31–s32` (licznik pseudopierścieniowy).

---

## Blok 2: Automaty synchroniczne (Mealy, Moore, redukcja, ROM)

### `materialy/PTCW4_26.pdf` (31 str. — wykład)
- `s2–s5`: Struktura Moore vs Mealy, **sumator szeregowy** (Mealy s3, Moore s4, graf s5).
- `s6–s15`: Procedura projektowania + **wykrywanie sekwencji `1101`** (Moore s7–s13, Mealy s14–s15).
- `s16–s22`: **Redukcja stanów (tablica równoważności)** — definicja s16–s17, przykład Moore s18–s21, Mealy s22.
- `s23`: Zasady kodowania stanów.
- `s24–s30`: Przykład 2: **Sterowany generator impulsów** (2 wejścia `IN1, IN0`, graf, tablica, funkcje JK, schemat).
- `s31`: Zadania domowe / warianty.

### `materialy/automaty.pdf` (41 str. — ćwiczenia)
- `s2–s3`: Struktury Moore vs Mealy.
- `s4–s13`: Przykład 1: **Zamiana NKB → U2** (Moore s6–s9 na D i JK; Mealy s10–s13).
- `s14–s18`: Przykład 2: **Dodaj 1 (`A → A+1` w NKB)** (Moore s15–s17, Mealy s18).
- `s19–s20`: Przykład 3: **Odejmij 1 (`A → A-1` w UZ)** (Mealy).
- `s21–s24`: Przykład 4 i 5: **Mnożenie `*3` w NKB** (1 wejście s21–s22, 2 wejścia s23–s24).
- `s25–s28`: Przykład 6: **Redukcja stanów nadmiarowych** (tablica równoważności).
- `s29–s35`: Przykład 7: **Odejmowanie 3 (`A → A-3` w UZ)** + minimalizacja stanów (s35).
- **`s36–s40`**: **Implementacja automatów w pamięci ROM** (Moore s38–s39, Mealy s40).

---

## Blok 3: Synteza wyższego rzędu (RTL, BO, ASM, BS)

### `materialy/ptc_w5_26swp.pdf` (56 str. — wykład)
- `s3–s14`: Metodologia RTL, mikrooperacje przesłań i arytmetyczne, synteza układu operacyjnego.
- `s15–s23`: **Przykład 1: Konwersja NKB → BCD (Double Dabble)** — algorytm i schemat BO.
- `s24–s34`: **Diagram ASM dla NKB → BCD**, tablica przejść, kodowanie Gray + dekoder 1zN, funkcje wyjść, struktura współpracy BO+BS.
- **`s35–s38`**: **Układ sterowania (BS) na pamięci ROM + rejestr** (schemat i wyznaczanie zawartości ROM).
- `s46–s53`: **Przykład 2: Algorytm NWD** — układ `|A-B|`, BO (s50–s51), diagram ASM i kodowanie `1 z N` (s52–s53).
- ❌ **POMIJAJ (mikrokod):** `s39–s45` oraz `s54–s56`.

### `materialy/ptc_cw5-6_26.pdf` (98 str. — ćwiczenia)
- `s2–s14`: Operacje RTL na rejestrze/liczniku, MUX, sumator/subtraktor, ładowanie i sortowanie.
- `s15–s19`: **Test liczby pierwszej** — algorytm i BO.
- `s20–s38`: **Diagramy ASM dla testu liczby pierwszej**, wyodrębnianie stanów, redukcja sygnałów, równania `1 z N` (s36–s37), tablica przejść (s38).
- `s58–s63`: **Algorytm NWD** — BO, diagram ASM, funkcje wzbudzeń i wyjść.
- `s67–s73`: **Przykład z pamięcią statyczną SRAM** (cykle odczytu/zapisu + BO + ASM).
- `s75–s77`: **Dzielenie liczb** (BO + ASM).
- `s78–s81`: **Mnożenie 2 liczb dodatnich w NKB** (2 warianty BO).
- `s82`: Zamiana zawartości pamięci (adresowanie).
- `s83–s98`: Uniwersalny układ przetwarzania danych.
- ❌ **POMIJAJ (mikrokod):** `s39–s57`, `s64–s66`, `s74`.

### `materialy/ptcw_14_25v.pdf` (22 str. — wykład uzupełniający)
- `s2`: Sumator szeregowy (iteracja w czasie).
- `s13–s22`: **Sekwencyjny układ mnożący** (algorytm, BO, przesunięcie, diagram ASM s22).
- ❌ **POMIJAJ:** `s3–s12` (sumatory równoległe CLA, mnożenie kombinacyjne/matrycowe).

---

## Blok 4: Pamięci półprzewodnikowe statyczne SRAM

### `materialy/PTCw_pamiec_25.pdf` (28 str. — wykład)
- **`s2–s6`**: **Pamięci statyczne SRAM** — komórka, schemat blokowy, cykle odczytu (`CS'`, `OE'`) i zapisu (`CS' + WE'`).
- **`s14–s19`**: **Parametry pojemności, linie adresowe, łączenie modułów SRAM** (przykłady 1 i 2, wydłużanie słowa, rozszerzanie przestrzeni, `GCS'`, dekoder).
- ❌ **POMIJAJ:** `s7–s13` (DRAM) oraz `s20–s28` (Cache / CAM / pamięci skojarzeniowe).

---

## Przykładowe zadania egzaminacyjne 2026 (opcjonalny PDF w `materialy/`)

### `materialy/przykladowe zadania 2026.pdf` (4 str. — **egzamin z całego PTC 1+2; tylko wybrane zadania dotyczą cz. 2!**)
- **`s2`** *(Blok 4 — SRAM)*: **Wykresy czasowe odczytu i zapisu SRAM** + zadanie liczbowe (`tAA=10, tACS=17, tDW=8, tAW=10, tCW=10, tWP=10`).
- **`s3` (dół)** *(Blok 1 — Liczniki)*: Test wielokrotnego wyboru o liczniku z 3 przerzutników (pierścieniowy, Gray, `1 z N`, NKB, stany przejściowe; pomiń opcje o pseudopierścieniowym).
- **`s4` (środek)** *(Blok 2/3 — ROM)*: Realizacja multipleksera (2 wejścia adresowe, 16 wejść danych) w pamięci ROM (min. liczba linii adresowych i danych).
- ❌ **POMIJAJ na kolokwium cz. 2 (cz. 1 lub egzamin ogólny):** `s1` (mnożenie matrycowe, CLA, sumator iteracyjny `-1`, opóźnienia inercyjne/transportowe), `s3` (góra: optymalizacja łączna `F1, F2`), `s4` (góra: automat mikroprogramowany/mikrokod; dół: `X NOR Y` na MUX-ach, D→JK).

---

## Pliki z PTC cz. 1 (NIE używać domyślnie — 251 stron poza zakresem cz. 2)
`ptc1_25.pdf` (76 str.), `PTCw2_25.pdf` (43 str., ewentualnie tylko jako referencja do MUX/DEMUX/komparatora), `funkcje_boolowskie_25_26.pdf` (40 str.), `liczby_binarna_26_27.pdf` (24 str.), `przyklady_25_cw1.pdf` (3 str.).
