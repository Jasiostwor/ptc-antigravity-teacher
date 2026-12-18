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
4. **Sprawdzanie minimalnej liczby bitów i bajtów:**
   - Zawsze najpierw sprawdź zakres wyniku (np. `-64 + -32 = -96` wymaga 8 bitów; w SRAM `16 bajtów × 1 bit` to **128 słów** = 7 linii adresowych, a NIE 16!).
5. **Top 4 pułapki z rzeczywistych kolokwiów PTC cz. 2 (2021–2026):**
   - **Komparator UZ:** na bicie znaku (MSB) relacja się **odwraca** (`A=0, B=1` $\Rightarrow$ `A > B`, bo dodatnia > ujemna!).
   - **Uniwersalny BO z `M0 -> {R1, R2, L, NOR}`:** bramka `NOR` bada wyjście `M0` — przed testem `ZERO` ustaw `M0` na badane źródło (`M0=4` dla `L`), stałe `1, 2` rób licznikiem `L` (`RL`, `C+`), `READY`/`END` w osobnym stanie ostatnim!
   - **ROM dla kodowania `1 z N`:** liczba linii stanu w adresie ROM to **$k = N$** (nie $\lceil\log_2 N\rceil$!).
   - **Zaznaczanie `X` w SRAM i testy śladu:** przy wydłużaniu słowa zaznacz `X` na **wszystkich** modułach w banku; w ASM i automatach zawsze dopisz wymagany test śladu (szczególnie przypadek brzegowy `0`).

---

## Nowe wpisy z PTC cz. 2 (spaced retrieval: `+1d / +3d / +7d`)

Format wpisu: `- [YYYY-MM-DD | Blok X | powtórka: YYYY-MM-DD | seria: 0/2] Co poszło nie tak → recepta.`
*(Po 2 kolejnych bezbłędnych powtórkach agent oznacza wpis jako `[OPANOWANE]` lub usuwa, żeby plik nie puchł).*
