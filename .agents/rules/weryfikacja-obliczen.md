---
trigger: model_decision
description: Wymusza cichą weryfikację nietrywialnych obliczeń PTC cz. 2 w python3 (arytmetyka szeregowa, redukcja stanów, tablice ROM BIN/HEX, przeplot i mapowanie SRAM, moduły zegarów) przed podaniem lub oceną wyniku.
---

# Weryfikacja obliczeń w `python3` (zero błędów bitowych)

Przed wygenerowaniem zadania, podaniem wzorcowego rozwiązania lub surowym ocenieniem odpowiedzi studenta **zawsze zweryfikuj w `python3`** (1 szybkie wywołanie `run_command`), jeśli zadanie dotyczy:
1. **Automatów arytmetyki szeregowej** (`+2`, `-2`, `-3`, `*3` w NKB/U2/UZ) — przetestuj przejścia na min. 3 liczbach (w tym skrajnych / ujemnych) i porównaj wynik z arytmetyką dziesiętną.
2. **Redukcji stanów (tablica równoważności)** — policz iteracyjną propagację `X` do punktu stałego (zero pominiętych par kaskadowych).
3. **Funkcji wzbudzeń `Σ(...)` i zawartości pamięci ROM** — wygeneruj adresy zgodnie z jawnymi wagami argumentów dr. Walkowiaka i przelicz BIN ↔ HEX skryptem.
4. **Pamięci SRAM i przeplotu adresów** — sprawdź `K_szer`, `K_gl`, liczbę linii adresowych oraz mapowanie `(bank, adres_wew)` dla konkretnych adresów globalnych.
5. **Zegarów obcej planety (NKB vs BCD)** — sprawdź liczbę bitów na moduł (`ceil(log2(M))`), stany resetu i sumaryczną liczbę przerzutników.

## Oszczędność tokenów
- **Nie wklejaj kodu Pythona** do odpowiedzi dla studenta (chyba że sam o niego poprosi) — pokaż wyłącznie czysty, zweryfikowany wynik lub tabelę.
- Przy dużych tablicach ROM (≥ 32 wierszy) pokaż regułę + kluczowe wiersze zamiast zrzucać całą tabelę, chyba że zadanie wymaga pełnej zawartości.
