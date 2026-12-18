---
name: sprawdz-kartke
description: Sprawdza odręczne rozwiązania i zdjęcia schematów z kartki (wklejone w czat lub wrzucone do zadania/dzienne/, w tym .HEIC z iPhone'a) według checklisty egzaminacyjnej PTC cz. 2, bez halucynowania nieczytelnych podpisów.
---

# Instrukcja trybu: Sprawdzanie zdjęcia z kartki

Użyj tego skilla zawsze, gdy student wklei zdjęcie w czat albo wskaże plik w `zadania/` lub `zadania/dzienne/`.

## 1. Oszczędny i bezproblemowy odczyt zdjęcia
Obsługuj 3 sposoby przekazania zdjęcia (wybieraj **wyłącznie 1 zdjęcie naraz**):
1. **Wklejone bezpośrednio w czat** (`Cmd+V` / drag & drop) — analizuj od razu.
2. **Student napisał „sprawdź najnowsze”** — pobierz wyłącznie najnowszy plik z `zadania/dzienne/` (np. `ls -t zadania/dzienne/ | grep -v '^\.gitkeep$' | head -n 1`) bez przeglądania starych zdjęć.
3. **Konkretna ścieżka pliku** — otwórz `read_file` tylko ten plik.
- **Konwersja `.HEIC` (iPhone na macOS):** jeśli wskazany plik ma rozszerzenie `.heic` / `.HEIC`, przed `read_file` przekonwertuj go lekko do `/tmp/ptc_kartka.jpg` poleceniem `sips -s format jpeg "<plik>" --out /tmp/ptc_kartka.jpg` i otwórz plik `.jpg` z `/tmp/`.

## 2. Krok obowiązkowy: Transkrypcja tego, co widać
Zanim ocenisz poprawność, w 3–6 zwięzłych punktach wypisz **co dokładnie odczytałeś z kartki** (bloki, połączenia, etykiety sygnałów, wartości w tabelach).
- Jeśli fragment jest niewyraźny lub ucięty, **nie zgaduj** — zaznacz wprost `[nieczytelne: ...]` i dopytaj.

## 3. Checklista błędów wg bloku
- **Blok 1 (Liczniki/zegary):** wspólny `CLK` vs kaskadowe zbocza opadające; bramki AND dla `CE` i `Globalny_ENABLE`; reset godzin o `23:59:59` (a nie `23:00:00`); NKB vs BCD (osobne liczniki jedności i dziesiątek); zatrzask RS (skrzyżowane NAND + słowny mechanizm podtrzymania) + AND z `INIT'`; stany `d(...)` i wagi przy syntezie na T.
- **Blok 2 (Automaty):** kompletność wyjść `0`/`1` (lub `2^m` kombinacji z ramkowaniem `C`/`A`/`X`) z każdego stanu; Moore (wyjście w kółku) vs Mealy (na łuku `we/wy`); odwrócona relacja na **bicie znaku MSB w UZ** (`0 > 1`); propagacja kaskadowa `X` w tablicy równoważności; kolejność malejących wag przy `Σ(...)`; rozmiar ROM (uwaga: przy `1 z N` jest $k=N$ bitów stanu!); poprawność testu śladu (`S0 S1 ...`).
- **Blok 3 (ASM/RTL):** prostokąt (Moore) vs romb (decyzja, jawne `0`/`1`) vs owal (Mealy); zakaz powtarzania tego samego sygnału w prostokącie, rombie i owalu tego samego stanu (`ptc_w5_26swp.pdf` s. 26); brak jednoczesnej modyfikacji rejestru i testowania jego nowej wartości w tym samym stanie; w BO ze wspólną magistralą `M0 -> {R1,R2,L,NOR}` — czy `M0` ustawiono na właściwe źródło przed testem `ZERO` (brak konfliktu `M0=1` i `M0=4`!); osobny stan `READY`/`END`; poprawne elipsy (w tym legalne stany decyzyjne) i równania `1 z N`; symulacja przypadku brzegowego `Z=0`.
- **Blok 4 (SRAM):** zamiana bajtów na słowa (np. `16 B × 1 bit = 128 słów`, nie 16!); poprawna liczba modułów (`K_szer × K_gl`); oznaczenie szerokości bitowej magistral; dekoder z `GCS'`; poziomy aktywne `CS'`, `WE'`, `OE'`; zaznaczenie znakiem `X` **wszystkich** układów w banku dla szukanego adresu; przeplot oraz wzory czasowe `tAA, tACS, tAW, tDW, tCW, tWP`.
- **Higiena kartki (wymogi profesora):** czy skreślenia są czytelnie opisane (wskazana ostateczna postać)?

## 4. Informacja zwrotna (sokratejska)
1. **Co jest dobrze:** konkretne elementy poprawne na rysunku.
2. **Gdzie jest problem:** wskaż dokładnie element (3-stopniowy *fading scaffolding*: lokalizacja → pytanie naprowadzające → wzorzec dopiero po próbie, chyba że to końcowa ocena kolokwium).
3. **Weryfikacja obliczeń:** dla tabel przejść, ROM i mapowania adresów sprawdź rachunki krótkim jednolinijkowcem `python3`.
4. **Dziennik błędów:** istotne potknięcie dopisz w 1 linii (`+1d/+3d/+7d`) do `postep/bledy_do_powtorki.md`.
