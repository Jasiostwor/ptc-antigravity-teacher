# Blok 2: Automaty synchroniczne (Mealy, Moore, redukcja, ROM)

## 1. Automat Moore'a vs. Automat Mealy'ego

| Cecha | Automat Moore'a | Automat Mealy'ego |
| :--- | :--- | :--- |
| **Od czego zależy wyjście?** | Wyłącznie od **stanu bieżącego** ($Y = f(Q)$). | Od **stanu bieżącego i wejścia** ($Y = f(Q, X)$). |
| **Zapis na grafie** | Wewnątrz kółka stanu: `A / 0` (stan / wyjście). Na strzałce tylko wejście: `1`. | Na strzałce przejścia: `1 / 0` (wejście / wyjście). W kółku tylko nazwa stanu `A`. |
| **Liczba stanów** | Zazwyczaj większa (co najmniej o 1 stan więcej). | Zazwyczaj mniejsza (bardziej zwarty). |
| **Reakcja wyjścia** | Dopiero po aktywnym zboczu `CLK` (synchronicznie ze stanem) — brak fałszywych szpilek od zmian wejścia między taktami. | Natychmiast po zmianie wejścia (kombinacyjnie) — odpowiedź jest o 1 takt wcześniej, ale wyjście jest wrażliwe na zmiany wejścia w trakcie trwania stanu. |
| **Schemat blokowy** | `WE` $\to$ UK wzbudzeń $\to$ Rejestr stanu $\to$ UK wyjść $\to$ `WY` (+ sprzężenie z Rejestru do UK wzbudzeń). | Jak Moore, ale linia `WE` wchodzi dodatkowo bezpośrednio do **UK wyjść**. |

---

## 2. Klasyczne przykłady z wykładu (`automaty.pdf`)

We wszystkich przykładach arytmetycznych liczby podawane są **szeregowo od najmłodszego bitu (LSB)**, a układ przed nową liczbą dostaje `RESET`.

### Przykład 1: Zamiana NKB na U2
- **Algorytm:** Przepisuj zera i pierwszą napotkaną jedynkę bez zmian, a wszystkie kolejne bity neguj.
- **Mealy (2 stany):**
  - `A` (przed pierwszą `1`): `0/0 -> A`, `1/1 -> B`.
  - `B` (po pierwszej `1`): `0/1 -> B`, `1/0 -> B`.
- **Moore (3 stany):**
  - `A/0` (nie było `1`): `0 -> A`, `1 -> B`.
  - `B/1` (była `1`, wyjście 1): `0 -> B`, `1 -> C`.
  - `C/0` (była `1`, wyjście 0): `0 -> B`, `1 -> C`.
  - *Uwaga:* W automacie Moore'a wyjście w stanie początkowym przed pierwszym zboczem `CLK` nie jest jeszcze odpowiedzią na pierwszy bit!

### Przykład 2: Dodaj 1 ($A \to A + 1$ w NKB)
- **Algorytm:** Do pierwszego bitu dodaj 1 i propaguj przeniesienie.
- **Mealy (po redukcji 2 stany: `C` jako start, `B` jako kopiowanie):**
  - `C` (dodaj 1 / jest przeniesienie): `0/1 -> B`, `1/0 -> C`.
  - `B` (brak przeniesienia, przepisuj): `0/0 -> B`, `1/1 -> B`.
  - *(Warto zauważyć: stan początkowy `A` i stan przeniesienia `C` są sobie równoważne, bo oba oznaczają „dodaj 1 do bieżącego bitu”!).*

### Przykład 3: Odejmij 1 ($A \to A - 1$ w UZ)
- **Algorytm:** W kodzie uzupełnieniowym $-1 = \dots 11111_{UZ}$, czyli do **każdego** bitu dodajemy `1` z uwzględnieniem przeniesień!
- **Mealy (po redukcji 2 stany: `AB` start, `C` przeniesienie):**
  - `AB` (przeniesienie $c=0$, dodajemy `1`): `0/1 -> AB` ($0+1=1, c=0$), `1/0 -> C` ($1+1=0, c=1$).
  - `C` (przeniesienie $c=1$, dodajemy `1` $\Rightarrow$ łącznie $+2$, czyli wynik = bit wejściowy, a $c$ zostaje `1`!): `0/0 -> C`, `1/1 -> C`.

### Przykład 4: Mnożenie przez 3 ($A \to 3 \cdot A$ w NKB)
- **Algorytm:** Stan automatu pamięta aktualne **przeniesienie** $c \in \{0, 1, 2\}$. Dla każdego bitu $x \in \{0, 1\}$ liczymy:
  $$S = 3 \cdot x + c$$
  - bit wyjściowy: $y = S \bmod 2$,
  - nowe przeniesienie (następny stan): $c^+ = \lfloor S / 2 \rfloor$.
- **Mealy (3 stany: `AB` ($c=0$), `C` ($c=1$), `D` ($c=2$)):**
  - `AB` ($c=0$): `0/0 -> AB` ($S=0$), `1/1 -> C` ($S=3 \Rightarrow y=1, c^+=1$).
  - `C` ($c=1$): `0/1 -> AB` ($S=1$), `1/0 -> D` ($S=4 \Rightarrow y=0, c^+=2$).
  - `D` ($c=2$): `0/0 -> C` ($S=2$), `1/1 -> D` ($S=5 \Rightarrow y=1, c^+=2$).
- **Test na `7 = 00111` (podajemy od LSB: `1,1,1,0,0`):**
  `AB --1/1--> C --1/0--> D --1/1--> D --0/0--> C --0/1--> AB` $\Rightarrow$ od LSB: `1,0,1,0,1` = `10101` = **21**.
- *Uwaga dla wielu liczb (Przykład 5):* Dochodzi drugie wejście `OBECNY` oraz wyjścia `LICZBA`, `BŁĄD`, `BITY_WY` oraz stany `E`, `F` wypisujące końcowe przeniesienie po zakończeniu liczby wejściowej (`OBECNY=0`).

### Przykład 5: Odejmowanie 3 ($A \to A - 3$ w UZ)
- **Algorytm:** $-3 = \dots 1111101_{UZ}$. Od LSB dodajemy kolejno:
  - bit 0: `+1` (stan `A`),
  - bit 1: `+0` (+ ew. przeniesienie z bitu 0: `B` gdy $c=0$, `D` gdy $c=1$),
  - bity $\ge 2$: `+1` (+ ew. przeniesienie: `C` gdy $c=0$, `E` gdy $c=1$).
- Po minimalizacji tablicą równoważności stany `C` i `D` okazują się identyczne! Zostają **4 stany (`A, B, CD, E`)**:
  - `A`: `0/1 -> B`, `1/0 -> CD`
  - `B`: `0/0 -> CD`, `1/1 -> CD`
  - `CD`: `0/1 -> CD`, `1/0 -> E`
  - `E`: `0/0 -> E`, `1/1 -> E`

### Przykład 6: Detektor sekwencji (np. `110` z nakładaniem)
- **Moore (4 stany):** `S1/0` (nic), `S2/0` (było `1`), `S3/0` (było `11`), `S4/1` (było `110`).
- **Zasada dla nakładania:** Gdy w stanie `S3` przyjdzie `1`, nie wracasz do `S1`! Ostatnie dwa bity to nadal `11`, więc zostajesz w `S3`. Gdy w `S4` (`110`) przyjdzie `1`, masz początek nowej sekwencji — idziesz do `S2` (a gdy `0` — do `S1`).
- **Zasada bez nakładania:** Ze stanu akceptującego `S4` zawsze wracasz do `S1` (lub zaczynasz liczyć nową sekwencję dopiero od kolejnego bitu, w zależności od treści zadania — czytaj uważnie!).

### Przykład 7: Komparator szeregowy (częsty w zakresie!)
Porównuje dwie liczby $A$ i $B$ podawane jednocześnie (2 wejścia: `a, b`):
- **Od najstarszego bitu (MSB -> LSB) — bardzo prosty, 3 stany:**
  - `EQ` ($A=B$ dotąd): `00, 11 -> EQ`; `10 -> GT`; `01 -> LT`.
  - `GT` ($A>B$): dla każdego wejścia zostaje w `GT`! (Pierwsza różnica na starszym bicie rozstrzyga wynik raz na zawsze).
  - `LT` ($A<B$): dla każdego wejścia zostaje w `LT`!
- **Od najmłodszego bitu (LSB -> MSB) — również 3 stany (`EQ`, `GT`, `LT`), ale uwaga:**
  - Starszy bit nadpisuje wynik młodszych!
  - Jeśli `a == b` (`00` lub `11`): zostajemy w **obecnym** stanie (decydują młodsze bity).
  - Jeśli `a > b` (`10`): z KAŻDEGO stanu idziemy do `GT`.
  - Jeśli `a < b` (`01`): z KAŻDEGO stanu idziemy do `LT`.

### Przykład 8: Automaty wielowejściowe z wykładu (`PTCW4_26.pdf`)
1. **Sumator szeregowy (`a, b`, od LSB, slajdy 3–5):** 2 wejścia `a, b`. W Mealy'ego wystarczają **2 stany** pamiętające przeniesienie `c=0` i `c=1` (dla `c=0`: `00/0->0, 01/1->0, 10/1->0, 11/0->1`; dla `c=1`: `00/1->0, 01/0->1, 10/0->1, 11/1->1`). W Moore'a trzeba 4 stany (`(c, suma)`) — odpowiedź pojawia się o 1 takt później.
2. **Sterowany generator impulsów (SGI, slajdy 24–30):** 2 wejścia `IN1, IN0` (czas impulsu `0..3` takty), 4 stany Moore'a: `S1/0`, `S2/1`, `S3/1`, `S4/1`.
   - **Zasada kompletności łuków wielowejściowych:** etykiety na łukach wychodzących z każdego stanu muszą wyczerpywać **wszystkie $2^m$ kombinacji** wejść (dla 2 wejść: `00, 01, 10, 11`). Zapis `XX` oznacza przejście bezwarunkowe (wszystkie 4 kombinacje).
   - Ponieważ stany tworzą łańcuch (`S1 -> S2 -> S3 -> S4 -> S1`), optymalnym kodowaniem jest **kod Graya** (`00, 01, 11, 10`), co radykalnie upraszcza funkcje `J1, K1, J0, K0` (a wyjście to po prostu $Y = Q_1 + Q_0$!).

---

## 3. Redukcja stanów (tablica równoważności / implikacji)

Dwa stany są równoważne, jeśli dla każdego ciągu wejściowego dają identyczne wyjścia.

### Algorytm krok po kroku (pewniak na kolokwium!)
1. **Narysuj dolny trójkąt (schodki):** Wiersze od 2. stanu do ostatniego (`B, C, D, E`), kolumny od 1. do przedostatniego (`A, B, C, D`).
2. **Przebieg 1 (Wyjścia):**
   - Jeśli dwa stany mają **różne wyjścia** (w Moore'a: inne wyjście stanu; w Mealy'ego: inne wyjście dla któregokolwiek wejścia `WE=0` lub `WE=1`) $\Rightarrow$ wpisz od razu **`X`**.
   - Jeśli wyjścia są takie same $\Rightarrow$ wypisz w kratce **pary stanów następnych** (dla każdego wejścia osobno).
   - Jeśli para stanów następnych to ten sam stan (np. `BB`) albo dokładnie rozważana para (np. `CD` w kratce `(C, D)`) — pomiń ją. Jeśli nie zostało żadnych zależności $\Rightarrow$ wpisz **`OK`** (lub zostaw ptaszek).
3. **Przebieg 2+ (Propagacja `X` — aż nic nowego nie wykreślisz!):**
   - Przeglądaj wszystkie kratki bez `X`.
   - Jeśli w kratce `(P, Q)` jest wpisana zależność `RS`, a kratka `(R, S)` ma już **`X`** $\Rightarrow$ skreśl kratkę `(P, Q)` (wpisz `X`, możesz dopisać numer przebiegu, np. `X2`).
   - Powtarzaj, aż w pełnym przejściu nie dołożysz żadnego nowego `X`.
4. **Łączenie w klasy równoważności:**
   - Wszystkie kratki, które przetrwały bez `X`, oznaczają pary stanów równoważnych.
   - Złącz je przechodnio (np. `AE`, `AD`, `DE` $\Rightarrow$ jedna klasa `ADE`; `BC` $\Rightarrow$ klasa `BC`).
   - Przepisz skróconą tablicę przejść i nowy graf!

---

## 4. Kodowanie stanów i funkcje wzbudzeń

Dla $N$ stanów:
- **NKB lub kod Graya:** potrzeba $k = \lceil \log_2 N \rceil$ przerzutników. Pozostałe $2^k - N$ kodów to **stany dowolne `d(...)`**, które pomagają w minimalizacji!
- **Kod 1 z N (one-hot):** potrzeba $N$ przerzutników (jeden przerzutnik na jeden stan; w danym momencie tylko jeden ma `1`). Równania dla przerzutników D odczytujesz prosto z grafu (suma wszystkich strzałek **wchodzących** do danego stanu!).
- **2 zasady optymalnego kodowania stanów (`PTCW4_26.pdf`, slajd 23)** (w celu uproszczenia funkcji wzbudzeń):
  1. **Zasada 1 (wspólny następnik):** Stanom mającym ten sam stan następny przypisz kody różniące się tylko **1 bitem** (sąsiednie w tablicy Karnaugha).
  2. **Zasada 2 (wspólny poprzednik):** Stanom następnym wychodzącym z tego samego stanu bieżącego przypisz kody różniące się tylko **1 bitem**.
  *(Dla łańcucha stanów naturalnym wyborem jest kod Graya).*

### Przypomnienie tablicy wzbudzeń przerzutników D, T, JK
| $Q \to Q^+$ | $D$ | $T$ | $J$ | $K$ |
| :---: | :---: | :---: | :---: | :---: |
| `0 -> 0` | `0` | `0` | `0` | `-` |
| `0 -> 1` | `1` | `1` | `1` | `-` |
| `1 -> 0` | `0` | `1` | `-` | `1` |
| `1 -> 1` | `1` | `0` | `-` | `0` |

### Konwencja wag u dr. Walkowiaka (BARDZO WAŻNE!)
Zawsze wypisz jawnie listę argumentów i ich wagi przy funkcji $\Sigma(\dots)$, np.:
- `DA(QB, QA, WE) = Σ(1, 2, 3, 6, 7), d(4, 5)` — wagi odpowiednio `QB=4, QA=2, WE=1`.
- Bez podania kolejności/wag prowadzący nie wie, skąd wzięły się numery mintermów!

---

## 5. Realizacja automatu z użyciem pamięci ROM

Pamięć ROM to nic innego jak **sprzętowa tablica prawdy** (kombinacyjna, bez minimalizacji Karnaugha!).
- Jeśli ROM ma $L_A$ linii adresowych i $L_D$ linii danych, to mieści $2^{L_A}$ słów po $L_D$ bitów (pojemność: $2^{L_A} \times L_D$ bitów).
- Pamięć ROM ma wejście wyboru układu `CS'` (aktywne poziomem niskim — na schemacie automatu podłączamy na stałe do `0` / masy, aby cały czas czytać!).
- Rejestr stanu musi mieć asynchroniczny `RESET` (ustawiający kod stanu początkowego).

### A. Automat Mealy'ego w ROM (1 układ ROM + Rejestr)
- **Wejścia adresowe ROM:** `Stan bieżący` ($k$ bitów) + `Wejścia automatu` ($m$ bitów) $\Rightarrow L_A = k + m$.
- **Wyjścia danych ROM:** `Stan następny` ($k$ bitów, idzie na wejście `D` Rejestru) + `Wyjścia automatu` ($p$ bitów, idą wprost na wyjście układu) $\Rightarrow L_D = k + p$.
- **Rozmiar ROM:** $2^{k+m}$ słów po $(k + p)$ bitów.

### B. Automat Moore'a w ROM (dwa warianty z wykładu, slajdy 38–39)
1. **Wariant z dwoma układami ROM (klasyczny):**
   - `ROM1` (funkcje przejść): adres = `(Stan bieżący, Wejście)` ($k+m$ linii), dane = `Stan następny` ($k$ linii) $\to$ wchodzi do Rejestru.
   - `ROM2` (funkcje wyjść): adres = `Stan bieżący` (TYLKO $k$ linii z wyjścia Rejestru!), dane = `Wyjście` ($p$ linii).
2. **Wariant z jednym ROM + rozszerzonym Rejestrem (stabilność wyjść):**
   - Jeden `ROM` o adresie `(Stan bieżący, Wejście)` i danych `(Stan następny, Wyjście_następnego_stanu)`.
   - Zarówno `Stan następny`, jak i `Wyjście` przechodzą przez przerzutniki D (Rejestr) taktowane wspólnym `CLK`! Dzięki temu wyjście zmienia się czysto synchronicznie ze stanem (jak w Moore'a).
   - *Uwaga:* Jeśli wyjście byłoby wzięte bezpośrednio z jednego ROM-u (bez rejestru na wyjściu), to nawet jeśli w tabeli nie zależy od wejścia, przy zmianie wejścia na adresie ROM-u mogłyby się pojawić chwilowe zakłócenia (szpilki)!

---

## 6. Wzorce z rzeczywistych kolokwiów dr. Walkowiaka (2024–2026)

1. **Komparator szeregowy w kodzie uzupełnieniowym (UZ!) z ramkowaniem `C=1` (`16.01.2026 W1/W2`, 25 pkt — Zad. 3A):**
   - **Krytyczna pułapka bitu znaku (MSB):** w UZ najstarszy bit ma **ujemną wagę** (`-2^{n-1}`), więc na bicie znaku **`A=0, B=1` oznacza `A > B`** (dodatnia > ujemna), a **`A=1, B=0` oznacza `A < B`** — odwrotnie niż na bitach modułu!
   - **Od LSB (`W1`):** `C=1` oznacza pierwszy lub ostatni bit; `S0` (spoczynek), `S1` (EQ), `S2` (GT), `S3` (LT). Gdy przychodzi ostatni bit (`C=1` w `S1/S2/S3`), jest to **bit znaku**: jeśli `A=B`, o wyniku decyduje bieżący stan (`S1->00`, `S2->10`, `S3->01`); jeśli `A≠B`, znak natychmiast nadpisuje wynik (`01 -> 10 [A>B]`, `10 -> 01 [A<B]`) i automat wraca do `S0`.
   - **Od MSB (`W2`):** `C=1` ze stanu `S0` to od razu **bit znaku** (`00/11 -> S1`, `01 -> S2 [A>B]`, `10 -> S3 [A<B]`). Po wejściu do `S2` lub `S3` wynik jest już rozstrzygnięty aż do końcowego `C=1` (powrót do `S0` z wynikiem `10`/`01`).
2. **Ramkowanie ciągu, bit stopu i sygnalizacja błędu (`10.02.2026`, `26.02.2026`):**
   - W realnych zadaniach liczby przychodzą ciągle z sygnałem obecności (`A=1`/`X=1`) albo granic (`B=1`/`C=1` na LSB i MSB).
   - **Wzorzec błędu (`10.02.2026`, `+2` w NKB):** jeśli po końcu liczby (`X=0`) trzeba jeszcze wypisać końcowe przeniesienie, to **następny takt musi być bitem stopu (`AB=00`)**. Jeśli w trakcie tego taktu pojawi się już kolejna liczba (`X=1`), stan bitu stopu zapętla się, wystawiając błąd `C=1` aż do końca ignorowanej liczby!
3. **Uogólnienie mnożenia szeregowego (`16.01.2026 W1/W2` — „wersje ratunkowe” 3B + kolokwium ZM):**
   - **Mealy `×K` w NKB (od LSB):** dokładnie **$K$ stanów** (przeniesienie $c \in \{0, \dots, K-1\}$), dla bitu $x$: $S = K \cdot x + c$, $y = S \bmod 2$, $c^+ = \lfloor S/2 \rfloor$ (dla `×5`: 5 stanów `c=0..4`).
   - **Moore `×4` w NKB (od LSB):** przesunięcie o 2 bity = opóźnienie o 2 takty; stan pamięta trójkę `(wyjście_teraz, bit_za_1_takt, bit_za_2_takty)` $\Rightarrow$ **$2^3 = 8$ nierównoważnych stanów**!
   - **Moore `×2` w Znak-Moduł (ZM, od LSB — 9 stanów):** mnożenie modułu przez 2 dopisuje `0` na LSB, a na końcu wypisuje znak. Jeśli przy nadejściu bitu znaku (`B=1`) buforowany najstarszy bit modułu `buf == 0`, to pomijamy to wiodące zero i od razu wypisujemy znak (`L0`/`L1`) — dzięki temu potrzeba tylko **9 stanów** zamiast 11!
4. **Pułapka ROM przy kodowaniu `1 z N` (`08.02.2024`, `16.01.2026 Zad. 2`):**
   - W kodowaniu `1 z N` liczba przerzutników (bitów stanu) to **$k = N$**, a NIE $\lceil \log_2 N \rceil$! Dla 5-stanowego automatu z 1 wejściem ROM ma $L_A = 5 + 1 = 6$ linii adresowych (64 słowa), a nie $3 + 1 = 4$!
5. **Obowiązkowe testy śladu i format `Σ(...)`:**
   - Prawie każde zadanie wymaga jawnego **testu przebiegu** (`S0 S1 S2 ...` + wyjścia, np. dla `-4` i `2` albo `15` i `10`) — zawsze sprawdź znaki i bity od LSB/MSB!
   - Przy funkcjach wzbudzeń `Fi(...) = Σ(...)` prowadzący wymaga wypisania zmiennych **w kolejności malejących wag** (`26.02.2026`).
   - *(Pełen zestaw zadań z kolokwiów: `zadania/02_zadania_z_kolokwiow.md`, Zad. K2.1–K2.6.)*
