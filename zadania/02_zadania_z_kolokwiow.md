# Zadania z rzeczywistych kolokwiów PTC cz. 2 (2021–2026)

Najważniejszy zbiór treningowy — odtwarza autentyczne zadania, **graficzne schematy BO i diagramy ASM**, punktacje i pułapki z kolokwiów (`22.01.2021 A/B`, `14.01.2022`, `08.02.2024`, `20.02.2024`, `16.01.2026 W1/W2`, `10.02.2026`, `26.02.2026`) oraz zadań z zakresu cz. 2 z arkusza przykładowego 2026.

> **Zasady kolokwium:**
> 1. Rozwiązania częściowo niepoprawne oceniane są **proporcjonalnie do zakresu opanowanych umiejętności**, a nie do procentu objętości kartki.
> 2. Każde zadanie pisz na **oddzielnej kartce** (góra strony: numer zadania, imię i nazwisko, numer indeksu, data). Wszelkie **skreślenia opisz słownie**, wskazując ostateczną postać bez skreśleń, a każde rozwiązanie podsumuj zdaniem opisującym zakres wykonanych prac i rysunki.
> 3. **Klucz odpowiedzi** jest w `zadania/02_klucz_kolokwiow.md` — **nie otwieraj przed własną próbą!**
> 4. **Schematy 1:1:** wszystkie rysunki z poleceń (`K3.1–K3.7`, `K4.2`) są zapisane jako czyste wektorowe SVG w `zadania/schematy/` oraz dostępne w przeglądarce w `narzedzia/zadania_graficzne.html` (z trybem druku).
>
> **Mapa sekcji (dla oszczędnego czytania wybranego bloku przez `StartLine`/`EndLine`):**
> `Blok 1 (K1.1–K1.4): L16–L43` | `Blok 2 (K2.1–K2.8): L44–L94` | `Blok 3 (K3.1–K3.8): L95–L166` | `Blok 4 (K4.1–K4.3): L167–L190`

---

## Blok 1: Liczniki i łączenie liczników

### Zadanie K1.1 — Licznik niestandardowy i mod-8 na przerzutnikach T `[08.02.2024 / 10.02.2026]`
1. **(2 pkt, 08.02.2024)** Wyznacz funkcje wzbudzeń przerzutników **T** tworzących licznik synchroniczny liczący cyklicznie w kodzie **`0, 4, 2, 3, 5`** po wyzerowaniu sygnałem `RESET`. Zapisz wynik w formacie `Ti(Q2,Q1,Q0)=SUMA(...),d(...)` przy wagach `Q2=4, Q1=2, Q0=1`.
2. **(8 pkt, 10.02.2026)** Narysuj schemat licznika **synchronicznego modulo 8** liczącego w NKB zbudowanego z przerzutników **T** oraz wypisz wartości binarne kolejnych stanów, które mogą pojawić się na wyjściach.

### Zadanie K1.2 — Skracanie zakresu mod-20 + zatrzask RS + `Globalny_ENABLE` `[20.02.2024 / Kolokwium]`
1. **(20.02.2024)** Zaprojektuj metodą skracania **licznik synchroniczny z asynchronicznym zerowaniem** liczący modulo **20** w NKB od zera. Ze względu na asynchroniczne zerowanie zapewnij odpowiedni czas trwania aktywnego poziomu sygnału zerującego.
2. **(Wariant kolokwialny)** Wyjaśnij słownie (odwołując się do sygnałów na wejściach bramek zatrzasku RS), dlaczego zatrzask stabilizuje pracę w trakcie zerowania, oraz wskaż, jak dodać wejście **`Globalny_ENABLE`**, przy którym dla `Globalny_ENABLE=0` układ nie może zmienić swojego stanu.

### Zadanie K1.3 — Własności licznika z 3 przerzutników `[Egzamin 2026 — cz. 2]`
Wskaż **wszystkie prawdziwe** stwierdzenia o liczniku zbudowanym z 3 przerzutników *(pomiń podpunkty o liczniku pseudopierścieniowym, bo są poza zakresem kolokwium cz. 2)*:
- a) licznik pierścieniowy ma 3 stany stabilne,
- b) licznik w kodzie Graya nie ma stanów przejściowych,
- c) licznik w kodzie `1 z N` nie ma stanów przejściowych,
- d) licznik w naturalnym kodzie binarnym ma nie więcej niż 8 stanów stabilnych,
- e) licznik w kodzie `1 z N` może mieć co najwyżej 8 stanów stabilnych.

### Zadanie K1.4 (14 pkt) — Moduł `U1` (mod 10 na T) + synchroniczny licznik wydobycia węgla BCD `[14.01.2022]`
1. **(Układ `U1`, 4 pkt):** Zaprojektuj **z dokładnością do bramki logicznej** licznik **modulo 10** (`0..9`) na przerzutnikach typu **T** z **synchronicznym** wejściem zerującym `RESET` (aktywnym poziomem wysokim `1`) oraz wejściem `ENABLE` (zgoda na liczenie).
2. **(Układ `U2`, 10 pkt):** Używając `U1` (`CLK, RESET, ENABLE`, 4 wyjścia) jako gotowego modułu, zaprojektuj **licznik SYNCHRONICZNY w kodzie BCD** zliczający wydobycie węgla wyrażone w:
   - **samochodach (`S`)** — 1 samochód = 2 tony = `2000 kg` (wystarczy **1 cyfra dziesiętna** `0..9`),
   - **workach (`B`)** — 1 worek = `50 kg`,
   - **kilogramach (`K`)** — `1` impuls zbocza narastającego `CLK` = `1 kg` węgla.
   - *(Przykład przelicznika z arkusza: `20051 kg` = `10` samochodów [10×2 t], `1` worek [1×50 kg] i `1` kg.)* Oznacz wyjścia symbolami użytymi na bramkach.

---

## Blok 2: Automaty synchroniczne (Mealy, Moore, ROM)

### Zadanie K2.1 (3A, 25 pkt) — Komparator szeregowy UZ od **LSB** z ramkowaniem `C` `[16.01.2026 W1]`
Zaprojektuj **automat typu Mealy'ego** z 3 wejściami (`A, B, C`) i 2 wyjściami (`Y1, Y0`):
- Na wejściach `A` i `B` pojawiają się szeregowo dwie liczby w **kodzie uzupełnieniowym (UZ)** począwszy od **najmłodszego bitu (LSB)**.
- Na wejściu `C` jedynka pojawia się wtedy, gdy na `A` i `B` znajduje się **pierwszy lub ostatni** bit liczby. Bity pojawiają się bez przerwy; minimalna długość liczby wynosi 2 bity.
- Wyjścia kodują wynik: `11` = brak wyniku (brak liczby lub analiza w trakcie), `00` = `A=B`, `10` = `A>B`, `01` = `A<B`. Stan `S0` jest stanem początkowym.
- **Zakres:** (1) graf o minimalnej liczbie stanów (**4**), (2) ewentualna minimalizacja, (3) tablica przejść i wyjść, (4) kolejne stany (`S0 S1 ...`) i wynik dla porównania liczb 5-bitowych **`-4` i `2`**.

### Zadanie K2.2 (3A, 25 pkt) — Komparator szeregowy UZ od **MSB** z ramkowaniem `C` `[16.01.2026 W2]`
Jak w K2.1, ale liczby w **kodzie uzupełnieniowym (UZ)** pojawiają się począwszy od **najstarszego bitu (MSB)**!
- **Zakres:** (1) graf minimalny (**4 stany**), (2) tablica przejść i wyjść, (3) kolejne stany i wynik dla liczb 5-bitowych: **`4` i `-1`** oraz **`4` i `2`**.

### Zadanie K2.3 (3B — „wersje ratunkowe”, 15 pkt) — Mnożenie i odejmowanie szeregowe `[16.01.2026 W1/W2, 08.02.2024, 20.02.2024]`
Wybierz i rozwiąż każdy z 3 klasycznych automatów 1-wejściowych (dane od LSB):
1. **Mealy `×5` w NKB** `[16.01.2026 W1 / 08.02.2024]`: minimalnie **5 stanów**. Dodatkowo (jak 08.02.2024): tablica przejść/wyjść, test dla **`15 (01111 bin)`** i **`10 (1010 bin)`** (ciąg stanów i wyjść w formacie `ABCCCB 101011`) oraz **słowny opis wyznaczenia wielkości pamięci ROM** implementującej funkcje wzbudzeń przy kodowaniu **`1 z N`** i przerzutnikach **T**.
2. **Moore `×4` w NKB** `[16.01.2026 W2]`: minimalnie **8 stanów** (graf przejść).
3. **Mealy `-3` w UZ** `[20.02.2024]`: minimalnie **4 stany** (graf przejść).

### Zadanie K2.4 (8 pkt) — Parzystość jedynek od MSB + kod Graya + wzbudzenia D `[26.02.2026]`
Zaprojektuj **automat Mealy'ego** z 2 wejściami (`A, B`) i 2 wyjściami (`X, Y`):
- Na `B` pojawia się liczba w NKB od **MSB** tak długo, jak długo `A=1`.
- `X=1` oznacza, że zakończona liczba miała **parzystą** liczbę jedynek; `Y=1` oznacza, że wynik jest dostępny (pojawia się na 1 takt natychmiast po zakończeniu liczby).
- Przykład: `A=000111000`, `B=111111111` → `X=000000000`, `Y=000000100` (liczba `7` ma 3 jedynki → nieparzysta).
- **Zakres:** (1) graf 3-stanowy ze stanem początkowym (3 pkt), (2) tablica przejść (1 pkt) i wyjść (1 pkt), (3) kodowana tablica przejść w **kodzie Graya** (1 pkt), (4) 2 funkcje wzbudzeń przerzutników **D** w formacie `Fi(x,y,...,z) = Σ(...)` ze zmiennymi **w kolejności malejących wag** (2 pkt).

### Zadanie K2.5 (17 pkt) — Dodawanie `+2` w NKB z bitem stopu i sygnalizacją błędu `[10.02.2026]`
Zaprojektuj graf **automatu Mealy'ego** dodającego `2` do liczby NKB od LSB:
- Wejścia `X, Y`: `X=1` obecność liczby, `Y` bieżący bit. Wyjścia `A, B, C`: `A=1` wypisywanie wyniku, `B` bieżący bit wyniku, `C=1` sygnalizacja błędu.
- Wynik kończy się bitem stopu `AB=00` (np. wypisanie `5`: `A=1110`, `B=1010`). Pojawienie się nowej liczby **podczas bitu stopu** starej generuje `C=1` przez cały czas trwania tej ignorowanej liczby.
- Przykład (liczba `3` i zbyt szybko kolejna `3`): `X=110110`, `Y=111111` → `A=111000`, `B=101000`, `C=000110`. Minimalna liczba stanów: **4**.

### Zadanie K2.6 (24 pkt) — Mnożenie `×2` w kodzie znak-moduł (ZM) `[Kolokwium — ZM]`
Zaprojektuj **automat Moore'a** z 2 wejściami (`A, B`) i 2 wyjściami (`C, D`):
- Na `A` pojawia się liczba w kodzie **znak-moduł (ZM)** od LSB (min. 2 bity). `B=1` oznacza LSB lub MSB liczby.
- Na `C` pojawiają się (od LSB) bity liczby `2` razy większej; towarzyszy im `D=1`. Liczba bitów wyniku **może być większa** o 1, jeśli wymaga tego zapis wyniku; między liczbami jest wystarczająca przerwa.
- **Zakres:** graf minimalny (**9 stanów**), tablica przejść i wyjść, test dla **`15 (01111 bin)`** i **`-2 (1010 bin)`** (stany i wyjścia).

### Zadanie K2.7 (20 pkt) — Automat Moore'a `×3` w NKB (6 stanów) `[14.01.2022]`
Zaprojektuj **automat typu Moore'a** z 1 wejściem i 1 wyjściem mnożący liczbę NKB (podawaną szeregowo od LSB) przez **3**:
- **Zakres:** (1) graf automatu o minimalnej liczbie stanów (**6 stanów**, 15 pkt) + ewentualna minimalizacja, (2) test poprawności wyniku dla liczb **`9 (0001001 bin)`** i **`3 (0011 bin)`** ze wskazaniem kolejno odwiedzanych stanów (np. `ABCCCB`, 5 pkt).

### Zadanie K2.8 — Trzy klasyki testowe: ROM dla Moore'a (NKB vs `1 z N`), Gray na D i pierwsza jedynka od MSB `[22.01.2021 A/B]`
1. **(8 pkt, 2 warianty — ROM):** Ilu przerzutników i jakich dwóch układów pamięci ROM (minimalna wielkość: `[przerzutniki, LA_wzb, LD_wzb, LA_wyj, LD_wyj]`) potrzeba do implementacji automatu **Moore'a o 5 stanach, 2 wejściach i 4 wyjściach** przy kodowaniu:
   - **A)** w kodzie **NKB**,
   - **B)** w kodzie **`1 z N`**?
2. **(26 pkt — Moore na 2 przerzutnikach D):** Zaprojektuj automat Moore'a z dwoma przerzutnikami D (`A` i `B`, gdzie `QB` to starszy/lewy bit stanu) i wejściem `X`: gdy `X=1` układ przechodzi cyklicznie `00 -> 01 -> 11 -> 10 -> 00`; gdy `X=0` pozostaje w obecnym stanie (w `00` pozostaje w `00`). Zapisz `DA(QB,QA,X) = SUMA(...)` oraz `DB(QB,QA,X) = SUMA(...)` (**zmienne w kolejności malejących wag**!).
3. **(26 pkt — Mealy, pierwsza `1` od MSB):** Zaprojektuj układ wykrywający **pierwszą jedynkę** w liczbie podawanej szeregowo od **MSB** na wejściu `X`. Bit wyjściowy `Z` musi pojawić się **jeszcze w tym samym cyklu zegarowym** (`Z=1` wyłącznie dla pierwszej jedynki; `Z=0` dla zer przed nią i wszystkich bitów po niej). Koniec liczby i powrót do stanu początkowego `A` sygnalizuje `Y=1` (przez 1 cykl; inaczej `Y=0`). Zbuduj tablicę przejść i wyjść o minimalnej liczbie stanów (≤ 3).

---

## Blok 3: Synteza wyższego rzędu (BO, Sieć działań, Diagram ASM, BS)

### Zadanie K3.1 (35 pkt!) — Uniwersalny BO z mnożarką: $Z^Z$ (W1) i $2^Z$ (W2) `[16.01.2026 W1/W2]`
Dany jest poniższy 8-bitowy Blok Operacyjny (BO) ze wspólną magistralą sterowaną 5-wejściowym multiplekserem `M0` (schemat 1:1: `zadania/schematy/K3_1_bo_mnozenie.svg`, podgląd: `narzedzia/zadania_graficzne.html#K3.1`):

![Schemat BO 1:1 — K3.1 (M0, R1, R2, L, NOR, A*B)](schematy/K3_1_bo_mnozenie.svg)

Wartość $Z \ge 0$ na `Wejście` można pobrać w dowolnej chwili przetwarzania. Start po sygnale `START=1`. Po zakończeniu wynik ma być w `R1`. Stan `S0` oczekuje na `START=1`, a sygnalizacja `READY=1` odbywa się w **osobnym stanie ostatnim** przed powrotem do `S0`.
- **Wersja 1 (`16.01.2026 W1`):** Oblicz **$Z^Z$** ($0^0 = 1$).
- **Wersja 2 (`16.01.2026 W2`):** Oblicz **$2^Z$** ($2^0 = 1$).
- **Polecenia:** (1) *(15 pkt)* sieć działań i przypisanie wartości sygnałów sterujących, (2) *(15 pkt)* minimalny diagram ASM (`S0, S1, ...`), (3) *(5 pkt)* test symulacyjny dla **`Z = 0`** i **`Z = 3`**.

### Zadanie K3.2 (10 pkt) — Gotowy diagram ASM: wyodrębnianie stanów, `1 z N` i ROM `[16.01.2026 W1/W2]`
Dany jest poniższy diagram ASM 1:1 (`zadania/schematy/K3_2_asm_stany.svg`, podgląd: `narzedzia/zadania_graficzne.html#K3.2`; przyjmij i zapisz jawną konwencję na rombach: gałąź lewa = `0`, prawa = `1`):

![Diagram ASM 1:1 — K3.2 (3 lub 5 stanów)](schematy/K3_2_asm_stany.svg)

- **Wersja 1 (`16.01.2026 W1`):** Diagram składa się z **3 stanów** (`S1, S2, S3`).
- **Wersja 2 (`16.01.2026 W2`):** Diagram składa się z **5 stanów** (`S1, S2, S3, S4, S5`).
- **Polecenia:** (1) Zaznacz stany (z zachowaniem zakazu powtarzania sygnału w prostokącie, rombie i owalu jednego stanu — `ptc_w5_26swp.pdf` s. 26) i wyznacz równania wzbudzeń D w kodzie **`1 z N`** oraz wyjść `A, B, C`. (2) Określ rozmiar pamięci **ROM** dla tych funkcji (linie adresowe i danych + uzasadnienie).

### Zadanie K3.3 (20 pkt) — Suma $N$ liczb na uniwersalnym BO z `READY` i `END` `[10.02.2026]`
Dany jest 8-bitowy BO ze wspólną magistralą `M0` i **sumatorem `A+B`** (schemat 1:1: `zadania/schematy/K3_3_bo_sumowanie.svg`, podgląd: `narzedzia/zadania_graficzne.html#K3.3`):

![Schemat BO 1:1 — K3.3 (M0, R1, R2, L, NOR, A+B)](schematy/K3_3_bo_sumowanie.svg)

- Sygnał `START=1` informuje o gotowości liczby $N$ na `Wejście`. Przed odczytaniem **każdej kolejnej sumowanej liczby** układ w **stanie wcześniejszym** musi wystawić `READY=1`. Wynik ma być w `R1`; w osobnym stanie ostatnim układ wystawia `END=1` i wraca do `S0`.
- **Polecenia:** (1) Minimalny diagram ASM (`S0, S1, ...`, 15 pkt), (2) test symulacyjny dla `N=1` (np. `1, 5`) oraz dla sekwencji **`3, 1, 2, 3`** (5 pkt).

### Zadanie K3.4 — BO ze `SHR` (średnia 4 liczb) i BO z komparatorem (minimum) `[08.02.2024 / 26.02.2026]`
1. **(6 pkt, 08.02.2024 — średnia całkowita 4 liczb w `R1`):** Zaprojektuj **diagram ASM** (z wektorami `M0, M1, M2`) i podaj **czas realizacji w taktach** dla poniższego BO 1:1 (`zadania/schematy/K3_4a_bo_srednia.svg`, każdy rejestr ma `LEi, SHRi, SHLi`):

![Schemat BO 1:1 — K3.4a (M0, R1..R4, M1, M2, SUMATOR)](schematy/K3_4a_bo_srednia.svg)

2. **(10 pkt, 26.02.2026 — minimum wpisane do `R1, R2, R3`):** Zaprojektuj **diagram ASM** wpisujący najmniejszą z 3 liczb (`R1, R2, R3`) do wszystkich rejestrów `R1, R2, R3` i **obok każdego stanu po prawej stronie opisz oczekiwany efekt** (`zadania/schematy/K3_4b_bo_minimum.svg`):

![Schemat BO 1:1 — K3.4b (M0, R1..R3, Rx, M1, M2, Komparator)](schematy/K3_4b_bo_minimum.svg)

### Zadanie K3.5 (5 pkt) — NWD na BO z transkoderem `U2/NKB` `[20.02.2024]`
Dany jest poniższy BO 1:1 (`zadania/schematy/K3_5_bo_nwd.svg`, podgląd: `narzedzia/zadania_graficzne.html#K3.5` — zwróć uwagę, gdzie podpięte jest **`wyjście`** i jakie wejścia mają rejestry!):

![Schemat BO 1:1 — K3.5 (NWD z U2/NKB, subtraktorem i RST)](schematy/K3_5_bo_nwd.svg)

Narysuj **sieć działań**, **diagram ASM** dla `NWD(a, b)` oraz przeprowadź **symulację od podania `77` i `35` do uzyskania `7` na `wyjściu`**.

### Zadanie K3.6 (2 × 14 pkt) — Analiza 2-stanowego diagramu ASM (Moore: `1 z N` + odpowiedź czasowa) `[22.01.2021 A/B]`
Dany jest poniższy diagram ASM 1:1 (`zadania/schematy/K3_6_asm_moore_ab.svg`; prostokąty `A` i `B` definiują stany układu):

![Diagram ASM 1:1 — K3.6 (Moore A, B:Z)](schematy/K3_6_asm_moore_ab.svg)

1. **(14 pkt):** Zapisz równania boolowskie funkcji wzbudzeń przerzutników **D** (`DA`, `DB`) i funkcji wyjścia `Z` przy kodowaniu stanów **`1 z N`**.
2. **(14 pkt):** Po sygnale `RESET` na wejściach pojawiają się kolejno ciągi 6-bitowe: **`X = 110010`**, **`Y = 010011`**. Podaj **7-znakową** odpowiedź na wyjściu `Z` (znaki `0`, `1` lub `U` = nieznana). *(Zwróć uwagę, dlaczego ciąg `Z` ma **7** znaków przy 6 bitach wejścia!)*

### Zadanie K3.7 (14 pkt) — Analiza 3-stanowego diagramu ASM (Mealy: odpowiedź czasowa) `[22.01.2021 B]`
Dany jest poniższy diagram ASM 1:1 (`zadania/schematy/K3_7_asm_mealy_zmiana.svg`; każdy prostokąt definiuje osobny stan):

![Diagram ASM 1:1 — K3.7 (Mealy detektor zmiany bitu)](schematy/K3_7_asm_mealy_zmiana.svg)

Po sygnale `RESET` kolejne wartości na wejściu wynoszą **`X = 110010`**. Podaj **6-znakową** odpowiedź `Z` (znaki `0`, `1` lub `U`). Jaką funkcję realizuje ten układ i dlaczego ciąg `Z` ma tu **6** znaków, a w K3.6 miał **7**?

### Zadanie K3.8 (36 pkt: 18 BO + 18 ASM) — Projekt od zera: zliczanie wystąpień 2-elementowego wzorca w pamięci `[14.01.2022]`
Zaprojektuj kompletny układ cyfrowy (RTL):
- **Wejścia:** `Start` (testowane w stanie początkowym), `LiczbaA` (NKB — adres początku pamięci), `LiczbaB` (NKB — liczba czytanych wartości, `LiczbaB > 4`), `Dane` (wartość czytana automatycznie z pamięci spod bieżącego `ADRES` — bez dodatkowego sterowania pamięcią).
- **Wyjścia:** `GOTOWY`, `WYNIK`, `ADRES`.
- **Działanie:** Układ analizuje `LiczbaB` liczb czytanych od `LiczbaA` i zwraca na `WYNIK`, **ile razy w pamięci wystąpił 2-elementowy ciąg równy dwóm pierwszym liczbom** (z adresów `LiczbaA` i `LiczbaA+1`), **bez nakładania**.
  - *Przykład:* dla ciągu `2, 2, 2, 2, 2, 3, 3, 1, 2, 1` wynik = **`2`** (para `2, 2` wystąpiła na pozycjach `1–2` oraz `3–4`).
- **Zakres:**
  - **Część A (18 pkt):** liczba i znaczenie rejestrów/liczników, lista operacji RTL, czytelny **schemat BO**, opis wszystkich sygnałów sterujących i stanu.
  - **Część B (18 pkt):** **diagram ASM** z wyraźnym podziałem na stany (elipsy), czytelnymi kształtami bloków, warunkami przejść, miejscami wejścia do stanów i słownym opisem zadania każdego stanu.

---

## Blok 4: Pamięci statyczne SRAM (budowa + czasy dostępu)

### Zadanie K4.1 (3 pkt) — Pamięć `512 × 8b` z modułów `16 B × 1 bit` `[08.02.2024]`
Dostępne są moduły SRAM o organizacji: **wielkość modułu = 16 bajtów**, **słowo pamięci = 1 bit**, dwukierunkowe dane, `CS'` i `WE'` aktywne poziomem niskim.
Zaprojektuj pamięć mieszczącą **512 słów 8-bitowych** (wyprowadzenia globalne: `GCS'`, `WE'`, 8 we/wy danych, linie adresowe):
1. Podaj liczbę użytych modułów i liczbę linii adresowych (modułu i całego układu).
2. Narysuj czytelny schemat (każdą magistralę jako **jedną linię z liczbą bitów obok**).
3. Zaznacz czytelnie znakiem **`X`** na schemacie **wszystkie moduły**, w których znajdują się komórki o adresie dziesiętnym **`300`**.

### Zadanie K4.2 — Czasy dostępu SRAM i MUX w ROM `[Egzamin 2026 — cz. 2]`
1. **(SRAM — `przykladowe zadania 2026.pdf`, s. 2; wykresy 1:1: `zadania/schematy/K4_2_sram_czasy.svg`, podgląd: `narzedzia/zadania_graficzne.html#K4.2`)**

![Wykresy czasowe SRAM 1:1 — K4.2 (odczyt i zapis)](schematy/K4_2_sram_czasy.svg)

Parametry pamięci statycznej SRAM: `tAA = 10 ns`, `tACS = 17 ns`, `tDW = 8 ns`, `tAW = 10 ns`, `tCW = 10 ns`, `tWP = 10 ns`. Pozostałe parametry są spełnione.
   - **A)** Odczyt (`WE'=1`): adres pojawił się **4 ns po** wybraniu pamięci (`CS'`). Kiedy (od momentu wybrania pamięci) pojawią się poprawne dane na wyjściu?
   - **B)** Zapis: impuls `WE'=0` trwał **10 ns** (opadające zbocze `CS'` i `WE'` w $t=0$). Adres zmienił się **5 ns po** zboczu opadającym `CS'` i `WE'`, a dane pojawiły się **5 ns po** ustaleniu adresu. Czy zapis nastąpi poprawnie?
   - **C)** Kiedy **najwcześniej** (od momentu wybrania pamięci) wystąpiłby poprawny moment zapisu w sytuacji z punktu B?
2. **(ROM — `przykladowe zadania 2026.pdf`, s. 4)** Do realizacji multipleksera z **2 wejściami adresowymi** i **16 wejściami danych** (4 wektory po 4 bity) użyto pamięci ROM. Jaka jest minimalna liczba linii adresowych i linii danych tej pamięci? Uzasadnij.

### Zadanie K4.3 (2 × 8 pkt) — Liczba modułów SRAM i liczba linii adresowych demultipleksera `[22.01.2021 A/B]`
Podaj dwie liczby (`liczba_modułów liczba_wejść_adresowych_demuxa`):
1. **Wariant A (pułapka!):** Z modułów **`1 KiB` o słowie 1-bitowym** budujemy pamięć **`1 Mib` o słowie 4-bitowym**.
2. **Wariant B:** Z modułów **`1 Kib` o słowie 1-bitowym** budujemy pamięć **`1 Mib` o słowie 1-bitowym**.
