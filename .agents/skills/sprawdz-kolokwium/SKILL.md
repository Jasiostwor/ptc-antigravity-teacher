---
name: sprawdz-kolokwium
description: Symulator kolokwium „PTC część 2” (1,5 h = 90 minut, 70 punktów — Wariant A 4-blokowy w stylu 14.01.2022 lub Wariant B w stylu 16.01.2026). Generuje realistyczny arkusz, opcjonalnie uruchamia timer, a potem surowo ocenia rozwiązania studenta wg zasad profesora.
---

# Instrukcja trybu: Symulator Kolokwium PTC cz. 2

## Faza 1: Generowanie arkusza próbnego *(uruchamiane też skrótem `egzamin`)*
Wygeneruj realistyczny, świeży arkusz kolokwialny w stylu profesora (**1,5 h = 90 minut, 70 punktów**) i zapisz go jako `zadania/kolokwium_probne_XX.md` (z kolejnym numerem — ignorowany przez `.gitignore`).

**Wybór formatu arkusza (oba warianty na 70 pkt / 90 min):** zaproponuj studentowi przez `ask_question` (albo stosuj naprzemiennie przy kolejnych próbach #1, #2, #3):
- **Wariant A — Pełny przekrój 4 bloków (70 pkt, 90 min — styl `14.01.2022`):**
  - **Zadanie 1 (15 pkt, ~15 min) — Liczniki i zegary:** Zegar Ziemi/planety (NKB lub BCD, synch. lub asynch., `INIT'`, opcjonalnie `Globalny_ENABLE`) LUB skracanie zakresu (np. mod 20) z opisem zatrzasku RS / synteza na przerzutnikach T z jawnymi wagami.
  - **Zadanie 2 (20 pkt, ~22 min) — Automaty synchroniczne (opcjonalnie wybór 2A pełne / 2B ratunkowe):** Graf (Mealy/Moore: komparator UZ od LSB/MSB z ramkowaniem `C=1`, analiza ciągu z bitem stopu/błędem, arytmetyka szeregowa `×K`/`+2`/`-3`/`×2` ZM) + obowiązkowy **test śladu (`S0 S1 ...`)** LUB redukcja tablicą równoważności + kodowanie (`Gray`/`1 z N`) + wzbudzenia `Σ(...)` z malejącymi wagami / rozmiar ROM.
  - **Zadanie 3 (20 pkt, ~28 min) — Synteza wyższego rzędu (RTL / ASM):** Podany schemat BO (w tym wariant z uniwersalną magistralą `M0 -> {R1, R2, L, NOR}` lub rejestrami `SHR`/komparatorem) → sieć działań + sygnały + diagram ASM (minimalna liczba stanów, osobny stan `READY`/`END`) + **test symulacyjny dla 2 przypadków brzegowych** LUB gotowy ASM → wyodrębnienie stanów + równania `1 z N` + rozmiar ROM. **ZAKAZ mikrokodu!**
  - **Zadanie 4 (15 pkt, ~15 min) — Pamięci statyczne SRAM:** Budowa struktury (w tym pułapka modułów w bajtach przy słowie 1-bitowym), schemat magistral z szerokościami bitowymi, `GCS'`, zaznaczenie znakiem `X` wszystkich modułów dla podanego adresu (wariant blokowy lub przeplot) + opcjonalnie krótkie pytanie o czasy dostępu (`tAA, tACS, tAW, tDW, tCW, tWP`).
- **Wariant B — Format dużej syntezy BO/ASM + wybór 3A/3B (70 pkt, 90 min — styl `16.01.2026`):**
  - **Zadanie 1 (35 pkt, ~40 min):** Podany 8-bitowy BO ze wspólną magistralą `M0 -> {R1, R2, L, NOR}` i blokiem `A*B` lub `A+B` → (1) sieć działań i sygnały (15 pkt), (2) minimalny diagram ASM z `S0` na `START=1` i osobnym stanem `READY=1`/`END=1` (15 pkt), (3) test symulacyjny dla 2 danych (w tym brzegowe `0`, 5 pkt).
  - **Zadanie 2 (10 pkt, ~15 min):** Gotowy diagram ASM → zaznaczenie wskazanej liczby stanów (wykorzystując legalne kształty stanu, w tym samą klatkę decyzyjną + owal) + równania `1 z N` (D) i wyjść + rozmiar pamięci ROM dla tych funkcji (z uzasadnieniem linii adresowych i danych).
  - **Zadanie 3A (25 pkt, ~25 min) LUB 3B (15 pkt — „wersja ratunkowa”):** 3A to wielowejściowy automat (np. komparator UZ od LSB/MSB z `C=1`, dodawanie z bitem stopu i błędem `C=1`, mnożenie `×2` w ZM) z grafem minimalnym, tablicą i testem śladu; 3B to 1-wejściowy automat arytmetyczny (`×5` Mealy / `×4` Moore / `-3` UZ).
- *(W obu wariantach zostaje ~10 min na sprawdzenie pułapek i higienę kartki!)*

**Nagłówek egzaminacyjny i grafika 1:1 w arkuszu:** dodaj na górze zasady profesora (oddzielne kartki z numerem zadania, imieniem, indeksem i datą; opisanie wszelkich skreśleń; ocena proporcjonalna do zakresu opanowanych umiejętności). **Każde zadanie oparte na schemacie BO, diagramie ASM lub wykresach SRAM MUSI zawierać pełną grafikę** — przy zadaniach bazujących na oryginalnych schematach z banku (`K3.1–K3.7`, `K4.2`) osadź bezpośrednio wektorowy SVG 1:1 (`![...](schematy/*.svg)`) + link do `narzedzia/zadania_graficzne.html#<ID>` (z trybem druku), a dla zupełnie nowych schematów narysuj kompletny diagram **Mermaid** (`[]` prostokąt, `{}` romb, `([])` owal — nigdy sam opis tekstowy)!

**Weryfikacja zadań przed oddaniem arkusza:** Jeśli zadanie zawiera obliczenia (arytmetyka szeregowa, komparator UZ, tabela równoważności, ślady BO/ASM, zawartość ROM, mapowanie/czasy SRAM), zweryfikuj ich spójność krótkim skryptem `python3`.

Nie pokazuj jeszcze odpowiedzi! Przypomnij studentowi, żeby rozwiązał arkusz **długopisem na kartce w 1,5 h (90 minut)**, a potem wkleił zdjęcia w czat lub wrzucił do `zadania/dzienne/`.
- **Opcjonalny timer:** zapytaj przez `ask_question`, czy masz ustawić wbudowany timer Antigravity (`schedule`: przypomnienie po **75 min** „zostało 15 minut na sprawdzenie!” oraz koniec po **90 min**), czy student mierzy czas w `narzedzia/index.html` / na telefonie.

## Faza 2: Surowa, egzaminacyjna ocena
Gdy student odda odpowiedzi / zdjęcia:
1. Dla zdjęć najpierw zastosuj krok transkrypcji ze skilla `sprawdz-kartke` (w tym konwersję `.HEIC` na macOS).
2. Wszystkie obliczenia w kluczu (tabele przejść, ślady, redukcje, HEX/BIN w ROM, przeplot i czasy SRAM) potwierdź w `python3`.
3. **Zasada oceniania profesora:** oceniaj rozwiązania częściowo niepoprawne **proporcjonalnie do zakresu opanowanych umiejętności**, a nie do procentu zapisanej kartki (np. narysowanie ładnej tabeli z pomylonym bitem znaku UZ nie daje 90% punktów!). Podaj dokładne rozbicie za co poszły punkty, a gdzie zostały ucięte.
4. Pilnuj autentycznych pułapek punktowych profesora (2021–2026):
   - brak podanych argumentów lub **kolejności malejących wag** przy funkcjach `Σ(...)`,
   - pomylenie poziomów aktywnych (`CS'`, `WE'`, `INIT'`), brak `GCS'` lub niezaznaczenie znakiem `X` **wszystkich** układów w banku SRAM (oraz mylenie `16 B × 1 bit` z 16 słowami zamiast 128!),
   - w komparatorze UZ: brak odwrócenia relacji na **bicie znaku MSB** (`0 > 1`!),
   - w ROM dla kodowania `1 z N`: wpisanie $\lceil\log_2 N\rceil$ zamiast **$k = N$** linii stanu w adresie,
   - w uniwersalnym BO (`M0 -> {R1, R2, L, NOR}`): test `ZERO` bez ustawienia `M0` na badane źródło albo równoczesne mnożenie/sumowanie (`M0=1`) i badanie `L==0` (`M0=4`), brak osobnego stanu `READY`/`END`, brak testu przypadku brzegowego `Z=0`,
   - w ASM: pomylenie prostokąta (Moore) z owalem (Mealy), powtórzenie tego samego sygnału w prostokącie/rombie/owalu tego samego stanu (`ptc_w5_26swp.pdf` s. 26), brak jawnej konwencji `0`/`1` na rombach, jednoczesna modyfikacja i test nowej wartości rejestru w tym samym takcie,
   - w redukcji i zegarach: pominięcie kaskadowego `X` w tablicy równoważności; reset godzin BCD o `23:00:00` zamiast `23:59:59`; brak opisania skreśleń.
5. Podsumuj wynik całkowity (**`X / 70 pkt`**), wskaż 3 najważniejsze rzeczy do poprawy, zaktualizuj szacunek gotowości w `postep/plan_nauki.md` i dopisz wykryte błędy do `postep/bledy_do_powtorki.md`.
