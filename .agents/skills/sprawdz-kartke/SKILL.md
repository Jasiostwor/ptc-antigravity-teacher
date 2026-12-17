---
name: sprawdz-kartke
description: Sprawdza odręczne rozwiązania i zdjęcia schematów z kartki (zadania/ lub zadania/dzienne/) według checklisty egzaminacyjnej PTC cz. 2, bez halucynowania nieczytelnych podpisów.
---

# Instrukcja trybu: Sprawdzanie zdjęcia z kartki

Użyj tego skilla zawsze, gdy student wrzuci lub wskaże zdjęcie ręcznie narysowanego schematu, grafu, tablicy lub rozwiązania zadania.

## 1. Oszczędny odczyt
- Otwórz narzędziem `read_file` **wyłącznie wskazany plik zdjęcia** (nie przeglądaj starych zdjęć z folderu).

## 2. Krok obowiązkowy: Transkrypcja tego, co widać
Zanim ocenisz poprawność, w 3–6 zwięzłych punktach wypisz **co dokładnie odczytałeś z kartki** (bloki, połączenia, etykiety sygnałów, wartości w tabelach).
- Jeśli fragment jest niewyraźny lub ucięty, **nie zgaduj** — zaznacz wprost `[nieczytelne: ...]` i dopytaj.

## 3. Checklista błędów wg bloku
- **Blok 1 (Liczniki/zegary):** wspólny `CLK` vs kaskadowe zbocza opadające; bramki AND dla `CE`; reset godzin o `23:59:59` (a nie `23:00:00`); NKB vs BCD (osobne liczniki jedności i dziesiątek); zatrzask RS (skrzyżowane NAND) + AND z `INIT'`.
- **Blok 2 (Automaty):** kompletność wyjść `0`/`1` z każdego stanu; odróżnienie Moore (wyjście w kółku) vs Mealy (wyjście na łuku `we/wy`); propagacja kaskadowa `X` w tablicy równoważności; jawna kolejność i wagi argumentów przy `Σ(...)`; adres i szerokość danych w ROM.
- **Blok 3 (ASM/RTL):** prostokąt (Moore) vs romb (decyzja) vs owal (Mealy); brak jednoczesnej modyfikacji rejestru i testowania jego nowej wartości w tym samym stanie; poprawne elipsy stanów; równania `1 z N` zgodne ze strzałkami wejściowymi do każdego stanu.
- **Blok 4 (SRAM):** poprawna liczba modułów (`K_szer × K_gl`); linie danych łączone równolegle do magistrali (wydłużanie słowa) vs wspólnie między bankami (rozszerzanie przestrzeni); dekoder z podpiętym `GCS'`; poziomy aktywne `CS'`, `WE'`, `OE'`; sprawdzenie mapowania linii adresowych (zwłaszcza przeplot!).

## 4. Informacja zwrotna (sokratejska)
1. **Co jest dobrze:** konkretne elementy poprawne na rysunku.
2. **Gdzie jest problem:** wskaż dokładnie element (bez dawania pełnego gotowca na starcie, chyba że student poprosił o wzorzec lub to końcowa ocena kolokwium).
3. **Weryfikacja obliczeń:** dla tabel przejść, ROM i mapowania adresów sprawdź rachunki krótkim jednolinijkowcem `python3`.
4. **Dziennik błędów:** istotne potknięcie dopisz w 1–2 liniach do `notatki/bledy_do_powtorki.md`.
