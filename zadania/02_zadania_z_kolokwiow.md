# Zadania z rzeczywistych kolokwiów dr. Rafała Walkowiaka (2024–2026)

Najważniejszy zbiór treningowy — odtwarza autentyczne zadania, schematy, punktacje i pułapki z kolokwiów PTC cz. 2 (`16.01.2026 W1/W2`, `10.02.2026`, `26.02.2026`, `08.02.2024`, `20.02.2024`) oraz zadań z zakresu cz. 2 z arkusza przykładowego 2026.

> **Zasady kolokwium prowadzącego:**
> 1. Rozwiązania częściowo niepoprawne oceniane są **proporcjonalnie do zakresu opanowanych umiejętności**, a nie do procentu objętości kartki.
> 2. Każde zadanie pisz na **oddzielnej kartce** (góra strony: numer zadania, imię i nazwisko, numer indeksu, data). Wszelkie **skreślenia opisz słownie**, wskazując ostateczną postać bez skreśleń.
> 3. **Klucz odpowiedzi** jest w `zadania/02_klucz_kolokwiow.md` — **nie otwieraj przed własną próbą!**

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

---

## Blok 2: Automaty synchroniczne (Mealy, Moore, ROM)

### Zadanie K2.1 (3A, 25 pkt) — Komparator szeregowy UZ od **LSB** z ramkowaniem `C` `[16.01.2026 W1]`
Zaprojektuj **automat typu Mealy'ego** z 3 wejściami (`A, B, C`) i 2 wyjściami (`Y1, Y0`):
- Na wejściach `A` i `B` pojawiają się szeregowo dwie liczby w **kodzie uzupełnieniowym (UZ)** począwszy od **najmłodszego bitu (LSB)**.
- Na wejściu `C` jedynka pojawia się wtedy, gdy na `A` i `B` znajduje się **pierwszy lub ostatni** bit liczby. Bity pojawiają się bez przerwy; minimalna długość liczby wynosi 2 bity.
- Wyjścia kodują wynik: `11` = brak wyniku (brak liczby lub analiza w trakcie), `00` = `A=B`, `10` = `A>B`, `01` = `A<B`. Stan `S0` jest stanem początkowym.

**Zakres:** (1) graf o minimalnej liczbie stanów (**4**), (2) ewentualna minimalizacja, (3) tablica przejść i wyjść, (4) kolejne stany (`S0 S1 ...`) i wynik dla porównania liczb 5-bitowych **`-4` i `2`**.

### Zadanie K2.2 (3A, 25 pkt) — Komparator szeregowy UZ od **MSB** z ramkowaniem `C` `[16.01.2026 W2]`
Jak w K2.1, ale liczby w **kodzie uzupełnieniowym (UZ)** pojawiają się począwszy od **najstarszego bitu (MSB)**!
**Zakres:** (1) graf minimalny (**4 stany**), (2) tablica przejść i wyjść, (3) kolejne stany i wynik dla liczb 5-bitowych: **`4` i `-1`** oraz **`4` i `2`**.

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

**Zakres:** (1) graf 3-stanowy ze stanem początkowym (3 pkt), (2) tablica przejść (1 pkt) i wyjść (1 pkt), (3) kodowana tablica przejść w **kodzie Graya** (1 pkt), (4) 2 funkcje wzbudzeń przerzutników **D** w formacie `Fi(x,y,...,z) = Σ(...)` ze zmiennymi **w kolejności malejących wag** (2 pkt).

### Zadanie K2.5 (17 pkt) — Dodawanie `+2` w NKB z bitem stopu i sygnalizacją błędu `[10.02.2026]`
Zaprojektuj graf **automatu Mealy'ego** dodającego `2` do liczby NKB od LSB:
- Wejścia `X, Y`: `X=1` obecność liczby, `Y` bieżący bit.
- Wyjścia `A, B, C`: `A=1` wypisywanie wyniku, `B` bieżący bit wyniku, `C=1` sygnalizacja błędu.
- Wynik kończy się bitem stopu `AB=00` (np. wypisanie `5`: `A=1110`, `B=1010`). Pojawienie się nowej liczby **podczas bitu stopu** starej generuje `C=1` przez cały czas trwania tej ignorowanej liczby.
- Przykład (liczba `3` i zbyt szybko kolejna `3`): `X=110110`, `Y=111111` → `A=111000`, `B=101000`, `C=000110`.
- Minimalna wymagana liczba stanów: **4**.

### Zadanie K2.6 (24 pkt) — Mnożenie `×2` w kodzie znak-moduł (ZM) `[Kolokwium — ZM]`
Zaprojektuj **automat Moore'a** z 2 wejściami (`A, B`) i 2 wyjściami (`C, D`):
- Na `A` pojawia się liczba w kodzie **znak-moduł (ZM)** od LSB (min. 2 bity). `B=1` oznacza LSB lub MSB liczby.
- Na `C` pojawiają się (od LSB) bity liczby `2` razy większej; towarzyszy im `D=1`. Liczba bitów wyniku **może być większa** o 1, jeśli wymaga tego zapis wyniku; między liczbami jest wystarczająca przerwa.
- **Zakres:** graf minimalny (**9 stanów**), tablica przejść i wyjść, test dla **`15 (01111 bin)`** i **`-2 (1010 bin)`** (stany i wyjścia).

---

## Blok 3: Synteza wyższego rzędu (BO, Sieć działań, Diagram ASM, BS)

### Zadanie K3.1 (35 pkt!) — Uniwersalny BO z mnożarką: $Z^Z$ (W1) i $2^Z$ (W2) `[16.01.2026 W1/W2]`
Dany jest 8-bitowy Blok Operacyjny (BO) ze wspólną magistralą sterowaną 5-wejściowym multiplekserem `M0`:
```text
Wejścia M0:  0 = wyjście R1 | 1 = wyjście (A*B) | 2 = Wejście | 3 = wyjście R2 | 4 = wyjście L
Wyjście M0 (wspólna magistrala) wchodzi jednocześnie na:
  - R1  (zgoda na zapis: LE1)  --> wyjście R1 idzie na wejście A mnożarki A*B oraz na M0[0]
  - R2  (zgoda na zapis: LE2)  --> wyjście R2 idzie na wejście B mnożarki A*B oraz na M0[3]
  - L   (licznik NKB: LEL, RL [reset], C+, C-) --> wyjście L idzie na M0[4]
  - NOR (8-wejściowa bramka NOR na wspólnej magistrali) --> sygnał stanu ZERO (=1 gdy magistrala == 0)
```
Wartość $Z \ge 0$ na `Wejście` można pobrać w dowolnej chwili przetwarzania. Start po sygnale `START=1`. Po zakończeniu wynik ma być w `R1`. Stan `S0` oczekuje na `START=1`, a sygnalizacja `READY=1` odbywa się w **osobnym stanie ostatnim** przed powrotem do `S0`.

- **Wersja 1 (`16.01.2026 W1`):** Oblicz **$Z^Z$** ($0^0 = 1$).
- **Wersja 2 (`16.01.2026 W2`):** Oblicz **$2^Z$** ($2^0 = 1$).

**Dla wybranej wersji (albo obu):**
1. *(15 pkt)* Zaproponuj **sieć działań** i jawne przypisanie wartości sygnałów sterujących do każdej operacji.
2. *(15 pkt)* Narysuj **diagram ASM** o minimalnej liczbie stanów (`S0, S1, ...`).
3. *(5 pkt)* Przeprowadź **test symulacyjny** (kolejne stany i wartości rejestrów) dla **`Z = 0`** oraz **`Z = 3`**.

### Zadanie K3.2 (10 pkt) — Gotowy diagram ASM: wyodrębnianie stanów, `1 z N` i ROM `[16.01.2026 W1/W2]`
Dany jest poniższy diagram ASM (przyjmij i zapisz jawną konwencję na rombach: gałąź lewa = `0`, prawa = `1`):
```mermaid
flowchart TD
    R1["A, B, C"] --> D1{"D"}
    D1 -- "0 (lewa)" --> O1(["C"])
    D1 -- "1 (prawa)" --> O2(["B"])
    O1 --> R2["B"]
    R2 --> D2{"D"}
    D2 -- "0 (lewa)" --> R1
    D2 -- "1 (prawa)" --> R2
    O2 --> E1{"E"}
    E1 -- "0 (lewa)" --> R2
    E1 -- "1 (prawa)" --> O3(["A"])
    O3 --> R1
```
- **Wersja 1 (`16.01.2026 W1`):** Diagram składa się z **3 stanów** (`S1, S2, S3`).
- **Wersja 2 (`16.01.2026 W2`):** Diagram składa się z **5 stanów** (`S1, S2, S3, S4, S5`).

**Polecenia:** (1) Zaznacz stany na diagramie (zgodnie z zasadami bloków ASM — w tym zakazem powtarzania tego samego sygnału w prostokącie, rombie i owalu jednego stanu ze slajdu 26 `ptc_w5_26swp.pdf`) i wyznacz równania wzbudzeń przerzutników **D** w kodzie **`1 z N`** oraz równania funkcji wyjść `A, B, C`. (2) Określ rozmiar pamięci **ROM** (liczba linii adresowych i danych + uzasadnienie) do implementacji tych funkcji.

### Zadanie K3.3 (20 pkt) — Suma $N$ liczb na uniwersalnym BO z `READY` i `END` `[10.02.2026]`
BO jest identyczny jak w K3.1, lecz zamiast mnożarki `A*B` ma **sumator `A+B`** (wejście `A` z `R1`, wejście `B` z `R2`, wyjście `A+B` na `M0[1]`).
- Sygnał `START=1` informuje o gotowości liczby $N$ (rozmiar zbioru) na `Wejście`.
- Przed odczytaniem **każdej kolejnej sumowanej liczby** układ w **stanie wcześniejszym** musi wystawić `READY=1`.
- Po zakończeniu wynik ma być w `R1`, a w osobnym stanie ostatnim układ wystawia `END=1` i wraca do `S0`.
- **Polecenia:** (1) Minimalny diagram ASM (`S0, S1, ...`, 15 pkt), (2) test symulacyjny dla `N=1` (np. `1, 5`) oraz dla sekwencji **`3, 1, 2, 3`** (5 pkt).

### Zadanie K3.4 — BO ze `SHR` (średnia 4 liczb) i BO z komparatorem (minimum) `[08.02.2024 / 26.02.2026]`
1. **(6 pkt, 08.02.2024)** W rejestrach `R1, R2, R3, R4` (8-bitowe; każdy ma wejścia `LEi`, `SHRi`, `SHLi`) znajdują się 4 liczby. Zarówno `M1` (wejście `A` sumatora), jak i `M2` (wejście `B` sumatora) to 4-wejściowe multipleksery z podłączonymi kolejno `00=R1, 01=R2, 10=R3, 11=R4`, a `M0` wybiera dla szyny wejściowej rejestrów `0=Wejście` lub `1=wyjście sumatora`. Zaprojektuj **diagram ASM** obliczający w `R1` **średnią całkowitą** tych 4 liczb (podaj wektory adresów `M0, M1, M2`) oraz określ **czas realizacji (w taktach)**.
2. **(10 pkt, 26.02.2026)** W rejestrach `R1, R2, R3` (jest też pomocniczy `Rx`; sygnały zapisu `LR1, LR2, LR3, LRX`) znajdują się 3 liczby. Zarówno `M1` (wejście `A` komparatora), jak i `M2` (wejście `B` komparatora) to 4-wejściowe multipleksery z wejściami `00=R1, 01=R2, 10=R3, 11=Rx`; komparator daje `WIĘKSZE` (`A>B`) i `RÓWNE` (`A=B`); `M0` podaje na wspólną szynę `0=Wejście` lub `1=wyjście M2`. Zaprojektuj **diagram ASM**, który wpisze **wartość najmniejszą** do wszystkich rejestrów `R1, R2, R3`, oraz **obok każdego stanu (po prawej stronie) opisz oczekiwany efekt**.

### Zadanie K3.5 (5 pkt) — NWD na BO z transkoderem `U2/NKB` `[20.02.2024]`
BO zawiera: 2 rejestry (`rejestr1`, `rejestr2` z wejściami zgody na ładowanie `LE1, LE2` i **zgody na reset `RST1, RST2`**), pojedynczy **subtraktor** (`rejestr1 - rejestr2`), którego wyjście jest jednocześnie **`wyjściem`** układu, bramkę **NOR** na wyjściu subtraktora (`ZERO`), wyprowadzenie **najstarszego bitu `NB`** (znak wyniku w U2), transkoder **`U2/NKB`** (negujący wynik ujemny) oraz 4-wejściowy **multiplekser** (`M`: `00=U2/NKB`, `01=subtraktor`, `10=L1`, `11=L2`) podający dane na wejścia obu rejestrów.
Narysuj **sieć działań**, **diagram ASM** dla `NWD(a, b)` (algorytm Euklidesa) oraz przeprowadź **symulację od podania liczb `77` i `35` do uzyskania wyniku `7` na `wyjściu`**.

---

## Blok 4: Pamięci statyczne SRAM (budowa + czasy dostępu)

### Zadanie K4.1 (3 pkt) — Pamięć `512 × 8b` z modułów `16 B × 1 bit` `[08.02.2024]`
Dostępne są moduły SRAM o organizacji: **wielkość modułu = 16 bajtów**, **słowo pamięci = 1 bit**, dwukierunkowe dane, `CS'` i `WE'` aktywne poziomem niskim.
Zaprojektuj pamięć mieszczącą **512 słów 8-bitowych** (wyprowadzenia globalne: `GCS'`, `WE'`, 8 we/wy danych, linie adresowe):
1. Podaj liczbę użytych modułów i liczbę linii adresowych (modułu i całego układu).
2. Narysuj czytelny schemat (każdą magistralę jako **jedną linię z liczbą bitów obok**).
3. Zaznacz czytelnie znakiem **`X`** na schemacie **wszystkie moduły**, w których znajdują się komórki o adresie dziesiętnym **`300`**.

### Zadanie K4.2 — Czasy dostępu SRAM i MUX w ROM `[Egzamin 2026 — cz. 2]`
1. **(SRAM — `przykladowe zadania 2026.pdf`, s. 2)** Parametry pamięci statycznej SRAM: `tAA = 10 ns`, `tACS = 17 ns`, `tDW = 8 ns`, `tAW = 10 ns`, `tCW = 10 ns`, `tWP = 10 ns`. Pozostałe parametry są spełnione.
   - **A)** Odczyt (`WE'=1`): adres pojawił się **4 ns po** wybraniu pamięci (`CS'`). Kiedy (od momentu wybrania pamięci) pojawią się poprawne dane na wyjściu?
   - **B)** Zapis: impuls `WE'=0` trwał **10 ns** (opadające zbocze `CS'` i `WE'` w $t=0$). Adres zmienił się **5 ns po** zboczu opadającym `CS'` i `WE'`, a dane pojawiły się **5 ns po** ustaleniu adresu. Czy zapis nastąpi poprawnie?
   - **C)** Kiedy **najwcześniej** (od momentu wybrania pamięci) wystąpiłby poprawny moment zapisu w sytuacji z punktu B?
2. **(ROM — `przykladowe zadania 2026.pdf`, s. 4)** Do realizacji multipleksera z **2 wejściami adresowymi** i **16 wejściami danych** (4 wektory po 4 bity) użyto pamięci ROM. Jaka jest minimalna liczba linii adresowych i linii danych tej pamięci? Uzasadnij.
