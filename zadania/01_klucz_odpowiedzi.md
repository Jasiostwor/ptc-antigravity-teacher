# Klucz odpowiedzi do Zestawu Startowego

---

## Blok 1

### Odpowiedź 1.1 (Kepler-PTC: 45s / 30m / 18h)
1. **Liczba przerzutników:**
   - **NKB:**
     - Sekundy (mod 45, `0..44`): $\lceil \log_2 45 \rceil = 6$ bitów.
     - Minuty (mod 30, `0..29`): $\lceil \log_2 30 \rceil = 5$ bitów.
     - Godziny (mod 18, `0..17`): $\lceil \log_2 18 \rceil = 5$ bitów.
     - **Razem NKB: 16 przerzutników.**
   - **BCD:**
     - Sekundy (`00..44`): `S1` mod 10 (4 bity) + `S10` mod 5 (3 bity) = 7 bitów.
     - Minuty (`00..29`): `M1` mod 10 (4 bity) + `M10` mod 3 (2 bity) = 6 bitów.
     - Godziny (`00..17`): `H1` mod 10 (4 bity) + `H10` mod 2 (1 bit) = 5 bitów.
     - **Razem BCD: 18 przerzutników.**
2. **Równania synchroniczne BCD (wspólny `CLK`):**
   - `CE_S1 = 1`; koniec sekund w stanie `44`: `TC_S = (S10 == 4) * (S1 == 4)` = `Q2_S10 * Q2_S1`.
   - `CE_S10 = (S1 == 9) = Q3_S1 * Q0_S1`.
   - `SRST_S1 = SRST_S10 = TC_S` (zeruje sekundy synchronicznie z `44 -> 00`!).
   - `CE_M1 = TC_S`; `CE_M10 = TC_S * (M1 == 9)`.
   - `TC_M = TC_S * (M10 == 2) * (M1 == 9)` (stan `29:44`).
   - *(Ponieważ `M1` to mod 10 a `M10` to mod 3, na `29` oba same zawiną się do `00` przy `CE`, więc osobny `SRST_M` nie jest nawet konieczny, jeśli `M1` i `M10` to gotowe mod 10 i mod 3!)*
   - `CE_H1 = TC_M`; `CE_H10 = TC_M * (H1 == 9)`.
   - Koniec doby w stanie `17:29:44`: `SRST_H1 = SRST_H10 = TC_M * (H10 == 1) * (H1 == 7)` = `TC_M * Q0_H10 * Q2_H1 * Q1_H1 * Q0_H1`.

### Odpowiedź 1.2 (Zegar Ziemi — asynchroniczny BCD `00:00..23:59`)
- `M1` (mod 10): `CLK` = impuls 1/min. Wyjście `Q3_M1` (opada na `9->0`) idzie na `CLK` (zbocze opadające) modułu `M10`.
- `M10` (mod 6): wyjście `Q2_M10` (opada na `5->0`) idzie na `CLK` (zbocze opadające) modułu `H1`.
- `H1` (mod 10): wyjście `Q3_H1` (opada na `9->0`) idzie na `CLK` (zbocze opadające) modułu `H10`.
- **Detektor stanu `24`:** `H10 = 2` (`Q1_H10 = 1`) oraz `H1 = 4` (`Q2_H1 = 1`) $\Rightarrow$ 2-wejściowa bramka NAND dająca `0` przy stanie `24` (przez zatrzask RS lub bezpośrednio, jeśli moduły mają wewnętrzną ochronę — na kolokwium lepiej dodać zatrzask RS!).
- **Łączenie resetów:** Ponieważ `INIT'` i wyjście detektora `24` są aktywne zerem, łączymy je **bramką AND** i podajemy na `CLR'` modułów `H1` i `H10` (a `INIT'` także na `CLR'` `M1` i `M10`).

---

## Blok 2

### Odpowiedź 2.1 (Automat `A + 2` od LSB)
`+2` binarnie to `...00010`: bit 0 przepisujemy bez zmian (`+0`), a od bitu 1 w górę dodajemy `1` (dokładnie jak w automacie `+1`!).
- **Mealy (3 stany: `S0` bit 0, `S1` dodaj 1 / przeniesienie, `S2` przepisuj resztę):**
  - `S0` (bit 0): `0/0 -> S1`, `1/1 -> S1`
  - `S1` (bit $\ge 1$, +1): `0/1 -> S2`, `1/0 -> S1`
  - `S2` (brak przeniesienia): `0/0 -> S2`, `1/1 -> S2`
  *(Test na `5 = 0101`, od LSB `1,0,1,0`: `S0 --1/1-> S1 --0/1-> S2 --1/1-> S2 --0/0-> S2` $\Rightarrow$ `0111 = 7`!)*
- **Moore (dokładnie 5 nierównoważnych stanów — zero redukcji!):**
  - `A/0` (start, przed bitem 0): `0 -> B0`, `1 -> B1`
  - `B0/0` (był bit 0, dalej `+1`, wyjście `0`): `0 -> C1`, `1 -> B0`
  - `B1/1` (był bit 0, dalej `+1`, wyjście `1`): `0 -> C1`, `1 -> B0`
  - `C0/0` (brak przeniesienia, wyjście `0`): `0 -> C0`, `1 -> C1`
  - `C1/1` (brak przeniesienia, wyjście `1`): `0 -> C0`, `1 -> C1`
  *(Uwaga: `A/0`, `B0/0` i `C0/0` mają to samo wyjście `0`, ale żadna z tych par NIE jest równoważna: dla `WE=0` dają odpowiednio `B0` (wy `0`), `C1` (wy `1`) i `C0` (wy `0`), więc `(A, B0)` i `(B0, C0)` odpadają od razu, a `(A, C0)` odpada w kolejnym kroku przez `(B0, C0)`!)*
- **Kodowanie Mealy w NKB:** `S0 = 00`, `S1 = 01`, `S2 = 10` (stan `11` = `d`). Wagi: `Q1=4, Q0=2, WE=1`.
  - `D1(Q1, Q0, WE) = Σ(2, 4, 5), d(6, 7)` (przejście do `10` z `(01,0)`, `(10,0)`, `(10,1)`).
  - `D0(Q1, Q0, WE) = Σ(0, 1, 3), d(6, 7)` (przejście do `01` z `(00,0)`, `(00,1)`, `(01,1)`).
  - `WY(Q1, Q0, WE) = Σ(1, 2, 5), d(6, 7)`.
- **ROM dla Mealy'ego:** $L_A = 2 + 1 = 3$ linie adresowe ($2^3 = 8$ słów), $L_D = 2 + 1 = 3$ linie danych (`Q1+, Q0+, WY`):
  - `000 -> 010`, `001 -> 011`, `010 -> 101`, `011 -> 010`, `100 -> 100`, `101 -> 101`, `110 -> ---`, `111 -> ---`.

### Odpowiedź 2.2 (Redukcja stanów)
1. **Przebieg 1 (różne wyjścia -> X):**
   - Grupa wy=0: `{A, C, D}`. Grupa wy=1: `{B, E, F}`. Wszystkie pary mieszane dostają `X`.
   - Pozostałe pary (zależności dla `WE=0`, `WE=1`):
     - `(C, A)`: `FB`, `AC` (skreślamy `AC` bo to ta sama para $\to$ zostaje `FB`)
     - `(D, A)`: `BB` (pomiń), `CC` (pomiń) $\Rightarrow$ **`OK`**!
     - `(D, C)`: `BF`, `CA`
     - `(E, B)`: `FD`, `EA` $\Rightarrow$ `FD` ma już `X` (różne wyjścia F=1, D=0)! Więc `(E, B)` dostaje **`X2`**!
     - `(F, B)`: `DD`, `EE` $\Rightarrow$ **`OK`**!
     - `(F, E)`: `DF`, `EA` $\Rightarrow$ `DF` ma już `X`! Więc `(F, E)` dostaje **`X2`**!
2. **Przebieg 2:**
   - `(C, A)` zależy od `FB` (jest `OK`) $\Rightarrow$ zostaje!
   - `(D, C)` zależy od `BF` (`OK`) i `CA` (zostaje) $\Rightarrow$ zostaje!
   - Brak nowych `X` — KONIEC!
3. **Klasy równoważności (3 stany!):**
   - `ACD` (wyjście `0`): `0 -> BF`, `1 -> ACD`
   - `BF` (wyjście `1`): `0 -> ACD`, `1 -> E`
   - `E` (wyjście `1`): `0 -> BF`, `1 -> ACD`
4. **Rozmiar ROM (Moore, 2 ROM-y):** 3 stany $\Rightarrow k = 2$ bity stanu, $m = 1$ wejście, $p = 1$ wyjście.
   - `ROM1`: $2+1 = 3$ linie adresowe (8 słów), $2$ linie danych (16 bitów).
   - `ROM2`: $2$ linie adresowe (4 słowa), $1$ linia danych (4 bity).

### Odpowiedź 2.3 (Sterowany generator impulsów — Gray + JK)
1. **Tablica przejść (kod Graya: `S1=00, S2=01, S3=11, S4=10`):**
   - `00`: `00 -> 00`, `01/10/11 -> 01`
   - `01`: `00/01 -> 00`, `10/11 -> 11`
   - `11`: `00/01/10 -> 00`, `11 -> 10`
   - `10`: `00/01/10/11 -> 00`
2. **Funkcje wzbudzeń JK** — jawna kolejność i wagi `(Q1, Q0, IN1, IN0) = (8, 4, 2, 1)`:
   - `J1(Q1, Q0, IN1, IN0) = Σ(6, 7), d(8, 9, 10, 11, 12, 13, 14, 15)` $\Rightarrow J_1 = Q_0 \cdot IN_1$
   - `K1(Q1, Q0, IN1, IN0) = Σ(8, 9, 10, 11, 12, 13, 14), d(0, 1, 2, 3, 4, 5, 6, 7)` $\Rightarrow K_1 = Q_0' + IN_1' + IN_0'$
   - `J0(Q1, Q0, IN1, IN0) = Σ(1, 2, 3), d(4, 5, 6, 7, 12, 13, 14, 15)` $\Rightarrow J_0 = Q_1' \cdot (IN_1 + IN_0)$
   - `K0(Q1, Q0, IN1, IN0) = Σ(4, 5, 12, 13, 14, 15), d(0, 1, 2, 3, 8, 9, 10, 11)` $\Rightarrow K_0 = Q_1 + IN_1'$
3. **Funkcja wyjścia Moore'a:** `Y(Q1, Q0) = Q1 + Q0` (bo tylko `S1 = 00` daje `Y = 0`).

---

## Blok 3

### Odpowiedź 3.1 (Suma N liczb)
1. **BO:** `RSUM` (wyjście idzie na wejście A sumatora i na wyjście układu; wejście B sumatora to `DANE`; wyjście sumatora wraca na wejście `RSUM`). `LK` ładuje `N_WE` sygnałem `LE_LK`, zmniejsza sygnałem `CD`, bramka NOR na wyjściu `LK` daje `ZERO`.
2. **ASM (2 stany — bardzo zgrabny!):**
   - **Stan `S1` (oczekiwanie):** Romb `START`. Dla `0`: powrót do `S1`. Dla `1`: owal `RESET, LE_LK` (zeruje `RSUM`, ładuje `N` do `LK`) $\to$ idzie do `S2`.
   - **Stan `S2` (sumowanie):** Romb `ZERO`. Dla `0` (jeszcze nie koniec): owal `LE, CD` (dodaje bieżące `DANE` do `RSUM` i zmniejsza `LK`) $\to$ powrót do `S2`. Dla `1` (`LK == 0`): owal `GOTOWY` $\to$ powrót do `S1`.
3. **Równania (kodowanie `1 z N`):**
   - `DS1 = S1 * START' + S2 * ZERO`
   - `DS2 = S1 * START + S2 * ZERO'`
   - `RESET = LE_LK = S1 * START`
   - `LE = CD = S2 * ZERO'`
   - `GOTOWY = S2 * ZERO`

### Odpowiedź 3.2 (ROM dla NWD)
- $k = 1$ bit stanu (`0` = S1, `1` = S2), $m = 3$ wejścia (`START, A>B, A=B`) $\Rightarrow L_A = 4$ linie adresowe ($2^4 = 16$ słów).
- $L_D = 1$ bit `Stan+` + $4$ bity wyjść (`NOWA, LERA, LERB, GOTOWY`) = **5 linii danych**. Pojemność: $16 \times 5 = \mathbf{80\text{ bitów}}$.
- **Zawartość ROM** (Adres: `S, START, A>B, A=B` $\to$ Dane: `S+, NOWA, LERA, LERB, GOTOWY`):
  - `0000`–`0011` (`S1`, `START=0`): `00000` (zostaje `S1`, brak akcji)
  - `0100`–`0111` (`S1`, `START=1`): `11110` (idzie `S2`, aktywne `NOWA, LERA, LERB`)
  - `1000`, `1100` (`S2`, `A>B=0, A=B=0`): `10010` (zostaje `S2`, aktywne `LERB`)
  - `1001`, `1101` (`S2`, `A>B=0, A=B=1`): `00001` (idzie `S1`, aktywne `GOTOWY`)
  - `1010`, `1110` (`S2`, `A>B=1, A=B=0`): `10100` (zostaje `S2`, aktywne `LERA`)
  - `1011`, `1111` (`S2`, `A>B=1, A=B=1`): `XXXXX` (niemożliwe — w ROM wpisujemy np. `00000`)

---

## Blok 4

### Odpowiedź 4.1 (8 KiB = 4Ki × 16b z modułów 1Ki × 8b)
1. **Parametry:**
   - Liczba słów docelowej pamięci: $\frac{8\text{ Ki} \cdot 8\text{ b}}{16\text{ b}} = \mathbf{4\text{ Ki} = 4096\text{ słów}}$.
   - Linie adresowe modułu: $\log_2(1024) = \mathbf{10}$ ($A_0 \dots A_9$).
   - Linie adresowe docelowe: $\log_2(4096) = \mathbf{12}$ ($A_0 \dots A_{11}$).
   - Szerokość: $16 / 8 = 2$ układy na bank. Głębokość: $4096 / 1024 = 4$ banki.
   - **Łącznie: $2 \times 4 = 8$ modułów SRAM.**
2. **Połączenia:** 4 banki po 2 moduły (`D0..D7` i `D8..D15`). Wewnątrz banku wspólne `CS'`. Linie `A0..A9` i `WE'` wspólne dla wszystkich 8 układów. Linie `A11, A10` wchodzą na demultiplekser 1 z 4 (z wejściem danych `GCS'`), którego 4 wyjścia sterują `CS'` poszczególnych banków.
3. **Adres `2500` (standardowo):**
   - $2500 = 2 \cdot 1024 + 452$ (binarnie: `10 0111000100`).
   - $A_{11} A_{10} = 10_2 = 2 \Rightarrow$ **Bank 2 (3. bank od góry)**.
   - Adres wewnętrzny = **`452`** (`0111000100`).

### Odpowiedź 4.2 (Przeplot adresów)
1. **Połączenie:** Na wejścia adresowe demultipleksera 1 z 4 podłączamy **`A1, A0`** (zamiast `A11, A10`), a na wejścia adresowe modułów SRAM podłączamy **`A11..A2`**.
2. **Położenie słów:**
   - Adres `2500`: $2500 = 625 \cdot 4 + 0 \Rightarrow$ **Bank 0** (`A1 A0 = 00`), adres wewnętrzny = **`625`**.
   - Adres `15`: $15 = 3 \cdot 4 + 3 \Rightarrow$ **Bank 3** (`A1 A0 = 11`), adres wewnętrzny = **`3`**.
