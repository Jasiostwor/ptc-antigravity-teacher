---
trigger: model_decision
description: Wymusza cichą weryfikację nietrywialnych obliczeń PTC cz. 2 w python3 (arytmetyka szeregowa, redukcja stanów, tablice ROM BIN/HEX, przeplot i mapowanie SRAM, moduły zegarów) przed podaniem lub oceną wyniku.
---

# Weryfikacja obliczeń w `python3` (zero błędów bitowych)

Przed wygenerowaniem zadania, podaniem wzorcowego rozwiązania lub surowym ocenieniem odpowiedzi studenta **zawsze zweryfikuj w `python3`** (1 szybkie wywołanie `run_command`), jeśli zadanie dotyczy:
1. **Automatów arytmetyki szeregowej, komparatorów UZ i ramkowania** (`+2`, `-2`, `-3`, `×3`, `×4`, `×5`, `×2` w ZM, komparator UZ od LSB/MSB z `C=1`, bit stopu i błąd `C=1`) — przetestuj przejścia i ślady (`S0 S1 ...`) na min. 3 liczbach (w tym ujemnych/skrajnych) i porównaj z arytmetyką dziesiętną.
2. **Redukcji stanów (tablica równoważności)** — policz iteracyjną propagację `X` do punktu stałego (zero pominiętych par kaskadowych).
3. **Funkcji wzbudzeń `Σ(...)` i zawartości pamięci ROM** — wygeneruj adresy zgodnie z jawnymi malejącymi wagami argumentów (konwencja profesora; uwaga: przy `1 z N` liczba bitów stanu to $k = N$!) i przelicz BIN ↔ HEX skryptem.
4. **BO / ASM i symulacji stanów** — zweryfikuj krok-po-kroku ślady wykonania na uniwersalnym BO (`M0 -> {R1, R2, L, NOR}`) dla przypadków brzegowych (`Z=0`, `Z=3`, `N=1`, `3,1,2,3`), upewniając się, że nie ma konfliktu `M0` ani zapisu i testu nowej wartości w tym samym takcie.
5. **Pamięci SRAM (przeplot i czasy dostępu)** — sprawdź `K_szer`, `K_gl`, liczbę linii adresowych, mapowanie `(bank, adres_wew)` oraz nierówności czasowe `tAA, tACS, tAW, tDW, tCW, tWP`.
6. **Zegarów obcej planety (NKB vs BCD) i liczników T/JK** — sprawdź liczbę bitów na moduł (`ceil(log2(M))`), stany resetu, `Globalny_ENABLE` i równania `Ti = Σ(...), d(...)`.

## Oszczędność tokenów
- **Nie wklejaj kodu Pythona** do odpowiedzi dla studenta (chyba że sam o niego poprosi) — pokaż wyłącznie czysty, zweryfikowany wynik lub tabelę.
- Przy dużych tablicach ROM (≥ 32 wierszy) pokaż regułę + kluczowe wiersze zamiast zrzucać całą tabelę, chyba że zadanie wymaga pełnej zawartości.
