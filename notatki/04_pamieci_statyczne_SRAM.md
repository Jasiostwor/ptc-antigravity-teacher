# Blok 4: Pamięci półprzewodnikowe statyczne (SRAM)

## 1. Budowa i sygnały pamięci SRAM

Komórka SRAM to układ bistabilny (dwa skrzyżowane inwertery + 2 tranzystory dostępowe — łącznie 6 tranzystorów). Nie wymaga odświeżania (w przeciwieństwie do DRAM), jest szybka, ale droższa.

### Wyprowadzenia (sygnały) modułu SRAM
- **Linie adresowe ($A_0 \dots A_{LA-1}$):** Wybierają jedno z $2^{LA}$ słów pamięci.
- **Linie danych ($D_0 \dots D_{W-1}$):** Dwukierunkowe (lub rozdzielone we/wy) o szerokości słowa $W$ bitów.
- **`CS'` (Chip Select — aktywny zerem `0`):** Wybór układu pamięci. Gdy `CS' = 1`, układ ignoruje zapis, a jego wyjścia danych są w **stanie wysokiej impedancji (`Z`)** — nie zakłócają wspólnej magistrali!
- **`WE'` (Write Enable — aktywny zerem `0`):** Zezwolenie na zapis.
  - **Odczyt:** `CS' = 0`, `WE' = 1` (oraz `OE' = 0`, jeśli układ posiada `OE'`).
  - **Zapis:** `CS' = 0`, `WE' = 0`. Fizyczne zatrzaśnięcie danych następuje na **zboczu narastającym** sygnału `CS' + WE'` (czyli w momencie, gdy którykolwiek z nich wraca z `0` na `1`).
- **`OE'` (Output Enable — aktywny zerem `0`, opcjonalny):** Otwiera trójstanowe bufory wyjściowe przy odczycie.

### Kluczowe parametry czasowe cykli odczytu i zapisu (`PTCw_pamiec_25.pdf`, slajdy 4–6)
- **Cykl odczytu (`WE' = 1`):** `tRC` (czas całego cyklu), `tAA` (czas dostępu od ustalenia adresu), `tACS` (od `CS'`), `tOE` (od `OE'`), `tOHZ` / `tCHZ` (czas przejścia wyjść w stan wysokiej impedancji `Z` po dezaktywacji `OE'` / `CS'`).
- **Cykl zapisu (`CS' = 0, WE' = 0`):** `tWC` (czas cyklu), `tAW` / `tAS` (wyprzedzenie stabilnego adresu przed zapisem / przed `CS'`), `tWP` i `tCW` (minimalna szerokość impulsu `WE'` i `CS'`), `tDW` (wyprzedzenie danych przed narastającym zboczem `CS'+WE'`), `tDH` (czas podtrzymania danych **po** tym zboczu).
- **Pytanie ze slajdu 5 („kiedy brak spełnienia `tAW, tCW, tDW, tWP, tDH`?”):**
  - Zbyt szybka zmiana adresu przed `CS'`/`WE'` (łamie `tAS`/`tAW`) grozi nadpisaniem **złej komórki**.
  - Zbyt krótki impuls `CS'`/`WE'` (łamie `tCW`/`tWP`) albo zmiana danych tuż przed/po zboczu `CS'+WE'` (łamie `tDW`/`tDH`) powoduje **zapis śmieci** — dlatego w Bloku 3 (ASM z SRAM, `ptc_cw5-6_26.pdf` s. 73) zapis trwa **2 takty**: w 1. takcie `CS'=0, WE'=0, OE=1` (spełnia `tAW, tDW, tWP`), a w 2. takcie `CS'=1, WE'=1`, ale `OE` nadal podtrzymuje dane na magistrali (spełnia `tDH`!).

### Obliczanie czasów dostępu SRAM (zadanie liczbowe z `przykladowe zadania 2026.pdf`, s. 2)
Mierz wszystko względem jednego wspólnego punktu odniesienia (np. $t=0$ = opadające zbocze `CS'`):
- **Odczyt (`WE' = 1`) — czas pojawienia się poprawnych danych:** muszą upłynąć **wszystkie** czasy dostępu jednocześnie:
  $$t_{odczyt} = \max(t_{ACS},\; t_{adr} + t_{AA}\;[, t_{OE\_start} + t_{OE}])$$
  *Przykład (`tAA=10, tACS=17`, adres w $t_{adr}=4\text{ ns}$):* $\max(17,\; 4+10) = \mathbf{17\text{ ns}}$.
- **Zapis (`CS' = 0, WE' = 0`) — najwcześniejsze poprawne zbocze narastające `CS'+WE'`:**
  $$t_{zapis} = \max(t_{CW},\; t_{WP\_start} + t_{WP},\; t_{adr} + t_{AW},\; t_{dane} + t_{DW})$$
  *Przykład (`tCW=tWP=tAW=10, tDW=8`, `CS'` i `WE'` opadają w $0$, adres w $t=5\text{ ns}$, dane w $t=5+5=10\text{ ns}$):*
  - Impuls `WE'=0` o długości `10 ns` kończy się w $t=10\text{ ns} \Rightarrow$ **NIEPOPRAWNY** (naruszone `tAW` wymaga $15\text{ ns}$ i `tDW` wymaga $18\text{ ns}$!).
  - Najwcześniejszy poprawny zapis: $\max(10,\; 10,\; 5+10,\; 10+8) = \mathbf{18\text{ ns}}$.

---

## 2. Obliczanie pojemności, liczby słów i linii adresowych

**Złote wzory:**
- $1\text{ bajt (B)} = 8\text{ bitów (b)}$
- $1\text{ Ki} = 2^{10} = 1024$
- $1\text{ Mi} = 2^{20} = 1024 \cdot 1024$
- $1\text{ Gi} = 2^{30}$
- $\text{Liczba słów} = \dfrac{\text{Pojemność w bitach}}{\text{Długość słowa w bitach}}$
- $\text{Liczba linii adresowych } LA = \log_2(\text{Liczba słów})$

### Szybkie przykłady do wyćwiczenia w pamięci
1. `8 B`, słowo 1-bitowe $\Rightarrow 8 \cdot 8 = 64$ słowa $= 2^6 \Rightarrow \mathbf{6}$ linii adresowych.
2. `64 B`, słowo 4-bitowe $\Rightarrow \frac{64 \cdot 8}{4} = 128$ słów $= 2^7 \Rightarrow \mathbf{7}$ linii adresowych.
3. `1 KiB`, słowo 1-bitowe $\Rightarrow 1\text{ Ki} \cdot 8 = 8\text{ Ki}$ słów $= 2^3 \cdot 2^{10} = 2^{13} \Rightarrow \mathbf{13}$ linii adresowych.
4. `512 Kib`, słowo 1-bajtowe (8b) $\Rightarrow \frac{512\text{ Ki}}{8} = 64\text{ Ki}$ słów $= 2^6 \cdot 2^{10} = 2^{16} \Rightarrow \mathbf{16}$ linii adresowych.
5. `20` linii adresowych, słowo 4-bitowe $\Rightarrow 2^{20} = 1\text{ Mi}$ słów $\times 4\text{ b} = 4\text{ Mib} = \mathbf{0{,}5\text{ MiB}}$.

---

## 3. Łączenie modułów SRAM w większe struktury

Załóżmy, że mamy moduły składowe: **$M_{słów} \times W_{mod}$** i budujemy pamięć docelową: **$T_{słów} \times W_{doc}$**.

### Krok 1: Oblicz liczbę modułów
1. **Współczynnik szerokości (wydłużanie słowa):**
   $$K_{szer} = \left\lceil \frac{W_{doc}}{W_{mod}} \right\rceil$$
   *(W zadaniach zazwyczaj $W_{doc}$ dzieli się przez $W_{mod}$, np. 8 bitów / 4 bity = 2 moduły obok siebie).*
2. **Współczynnik głębokości (rozszerzanie przestrzeni adresowej):**
   $$K_{gl} = \left\lceil \frac{T_{słów}}{M_{słów}} \right\rceil$$
   *(np. 1024 słowa / 256 słów = 4 banki jeden pod drugim).*
3. **Łączna liczba modułów:**
   $$N = K_{szer} \times K_{gl}$$
4. **Linie adresowe:**
   - Moduł ma $LA_{mod} = \log_2(M_{słów})$ linii adresowych.
   - Pamięć docelowa ma $LA_{doc} = \log_2(T_{słów})$ linii adresowych.
   - Różnica $k = LA_{doc} - LA_{mod} = \log_2(K_{gl})$ to **liczba linii sterujących demultiplekserem** (selektorem 1 z $K_{gl}$)!
   - **UWAGA NA PUŁAPKĘ Z KOLOKWIUM (`22.01.2021`):** Demultiplekser wybiera **bank** ($K_{gl}$), a **NIE** pojedynczy układ ($N = K_{szer} \times K_{gl}$)! Np. przy 128 modułach (`32 banki × 4 moduły na słowo 4-bitowe`) demux potrzebuje $\log_2(32) = \mathbf{5}$ linii adresowych (nie $\log_2(128) = 7$!).

### Krok 2: Jak połączyć (schemat)
1. **Wydłużanie słowa (połączenie równoległe — jeden bank z $K_{szer}$ układów):**
   - **Wspólna** szyna adresowa ($A_0 \dots A_{LA_{mod}-1}$) wchodzi do wszystkich układów w banku.
   - **Wspólne** sygnały sterujące `CS'` (dla tego banku) oraz `WE'` (globalny dla całej pamięci).
   - **Rozdzielona** szyna danych: 1. układ obsługuje bity $D_0 \dots D_3$, 2. układ obsługuje $D_4 \dots D_7$ itd.
2. **Rozszerzanie przestrzeni adresowej ($K_{gl}$ banków):**
   - **Wspólna** szyna danych ($D_0 \dots D_{W_{doc}-1}$) podłączona do wszystkich banków (dlatego tylko jeden bank może mieć `CS'=0` w danej chwili!).
   - **Wspólne** `WE'` do wszystkich banków.
   - **Młodsze** linie adresowe ($A_0 \dots A_{LA_{mod}-1}$) podłączone równolegle do wejść adresowych wszystkich banków.
   - **Najstarsze** $k$ linii adresowych ($A_{LA_{mod}} \dots A_{LA_{doc}-1}$) podłączone na wejścia adresowe **demultipleksera (dekodera) 1 z $K_{gl}$**.
   - **Globalny wybór układu `GCS'`** (aktywny zerem) podłączony na **wejście danych (lub `EN'`) demultipleksera** — gdy `GCS' = 0`, dokładnie jedno wyjście demultipleksera wystawia `0` na `CS'` wybranego banku (pozostałe mają `1` $\Rightarrow$ wysoka impedancja). Gdy `GCS' = 1`, wszystkie wyjścia demultipleksera mają `1` i cała pamięć jest odłączona!

---

## 4. Ulubione pytania podchwytliwe: położenie słowa i przeplot!

W przykładzie z wykładu (1Ki × 8b zbudowane z 4 banków po 256 × 8b, adres 10-bitowy $A_9 A_8 A_7 A_6 A_5 A_4 A_3 A_2 A_1 A_0$):

### Przypadek 1: Adresowanie standardowe (blokowe)
- Do demultipleksera wchodzą **$A_9, A_8$** (najstarsze bity), do modułów **$A_7 \dots A_0$**.
- Bank 0 (wyjście `00` demuxa): adresy `0 – 255`
- Bank 1 (wyjście `01` demuxa): adresy `256 – 511`
- Bank 2 (wyjście `10` demuxa): adresy `512 – 767`
- Bank 3 (wyjście `11` demuxa): adresy `768 – 1023`
- **Gdzie leży np. adres `600`?**
  - $600_{10} = \mathbf{10}\,01011000_2$.
  - Bity $A_9 A_8 = 10_2 = 2 \Rightarrow$ **Bank 2 (3. bank od góry)**.
  - Bity $A_7 \dots A_0 = 01011000_2 = 88 \Rightarrow$ **adres wewnętrzny 88** (bo $600 - 512 = 88$).

### Przypadek 2: „Jak spowodować, aby adres `2` znajdował się w 3. module (banku o indeksie 2)?”
Pytanie ze slajdu 19 `PTCw_pamiec_25.pdf`! Adres `2` to binarnie `0000000010` ($A_1=1, A_0=0$, reszta zer).
Masz **dwa poprawne sposoby** (najlepszy i najczęściej oczekiwany to sposób 1 — **przeplot / interleaving**):
1. **Przeplot (podłączenie młodszych bitów do demultipleksera):**
   - Na wejścia sterujące demultipleksera podajemy **$A_1, A_0$** (zamiast $A_9, A_8$).
   - Na wejścia adresowe modułów podajemy **$A_9 \dots A_2$**.
   - Efekt: adres `0` (`...00`) $\to$ Bank 0 (1. moduł), adres `1` (`...01`) $\to$ Bank 1 (2. moduł), **adres `2` (`...10`) $\to$ Bank 2 (3. moduł)**, adres `3` (`...11`) $\to$ Bank 3 (4. moduł)!
   - Ogólnie: $\text{Bank} = \text{Adres} \bmod 4$, a $\text{Adres wewnętrzny} = \lfloor \text{Adres} / 4 \rfloor$.
2. **Zamiana wyjść demultipleksera (przy standardowym podłączeniu $A_9, A_8$):**
   - Podłączenie wyjścia `0` demultipleksera do `CS'` 3. modułu, a wyjścia `2` do `CS'` 1. modułu przesuwa cały zakres `0–255` (w tym adres `2`) do 3. modułu. *(Mniej ogólne, ale również poprawne, jeśli pytanie nie wymaga przeplotu kolejnych słów).*

**Ogólna metoda dla DOWOLNEGO podłączenia linii adresowych:**
1. Zapisz szukany adres globalny w systemie binarnym na $LA_{doc}$ bitach ($A_{LA-1} \dots A_0$).
2. Odczytaj bity podłączone do wejść adresowych **demultipleksera** (w kolejności od MSB do LSB demuxa) $\Rightarrow$ numer wyjścia demuxa wskazuje **bank/moduł**.
3. Odczytaj pozostałe bity podłączone do wejść adresowych **modułu** (w kolejności od jego najstarszego do najmłodszego wejścia) $\Rightarrow$ to jest **adres wewnętrzny słowa** w tym module!

---

## 5. Pułapki z rzeczywistych kolokwiów (`08.02.2024`, zadania 2026)

1. **Moduł podany w bajtach przy słowie 1-bitowym (`08.02.2024`, Zad. 1):**
   - Zapis *„wielkość modułu pamięci to 16 bajtów, a słowo ma 1 bit”* oznacza $16 \cdot 8 = \mathbf{128\text{ słów} \times 1\text{ bit}}$ ($LA_{mod} = 7$ linii adresowych), a NIE 16 słów!
   - Do zbudowania `512 × 8b` potrzeba wtedy $K_{szer} = 8/1 = 8$ i $K_{gl} = 512/128 = 4 \Rightarrow \mathbf{32\text{ moduły}}$.
2. **Zaznaczanie znakiem `X` modułów przechowujących dany adres (np. `300`):**
   - Jeśli słowo jest rozbite na $K_{szer}$ modułów (wydłużanie słowa, np. 8 układów 1-bitowych na słowo 8-bitowe), to znakiem `X` musisz oznaczyć **WSZYSTKIE $K_{szer}$ modułów w wybranym banku**, a nie tylko jeden układ!
3. **Konwencja rysowania magistral na kolokwium:**
   - Rysuj każdą magistralę jako **pojedynczą linię z ukośnikiem i liczbą bitów obok** (np. `7` dla `A0..A6`, `8` dla `D0..D7`, `2` dla linii do demultipleksera).
   - *(Zadania treningowe z kolokwiów: `zadania/02_zadania_z_kolokwiow.md`, Zad. K4.1–K4.2.)*
