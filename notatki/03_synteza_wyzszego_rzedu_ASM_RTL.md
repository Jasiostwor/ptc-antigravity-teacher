# Blok 3: Synteza wyższego rzędu (RTL, BO, Diagram ASM, BS)

## 1. Architektura ogólna (podział na 2 bloki)

Każdy złożony układ cyfrowy dzielimy na dwa współpracujące ze wspólnym zegarem `CLK` bloki:
1. **Układ Operacyjny / Blok Operacyjny (BO, ścieżka danych / datapath):**
   - Przechowuje dane (rejestry, liczniki, pamięć SRAM) i wykonuje operacje (sumatory, subtraktory, komparatory, multipleksery, bramki, bufory 3-stanowe).
   - Odbiera z BS **sygnały sterujące** (np. `LE`, `RESET`, `CU`, `CD`, `SHL`, `SHR`, `MUX`, `CS'`, `WE'`, `OE`).
   - Wysyła do BS **sygnały stanu przetwarzania** (np. `A=B`, `A>B`, `ZERO`, `UJEMNA` = MSB różnicy, `K>=5`, `LK=1`).
2. **Układ Sterowania / Blok Sterowania (BS, automat FSM):**
   - Pilnuje kolejności kroków algorytmu.
   - Odbiera zewnętrzne wejścia (np. `START`) oraz sygnały stanu z BO.
   - Generuje sygnały sterujące dla BO i wyjścia zewnętrzne (np. `GOTOWY`, `WYNIK`, `PIERWSZA`).

---

## 2. Podstawowe klocki BO i operacje RTL (ściąga z ćwiczeń)

| Operacja w algorytmie | Jaki blok w BO? | Sygnał sterujący / stanu |
| :--- | :--- | :--- |
| Przechowanie zmiennej `R1 <- WE` | Rejestr z równoległym wpisem | `LE` (Load Enable) |
| Zerowanie `R1 <- 0` | Rejestr z wejściem zerującym | `RESET` |
| Zliczanie `L <- L+1` / `L <- L-1` | Licznik w górę (`CU`/`CUP`) lub w dół (`CD`/`CDOWN`) | `CU`, `CD`, `LE`, `RESET` |
| Mnożenie / dzielenie przez 2 | Rejestr przesuwny (`SHL` z wpisem `0`, `SHR` z wpisem `0`) | `SHL`, `SHR` |
| Wybór źródła danych do rejestru lub sumatora | **Multiplekser (MUX)** | linia adresowa `MUX` (`0` / `1`) |
| Dodawanie / odejmowanie `A +/- B` | Sumator/subtraktor (`B` przez XOR z `C0`; dla `C0=1` liczy `A + B' + 1 = A - B`) | `O/D'` (`1`=odejmuj, `0`=dodaj) |
| Test wektora `= 0` | Wielowejściowa bramka **NOR** (daje `1` tylko dla samych zer!) | sygnał stanu `ZERO` |
| Test `R = stała` lub `A > B`, `A = B` | **Komparator** | sygnały stanu `A=B`, `A>B`, `DWA` |
| Test liczby ujemnej w UZ (`< 0`) | Wyciągnięcie najstarszego bitu (**MSB**) z wyjścia subtraktora | sygnał stanu `UJEMNA` |
| Zapis do pamięci SRAM o wspólnej szynie danych | **Bufor trójstanowy (3st)** na ścieżce zapisu | `OE` (otwiera bufor przy zapisie, w stanie wysokiej impedancji `Z` przy odczycie!) |

### Bardzo ważna zasada czasu (RTL):
Sygnał sterujący (np. `LE = 1`) wystawiony przez BS w bieżącym stanie **nie zapisuje rejestru natychmiast** — rejestr zapisze nową wartość na **najbliższym narastającym zboczu zegara** (czyli efekt zobaczymy dopiero w **następnym stanie**!).
Natomiast sygnały do układów **kombinacyjnych** (np. adres `MUX`, wybór operacji `SUM/SUB`) działają **asynchronicznie** (efekt po czasie propagacji — widoczny jeszcze w **tym samym stanie**!).
*Dlatego w NKB->BCD w stanie `A1` ustawiamy `MUX'` (klatka operacyjna), w tym samym stanie komparator widzi wynik i od razu testujemy `K>=5` (romb), i jeśli prawda, wystawiamy `LoadR2` (owal — zapis nastąpi na zboczu przechodzącym do `A2`)!*

---

## 3. Diagram ASM — elementy i wyodrębnianie stanów

### Trzy rodzaje klatek na diagramie ASM:
1. **Klatka operacyjna (prostokąt):** Reprezentuje sygnały aktywowane **bezwarunkowo** przy wejściu do stanu $\Rightarrow$ **wyjścia Moore'a**. Nazwa stanu (np. `S1`, `A2`) stoi obok prostokąta.
2. **Klatka decyzyjna (romb):** Sprawdza jeden lub więcej warunków (sygnałów stanu / wejść), rozgałęziając ścieżkę przejścia.
3. **Warunkowa klatka wyjść (owal / zaokrąglony prostokąt):** Leży na wyjściu z rombu. Sygnały w niej są aktywne tylko, gdy jesteśmy w danym stanie **ORAZ** spełniony jest warunek z rombu $\Rightarrow$ **wyjścia Mealy'ego**.

### Jak wyodrębniać stany (elipsy) z diagramu ASM?
- Jeden **stan automatu** (jeden takt zegara!) składa się z:
  - opcjonalnej **klatki operacyjnej** (maksymalnie jednej — wejście do kolejnego prostokąta ZAWSZE zaczyna nowy stan!),
  - podległych jej **klatek decyzyjnych** (rombów) oraz
  - **klatek warunkowych** (owali) leżących na drogach wyjściowych z tych rombów.
- **Złota zasada:** W jednym stanie NIE możesz jednocześnie zmodyfikować rejestru synchronicznego i testować jego NOWEJ wartości w tym samym takcie! Jeśli w kroku A robisz `R <- R - 1` albo `SHIFT`, a potem sprawdzasz wynik, to sprawdzenie nowego wyniku musi być w **następnym stanie** (wyjątek: gdy komparator testuje wyjście kombinacyjnego subtraktora/sumatora przed zapisem, albo gdy sprawdzasz warunek przed modyfikacją — jak `LK=1` w stanie `A3` konwertera NKB->BCD, gdzie przy `LK=1` w tym samym takcie robimy ostatni `SHIFT` i `DEC_LK`, a w nowym stanie `A4` robimy `LoadR4`!).
- **Zasada interpretacji wyjść w DASM (kolokwium `22.01.2021`):**
  - Brak wypisanego sygnału wyjściowego w klatce DASM oznacza jego wartość **`0`** (a nie nieznaną `U`).
  - Jeśli wyjście leży w **prostokącie (Moore)**, to dla $n$ taktów wejścia otrzymujesz **$n+1$** wartości wyjścia (pierwszą już w stanie początkowym zaraz po `RESET`, zanim przyjdzie pierwsze zbocze `CLK`!). Jeśli wyjście leży w **owalu (Mealy)**, to dla $n$ taktów wejścia otrzymujesz dokładnie **$n$** wartości wyjścia.

---

## 4. Implementacja Układu Sterowania (BS) na dwa sposoby

### Sposób A: Rejestr + bramki — Kodowanie 1 z N (NAJPROSTSZE i ulubione na kolokwium!)
Dla $N$ stanów (`S1, S2, ..., SN`) bierzemy **$N$ przerzutników D**. Wyjście $Q_i$ nazywamy wprost nazwą stanu $S_i$.

**Jak błyskawicznie napisać równania z diagramu ASM?**
1. **Funkcje wzbudzeń $D_{S_i}$:** Patrzysz na WSZYSTKIE strzałki **WCHODZĄCE** do elipsy stanu $S_i$. Każda strzałka daje jeden iloczyn: `(stan źródłowy) * (warunki po drodze)`. Sumujesz je znakiem `+`!
   - *Przykład z NWD (2 stany: `S1`, `S2`):*
     - Do `S1` wraca pętla z `S1` gdy `START'=1` oraz strzałka z `S2` gdy `(A=B)=1`:
       $$D_{S1} = S1 \cdot START' + S2 \cdot (A=B)$$
     - Do `S2` wchodzi strzałka z `S1` gdy `START=1` oraz pętla z `S2` gdy `(A=B)'=1` (zarówno dla `1,0`, jak i `0,0`):
       $$D_{S2} = S1 \cdot START + S2 \cdot (A=B)'$$
2. **Funkcje wyjść (sygnałów sterujących):** Szukasz WSZYSTKICH miejsc (prostokątów i owali), gdzie występuje dany sygnał:
   - Jeśli jest w **prostokącie** stanu $S_k$ $\Rightarrow$ dodajesz samo `Sk`.
   - Jeśli jest w **owalu** stanu $S_k$ za warunkiem `W` $\Rightarrow$ dodajesz `Sk * W`.
   - *Przykład z NWD:*
     - `NOWA = S1 * START`
     - `LERA = S1 * START + S2 * (A>B) * (A=B)'`
     - `LERB = S1 * START + S2 * (A>B)' * (A=B)'`
     - `GOTOWY = S2 * (A=B)`
   - *Ważne przy inicjalizacji 1 z N:* Reset początkowy ustawia `S1 = 1` (wejście `SET'`/`PRE'`) oraz `S2 = S3 = ... = SN = 0` (wejścia `CLR'`)!

### Sposób B: Kodowanie NKB / Gray + Tablica przejść + Bramki lub Pamięć ROM
1. Przypisujesz stanom kody binarne na $k = \lceil \log_2 N \rceil$ bitach (np. dla 5 stanów w NKB->BCD: 3 bity `000, 001, 011, 010, 110`).
2. Budujesz **tablicę przejść i wyjść**:
   - Kolumny wejściowe (ADRES ROM): `[bity stanu bieżącego] + [wszystkie sygnały warunkowe/wejściowe]`.
   - Kolumny wyjściowe (DANE ROM): `[bity stanu następnego] + [wszystkie sygnały sterujące]`.
3. **Rozmiar pamięci ROM:**
   - Liczba linii adresowych: $L_A = k + m$ (gdzie $k$ = bity stanu, $m$ = liczba testowanych warunków).
   - Liczba linii danych: $L_D = k + p$ (gdzie $p$ = liczba unikalnych sygnałów sterujących).
   - Rozmiar: $2^{L_A}$ słów po $L_D$ bitów.
   - *Przykład z wykładu (NKB->BCD, slajd 37–38):* 3 bity stanu + 3 wejścia (`Start`, `K>=5`, `LK=1`) = **6 linii adresowych** ($2^6 = 64$ słowa). 3 bity stanu następnego + 6 wyjść (`INIT`, `SHIFT`, `LO_R2`, `LO_R3`, `LO_R4`, `MUX`) = **9 linii danych**.
   - **Uwaga na X w tabeli przejść:** Jeśli w wierszu tabeli przy warunku jest `X` (stan bez znaczenia, np. w stanie `A0` nie interesują nas `K>=5` i `LK=1`), to ten wiersz generuje w ROM-ie **wszystkie kombinacje** za `X` (dla dwóch `X`-ów są to $2^2 = 4$ komórki pamięci o tej samej zawartości, np. adresy `0..3` dla `000 0 X X`!). Natomiast `X` na wyjściu (np. `MUX = X`) w ROM-ie wpisujemy dowolnie (zazwyczaj `0`).

---

## 5. Szybka ściąga z wzorcowych układów z wykładu i ćwiczeń

1. **Konwersja NKB -> BCD (Double Dabble):** 8-bitowa liczba w rejestrze przesuwnym `R1` wsuwana od lewej do dwóch 4-bitowych rejestrów `R2` (jedności) i `R3` (dziesiątki). Przed każdym przesunięciem w lewo: jeśli czwórka $\ge 5$, dodaj `3` (dlaczego? Bo $+3$ przed mnożeniem $\times 2$ to dokładnie korekta $+6$ po mnożeniu, ale mieści się na 4 bitach!). 8 kroków liczy `LicznikKroków`.
2. **NWD (Algorytm Euklidesa):** Dwa rejestry `RA`, `RB`. Komparator daje `A>B` i `A=B`. Dwa multipleksery sterowane `A>B` podają na sumator (z `CIN=1`, prawy MUX zanegowany!) większą liczbę minus mniejszą (`|A-B|`). Wynik wraca do `RA` (gdy `A>B`) lub `RB` (gdy `A<B`). Koniec gdy `A=B` $\to$ `GOTOWY`.
3. **Test liczby pierwszej ($n \ge 2$):** `R1` trzyma liczbę, licznik w dół `L1` trzyma dzielnik (start od $n$, zmniejszany o 1). Dzielenie przez wielokrotne odejmowanie `R2 <- R2 - L1`. Jeśli `DWA` ($L1=2$ przed dekrementacją $\Rightarrow$ po dekrementacji dzielnik=1) $\to$ **PIERWSZA**. Jeśli różnica `ZERO` $\to$ **ZŁOŻONA**. Jeśli `UJEMNA` (MSB=1) $\to$ następny dzielnik.
4. **Wypełnianie SRAM wartością MAX (od adresu A do B):**
   - Zapis do pamięci statycznej wymaga **dwóch kolejnych stanów**:
     - stan 1: `SEL=1, W=1, OE=1` (czyli `CS'=0, WE'=0`, bufor otwarty — adres i dane stabilne),
     - stan 2: `SEL'=1, W'=1, OE=1, LICZ=1` (czyli `CS'=1, WE'=1` — **narastające zbocze `CS'+WE'` zatrzaskuje zapis w SRAM!**, a `OE` trzyma jeszcze dane przez czas podtrzymania $t_{DH}$).
   - Zapamiętaj tę dwutaktową sekwencję zapisu do SRAM — to bardzo ważny niuans z ćwiczeń (slajd 73)!

---

## 6. Wzorce z rzeczywistych kolokwiów (2021–2026 — aż 50–64% punktów!)

W głównym kolokwium ze stycznia 2026 (`16.01.2026 W1/W2`) Blok 3 stanowił **45 z 70 pkt** (Zad. 1: 35 pkt + Zad. 2: 10 pkt). Opanowanie poniższych 4 wzorców daje ogromną przewagę:

1. **Uniwersalny BO ze wspólną magistralą `M0 -> {R1, R2, L, NOR}` (`16.01.2026`: $Z^Z$ i $2^Z$; `10.02.2026`: suma $N$ liczb):**
   - **Pułapka bramki `NOR` (`ZERO`):** w tym BO bramka `NOR` jest podpięta do **wyjścia `M0`** (wspólnej magistrali), a NIE na stałe do licznika `L`! Żeby zbadać `L == 0`, stan ASM **musi ustawić `M0 = 4`** (wejście z `L`). Dlatego nie można w jednym takcie jednocześnie mnożyć/sumować (`M0 = 1`) i testować `L == 0` (`M0 = 4`) — to muszą być 2 osobne stany!
   - **Generowanie stałych `0, 1, 2` bez stałych wejść:** jeśli na wejściach `M0` nie ma stałych, wytwarzasz je licznikiem `L`: `RL` (`L<-0`), `C+` (`L<-1`), `M0=4, LE1, C+` — **równoległy trik oszczędzający 1 stan:** na zboczu zegara `R1` zatrzaskuje **starą** wartość `L=1`, a `L` jednocześnie inkrementuje się do `2`!
   - **Równoległy zapis i test na wspólnej magistrali:** gdy `M0=2` (`Wejście`), w jednym takcie możesz załadować np. `LEL=1` (`L<-Z`) i od razu zbadać `ZERO` (czy `Z == 0`) w rombie tego samego stanu!
   - **Wymóg osobnego stanu końcowego:** prowadzący wprost wymaga, aby `S0` oczekiwał na `START=1`, a `READY=1` / `END=1` był wystawiany w **osobnym stanie ostatnim** przed powrotem do `S0` (a w zadaniu sumowania `10.02.2026` — wystawiania `READY=1` w stanie poprzedzającym odczyt każdej kolejnej liczby).
2. **Wyodrębnianie stanów na gotowym diagramie ASM (`16.01.2026 Zad. 2`, 10 pkt):**
   - **Krytyczna zasada ze slajdu 26 (`ptc_w5_26swp.pdf`):** **klatki operacyjna (prostokąt), decyzyjna (romb) i warunkowa (owal) TEGO SAMEGO STANU nie mogą zawierać tego samego sygnału!** Jeśli prostokąt ma `A, B, C`, a owale pod kolejnym rombem mają `C` i `B`, to prostokąt **musi** być osobnym stanem (inaczej owale łamałyby tę regułę i zniknęły przez pochłanianie!).
   - Pamiętaj o **5 legalnych kształtach stanu** ze slajdu 23 (`ptc_cw5-6_26.pdf`): (a) prostokąt+romb+owal, (b) prostokąt+romb, (c) **sama klatka decyzyjna + owale** (także kilka powiązanych rombów, slajd 22), (d) sam prostokąt, (e) **sama klatka decyzyjna**.
   - Dzięki tym regułom ten sam schemat może mieć np. **3 stany** (W1) lub **5 stanów** (W2)!
   - Jeśli na rombach brak podpisów `0`/`1`, **jawnie zapisz przyjętą konwencję** (np. lewa = `0`, prawa = `1`) i trzymaj się jej we wszystkich równaniach `1 z N`.
   - **Pułapka pytania o rozmiar ROM „dla tych funkcji”:** przy kodowaniu `1 z N` masz $k = N$ przerzutników (`S1..SN`), więc $L_A = N + m$, $L_D = N + p$ (warto dopisać w nawiasie porównanie dla NKB: $k = \lceil\log_2 N\rceil$).
3. **Inne realne BO z kolokwiów i wymogi opisu:**
   - **Rejestry ze `SHR`/`SHL`** (`08.02.2024`: średnia 4 liczb = 3 sumowania + `2× SHR1` = **5 taktów**).
   - **Pojedynczy subtraktor + `NB` (MSB) + transkoder `U2/NKB`** (`20.02.2024`: NWD — przy `NB=1` transkoder zamienia ujemną różnicę na `|R1-R2|`; **PUŁAPKA `wyjścia`:** ponieważ `wyjście` jest wprost na wyjściu subtraktora, po `ZERO=1` trzeba wyzerować `rejestr2` sygnałem **`RST2`**, aby w końcowym stanie `wyjście = R1 - 0 = NWD`!).
   - **Adnotacje po prawej stronie stanów** (`26.02.2026`): przy każdym stanie ASM dopisz krótko oczekiwany efekt operacji (np. `R1 = min(R1, R2)`).
4. **Obowiązkowy test symulacyjny (5 pkt w Zad. 1!):**
   - Zawsze sprawdź przypadek brzegowy (`Z = 0` lub `N = 1`) oraz przypadek pętlowy (`Z = 3`, `3,1,2,3`, `77 i 35`), wypisując kolejne stany `S0 -> S1 -> ...` i zawartości rejestrów!
   - *(Pełen zestaw zadań z kolokwiów: `zadania/02_zadania_z_kolokwiow.md`, Zad. K3.1–K3.5.)*
