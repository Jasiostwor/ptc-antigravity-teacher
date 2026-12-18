# Klucz odpowiedzi — Zadania z rzeczywistych kolokwiów (2024–2026)

> **Ochrona przed spoilerem:** NIE otwieraj ani nie zdradzaj tego pliku przed samodzielną próbą studenta! Wszystkie przejścia, równania, ślady i czasy zweryfikowane skryptowo w `python3`.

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
