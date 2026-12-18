# Klucz odpowiedzi — Zadania z rzeczywistych kolokwiów (2021–2026)

> **Ochrona przed spoilerem:** NIE otwieraj ani nie zdradzaj tego pliku przed samodzielną próbą studenta! Wszystkie przejścia, równania, ślady i czasy zweryfikowane skryptowo w `python3`.
>
> **Mapa sekcji (czytaj wyłącznie bieżący blok przez `StartLine`/`EndLine`):**
> `Blok 1 (K1.1–K1.4): L10–L61` | `Blok 2 (K2.1–K2.8): L62–L181` | `Blok 3 (K3.1–K3.8): L182–L344` | `Blok 4 (K4.1–K4.3): L345–L377`

---

## Blok 1: Liczniki i łączenie liczników

### Odpowiedź K1.1 — Licznik `0, 4, 2, 3, 5` (T) oraz mod-8 NKB (T)
1. **Sekwencja `0 -> 4 -> 2 -> 3 -> 5 -> 0` (stany nieużywane `1, 6, 7` to `d`):**
   - `0 (000) -> 4 (100)`: zmienia się `Q2` (`T=100`)
   - `4 (100) -> 2 (010)`: zmieniają się `Q2, Q1` (`T=110`)
   - `2 (010) -> 3 (011)`: zmienia się `Q0` (`T=001`)
   - `3 (011) -> 5 (101)`: zmieniają się `Q2, Q1` (`T=110`)
   - `5 (101) -> 0 (000)`: zmieniają się `Q2, Q0` (`T=101`)
   - **Wagi `Q2=4, Q1=2, Q0=1`:**
     - `T2(Q2,Q1,Q0) = Σ(0, 3, 4, 5), d(1, 6, 7)`
     - `T1(Q2,Q1,Q0) = Σ(3, 4), d(1, 6, 7)`
     - `T0(Q2,Q1,Q0) = Σ(2, 5), d(1, 6, 7)`
2. **Synchroniczny mod-8 NKB na 3 przerzutnikach T:**
   - Wspólny `CLK` dla `Q0, Q1, Q2`; wejścia: `T0 = 1`, `T1 = Q0`, `T2 = Q0 * Q1` (bramka AND).
   - Kolejne stany binarne `(Q2 Q1 Q0)`: `000, 001, 010, 011, 100, 101, 110, 111`, potem wraca do `000`.

### Odpowiedź K1.2 — Synchroniczny mod-20 z asynchronicznym zerowaniem + RS + `Globalny_ENABLE`
1. **Konstrukcja mod-20 (`0..19`, stan zakazany `20 = 10100_2` na 5 przerzutnikach `Q4..Q0`):**
   - Licznik synchroniczny 5-bitowy: wspólny `CLK`, `T0 = CE`, `T1 = CE*Q0`, `T2 = CE*Q0*Q1`, `T3 = CE*Q0*Q1*Q2`, `T4 = CE*Q0*Q1*Q2*Q3`.
   - **Detektor stanu zakazanego `20 (10100)`:** pierwszy stan o jednocześnie `Q4=1` i `Q2=1` (w `0..19` najwyżej `19 = 10011`, więc `Q4` i `Q2` nigdy wcześniej nie są razem `1`!) $\Rightarrow$ 2-wejściowa bramka **NAND** na `(Q4, Q2)` daje `0` w stanie `20`.
   - **Stabilizacja zatrzaskiem RS (2 skrzyżowane NAND, dokładnie wg `liczniki.pdf` s. 45):** górne wejście `RESET' z UK` pochodzi z detektora NAND (`Q4, Q2`, aktywne `0`), a dolne wejście z sygnału `ZEGAR` (dla licznika wyzwalanego zboczem narastającym — po zboczu aktywnym `ZEGAR = 1`; przy zboczu opadającym podajemy `ZEGAR'`). Górne wyjście zatrzasku (`Q`) jest aktywne `1` (`RESET DO LICZNIKA` na slajdzie 45), natomiast **dolne wyjście (`Q'`) jest aktywne `0`** — łączymy je bramką **AND** z zewnętrznym `INIT'` i prowadzimy na asynchroniczne `CLR'` wszystkich 5 przerzutników.
2. **Wyjaśnienie słowne zatrzasku RS i `Globalny_ENABLE`:**
   - **Dlaczego zatrzask RS (3 fazy sygnałów na wejściach, slajd 45):** Bez zatrzasku, po wykryciu `10100`, najszybszy przerzutnik (np. `Q2`) wyzeruje się jako pierwszy, zdejmując `0` z wyjścia detektora NAND (`RESET' -> 1`) zanim wolniejszy przerzutnik (`Q4`) zdąży się wyzerować (za krótki impuls zerujący). Z zatrzaskiem RS:
     1. Po aktywnym zboczu zegara `ZEGAR = 1`; wykrycie stanu `20` daje `RESET' = 0`, co **ustawia zatrzask** (`Q = 1`, `Q' = 0` → aktywne zerowanie licznika).
     2. Gdy pierwszy przerzutnik się wyzeruje, `RESET'` wraca na `1`, ale ponieważ `ZEGAR = 1`, zatrzask **podtrzymuje stan aktywny** (`Q = 1`, `Q' = 0`), dając czas wolniejszym przerzutnikom na pełne wyzerowanie.
     3. Dopiero gdy `ZEGAR` opadnie na `0` (przy już nieaktywnym `RESET' = 1`), zatrzask **zwalnia zerowanie** (`Q = 0`, `Q' = 1`).
   - **`Globalny_ENABLE`:** Podajemy `Globalny_ENABLE` jako wejście `CE` licznika (tzn. `T0 = Globalny_ENABLE`, a kolejne `Ti` mnożą `Globalny_ENABLE` przez wszystkie młodsze `Q` w bramkach AND). Dla `Globalny_ENABLE=0` wszystkie `Ti = 0`, więc żaden przerzutnik nie może zmienić stanu.

### Odpowiedź K1.3 — Własności licznika z 3 przerzutników
- **Prawdziwe:** **a)** (pierścieniowy ma $N=3$ stany: `100, 010, 001`), **b)** (Gray zmienia zawsze tylko 1 bit $\Rightarrow$ brak stanów przejściowych), **d)** (NKB na 3 bitach ma max $2^3=8$ stanów stabilnych).
- **Fałszywe:** **c)** (`1 z N` zmienia 2 bity naraz: `1->0` i `0->1` $\Rightarrow$ **MA** stany przejściowe!), **e)** (`1 z N` na 3 przerzutnikach ma co najwyżej **3** stany stabilne, nie 8!).

### Odpowiedź K1.4 (`14.01.2022`, Zad. 1, 14 pkt) — Moduł `U1` (mod 10 na T) + licznik węgla BCD (`U2`)
1. **Układ `U1` (mod 10 na 4 przerzutnikach T z synchronicznym `RESET` aktywnym `1` i `ENABLE`):**
   - Wspólny `CLK` (zbocze narastające) dla `Q0..Q3`.
   - Wejścia `T`: `T0 = ENABLE`, `T1 = ENABLE * Q0`, `T2 = ENABLE * Q0 * Q1`, `T3 = ENABLE * Q0 * Q1 * Q2` (bramki AND).
   - **Synchroniczne skracanie do mod 10 + zewnętrzny `RESET` (aktywny `1`):** stan maksymalny to `9 (1001)` (`Q3 * Q0`). Na synchroniczne wejście zerujące `SRST` wszystkich 4 przerzutników T podajemy:
     $$SRST_{wew} = RESET + ENABLE \cdot Q_3 \cdot Q_0$$
     *(3-wejściowa bramka AND na `(ENABLE, Q3, Q0)` + 2-wejściowa bramka OR z `RESET` — dzięki obecności `ENABLE` w iloczynie, gdy `ENABLE=0` w stanie `9`, licznik trzyma stan `9`!).*
2. **Układ `U2` (synchroniczny licznik wydobycia węgla w BCD — 5 modułów `U1`, wspólny `CLK`):**
   - Przeliczniki: `1 worek = 50 kg` (`K`: `00..49` → `K1` mod 10, `K10` mod 5), `1 samochód = 2 tony = 2000 kg = 40 worków` (`B`: `00..39` → `B1` mod 10, `B10` mod 4), samochody `S`: 1 cyfra (`0..9` → `S` mod 10).
   - **Połączenia (zewnętrzny reset początkowy = `INIT`, aktywny `1`):**
     - `K1` (jedności kg, `0..9`): `ENABLE_K1 = 1`, `RESET_K1 = INIT`. Lokalny max: `MAX_K1 = Q3_K1 * Q0_K1` (stan `9`).
     - `K10` (dziesiątki kg, `0..4`): `ENABLE_K10 = MAX_K1`. Koniec `49 kg`: `TC_K = Q2_K10 * MAX_K1` (`K10==4` i `K1==9`). `RESET_K10 = INIT + TC_K` *(synchronicznie skraca `K10` z `4 -> 0` przy `49 -> 00`; `K1` sam zawija się `9 -> 0`!)*.
     - `B1` (jedności worków, `0..9`): `ENABLE_B1 = TC_K`, `RESET_B1 = INIT`. Lokalny max: `MAX_B1 = Q3_B1 * Q0_B1`.
     - `B10` (dziesiątki worków, `0..3`): `ENABLE_B10 = TC_K * MAX_B1`. Koniec `39 worków, 49 kg`: `TC_B = TC_K * MAX_B1 * Q1_B10 * Q0_B10` (`B10==3` i `B1==9` i `49 kg`). `RESET_B10 = INIT + TC_B`.
     - `S` (samochody, `0..9`): `ENABLE_S = TC_B`, `RESET_S = INIT`.
   - *(Uwaga: przykład `20051 kg = 10 sam., 1 worek, 1 kg` ilustruje przelicznik jednostek; na 1 cyfrze dziesiętnej `S` zlicza `0..9` i przy `20000 kg` zawija się na `0`.)*

---

## Blok 2: Automaty synchroniczne

### Odpowiedź K2.1 (`16.01.2026 W1`, 3A) — Komparator UZ od **LSB** (Mealy, 4 stany)
- **Kluczowa zasada UZ:** Na **ostatnim bicie** (`C=1` w trakcie liczby) pojawia się **bit znaku (MSB)** o ujemnej wadze! Dlatego przy `A=0, B=1` zawsze zachodzi `A > B` (`10`), a przy `A=1, B=0` zawsze `A < B` (`01`), niezależnie od młodszych bitów! Gdy `A=B` na bicie znaku, o wyniku rozstrzyga stan z młodszych bitów.
- **4 stany:** `S0` (oczekiwanie), `S1` (dotąd `A=B`), `S2` (dotąd `A>B`), `S3` (dotąd `A<B`).
- **Tablica przejść i wyjść `(stan_nast / Y1Y0)`:**

| Stan | `C=0` (dowolne `AB` w `S0`, lub środek liczby) | `C=1, AB=00` | `C=1, AB=11` | `C=1, AB=10` | `C=1, AB=01` |
| :---: | :--- | :---: | :---: | :---: | :---: |
| **`S0`** | `S0 / 11` | `S1 / 11` | `S1 / 11` | `S2 / 11` | `S3 / 11` |
| **`S1` (EQ)** | `00,11 -> S1/11`; `10 -> S2/11`; `01 -> S3/11` | `S0 / 00` | `S0 / 00` | `S0 / 01` *(A<0, B>=0!)* | `S0 / 10` *(A>=0, B<0!)* |
| **`S2` (GT)** | `00,11 -> S2/11`; `10 -> S2/11`; `01 -> S3/11` | `S0 / 10` | `S0 / 10` | `S0 / 01` | `S0 / 10` |
| **`S3` (LT)** | `00,11 -> S3/11`; `10 -> S2/11`; `01 -> S3/11` | `S0 / 01` | `S0 / 01` | `S0 / 01` | `S0 / 10` |

- **Test dla 5-bitowych `-4` (`11100`, od LSB: `0,0,1,1,1`) i `2` (`00010`, od LSB: `0,1,0,0,0`):**
  - Takt 1 (`A=0, B=0, C=1`): `S0 -> S1 / 11`
  - Takt 2 (`A=0, B=1, C=0`): `S1 -> S3 / 11`
  - Takt 3 (`A=1, B=0, C=0`): `S3 -> S2 / 11`
  - Takt 4 (`A=1, B=0, C=0`): `S2 -> S2 / 11`
  - Takt 5 (`A=1, B=0, C=1`, bit znaku!): `S2 -> S0 / 01` (`A < B`)!
  - **Ciąg stanów:** `S0 S1 S3 S2 S2 S0`; **wyjścia:** `11, 11, 11, 11, 01` (`-4 < 2`).

### Odpowiedź K2.2 (`16.01.2026 W2`, 3A) — Komparator UZ od **MSB** (Mealy, 4 stany)
- **Kluczowa zasada UZ:** **Pierwszy bit** (`C=1` ze stanu `S0`) jest bitem znaku! `AB=01` $\Rightarrow$ `S2` (`A>B`), `AB=10` $\Rightarrow$ `S3` (`A<B`), `AB=00/11` $\Rightarrow$ `S1` (`A=B`). Raz osiągnięty stan `S2` lub `S3` nigdy już nie zmienia wyniku do końca liczby!
- **Tablica przejść i wyjść:**
  - **`S0`:** `C=0 -> S0/11`; `C=1`: `00,11 -> S1/11`, `01 -> S2/11` *(A>=0 > B<0!)*, `10 -> S3/11` *(A<0 < B>=0!)*.
  - **`S1` (EQ):** `C=0`: `00,11 -> S1/11`, `10 -> S2/11`, `01 -> S3/11`; `C=1`: `00,11 -> S0/00`, `10 -> S0/10`, `01 -> S0/01`.
  - **`S2` (GT):** `C=0 -> S2/11` (dla każdego `AB`); `C=1 -> S0/10` (dla każdego `AB`).
  - **`S3` (LT):** `C=0 -> S3/11` (dla każdego `AB`); `C=1 -> S0/01` (dla każdego `AB`).
- **Testy (5 bitów, od MSB):**
  - `4 (00100)` i `-1 (11111)`: `S0 S2 S2 S2 S2 S0`, wyjścia `11, 11, 11, 11, 10` (`4 > -1`).
  - `4 (00100)` i `2 (00010)`: `S0 S1 S1 S2 S2 S0`, wyjścia `11, 11, 11, 11, 10` (`4 > 2`).

### Odpowiedź K2.3 (3B — „wersje ratunkowe”)
1. **Mealy `×5` w NKB (5 stanów = przeniesienie $c \in \{0,1,2,3,4\}$: `A=0, B=1, C=2, D=3, E=4`; $S = 5x + c$, $y = S \bmod 2$, $c^+ = \lfloor S/2 \rfloor$):**
   - `A (c=0)`: `0/0 -> A`, `1/1 -> C`
   - `B (c=1)`: `0/1 -> A`, `1/0 -> D`
   - `C (c=2)`: `0/0 -> B`, `1/1 -> D`
   - `D (c=3)`: `0/1 -> B`, `1/0 -> E`
   - `E (c=4)`: `0/0 -> C`, `1/1 -> E`
   - **Test dla `15` (`01111` + 2 zera dopisujące przeniesienie, od LSB `1,1,1,1,0,0,0`):**
     - Stany: `A C D E E C B A`, wyjścia (od LSB): `1101001` $\Rightarrow$ MSB→LSB: `1001011_2 = 75` ($15 \times 5 = 75$).
   - **Test dla `10` (`1010` + 2 zera, od LSB `0,1,0,1,0,0`):**
     - Stany: `A A C B D B A`, wyjścia (od LSB): `010011` $\Rightarrow$ MSB→LSB: `110010_2 = 50` ($10 \times 5 = 50$).
   - **Rozmiar ROM przy kodowaniu `1 z N` i przerzutnikach T:**
     - **PUŁAPKA:** W kodowaniu `1 z N` dla 5 stanów potrzeba **$k = 5$ przerzutników T** (nie 3!).
     - Linie adresowe ROM: $L_A = 5\text{ (stan } Q_4\dots Q_0\text{)} + 1\text{ (wejście } x\text{)} = \mathbf{6}$ ($2^6 = 64$ słowa).
     - Linie danych ROM: $5$ funkcji wzbudzeń `T4..T0` (ew. $+ 1$ bit wyjścia `Y` = **6 linii danych**, jeśli ROM realizuje także wyjście; dla samych funkcji wejść przerzutników T: **5 linii danych**, czyli $64 \times 5 = 320$ bitów, a z wyjściem `Y`: $64 \times 6 = 384$ bity).
2. **Moore `×4` w NKB (8 stanów — opóźnienie strumienia bitów o 2 takty):**
   - Stany oznaczamy trójką `(y, d1, d0)` z wyjściem Moore'a równym `y` (start: `000 / 0`), przejście przy wejściu `x`: `(y, d1, d0) --x--> (d1, d0, x)`!
   - `000/0`: `0->000, 1->001`; `001/0`: `0->010, 1->011`; `010/0`: `0->100, 1->101`; `011/0`: `0->110, 1->111`;
   - `100/1`: `0->000, 1->001`; `101/1`: `0->010, 1->011`; `110/1`: `0->100, 1->101`; `111/1`: `0->110, 1->111`.
   - Wszystkie 8 stanów jest parami nierównoważnych (każda para różni się wyjściem dziś, za 1 takt lub za 2 takty!).
3. **Mealy `-3` w UZ (4 stany: `A, B, CD, E` — por. `notatki/02`, Przykład 5):**
   - `A`: `0/1 -> B`, `1/0 -> CD`; `B`: `0/0 -> CD`, `1/1 -> CD`; `CD`: `0/1 -> CD`, `1/0 -> E`; `E`: `0/0 -> E`, `1/1 -> E`.

### Odpowiedź K2.4 (`26.02.2026`, Zad. 3) — Parzystość jedynek od MSB (3 stany, Gray, D)
- **Stany:** `S0` (oczekiwanie, `A=0`), `S1` (w trakcie liczby, parzysta liczba `1`), `S2` (w trakcie liczby, nieparzysta liczba `1`).
- **Przejścia i wyjścia `(stan+ / XY)`:**
  - `S0`: `A=0, B=* -> S0/00`; `A=1, B=0 -> S1/00`; `A=1, B=1 -> S2/00`.
  - `S1`: `A=0, B=* -> S0/11` *(koniec: parzysta!)*; `A=1, B=0 -> S1/00`; `A=1, B=1 -> S2/00`.
  - `S2`: `A=0, B=* -> S0/01` *(koniec: nieparzysta!)*; `A=1, B=0 -> S2/00`; `A=1, B=1 -> S1/00`.
- **Kodowanie Graya:** `S0 = 00`, `S1 = 01`, `S2 = 11` (kod `10` jest nieużywany $\Rightarrow$ `d`).
- **Funkcje wzbudzeń D w kolejności malejących wag `(Q1=8, Q0=4, A=2, B=1)`:**
  - `D1(Q1, Q0, A, B) = Σ(3, 7, 14), d(8, 9, 10, 11)`
  - `D0(Q1, Q0, A, B) = Σ(2, 3, 6, 7, 14, 15), d(8, 9, 10, 11)`
  - *(Pomocniczo wyjścia: `X(Q1,Q0,A,B) = Σ(4, 5), d(8..11)`, `Y(Q1,Q0,A,B) = Σ(4, 5, 12, 13), d(8..11)`.)*

### Odpowiedź K2.5 (`10.02.2026`, Zad. 3) — Mealy `+2` w NKB + bit stopu `AB=00` + błąd `C=1` (4 stany)
- **Stany:**
  - `S0` (spoczynek): `X=0, Y=* -> S0 / 000`; `X=1, Y=0 -> S1 / 100`; `X=1, Y=1 -> S1 / 110`.
  - `S1` (w liczbie, przeniesienie `+1` od bitu 1): `X=1, Y=0 -> S2 / 110`; `X=1, Y=1 -> S1 / 100`; `X=0, Y=* -> S3 / 110` *(wypisuje końcowe przeniesienie `1`, następny takt musi być bitem stopu!)*.
  - `S2` (w liczbie, brak przeniesienia): `X=1, Y=0 -> S2 / 100`; `X=1, Y=1 -> S2 / 110`; `X=0, Y=* -> S0 / 000` *(bit stopu `AB=00` wypisany od razu!)*.
  - `S3` (bit stopu / ignorowanie zbyt wczesnej liczby): `X=0, Y=* -> S0 / 000`; `X=1, Y=* -> S3 / 001` *(bit stopu `AB=00` + błąd `C=1` przez cały czas trwania kolizyjnej liczby!)*.
- **Weryfikacja przykładu (`X=110110, Y=111111`):** `S0 -(11/110)-> S1 -(11/100)-> S1 -(01/110)-> S3 -(11/001)-> S3 -(11/001)-> S3 -(01/000)-> S0` $\Rightarrow$ `A=111000, B=101000, C=000110` (100% zgodności!).

### Odpowiedź K2.6 (`Kolokwium — ZM`) — Moore `×2` w Znak-Moduł (9 stanów!)
- **Klucz do 9 stanów (a nie 11!):** Gdy na wejściu pojawia się ostatni bit (`B=1`, **bit znaku**), a buforowany najstarszy bit modułu `buf == 0`, to jest to zbędne zero wiodące modułu — NIE emitujemy go, tylko od razu przechodzimy do stanu emitującego znak (`L0`/`L1`)! Dopiero gdy `buf == 1`, musimy go wypisać (`F10`/`F11`), co wydłuża wynik o 1 bit.
- **9 stanów Moore'a `Nazwa / CD`:**
  - `IDLE / 00`: `B=0 -> IDLE`; `B=1, A=0 -> S00`; `B=1, A=1 -> S01`.
  - `S00 / 01` *(wy=0, buf=0)* i `S10 / 11` *(wy=1, buf=0)*: `B=0, A=0 -> S00`; `B=0, A=1 -> S01`; `B=1, A=0 -> L0`; `B=1, A=1 -> L1`.
  - `S01 / 01` *(wy=0, buf=1)* i `S11 / 11` *(wy=1, buf=1)*: `B=0, A=0 -> S10`; `B=0, A=1 -> S11`; `B=1, A=0 -> F10`; `B=1, A=1 -> F11`.
  - `F10 / 11` *(wypisuje `buf=1`, pamięta znak `0`)*: dowolne `AB` (przerwa `B=0`) `-> L0`.
  - `F11 / 11` *(wypisuje `buf=1`, pamięta znak `1`)*: dowolne `AB` (przerwa `B=0`) `-> L1`.
  - `L0 / 01` *(wypisuje znak `0`)* i `L1 / 11` *(wypisuje znak `1`)*: `B=0 -> IDLE`; (`B=1, A=0 -> S00`; `B=1, A=1 -> S01`).
- **Testy:**
  - `15 (01111_ZM)`, od LSB `1,1,1,1,0`: `IDLE -> S01(0) -> S11(1) -> S11(1) -> S11(1) -> F10(1) -> L0(0) -> IDLE` $\Rightarrow$ wynik `011110_ZM = +30` (6 bitów!).
  - `-2 (1010_ZM)`, od LSB `0,1,0,1`: `IDLE -> S00(0) -> S01(0) -> S10(1) -> L1(1) -> IDLE` $\Rightarrow$ wynik `1100_ZM = -4` (4 bity!).

### Odpowiedź K2.7 (`14.01.2022`, Zad. 2, 20 pkt) — Automat Moore'a `×3` w NKB (dokładnie 6 stanów)
- **Zasada konstrukcji:** W Mealy'ego dla `×3` wystarczają 3 przeniesienia $c \in \{0, 1, 2\}$. W **Moore'a** stan musi pamiętać parę `(przeniesienie c, wyjście y)` $\Rightarrow 3 \times 2 = \mathbf{6}$ parami nierównoważnych stanów (0 par redukowalnych!):
  - `A / 0` (`c=0, y=0`, **start**), `B / 1` (`c=0, y=1`),
  - `C / 0` (`c=1, y=0`), `D / 1` (`c=1, y=1`),
  - `E / 0` (`c=2, y=0`), `F / 1` (`c=2, y=1`).
- **Tablica przejść ($S = 3x + c \Rightarrow c^+ = \lfloor S/2 \rfloor,\; y^+ = S \bmod 2$):**
  - `A/0` i `B/1` (`c=0`): `0 -> A`, `1 -> D` (`3 -> c=1, y=1`)
  - `C/0` i `D/1` (`c=1`): `0 -> B` (`1 -> c=0, y=1`), `1 -> E` (`4 -> c=2, y=0`)
  - `E/0` i `F/1` (`c=2`): `0 -> C` (`2 -> c=1, y=0`), `1 -> F` (`5 -> c=2, y=1`)
- **Testy (bity od LSB; wyjście po każdym bicie to wyjście stanu docelowego):**
  - **`9` (`0001001`, od LSB `1,0,0,1,0,0,0`):** stany **`A D B A D B A A`** (`ADBADBAA`), wyjścia (LSB→MSB): `1,1,0,1,1,0,0` $\Rightarrow$ `0011011_2 = 27`!
  - **`3` (`0011`, od LSB `1,1,0,0`):** stany **`A D E C B`** (`ADECB`), wyjścia (LSB→MSB): `1,0,0,1` $\Rightarrow$ `1001_2 = 9`!

### Odpowiedź K2.8 (`22.01.2021 A/B`) — ROM dla Moore'a, Gray na D, Mealy pierwsza `1`
1. **ROM dla Moore'a (5 stanów, $m=2$ wejścia, $p=4$ wyjścia):**
   - **A) NKB:** $k = \lceil\log_2 5\rceil = 3$ przerzutniki; `ROM1` (wzbudzenia): $L_A = 3+2 = 5$, $L_D = 3$; `ROM2` (wyjścia): $L_A = 3$, $L_D = 4$ $\Rightarrow$ **`3 5 3 3 4`**.
   - **B) `1 z N` (PUŁAPKA!):** $k = \mathbf{5}$ przerzutników; `ROM1`: $L_A = 5+2 = \mathbf{7}$, $L_D = \mathbf{5}$; `ROM2`: $L_A = \mathbf{5}$, $L_D = \mathbf{4}$ $\Rightarrow$ **`5 7 5 5 4`**.
2. **Moore na 2 przerzutnikach D (`00 -> 01 -> 11 -> 10 -> 00` dla `X=1`, trzymanie stanu dla `X=0`; wagi malejące `QB=4, QA=2, X=1`):**
   - `DA(QB, QA, X) = SUMA(1, 2, 3, 6)` *(dla `00,1->01`; `01,0->01`; `01,1->11`; `11,0->11`)*
   - `DB(QB, QA, X) = SUMA(3, 4, 6, 7)` *(dla `01,1->11`; `10,0->10`; `11,0->11`; `11,1->10`)*
3. **Mealy wykrywający pierwszą `1` od MSB (wejścia `X, Y`, wyjście `Z`, minimalnie **2 stany**: `A` przed pierwszą `1`, `B` po pierwszej `1`):**

| Stan | `XY=00` | `XY=01` (koniec/reset) | `XY=10` | `XY=11` (1 i reset) |
| :---: | :---: | :---: | :---: | :---: |
| **`A` (start)** | `A / 0` | `A / 0` | `B / 1` *(pierwsza `1`!)* | `A / 1` *(pierwsza `1` i reset!)* |
| **`B` (po `1`)** | `B / 0` | `A / 0` | `B / 0` | `A / 0` |

*(Uwaga: jeśli na `Y=1` wejście `X` oznacza wyłącznie znak końca bez bitu danych, dla `XY=11` dopuszcza się `A / 0` lub `d` — warto to zapisać jednym zdaniem założenia.)*

---

## Blok 3: Synteza wyższego rzędu (BO, ASM, BS)

### Odpowiedź K3.1 (`16.01.2026 W1/W2`, 35 pkt) — Uniwersalny BO: $Z^Z$ i $2^Z$
**Kluczowe triki sprzętowe BO:**
1. Brak stałych `1` i `2` na wejściach `M0` $\Rightarrow$ wytwarzamy je licznikiem `L` (`RL` $\to 0$, `C+` $\to 1$, `C+` $\to 2$) i przesyłamy przez `M0=4` do `R1`/`R2`.
2. Bramka `NOR` (`ZERO`) wisi na **wyjściu `M0`** — żeby zbadać `L==0`, trzeba ustawić `M0=4`, a żeby zbadać `Wejście==0`, trzeba ustawić `M0=2`. Nie można w tym samym takcie mnożyć (`M0=1`) i testować `L==0` (`M0=4`).

#### Wersja 1: $Z^Z$ (7 stanów minimalnych: `S0..S6`)
- **Operacje i sygnały:**
  - `L <- 0, R2 <- Wejście`: `RL=1, M0=2, LE2=1`
  - `L <- L + 1`: `C+=1`
  - `R1 <- L`: `M0=4, LE1=1`
  - `L <- Wejście` + test `Wejście == 0`: `M0=2, LEL=1` + romb `ZERO`
  - `R1 <- R1 * R2, L <- L - 1`: `M0=1, LE1=1, C-=1`
  - Test `L == 0`: `M0=4` + romb `ZERO`
- **Diagram ASM (`S0..S6`):**
  - `S0`: romb `START`: `0 -> S0`; `1 ->` owal `RL, M0=2, LE2` `-> S1`.
  - `S1`: prostokąt `C+` `-> S2`.
  - `S2`: prostokąt `M0=4, LE1` `-> S3`. *(Teraz `R1 = 1`, `R2 = Z`.)*
  - `S3`: prostokąt `M0=2, LEL` + romb `ZERO`: `1 -> S6` *(dla `Z=0`, w `R1` już jest `1 = 0^0`!)*; `0 -> S4`.
  - `S4`: prostokąt `M0=1, LE1, C-` `-> S5`.
  - `S5`: prostokąt `M0=4` + romb `ZERO`: `1 -> S6`; `0 -> S4`.
  - `S6`: prostokąt `READY` `-> S0`.
- **Test symulacyjny:**
  - `Z = 0`: `S0 (L<-0, R2<-0) -> S1 (L<-1) -> S2 (R1<-1) -> S3 (L<-0, ZERO=1) -> S6 (READY=1, R1=1) -> S0`.
  - `Z = 3`: `S0 (L<-0, R2<-3) -> S1 (L<-1) -> S2 (R1<-1) -> S3 (L<-3, ZERO=0) -> S4 (R1<-3, L<-2) -> S5 (ZERO=0) -> S4 (R1<-9, L<-1) -> S5 (ZERO=0) -> S4 (R1<-27, L<-0) -> S5 (ZERO=1) -> S6 (READY=1, R1=27) -> S0`.

#### Wersja 2: $2^Z$ (8 stanów minimalnych: `S0..S7`)
- **Trik oszczędzający 1 stan w `S2`:** ponieważ rejestr `R1` zatrzaskuje **starą** wartość `L` (=1) na zboczu zegara, w jednym stanie `S2` robimy równolegle `M0=4, LE1` (`R1 <- 1`) **ORAZ** `C+` (`L <- 2`)!
- **Diagram ASM (`S0..S7`):**
  - `S0`: romb `START`: `0 -> S0`; `1 ->` owal `RL` `-> S1`.
  - `S1`: prostokąt `C+` `-> S2`. *(`L = 1`)*
  - `S2`: prostokąt `M0=4, LE1, C+` `-> S3`. *(`R1 = 1, L = 2`)*
  - `S3`: prostokąt `M0=4, LE2` `-> S4`. *(`R2 = 2`)*
  - `S4`: prostokąt `M0=2, LEL` + romb `ZERO`: `1 -> S7` *(`Z=0 => R1=1`)*; `0 -> S5`.
  - `S5`: prostokąt `M0=1, LE1, C-` `-> S6`.
  - `S6`: prostokąt `M0=4` + romb `ZERO`: `1 -> S7`; `0 -> S5`.
  - `S7`: prostokąt `READY` `-> S0`.
- **Test symulacyjny:**
  - `Z = 0`: `S0 -> S1 -> S2 (R1=1,L=2) -> S3 (R2=2) -> S4 (L=0, ZERO=1) -> S7 (READY=1, R1=1) -> S0`.
  - `Z = 3`: `S0 -> S1 -> S2 -> S3 -> S4 (L=3) -> S5 (R1=2,L=2) -> S6 -> S5 (R1=4,L=1) -> S6 -> S5 (R1=8,L=0) -> S6 (ZERO=1) -> S7 (READY=1, R1=8) -> S0`.

### Odpowiedź K3.2 (`16.01.2026 W1/W2`, 10 pkt) — Gotowy diagram ASM (`1 z N` + ROM)
*(Konwencja jawna na rombach: lewa gałąź = `0` (`D'`, `E'`), prawa = `1` (`D`, `E`). **Kluczowa zasada ze slajdu 26 `ptc_w5_26swp.pdf`:** klatki operacyjna, decyzyjna i warunkowa **tego samego stanu nie mogą zawierać tego samego sygnału!** Ponieważ górny prostokąt ma `A,B,C`, a owale pod górnym rombem `D` mają `C` i `B`, prostokąt `A,B,C` **MUSI** być osobnym stanem od górnego rombu `D` + owali `C, B` — inaczej owale `B` i `C` naruszałyby zasadę ze slajdu 26 i zniknęłyby przez pochłanianie!)*

- **Wersja 1 (3 stany: `S1, S2, S3`):**
  - Podział stanów zgodny ze slajdem 26 `ptc_w5_26swp.pdf` oraz slajdami 22–23 `ptc_cw5-6_26.pdf` (połączenie klatek decyzyjnych w jednym stanie):
    - `S1` = prostokąt `A,B,C` *(sam prostokąt — brak konfliktu z owalami `C, B`!)*.
    - `S2` = górny romb `D` + owale `C` (`D'`) i `B` (`D`) + romb `E` (gałąź `D=1`) + owal `A` (`D*E`) *(stan decyzyjno-warunkowy z 2 powiązanymi rombami; każdy owal jest aktywny!)*.
    - `S3` = prostokąt `B` + dolny romb `D`.
  - **Wzbudzenia D (`1 z N`):**
    - `DS1 = S2*D*E + S3*D'`
    - `DS2 = S1`
    - `DS3 = S2*D' + S2*D*E' + S3*D` *(równoważnie: `S2*(D' + E') + S3*D`)*
  - **Wyjścia:** `A = S1 + S2*D*E`, `B = S1 + S2*D + S3`, `C = S1 + S2*D'`.
  - **Pamięć ROM dla tych funkcji (`1 z N`):** $k=3$ bity stanu (`S1,S2,S3`) + $m=2$ wejścia (`D,E`) $\Rightarrow L_A = \mathbf{5}$ linii adresowych ($2^5 = 32$ słowa); $L_D = 3\text{ (DS1..DS3)} + 3\text{ (A,B,C)} = \mathbf{6}$ linii danych ($32 \times 6 = 192$ bity). *(Uwaga porównawcza: przy kodowaniu minimalnym NKB byłoby $k=2 \Rightarrow L_A = 4$ [16 słów], $L_D = 2+3 = 5$ bitów.)*
- **Wersja 2 (5 stanów: `S1..S5`):**
  - Podział na 5 legalnych kształtów stanu (slajd 23 `ptc_cw5-6_26.pdf` + slajd 26 `ptc_w5_26swp.pdf`):
    - `S1` = prostokąt `A,B,C`; `S2` = górny romb `D` + owale `C, B`; `S3` = prostokąt `B`; `S4` = dolny romb `D`; `S5` = romb `E` + owal `A`.
  - **Wzbudzenia D (`1 z N`):** `DS1 = S4*D' + S5*E`, `DS2 = S1`, `DS3 = S2*D' + S4*D + S5*E'`, `DS4 = S3`, `DS5 = S2*D`.
  - **Wyjścia:** `A = S1 + S5*E`, `B = S1 + S2*D + S3`, `C = S1 + S2*D'`.
  - **Pamięć ROM dla tych funkcji (`1 z N`):** $k=5$ bitów stanu + $m=2$ wejścia $\Rightarrow L_A = \mathbf{7}$ linii adresowych ($2^7 = 128$ słów); $L_D = 5 + 3 = \mathbf{8}$ linii danych ($128 \times 8 = 1024$ bity). *(Dla NKB: $k=3 \Rightarrow L_A = 5$, $L_D = 6$.)*

### Odpowiedź K3.3 (`10.02.2026`, 20 pkt) — Suma $N$ liczb na BO z `A+B` (6 stanów minimalnych!)
- **Sprytny trik (6 stanów `S0..S5`, obsługuje nawet $N=0$!):** pierwszą liczbę ładujemy wprost do `R1` (bez osobnego zerowania `R1`), a `M0=2` umieszczamy **w klatce operacyjnej (prostokącie) stanu `S0`** (bezpieczne przy `START=0`, bo żaden `LE` nie jest aktywny, gwarantuje ważne `ZERO` przed rombem `ZERO` i spełnia zasadę ze slajdu 26 — bez powtarzania `M0=2` w owalach!).
- **Diagram ASM (`S0..S5`):**
  - `S0`: prostokąt `M0=2` + romb `START`: `0 -> S0`; `1 ->` romb `ZERO` *(bada `Wejście == 0`)*:
    - `ZERO=1` ($N=0$): owal `LE1` (`R1 <- 0`) `-> S5`.
    - `ZERO=0` ($N \ge 1$): owal `LEL, READY` (`L <- N`, sygnalizacja gotowości na 1. liczbę!) `-> S1`.
  - `S1`: prostokąt `M0=2, LE1, C-` (`R1 <- x_1`, `L <- N-1`) `-> S2`.
  - `S2`: prostokąt `M0=4` + romb `ZERO`: `1 -> S5`; `0 ->` owal `C-, READY` (`L <- L-1`, gotowość na kolejną liczbę!) `-> S3`.
  - `S3`: prostokąt `M0=2, LE2` (`R2 <- x_i`) `-> S4`.
  - `S4`: prostokąt `M0=1, LE1` (`R1 <- R1 + R2`) `-> S2`.
  - `S5`: prostokąt `END` `-> S0`.
- **Test symulacyjny:**
  - Dla `N=1` (`1, 5`): `S0 (L<-1, READY=1) -> S1 (R1<-5, L<-0) -> S2 (ZERO=1) -> S5 (END=1, R1=5) -> S0`.
  - Dla `3, 1, 2, 3`: `S0 (L<-3, READY=1) -> S1 (R1<-1, L<-2) -> S2 (L!=0, L<-1, READY=1) -> S3 (R2<-2) -> S4 (R1<-3) -> S2 (L!=0, L<-0, READY=1) -> S3 (R2<-3) -> S4 (R1<-6) -> S2 (ZERO=1) -> S5 (END=1, R1=6) -> S0`.

### Odpowiedź K3.4 — Średnia 4 liczb (`08.02.2024`) i Minimum (`26.02.2026`)
1. **Średnia całkowita `(R1+R2+R3+R4)/4` w `R1` (`08.02.2024`):**
   - 5 kolejnych stanów (adresy 2-bitowe `M1, M2`: `00=R1, 01=R2, 10=R3, 11=R4`; 1-bitowy `M0=1` wybiera sumator):
     - `S1`: `M1=00, M2=01, M0=1, LE1` (`R1 <- R1 + R2`)
     - `S2`: `M1=00, M2=10, M0=1, LE1` (`R1 <- R1 + R3`)
     - `S3`: `M1=00, M2=11, M0=1, LE1` (`R1 <- R1 + R4`)
     - `S4`: `SHR1` (`R1 <- R1 >> 1`)
     - `S5`: `SHR1` (`R1 <- R1 >> 1`, wynik w `R1`!).
   - **Czas realizacji:** **5 taktów zegara** (5 okresów $T_{CLK}$). *(Uwaga inżynierska: przy dużych liczbach 8-bitowych suma 4 liczb może przekroczyć 8 bitów; warianty z wcześniejszym `SHR` każdego rejestru unikają przepełnienia kosztem zaokrąglenia i zajmują również ok. 5–6 taktów, jeśli `SHR1..SHR4` odpalisz równolegle w 2 taktach, a potem 3 sumowania = 5 taktów!)*
2. **Minimum z `R1, R2, R3` wpisane do wszystkich `R1, R2, R3` (`26.02.2026`, 3 stany):**
   - `S1`: prostokąt `M1=00, M2=01` + romb `WIĘKSZE` (`R1 > R2`): dla `1` owal `M0=1, LR1` (`R1 <- R2`) → `S2`. *Opis po prawej: `R1 = min(R1, R2)`.*
   - `S2`: prostokąt `M1=00, M2=10` + romb `WIĘKSZE` (`R1 > R3`): dla `1` owal `M0=1, LR1` (`R1 <- R3`) → `S3`. *Opis po prawej: `R1 = min(R1, R2, R3)`.*
   - `S3`: prostokąt `M2=00, M0=1, LR2, LR3` (`R2 <- R1, R3 <- R1`). *Opis po prawej: `R1 = R2 = R3 = min(R1, R2, R3)`.*

### Odpowiedź K3.5 (`20.02.2024`, Zad. 1) — NWD z transkoderem `U2/NKB` i wyjściem na subtraktorze
- **Kluczowa pułapka sprzętowa (po co rejestry mają `RST`?!):** Subtraktor zawsze liczy `R1 - R2`, a jego wyjście jest jednocześnie **`wyjściem`** całego układu! Gdy `ZERO = 1` (`R1 == R2`), na `wyjściu` jest **`R1 - R2 = 0`**, a NIE wynik `NWD`! Dlatego po wykryciu `ZERO = 1` trzeba **wyzerować `rejestr2` (`RST2 = 1`)** — wtedy w kolejnym stanie na `wyjściu` pojawia się **`R1 - 0 = R1 = NWD`**!
- **Kodowanie 2-bitowego adresu multipleksera `M`:** `00` = `U2/NKB` (`-(R1-R2) = R2-R1`), `01` = wyjście `subtraktora` (`R1-R2`), `10` = `L1`, `11` = `L2`. (Wspólny multiplekser $\Rightarrow$ wczytanie `L1` i `L2` wymaga 2 stanów.)
- **Diagram ASM (`S0..S3`):**
  - `S0`: prostokąt `M=10, LE1` (`R1 <- L1`) `-> S1` *(jeśli dodamy `START`, to w `S0` romb `START` + owal `M=10, LE1`)*.
  - `S1`: prostokąt `M=11, LE2` (`R2 <- L2`) `-> S2`.
  - `S2`: romb `ZERO` (`R1 == R2`?):
    - `ZERO=1`: owal **`RST2`** (`R2 <- 0`) `-> S3`.
    - `ZERO=0`: romb `NB` (`R1 < R2`?):
      - `NB=0` (`R1 > R2`): owal `M=01, LE1` (`R1 <- R1 - R2`) `-> S2`.
      - `NB=1` (`R1 < R2`): owal `M=00, LE2` (`R2 <- U2/NKB(R1 - R2) = R2 - R1`) `-> S2`.
  - `S3`: prostokąt pusty *(lub `GOTOWY`)* — na **`wyjściu`** jest **`R1 - R2 = R1 - 0 = NWD`**! (koniec / pętla `S3 -> S3` lub powrót do `S0`).
- **Symulacja `NWD(77, 35)`:**
  - `S0`: `R1 <- 77` $\to$ `S1`: `R2 <- 35`
  - `S2`: `(77, 35)` `[ZERO=0, NB=0: R1<-42]` $\to$ `(42, 35)` `[NB=0: R1<-7]` $\to$ `(7, 35)` `[NB=1, U2/NKB(-28)=28: R2<-28]` $\to$ `(7, 28)` `[NB=1: R2<-21]` $\to$ `(7, 21)` `[NB=1: R2<-14]` $\to$ `(7, 14)` `[NB=1: R2<-7]` $\to$ `(7, 7)` **`[ZERO=1: RST2 => R2<-0]`**
  - `S3`: `(7, 0)` $\Rightarrow$ **`wyjście = 7 - 0 = 7`**!

### Odpowiedź K3.6 (`22.01.2021 A/B`, 2 × 14 pkt) — 2-stanowy ASM Moore'a (`A`, `B:Z`)
1. **Równania `1 z N` (`QA` = stan `A`, `QB` = stan `B`):**
   - `DA = QA * X + QB * Y`
   - `DB = QA * X' + QB * Y'`
   - `Z = QB`
2. **Odpowiedź 7-znakowa `Z` dla `X = 110010`, `Y = 010011`:**
   - **KLUCZOWA ZASADA (komentarz prowadzącego!):** Ponieważ `Z` stoi w **prostokącie** (automat **Moore'a**), wyjście zależy wyłącznie od stanu bieżącego, a w DASM **brak sygnału w klatce oznacza `0` (nie `U`!)**. Stąd przy 6 taktach wejścia dostajemy **7 wartości `Z`**: 1. wartość już po `RESET` (w stanie `A`) + 6 wartości po kolejnych zboczach!
   - Przebieg: `RESET -> A(Z=0)` $\xrightarrow{X=1}$ `A(0)` $\xrightarrow{X=1}$ `A(0)` $\xrightarrow{X=0}$ `B(1)` $\xrightarrow{Y=0}$ `B(1)` $\xrightarrow{Y=1}$ `A(0)` $\xrightarrow{X=0}$ `B(1)`.
   - **Wynik:** **`0001101`**.

### Odpowiedź K3.7 (`22.01.2021 B`, 14 pkt) — 3-stanowy ASM Mealy'ego (detektor zmiany bitu)
- **Funkcja układu:** Detektor zbocza / zmiany bitu na wejściu `X` (`Z=1`, gdy bieżący bit różni się od poprzedniego; dla pierwszego bitu po `RESET` `Z=0`).
- **Dlaczego 6 znaków (a nie 7)?** Ponieważ `Z` jest w **owalu (wyjście Mealy'ego)** — każdemu z 6 bitów wejścia `X` odpowiada dokładnie 1 wyjście w tym samym takcie!
- Przebieg dla `X = 110010`:
  - `S0` + `1` $\to$ `SR` (`Z=0`)
  - `SR` + `1` $\to$ `SR` (`Z=0`)
  - `SR` + `0` $\to$ owal `Z` $\to$ `SL` (`Z=1`)
  - `SL` + `0` $\to$ `SL` (`Z=0`)
  - `SL` + `1` $\to$ owal `Z` $\to$ `SR` (`Z=1`)
  - `SR` + `0` $\to$ owal `Z` $\to$ `SL` (`Z=1`)
- **Wynik:** **`001011`**.

### Odpowiedź K3.8 (`14.01.2022`, Zad. 3, 36 pkt) — Zliczanie pary `(Dane[A], Dane[A+1])` bez nakładania
1. **Część A — Blok Operacyjny (BO): 5 rejestrów/liczników + 2 komparatory + NOR:**
   - `L_ADR` (licznik w górę: `LE_A`, `CU_A`) — bieżący `ADRES` w pamięci (ładowany `LiczbaA`).
   - `L_LICZ` (licznik w dół: `LE_B`, `CD_B` + `NOR` $\to$ `ZERO`) — liczba pozostałych nieprzeczytanych słów (ładowany `LiczbaB`).
   - `R_P1` (`LE_P1`), `R_P2` (`LE_P2`) — rejestry pamiętające wzorcową parę `(Dane[A], Dane[A+1])`.
   - `L_WYN` (licznik w górę: `RST_W`, `CU_W`) — licznik wystąpień wystawiany na `WYNIK`.
   - `CMP1` (`Dane == R_P1` $\to$ `EQ1`) oraz `CMP2` (`Dane == R_P2` $\to$ `EQ2`).
```mermaid
flowchart LR
    LA["LiczbaA"] --> LADR["L_ADR (LE_A, CU_A)"] --> ADR(["ADRES"])
    LB["LiczbaB"] --> LLICZ["L_LICZ (LE_B, CD_B)"] --> NOR["NOR"] --> Z(["ZERO"])
    D["Dane (z pamięci)"] --> RP1["R_P1 (LE_P1)"] --> CMP1["CMP1"] --> EQ1(["EQ1"])
    D --> RP2["R_P2 (LE_P2)"] --> CMP2["CMP2"] --> EQ2(["EQ2"])
    D --> CMP1
    D --> CMP2
    LW["L_WYN (RST_W, CU_W)"] --> WYN(["WYNIK"])
```
2. **Część B — Diagram ASM (`S0..S5`, 6 stanów, bez nakładania, obsługuje pułapkę prefiksu np. `2,3,2,2,3`!):**
   - `S0` *(oczekiwanie)*: romb `Start`: `0 -> S0`; `1 ->` owal `LE_A, LE_B, RST_W` (`L_ADR<-A, L_LICZ<-B, L_WYN<-0`) `-> S1`.
   - `S1` *(wczytanie 1. wzorca)*: prostokąt `LE_P1, CU_A, CD_B` (`R_P1<-Dane[A], ADR++, LICZ--`) `-> S2`.
   - `S2` *(wczytanie 2. wzorca + zaliczenie 1. pary)*: prostokąt `LE_P2, CU_A, CD_B, CU_W` (`R_P2<-Dane[A+1], ADR++, LICZ--, WYNIK<-1`) `-> S3`.
   - `S3` *(szukanie 1. elementu pary `P1`)*: romb `ZERO`: `1 -> S5`; `0 ->` romb `EQ1`:
     - `EQ1=0`: owal `CU_A, CD_B` `-> S3` *(idź dalej)*.
     - `EQ1=1`: owal `CU_A, CD_B` `-> S4` *(znaleziono `P1`, sprawdź następny element!)*.
   - `S4` *(sprawdzenie 2. elementu pary `P2`)*: romb `ZERO`: `1 -> S5`; `0 ->` romb `EQ2`:
     - `EQ2=1`: owal `CU_W, CU_A, CD_B` `-> S3` *(znaleziono pełną parę — zalicz i przejdź za parę, bez nakładania!)*.
     - `EQ2=0`: przejście **bez `CU_A`/`CD_B`** `-> S3` *(KLUCZOWA PUŁAPKA: bieżący element nie pasował do `P2`, ale może zaczynać nową parę jako `P1`, np. drugie `2` w `2,3,2,2,3` — dlatego w `S3` testujemy go jeszcze raz bez cofania adresu!)*.
   - `S5` *(koniec)*: prostokąt `GOTOWY` `-> S0`.
   - *(Test na `2,2,2,2,2,3,3,1,2,1`: `S1..S2` zalicza parę `1–2` [`WYN=1`]; `S3` widzi poz. 3 `2==P1` $\to$ `S4` widzi poz. 4 `2==P2` [`WYN=2`, idzie na poz. 5]; `S3` widzi poz. 5 `2==P1` $\to$ `S4` widzi poz. 6 `3!=P2` $\to$ wraca na poz. 6 do `S3`, dalej brak pary $\to$ `WYNIK = 2`!)*

---

## Blok 4: Pamięci statyczne SRAM

### Odpowiedź K4.1 (`08.02.2024`, Zad. 1) — `512 × 8b` z modułów `16 B × 1 bit`, adres `300`
- **Parametry modułu (PUŁAPKA BAJTÓW!):** `16 B` = $16 \times 8 = \mathbf{128\text{ bitów}}$. Przy słowie 1-bitowym moduł ma **$128$ słów $\times$ 1 bit** $\Rightarrow LA_{mod} = \log_2(128) = \mathbf{7}$ linii adresowych (`A0..A6`).
- **Parametry pamięci docelowej:** `512` słów $\times$ 8 bitów $\Rightarrow LA_{doc} = \log_2(512) = \mathbf{9}$ linii adresowych (`A0..A8`).
- **Liczba modułów:** $K_{szer} = 8 / 1 = \mathbf{8}$ modułów w banku (wydłużanie słowa); $K_{gl} = 512 / 128 = \mathbf{4}$ banki (rozszerzanie przestrzeni) $\Rightarrow$ łącznie **$8 \times 4 = \mathbf{32}$ moduły SRAM**.
- **Połączenia:** Demultiplekser `1 z 4` sterowany liniami `A8, A7` (2 bity) z wejściem danych `GCS'` zasila `CS'` czterech banków. Wspólne `A0..A6` (magistrala 7-bitowa) i `WE'` do wszystkich 32 modułów; w każdym banku 8 modułów podpiętych osobno pod bity `D0..D7` wspólnej 8-bitowej magistrali danych.
- **Położenie adresu `300`:** $300_{10} = \mathbf{10}\,0101100_2 = 2 \cdot 128 + 44$.
  - Bity `A8 A7 = 10_2 = 2` $\Rightarrow$ **Bank 2 (3. bank od góry)**, adres wewnętrzny **`44`**.
  - **PUŁAPKA ZNAKU `X`:** Znakiem `X` trzeba zaznaczyć **WSZYSTKIE 8 modułów** należących do Banku 2 (bo słowo 8-bitowe pod adresem `300` ma po 1 bicie w każdym z 8 układów tego banku!).

### Odpowiedź K4.2 (`przykladowe zadania 2026.pdf`, s. 2 i 4) — Czasy SRAM i MUX w ROM
1. **Czasy dostępu SRAM (`tAA=10, tACS=17, tDW=8, tAW=10, tCW=10, tWP=10`):**
   - **A) Odczyt:** Dane stają się ważne dopiero po spełnieniu OBU warunków (od `CS'` i od ustalenia adresu):
     $$t_{odczyt} = \max(t_{ACS},\; t_{adr} + t_{AA}) = \max(17,\; 4 + 10) = \mathbf{17\text{ ns}}$$
   - **B) Czy zapis przy `WE'=0` trwającym 10 ns się powiedzie?** **NIE!** Zapis zatrzaskuje się na narastającym zboczu `CS'+WE'` ($t = 10\text{ ns}$). Adres pojawił się w $t=5\text{ ns}$ (wymaga $5 + t_{AW} = 15\text{ ns}$), a dane w $t=10\text{ ns}$ (wymagają $10 + t_{DW} = 18\text{ ns}$). Oba czasy `tAW` i `tDW` są naruszone.
   - **C) Najwcześniejszy poprawny moment zapisu (od `CS'` w $t=0$):**
     $$t_{zapis} = \max(t_{CW},\; t_{WP},\; t_{adr} + t_{AW},\; t_{dane} + t_{DW}) = \max(10,\; 10,\; 5 + 10,\; 10 + 8) = \mathbf{18\text{ ns}}$$
2. **Multiplekser (2 linie adresowe, 16 wejść danych) w pamięci ROM:**
   - Każde wejście multipleksera (zarówno 2 wejścia adresowe wyboru kanału, jak i wszystkie 16 wejść danych) musi być podane na **linie adresowe ROM** $\Rightarrow L_A = 2 + 16 = \mathbf{18}$ linii adresowych ($2^{18}$ słów).
   - Ponieważ 2 wejścia adresowe wybierają 1 z $2^2 = 4$ kanałów, to 16 wejść danych tworzy 4 kanały po $16 / 4 = \mathbf{4}$ bity $\Rightarrow L_D = \mathbf{4}$ linie danych wyjściowych!

### Odpowiedź K4.3 (`22.01.2021 A/B`, 2 × 8 pkt) — Liczba modułów i wejść adresowych demuxa
1. **Wariant A (`1 KiB × 1 bit` $\to$ `1 Mib × 4 bity`) — KLASYCZNA PUŁAPKA DEMUXA:**
   - Moduł: $1\text{ KiB} = 8\text{ Kib} = 8192$ słów 1-bitowych ($LA_{mod} = 13$).
   - Pamięć docelowa: $1\text{ Mib} / 4\text{ b} = 256\text{ Ki}$ słów 4-bitowych ($LA_{doc} = 18$).
   - Szerokość: $K_{szer} = 4/1 = 4$ moduły w banku. Głębokość: $K_{gl} = 256\text{ Ki} / 8\text{ Ki} = \mathbf{32}$ banki.
   - Łączna liczba modułów: $4 \times 32 = \mathbf{128}$.
   - Liczba wejść adresowych demultipleksera = $\log_2(K_{gl}) = \log_2(32) = \mathbf{5}$ (NIE $\log_2(128) = 7$ — demux wybiera **bank**, nie pojedynczy układ!).
   - **Odpowiedź:** **`128 5`**.
2. **Wariant B (`1 Kib × 1 bit` $\to$ `1 Mib × 1 bit`):**
   - $K_{szer} = 1$, $K_{gl} = 1024\text{ Ki} / 1\text{ Ki} = 1024$ banki $\Rightarrow$ $\log_2(1024) = \mathbf{10}$ linii adresowych demuxa.
   - **Odpowiedź:** **`1024 10`**.
