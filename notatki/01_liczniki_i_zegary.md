# Blok 1: Liczniki synchroniczne i asynchroniczne oraz ich łączenie (zegary)

## 1. Szybka powtórka bazy z PTC cz. 1

### Przerzutniki
- **D:** $Q^+ = D$. Jako dwójka licząca w liczniku asynchronicznym: $D = Q'$. W synchronicznym NKB: $D_i = Q_i \oplus CE_i$.
- **T:** $Q^+ = Q \oplus T$. Jako dwójka licząca: $T = 1$ (zmienia stan), $T = 0$ (trzyma stan).
- **JK:** $J=K=0$ (trzyma), $J=1, K=0$ (ustawia 1), $J=0, K=1$ (zeruje 0), $J=K=1$ (zmienia stan jak $T=1$).

### Zasada liczenia w górę w NKB (pojedynczy moduł)
- **Asynchroniczny (kaskadowy):** Zewnętrzny `CLK` wchodzi TYLKO do $Q_0$. Wyjście proste $Q_i$ podłączasz do `CLK` kolejnego przerzutnika wyzwalanego **zboczem opadającym** (z kółkiem). Pierwszy przerzutnik może reagować na zbocze narastające lub opadające (zależnie od wymagań), kolejne muszą reagować na opadające przy zasilaniu z $Q$ (albo narastające przy zasilaniu z $Q'$).
- **Synchroniczny:** Wspólny `CLK` dla wszystkich przerzutników. Wejście zgody na zmianę $i$-tego bitu (dla T lub zwartych J=K):
  $$T_0 = CE_{mod}, \quad T_1 = CE_{mod} \cdot Q_0, \quad T_2 = CE_{mod} \cdot Q_0 \cdot Q_1, \quad T_3 = CE_{mod} \cdot Q_0 \cdot Q_1 \cdot Q_2$$
  *(gdzie $CE_{mod}$ to globalna zgoda na zliczanie całego modułu licznika — kluczowe przy łączeniu liczników!)*.

### Skracanie zakresu do modulo $M$ (gdzie $M < 2^n$)
1. **Asynchroniczne (z zatrzaskiem RS na bramkach NAND):**
   - Wykrywamy pierwszy **stan zakazany** równy $M$ (np. dla mod 10 wykrywamy `1010`, bramka NAND na $Q_3, Q_1$).
   - Wyjście detektora idzie na wejście $\overline{S}$ zatrzasku RS (dwie skrzyżowane bramki NAND), zegar `CLK` na wejście $\overline{R}$.
   - Wyjście dolnej bramki zatrzasku łączymy bramką AND z zewnętrznym `INIT'` i prowadzimy na asynchroniczne `CLR'` (aktywne zerem) przerzutników.
2. **Synchroniczne (czystsze przy dużych strukturach!):**
   - Wykrywamy **ostatni stan poprawny** równy $M - 1$ (np. dla mod 10 wykrywamy `9 = 1001`, bramka AND na $Q_3, Q_0$).
   - W momencie, gdy licznik jest w stanie $M-1$ **oraz** ma zgodę na zliczanie ($CE_{mod} = 1$), aktywujemy synchroniczne zerowanie (`SRST`) lub synchroniczne ładowanie zera (`LOAD` z danymi `0000`). W kolejnym zboczu zegara układ czysto przechodzi z $M-1 \to 0$ bez stanów przejściowych i bez zatrzasku RS!

---

## 2. NKB vs. BCD — absolutnie kluczowa różnica w zegarach

Załóżmy, że masz policzyć **sekundy od 0 do 59** (czyli modulo 60):

| Cecha | W kodzie NKB | W kodzie BCD |
| :--- | :--- | :--- |
| **Struktura** | **Jeden** licznik modulo 60. | **Dwa** połączone liczniki: jedności (mod 10: `0..9`) i dziesiątek (mod 6: `0..5`). |
| **Liczba bitów (przerzutników)** | $\lceil \log_2 60 \rceil = \mathbf{6}$ bitów (zakres do 64). | Jedności: **4 bity** (`0..9`), Dziesiątki: **3 bity** (`0..5`). Łącznie **7 bitów**. |
| **Wykrywanie końca cyklu** | Stan `59` (`111011`) dla synch. lub `60` (`111100`) dla asynch. | Jedności kończą się na `9` (`1001`), dziesiątki na `5` (`101`); cały blok sekund osiąga max w stanie `59` (`101` i `1001`). |

---

## 3. Jak łączyć moduły liczników w zegar (dwa warianty)

### Wariant A: Łączenie SYNCHRONICZNE (najpewniejsze i najbardziej eleganckie)
Wszystkie moduły liczników (sekundy, minuty, godziny) są taktowane **jednym, wspólnym zegarem `CLK`** (np. 1 Hz).
Zamiast sterować zegarem kolejnego stopnia, sterujemy jego wejściem zezwolenia na zliczanie **`CE` (Count Enable)** oraz wyjściem przeniesienia **`TC` (Terminal Count / RCO)**!

**Zasada:**
- Moduł o zakresie $0 \dots (M-1)$ generuje sygnał lokalnego maksimum: $MAX_i = 1$, gdy jego stan wynosi dokładnie $M-1$.
- Sygnał przeniesienia (zgody dla następnego modułu) musi uwzględniać WSZYSTKIE poprzednie moduły:
  $$TC_i = CE_i \cdot MAX_i$$
  $$CE_{i+1} = TC_i$$

**Przykład: Zegar Ziemi (24h) w kodzie BCD — synchronicznie**
Mamy 6 modułów liczników ze wspólnym `CLK`:
1. `S1` (jedności sekund, mod 10, 4 bity): `CE_S1 = 1`.
   - `MAX_S1 = Q3 * Q0` (stan 9 = `1001`).
   - `TC_S1 = MAX_S1` (ponieważ `CE_S1 = 1`).
2. `S10` (dziesiątki sekund, mod 6, 3 bity): `CE_S10 = TC_S1`.
   - `MAX_S10 = Q2 * Q0` (stan 5 = `101`).
   - `TC_S10 = CE_S10 * MAX_S10` (= `1` tylko w 59. sekundzie!).
3. `M1` (jedności minut, mod 10, 4 bity): `CE_M1 = TC_S10`.
   - `MAX_M1 = Q3 * Q0` (stan 9).
   - `TC_M1 = CE_M1 * MAX_M1`.
4. `M10` (dziesiątki minut, mod 6, 3 bity): `CE_M10 = TC_M1`.
   - `MAX_M10 = Q2 * Q0` (stan 5).
   - `TC_M10 = CE_M10 * MAX_M10` (= `1` tylko w `59:59`!).
5. `H1` (jedności godzin, mod 10, 4 bity) i `H10` (dziesiątki godzin, mod 3, 2 bity):
   - **UWAGA NA PUŁAPKĘ GODZIN!** Godziny w BCD idą: `00..09`, `10..19`, `20..23`, a potem wracają na `00`!
   - `H1` liczy normalnie mod 10 (`CE_H1 = TC_M10`), a `H10` liczy, gdy `CE_H10 = TC_M10 * MAX_H1` (czyli `09:59:59 -> 10:00:00` i `19:59:59 -> 20:00:00`).
   - **Dodatkowe zerowanie o 23:59:59:** Tworzymy sygnał:
     $$RST\_H = (H_{10} == 2) \cdot (H_1 == 3) \cdot TC_{M10}$$
     Ten sygnał podajemy na **synchroniczne zerowanie (`SRST`)** obu modułów godzin (`H1` oraz `H10`). Wtedy przy najbliższym zboczu zegara z `23:59:59` całość synchronicznie wskoczy na `00:00:00`!
   - *(Dlaczego `TC_M10` jest konieczne w `RST_H`? Gdyby go zabrakło, zegar wyzerowałby godziny już o `23:00:00` zamiast o `23:59:59`!)*

---

### Wariant B: Łączenie ASYNCHRONICZNE (kaskadowe)
Zewnętrzny zegar (1 Hz) wchodzi **tylko** do pierwszego modułu (`S1`). Każdy kolejny moduł jest taktowany na swoim wejściu `CLK` sygnałem przepełnienia z poprzedniego modułu!

**Jak wziąć czysty impuls zegarowy z poprzedniego licznika?**
1. Jeśli poprzedni licznik to moduł `mod 10` (`0..9`, zerowany na stanie 10=`1010`):
   - Najstarszy bit $Q_3$ jest `0` dla `0..7`, skacze na `1` przy `8`, trwa przez `9`, i **opada z `1` na `0`** w momencie zerowania z `9` na `0`!
   - Podłączasz więc $Q_3$ poprzedniego modułu bezpośrednio na wejście `CLK` (reagujące na **zbocze opadające**) następnego modułu!
2. Jeśli poprzedni licznik to moduł `mod 6` (`0..5`, zerowany na stanie 6=`110`):
   - Bit $Q_2$ jest `0` dla `0..3`, skacze na `1` przy `4`, trwa przez `5`, i **opada z `1` na `0`** przy zerowaniu z `5` na `0`!
   - Podłączasz $Q_2$ bezpośrednio na `CLK` (zbocze opadające) następnego modułu!
3. **A jak zrobić godziny 00..23 asynchronicznie w BCD?**
   - `H1` (mod 10) dostaje zegar z $Q_2$ modułu `M10`.
   - `H10` (mod 3 lub mod 4) dostaje zegar z $Q_3$ modułu `H1`.
   - Dodatkowo budujemy **detektor stanu zakazanego `24`** (`H10 == 2` czyli `Q1_H10 = 1` ORAZ `H1 == 4` czyli `Q2_H1 = 1` — pamiętaj, w stanie `24` bity `H10` to `10`, a `H1` to `0100`).
   - Bramka NAND na `(Q1_H10, Q2_H1)` (+ zatrzask RS lub odpowiednia bramka na wejścia `CLR'` obu liczników godzin) natychmiast zeruje `H10` i `H1` do `00` w momencie wejścia w `24`!
   - **UWAGA NA PUŁAPKĘ:** W liczniku asynchronicznym, gdy łączysz reset lokalny `H1` (od stanu `10`) z resetem globalnym godzin (od stanu `24`) i zewnętrznym `INIT'`, łączysz wszystkie sygnały aktywne poziomem niskim za pomocą **bramki AND** (zero na którymkolwiek wejściu daje zero na `CLR'`).

---

## 4. Schemat postępowania na kolokwium dla „zegara innej planety”

Przykład: *Planeta X: minuta = 40 sekund, godzina = 25 minut, doba = 16 godzin.*
1. **Przeczytaj uważnie, jaki kod!**
   - **Jeśli NKB:**
     - Sekundy: mod 40 $\rightarrow$ 6 bitów (stany `0..39`; synch. wykrywaj `39 = 100111`, asynch. `40 = 101000`).
     - Minuty: mod 25 $\rightarrow$ 5 bitów (stany `0..24`; synch. `24 = 11000`, asynch. `25 = 11001`).
     - Godziny: mod 16 $\rightarrow$ **4 bity pełny NKB!** Nie wymaga w ogóle skracania zakresu!
   - **Jeśli BCD:**
     - Sekundy `00..39`: `S1` (mod 10, 4 bity) + `S10` (mod 4, 2 bity — pełny NKB `0..3`!).
     - Minuty `00..24`: `M1` (mod 10, 4 bity) + `M10` (mod 3, 2 bity) + wspólny reset pary minut przy stanie `24` (synch., gdy `TC_S10=1`) lub `25` (asynch., bramka na `M10==2` i `M1==5`, czyli `Q1_M10, Q2_M1, Q0_M1`).
     - Godziny `00..15`: `H1` (mod 10, 4 bity) + `H10` (mod 2, 1 bit!) + wspólny reset pary godzin przy stanie `15` (synch., gdy `TC_M=1`) lub `16` (asynch., bramka na `H10==1` i `H1==6`, czyli `Q0_H10, Q2_H1, Q1_H1`).
2. **Sprawdź warunki brzegowe:** Czy w detektorze stanu zakazanego (np. `16` = `H10=1, H1=6`) nie da się go uprościć, bo żaden wcześniejszy poprawny stan nie ma takiej kombinacji jedynek?
   - Dla `16` (`H10=1`, `H1=0110`): wcześniej w `10..15` maksymalnie mamy `15` (`H10=1, H1=0101`). Żaden stan `00..15` nie ma jednocześnie `H10=1`, `Q2_H1=1`, `Q1_H1=1` — więc 3-wejściowa bramka NAND na `(H10, Q2_H1, Q1_H1)` w 100% wystarczy!
3. **Pamiętaj o sygnale `INIT'`:** Zawsze narysuj linię zerowania początkowego wszystkich liczników.

---

## 5. Wzorce i pułapki z rzeczywistych kolokwiów (2021–2026)

1. **`Globalny_ENABLE = 0` (zamrażanie licznika/zegara):**
   - W strukturze synchronicznej wpinasz `Globalny_ENABLE` jako `CE` pierwszego modułu (`T0 = Globalny_ENABLE`) — ponieważ `TC_i = CE_i * MAX_i`, dla `Globalny_ENABLE = 0` żaden przerzutnik i żaden kolejny stopień nie zmieni stanu (uważaj też, by `SRST` godzin w `23:59:59` zależało od `TC_M10`, czyli pośrednio od `Globalny_ENABLE`!).
2. **Opis słowny zatrzasku RS (często wymagany zamiast rysowania lub obok schematu — `20.02.2024`, kolokwium, `liczniki.pdf` s. 45):**
   - Bez zatrzasku RS najszybszy przerzutnik wyzeruje się pierwszy po wykryciu stanu zakazanego (np. `20 = 10100`, bramka NAND na `Q4, Q2`), co zdejmie `0` z wyjścia detektora (`RESET' -> 1`) zanim zdążą się wyzerować wolniejsze przerzutniki (za krótki impuls zerujący).
   - **Mechanizm 3 faz (2 skrzyżowane NAND: górne wejście `RESET' z UK`, dolne `ZEGAR` dla zbocza narastającego / `ZEGAR'` dla opadającego):**
     1. Po aktywnym zboczu zegara `ZEGAR = 1`; pojawienie się `RESET' = 0` ustawia zatrzask (górne wyjście `Q = 1` dla aktywnego `RESET`, dolne `Q' = 0` dla aktywnego `CLR'` łączonego przez **AND** z `INIT'`).
     2. Po wyzerowaniu pierwszego przerzutnika `RESET' = 1`, ale `ZEGAR = 1` nadal **podtrzymuje stan aktywny** zatrzasku, gwarantując wyzerowanie wszystkich przerzutników.
     3. Dopiero `ZEGAR = 0` (przy `RESET' = 1`) zwalnia zerowanie (`Q = 0, Q' = 1`).
3. **Licznik o niestandardowej sekwencji (np. `0, 4, 2, 3, 5` na przerzutnikach T — `08.02.2024`):**
   - Niezrealizowane kody (`1, 6, 7`) wpisuj jawnie jako stany dowolne `d(...)`. Zawsze zachowuj dokładny format prowadzącego z wagami: `T0(Q2,Q1,Q0)=SUMA(...),d(...)` (`Q2=4, Q1=2, Q0=1`).
4. **Pułapka teoretyczna: stany stabilne i przejściowe dla 3 przerzutników (`przykladowe zadania 2026.pdf`, s. 3):**
   - **Kod Graya:** **nie ma** stanów przejściowych (przy każdym takcie zmienia się dokładnie 1 bit).
   - **Kod `1 z N`:** **MA** stany przejściowe (zmieniają się jednocześnie 2 bity: `1->0` i `0->1`!) i przy 3 przerzutnikach ma co najwyżej **3** stany stabilne (nie 8!).
   - **Licznik pierścieniowy:** dokładnie $N = 3$ stany stabilne; **NKB:** co najwyżej $2^3 = 8$ stanów stabilnych (i ma stany przejściowe, gdy zmienia się >1 bit).
   - *(Zadania treningowe z kolokwiów: `zadania/02_zadania_z_kolokwiow.md`, Zad. K1.1–K1.3.)*
