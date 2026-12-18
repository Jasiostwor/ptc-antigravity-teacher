---
name: pdf-materialy
description: Oszczędne tokenowo wyszukiwanie i podgląd konkretnych slajdów z PDF-ów wykładowych profesora w materialy/ za pomocą notatki/indeks_slajdow.md i narzedzia/pdf_slajd.swift (lub pdf_slajd.py).
---

# Instrukcja trybu: Oszczędny dostęp do PDF-ów (`materialy/`)

**Twarda zasada (egzekwowana także hookiem `PreToolUse`):** NIGDY nie wywołuj `read_file` na całych plikach PDF z `materialy/` (mają łącznie 557 stron). Zamiast tego działaj w 3 krokach (na macOS: `swift narzedzia/pdf_slajd.swift`, na Windows/Linux lub uniwersalnie: `python3 narzedzia/pdf_slajd.py`):

## Krok 1: Zlokalizuj numer slajdu
- Przeczytaj `notatki/indeks_slajdow.md` (lub jego fragment dla danego bloku), aby znaleźć dokładny plik i numer slajdu.
- Jeśli szukasz konkretnego hasła/symbolu w zakresie PTC cz. 2:
  ```bash
  swift narzedzia/pdf_slajd.swift search "<fraza>"
  # lub cross-platform:
  python3 narzedzia/pdf_slajd.py search "<fraza>"
  ```
  (Automatycznie pomija slajdy spoza zakresu: mikrokod, DRAM, Cache/CAM oraz pliki z cz. 1).

## Krok 2: Najpierw tekst (prawie 0 tokenów)
- Wyciągnij tekst tylko wskazanych slajdów (1–4 slajdy naraz):
  ```bash
  swift narzedzia/pdf_slajd.swift text <plik.pdf> <zakres>
  ```
  Przykłady: `text PTCw_pamiec_25.pdf 16-17`, `text liczniki.pdf 47,49`.

## Krok 3: Obraz tylko dla schematów / grafów / ASM
- Jeśli na slajdzie kluczowy jest rysunek (schemat bramek, BO, diagram ASM, graf przejść), wyrenderuj **tylko ten 1 slajd** do PNG w `/tmp/`:
  ```bash
  swift narzedzia/pdf_slajd.swift render <plik.pdf> <strona>
  ```
- Następnie otwórz narzędziem `read_file` **wyłącznie wygenerowany plik PNG** (ok. 100–200 KB).
- Pamiętaj: NIGDY nie modyfikuj i nie usuwaj żadnych plików w `materialy/`.
