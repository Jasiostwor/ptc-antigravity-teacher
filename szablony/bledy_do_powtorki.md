# Dziennik błędów i pułapek do powtórki

Ten plik jest automatycznie aktualizowany w trakcie nauki w folderze `postep/` (ignorowanym przez Git). Zawiera konkretne pułapki, na które trzeba uważać na kolokwium 15.01.2027.

---

## Najczęstsze pułapki z PTC cz. 1 (lista startowa)

1. **Aktywny poziom niski (`'`) przy łączeniu resetów:**
   - Jeśli dwa sygnały zerujące są aktywne zerem (np. wyjście zatrzasku RS oraz zewnętrzne `INIT'`), łączymy je bramką **AND** (bo `0` na dowolnym wejściu daje `0` na wyjściu), a NIE bramką OR!
   - Ta sama zasada dotyczy sygnałów `CS'`, `WE'`, `OE'` w pamięciach SRAM.
2. **Synchroniczny vs. asynchroniczny licznik:**
   - W synchronicznym: wspólny `CLK`, a kolejne stopnie dostają `CE` przez bramki AND ze stanów maksymalnych poprzedników.
   - W asynchronicznym: wyjście $Q$ (lub najstarszy bit modułu) idzie na `CLK` (ze zboczem opadającym!) kolejnego stopnia. Nigdy nie mieszaj wspólnego `CLK` z kaskadowym `Q -> T` bez bramek AND!
3. **Jawne wagi i lista argumentów przy funkcjach wzbudzeń:**
   - Zawsze zapisuj np. `DA(QB, QA, WE) = Σ(...)` i podaj wagi `(4, 2, 1)`. Brak argumentów/wag w odpowiedzi = strata punktów.
4. **Sprawdzanie minimalnej liczby bitów:**
   - Zawsze najpierw sprawdź zakres wyniku (np. dla `-64 + -32 = -96` trzeba 8 bitów, nie 7; dla zegara w BCD liczymy osobno bity na cyfrę jedności i osobno na cyfrę dziesiątek!).

---

## Nowe wpisy z PTC cz. 2 (spaced retrieval: `+1d / +3d / +7d`)

Format wpisu: `- [YYYY-MM-DD | Blok X | powtórka: YYYY-MM-DD | seria: 0/2] Co poszło nie tak → recepta.`
*(Po 2 kolejnych bezbłędnych powtórkach agent oznacza wpis jako `[OPANOWANE]` lub usuwa, żeby plik nie puchł).*
