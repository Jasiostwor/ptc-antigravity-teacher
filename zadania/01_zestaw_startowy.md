# Zestaw startowy — 8 zadań egzaminacyjnych (po 2 z każdego bloku)

Rozwiązuj na kartce długopisem. Klucz odpowiedzi znajdziesz w `zadania/01_klucz_odpowiedzi.md` (nie podglądaj przed rozwiązaniem!).

---

## Blok 1: Łączenie liczników (zegary)

### Zadanie 1.1 (Zegar obcej planety — NKB vs BCD)
Na planecie „Kepler-PTC” minuta trwa **45 sekund**, godzina trwa **30 minut**, a doba ma **18 godzin**.
1. Określ minimalną liczbę przerzutników potrzebną do zbudowania zegara (sekundy, minuty, godziny) w kodzie **NKB** oraz w kodzie **BCD**.
2. Narysuj schemat blokowy **synchronicznego** zegara dla tej planety w kodzie **BCD** (użyj gotowych bloków liczników modulo z wejściami `CLK`, `CE`, `SRST` oraz wyjściami `Q`). Zapisz dokładne równania bramek generujących sygnały `CE` i `SRST` dla wszystkich modułów.

### Zadanie 1.2 (Zegar Ziemi — kaskada asynchroniczna)
Zaprojektuj **asynchroniczny** licznik minut i godzin dla Ziemi (`00:00` do `23:59`) w kodzie **BCD**, korzystając z modułów liczników mod 10 i mod 6 z asynchronicznym wejściem zerującym `CLR'` (aktywnym poziomem niskim) oraz zewnętrznym sygnałem `INIT'`. Zwróć uwagę na:
- które bity taktują kolejne moduły i na jakie zbocze zegara,
- jak wykryć stan zakazany dla godzin (`24`) i jak połączyć sygnały zerujące `H1` oraz `H10`.

---

## Blok 2: Automaty synchroniczne

### Zadanie 2.1 (Synteza automatu + ROM)
Zaprojektuj automat synchroniczny typu **Mealy'ego** oraz typu **Moore'a** realizujący operację **dodawania liczby 2** ($Y = A + 2$) do liczby binarnej w kodzie NKB podawanej szeregowo od najmłodszego bitu (LSB).
1. Narysuj oba grafy przejść (bez stanów nadmiarowych).
2. Dla automatu **Mealy'ego**: zakoduj stany w NKB, zapisz tablicę przejść i wyjść, wyznacz funkcje wzbudzeń dla przerzutników **D** (podaj listę argumentów i wagi!) oraz określ **rozmiar i pełną zawartość pamięci ROM** realizującej ten automat.

### Zadanie 2.2 (Redukcja stanów tablicą równoważności)
Dany jest automat Moore'a o 6 stanach (`A..F`), jednym wejściu (`0`/`1`) i jednym wyjściu (`Y`):

| Stan | WE=0 | WE=1 | Wyjście Y |
| :---: | :---: | :---: | :---: |
| A | B | C | 0 |
| B | D | E | 1 |
| C | F | A | 0 |
| D | B | C | 0 |
| E | F | A | 1 |
| F | D | E | 1 |

1. Wyznacz stany równoważne metodą tablicy równoważności (zaznacz kolejne przebiegi wykreślania `X`).
2. Narysuj skróconą tablicę przejść i graf po minimalizacji.
3. Ile linii adresowych i ile linii danych potrzebuje pamięć ROM (wariant z dwoma ROM-ami: `ROM1` i `ROM2`) do realizacji zminimalizowanego automatu?

### Zadanie 2.3 (Automat wielowejściowy + kod Graya + przerzutniki JK)
Zaprojektuj automat Moore'a będący **sterowanym generatorem impulsów** o 2 wejściach `IN1, IN0` (kodujących w NKB długość impulsu: `0..3` takty) i 1 wyjściu `Y`:
- Stan `S1/0` (spoczynek): dla `00` zostaje w `S1`; dla `01, 10, 11` przechodzi do `S2/1`.
- Stan `S2/1` (1. takt impulsu): dla `10, 11` idzie do `S3/1`; dla `00, 01` wraca do `S1/0`.
- Stan `S3/1` (2. takt impulsu): dla `11` idzie do `S4/1`; dla `00, 01, 10` wraca do `S1/0`.
- Stan `S4/1` (3. takt impulsu): dla dowolnych wejść (`XX`) bezwarunkowo wraca do `S1/0`.
1. Zakoduj stany w **kodzie Graya** (`S1=00, S2=01, S3=11, S4=10`) i zbuduj tablicę przejść.
2. Wyznacz funkcje wzbudzeń `J1, K1, J0, K0` dla przerzutników **JK** (wypisz jawnie kolejność i wagi argumentów `(Q1, Q0, IN1, IN0)` = `(8, 4, 2, 1)`!) oraz uproszczoną funkcję wyjścia `Y(Q1, Q0)`.

---

## Blok 3: Synteza wyższego rzędu (RTL / ASM)

### Zadanie 3.1 (Diagram ASM + kodowanie 1 z N)
Zaprojektuj układ obliczający **sumę $N$ kolejnych liczb** pobieranych z wejścia `DANE` (po jednej na takt po sygnale `START=1`, gdzie w pierwszym takcie na wejściu `N_WE` podana jest liczba $N \ge 1$).
1. Zaprojektuj schemat **Bloku Operacyjnego (BO)**: rejestr sumy `RSUM` (`RESET`, `LE`), sumator `RSUM + DANE`, licznik kroków w dół `LK` (`LE_LK`, `CD`, sygnał stanu `ZERO`).
2. Narysuj **diagram ASM**, wyodrębnij stany (zaznacz elipsami).
3. Wyznacz równania wzbudzeń przerzutników D (`DS_i`) oraz równania sygnałów sterujących przy kodowaniu stanów **1 z N**.

### Zadanie 3.2 (Implementacja układu sterowania w ROM)
Dla diagramu ASM z zadania o **NWD** (2 stany: `S1`, `S2`; 3 wejścia warunkowe: `START`, `A>B`, `A=B`; 4 wyjścia: `NOWA`, `LERA`, `LERB`, `GOTOWY` — zob. `notatki/03_synteza_wyzszego_rzedu_ASM_RTL.md`):
1. Zakoduj stany na minimalnej liczbie bitów (`S1 = 0`, `S2 = 1`).
2. Określ liczbę linii adresowych, liczbę linii danych i pojemność pamięci ROM (w bitach i słowach).
3. Wypisz pełną zawartość pamięci ROM dla wszystkich 16 adresów (przyjmij kolejność bitów adresu od MSB: `Stan, START, A>B, A=B` oraz kolejność bitów danych: `Stan+, NOWA, LERA, LERB, GOTOWY`; dla niemożliwej kombinacji `A>B=1, A=B=1` wpisz `X` lub `0`).

---

## Blok 4: Pamięci statyczne SRAM

### Zadanie 4.1 (Budowa pamięci 4Ki × 16b z modułów 1Ki × 8b)
Dysponujesz układami pamięci SRAM o organizacji **1 Ki słów × 8 bitów** (wyprowadzenia: linie adresowe, linie danych, `CS'`, `WE'`). Masz zbudować pamięć o pojemności **8 KiB** i organizacji słowa **16-bitowego**.
1. Oblicz liczbę słów pamięci docelowej, liczbę linii adresowych modułu i całej pamięci oraz liczbę niezbędnych modułów składowych.
2. Narysuj schemat połączeń (w tym demultiplekser sterowany `GCS'`).
3. W którym banku i pod jakim adresem wewnętrznym znajdzie się słowo o adresie globalnym **`2500`** przy adresowaniu standardowym?

### Zadanie 4.2 (Przeplot adresów — pytanie podchwytliwe)
Dla struktury z Zadania 4.1 (4 banki po 1024 słowa 16-bitowe, 12 linii adresowych $A_{11} \dots A_0$):
1. Jak podłączyć linie adresowe do demultipleksera i do modułów, aby kolejne adresy globalne `0, 1, 2, 3` trafiały kolejno do banków `0, 1, 2, 3` (czyli adres `2` znalazł się w 3. banku)?
2. Przy takim podłączeniu wskaż numer banku oraz adres wewnętrzny słowa o adresie globalnym **`2500`** oraz słowa **`15`**.
