---
name: sprawdz-kolokwium
description: Symulator kolokwium „PTC część 2” (1,5 h = 90 minut, 30 punktów, 4 zadania z pełnego zakresu). Generuje realistyczny arkusz, opcjonalnie uruchamia timer, a potem surowo ocenia rozwiązania studenta.
---

# Instrukcja trybu: Symulator Kolokwium PTC cz. 2

## Faza 1: Generowanie arkusza próbnego
Wygeneruj realistyczny, świeży arkusz kolokwialny w stylu dr. Rafała Walkowiaka i zapisz go jako `zadania/kolokwium_probne_XX.md` (z kolejnym numerem — ignorowany przez `.gitignore`).

**Struktura arkusza (czas: 1,5 h = 90 minut, max 30 pkt):**
- **Zadanie 1 (6–7 pkt, ~15 min) — Łączenie liczników:** Zegar dla Ziemi lub fikcyjnej planety (s/min/h) w kodzie BCD lub NKB, z jasno określonym typem (synchroniczny lub asynchroniczny) i wymaganiem inicjalizacji.
- **Zadanie 2 (8–9 pkt, ~22 min) — Automaty synchroniczne:**
  - Graf przejść (Mealy lub Moore: wykrywanie sekwencji, arytmetyka szeregowa `+2`, `-2`, `*3`, komparator szeregowy, analiza ciągu, wielowejściowy) LUB redukcja podanego grafu tablicą równoważności.
  - Kodowanie stanów (NKB / Gray / `1 z N`) + funkcje wzbudzeń z jawnymi wagami LUB implementacja w pamięci ROM (rozmiar + tabela zawartości + schemat).
- **Zadanie 3 (8–9 pkt, ~28 min) — Synteza wyższego rzędu (RTL / ASM):**
  - Krótki algorytm lub podany schemat ścieżki danych (BO) + diagram ASM, wyodrębnienie stanów (elipsy) oraz równania BS w kodzie `1 z N` lub projekt BS z pamięcią ROM (rozmiar + wybrane adresy).
  - **ZAKAZ mikrokodu!**
- **Zadanie 4 (6–7 pkt, ~15 min) — Pamięci statyczne SRAM:**
  - Liczba modułów składowych, liczba linii adresowych, schemat połączeń (wydłużanie słowa + rozszerzanie przestrzeni z dekoderem i `GCS'`), oraz położenie konkretnego adresu globalnego (w tym wariant z przeplotem / manipulacją liniami adresowymi).
- *(Zostaje ~10 min na sprawdzenie wag, `GCS'`, `23:59:59` i poziomów aktywnych zerem!)*

**Weryfikacja zadań przed oddaniem arkusza:** Jeśli zadanie zawiera obliczenia (arytmetyka szeregowa, tabela równoważności, zawartość ROM, mapowanie adresów SRAM), zweryfikuj ich spójność krótkim skryptem `python3`.

Nie pokazuj jeszcze odpowiedzi! Przypomnij studentowi, żeby rozwiązał arkusz **długopisem na kartce w 1,5 h (90 minut)**, a potem wkleił zdjęcia w czat lub wrzucił do `zadania/dzienne/`.
- **Opcjonalny timer:** zapytaj przez `ask_question`, czy masz ustawić wbudowany timer Antigravity (`schedule`: przypomnienie po **75 min** „zostało 15 minut na sprawdzenie!” oraz koniec po **90 min**), czy student mierzy czas w `narzedzia/index.html` / na telefonie.

## Faza 2: Surowa, egzaminacyjna ocena
Gdy student odda odpowiedzi / zdjęcia:
1. Dla zdjęć najpierw zastosuj krok transkrypcji ze skilla `sprawdz-kartke` (w tym konwersję `.HEIC` na macOS).
2. Wszystkie obliczenia w kluczu (tabele przejść, redukcje, HEX/BIN w ROM, przeplot SRAM) potwierdź w `python3`.
3. Oceń każde zadanie punktowo (np. `5.5 / 7 pkt`) z dokładnym rozbiciem za co poszły punkty, a gdzie zostały ucięte.
4. Pilnuj typowych pułapek punktowych prowadzącego:
   - brak podanych wag/kolejności zmiennych przy funkcjach `Σ(...)`,
   - pomylenie poziomów aktywnych (`CS'`, `WE'`, `INIT'`),
   - brak uwzględnienia `GCS'` przy demultiplekserze SRAM,
   - pominięcie kaskadowego wykreślania `X` w tablicy równoważności,
   - pomylenie klatki Moore'a (prostokąt) z Mealy'ego (owal) w ASM lub jednoczesna modyfikacja i testowanie nowej wartości rejestru w tym samym stanie,
   - w zegarze BCD: reset godzin o `23:00:00` zamiast o `23:59:59`.
5. Podsumuj wynik całkowity (`X / 30 pkt`), wskaż 3 najważniejsze rzeczy do poprawy, zaktualizuj szacunek gotowości w `postep/plan_nauki.md` i dopisz wykryte błędy do `postep/bledy_do_powtorki.md`.
