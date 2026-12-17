# PTC część 2 — Środowisko do nauki z agentem AI (WI PP, 15.01.2027)

Gotowe, zoptymalizowane pod kątem oszczędności tokenów środowisko przygotowawcze do sprawdzianu **„PTC część 2”**: kompendia ze wszystkich 4 bloków, indeks 557 stron slajdów, 3 interaktywne symulatory HTML, zestaw zadań z chronionym kluczem, 5 skilli egzaminacyjnych, 3 reguły oraz automatyczne hooki Antigravity (w tym działające w `/btw`).

Konfigurację lokalnego Gita, weryfikację narzędzi i personalizację profilu **zrobi za Ciebie agent jednym promptem**.

---

## 1. Wymagania (co trzeba mieć pobrane)

| Narzędzie | Status | Po co? | Skąd pobrać / jak zainstalować |
| :--- | :--- | :--- | :--- |
| **Google Antigravity** | **Wymagane** | Aplikacja z agentem AI uruchamiająca projekt (`GEMINI.md`, hooki, reguły, skille). | Aplikacja Google Antigravity |
| **Python 3** | **Wymagane** | Uruchamia automatyczne hooki (`.agents/hooks.json`), cichą weryfikację obliczeń binarnych/ROM/SRAM, `check_projekt.py` oraz `pdf_slajd.py` na Windows/Linux. | **macOS:** `brew install python` lub [python.org](https://www.python.org/downloads/)<br>**Windows:** [python.org](https://www.python.org/downloads/) *(zaznacz „Add python.exe to PATH”)*<br>**Linux:** `sudo apt install python3` |
| **Git** | **Zalecane** | Klonowanie repozytorium oraz lokalne „cofnij” (`git diff` / historia) dla zmian robionych przez agenta. | **macOS:** wbudowany (`xcode-select --install`)<br>**Windows:** [git-scm.com](https://git-scm.com/downloads)<br>**Linux:** `sudo apt install git` |
| **Biblioteka PDF dla Pythona** *(tylko Windows / Linux)* | *Opcjonalne na macOS* | Na **macOS** działa wbudowany `swift` (`narzedzia/pdf_slajd.swift`) bez żadnej instalacji. Na **Windows/Linux** pozwala `narzedzia/pdf_slajd.py` wyciągać i renderować pojedyncze slajdy PDF. | **Windows / Linux:** `pip install pymupdf` *(pełna obsługa: tekst + wyszukiwanie + render PNG)* lub lekko `pip install pypdf` *(tylko tekst)*. |

---

## 2. Jak uruchomić projekt (wybierz swój wariant)

### Wariant A: Dostałeś gotową paczkę `PTC_Kolokwium_2_Starter.zip`
1. **Rozpakuj** archiwum w wygodnym miejscu (np. `Dokumenty/PTC_Kolokwium_2`) — wszystkie PDF-y wykładowe są już w `materialy/`.
2. **Otwórz rozpakowany folder** w **Google Antigravity** jako projekt (`Projects`).

### Wariant B: Klonujesz projekt z GitHuba
1. Sklonuj repozytorium:
   ```bash
   git clone <URL_TEGO_REPO> PTC_Kolokwium_2
   ```
2. **Wrzuć pliki PDF z wykładów i ćwiczeń do `materialy/`** *(w publicznym repozytorium PDF-y wykładowe są domyślnie ignorowane przez `.gitignore` ze względów licencyjnych)*:
   - **Obowiązujące do PTC cz. 2 (8 plików):** `liczniki.pdf`, `PTCw3_25.pdf`, `PTCW4_26.pdf`, `automaty.pdf`, `ptc_w5_26swp.pdf`, `ptc_cw5-6_26.pdf`, `ptcw_14_25v.pdf`, `PTCw_pamiec_25.pdf`.
   - *(Opcjonalnie z cz. 1: `ptc1_25.pdf`, `PTCw2_25.pdf`, `funkcje_boolowskie_25_26.pdf`, `liczby_binarna_26_27.pdf`, `przyklady_25_cw1.pdf` — nie są wymagane).*
3. **Otwórz folder** `PTC_Kolokwium_2` w **Google Antigravity** jako projekt (`Projects`).

> **Tip oszczędnościowy:** jeśli masz w Antigravity włączone pluginy programistyczne niezwiązane z PTC (np. Expo, Firebase, Mobbin), wyłącz je tymczasowo w **Plugins Manager** — odzyskasz ok. 3–4 tys. tokenów na każdym zapytaniu.

---

## 3. Automatyczna konfiguracja przez agenta (1 prompt)

Otwórz pierwszy czat w tym projekcie i **wklej ten prompt**:

```text
Zainicjalizuj dla mnie ten projekt do nauki PTC cz. 2 automatycznie:
1. Sprawdź mój system operacyjny oraz obecność: python3 (lub python na Windows), git i narzędzia PDF (`pdf_slajd.swift` na macOS lub `pdf_slajd.py` na Windows/Linux). Jeśli na Windows komenda to `python` zamiast `python3`, dostosuj `.agents/hooks.json`. Jeśli czegoś brakuje, podaj 1 krótką komendę instalacji.
2. Uruchom `python3 narzedzia/check_projekt.py` (lub `python`) i potwierdź stan środowiska oraz obecność PDF-ów w `materialy/`.
3. Jeśli mam `git` i nie ma jeszcze `.git/`, zainicjalizuj lokalne repo (`git init -b main`), sprawdź/ustaw lokalne `user.name` i `user.email` i zrób bazowy commit (`start: konfiguracja PTC cz. 2`).
4. Zadaj mi 3 krótkie pytania onboardingowe i na podstawie odpowiedzi uzupełnij sekcję 1 w `GEMINI.md` oraz snapshot w `notatki/00_profil_i_plan_nauki.md`.
```

### Co działa potem automatycznie w tle:
- **Hooki `.agents/hooks.json`:**
  - `SessionStart` + idempotentny `PreInvocation` automatycznie wstrzykują snapshot postępów, aktywne błędy i odliczanie dni do `15.01.2027` na starcie każdego czatu — **również w wątkach pobocznych `/btw`** (bez duplikacji).
  - `PreToolUse` twardo blokuje przypadkowe czytanie całych PDF-ów z `materialy/` (oszczędność ~95% tokenów) oraz przypadkową modyfikację plików w `materialy/`.
- **Bezobsługowy zapis postępów:** po każdym domkniętym zadaniu/błędzie agent sam aktualizuje plan i dziennik błędów (rytm *spaced retrieval* `+1d / +3d / +7d`) — możesz zamknąć czat w dowolnym momencie bez pisania „kończymy na dziś”.
- **Cicha weryfikacja obliczeń w `python3`:** agent sprawdza tabele przejść, redukcje stanów, zawartości ROM i przeplot SRAM w Pythonie zamiast liczyć „w głowie”.

---

## 4. Struktura projektu

| Ścieżka | Zawartość |
| :--- | :--- |
| `GEMINI.md` | Pamięć projektu (budżet ≤ 5.5 KB): Twój profil (uzupełniany na starcie), pełny zakres, lista wykluczeń (bez VHDL, PLD, DRAM, Cache, mikrokodu) i zasady oszczędności. |
| `materialy/` | `zakres1.md`, `zakres2.md` oraz pliki PDF wykładowe/ćwiczeniowe (tylko do odczytu — chronione hookiem i ignorowane w `.gitignore`). |
| `notatki/00_profil_i_plan_nauki.md` | Snapshot stanu nauki (wstrzykiwany automatycznie na start sesji) + plan dzień po dniu i checklista umiejętności. |
| `notatki/01..04_*.md` | 4 kompendia: Liczniki/zegary, Automaty (Mealy/Moore/wielowejściowe/ROM), Synteza wyższego rzędu (ASM/RTL), Pamięci SRAM (+ parametry czasowe cykli). |
| `notatki/indeks_slajdow.md` | Mapa dokładnych numerów slajdów dla wszystkich 4 bloków z oznaczeniem wykluczonych stron. |
| `notatki/bledy_do_powtorki.md` | Dziennik pułapek ze *spaced retrieval* (`+1d / +3d / +7d`). |
| `zadania/` | `01_zestaw_startowy.md` (9 zadań), `01_klucz_odpowiedzi.md` (chroniony przed spoilerem) oraz `dzienne/` na zdjęcia odręcznych schematów. |
| `narzedzia/` | `pdf_slajd.swift` (macOS), `pdf_slajd.py` (cross-platform), `check_projekt.py` (sanity-check) oraz **3 interaktywne symulatory HTML** (zero zależności, otwórz w przeglądarce):<br>• `symulator_automatow.html` — automaty z wykładu krok po kroku (U2/UZ/NKB + `ROM1`/`ROM2` i wariant 2),<br>• `trener_redukcji.html` — interaktywna tablica równoważności (ćwiczenie + propagacja `X1 → X2 → X3`),<br>• `kalkulator_sram.html` — macierz SRAM, `GCS'`, przeplot i klikane własne podłączenie linii do demuxa. |
| `.agents/hooks.json` | Automatyczny kontekst (`SessionStart` + `/btw`-safe `PreInvocation`) i strażnik `materialy/` (`PreToolUse`). |
| `.agents/rules/` | 3 reguły: automatyczna aktualizacja kontekstu + lokalny Git, weryfikacja obliczeń w `python3`, higiena zadań/zdjęć. |
| `.agents/skills/` | 5 gotowych trybów pracy (lista poniżej). |

---

## 5. Codzienna praca — ściąga

- **1 czat = 1 blok lub 1 kolokwium próbne.** Nie ciągnij całej nauki w jednym długim wątku — stan jest zapisywany na dysku po każdym domkniętym kroku.
- **Zasada „najpierw Twoja próba” + rozgrzewka *interleaving*:** agent nie oddaje gotowców przed Twoją próbą (chroni przed iluzją kompetencji) i zaczyna nową sesję od 1 krótkiego pytania ze starszego bloku lub z `bledy_do_powtorki.md`.
- **Rysowanie na kartce:** rób zdjęcia pionowo, wykadrowane do rysunku, wrzucaj do `zadania/dzienne/` (np. `b1_zegar.jpg`) i wywołaj `/sprawdz-kartke`.
- **Dobór modelu:** lżejszy model do szybkich powtórek; mocniejszy do zdjęć schematów z kartki, trudnych zadań ASM/redukcji i próbnych kolokwiów.

### Gotowe komendy (skille) i przykładowe prompty
- `/trener-ptc` — nauka sokratejska krok po kroku + 8-minutowe sprinty pod tempo kolokwium (43 min):
  > *„Uruchom `/trener-ptc` — przeróbmy Blok 1 (zegar obcej planety w BCD) i daj mi 8-minutowy sprint na kartce.”*
- `/sprawdz-kartke` — ocena zdjęcia z kartki (najpierw transkrypcja tego, co widać na piśmie, dopiero potem błędy):
  > *„Wrzuciłem `zadania/dzienne/b1_zegar.jpg` — sprawdź przez `/sprawdz-kartke`.”*
- `/sprawdz-kolokwium` — symulacja pełnego arkusza (43 min, 30 pkt, 4 zadania) z surową oceną:
  > *„Uruchom `/sprawdz-kolokwium` — wygeneruj próbne kolokwium na 30 pkt.”*
- `/pdf-materialy` — podgląd 1 konkretnego slajdu dr. Walkowiaka bez zapychania kontekstu:
  > *„Pokaż mi przez `/pdf-materialy` schemat synchronicznego zegara BCD ze slajdów z ćwiczeń.”*
- `/wizualizator-ptc` — otwieranie gotowych symulatorów z `narzedzia/` lub generowanie nowych.

---

## 6. Publikacja własnego repo na GitHubie i sanity-check

- **Publiczne repo (bez PDF-ów wykładowych):** `.gitignore` automatycznie pomija `materialy/*.pdf` oraz zdjęcia z `zadania/dzienne/`. Po rozpakowaniu paczki wystarczy:
  ```bash
  git init -b main
  git add .
  git commit -m "start: srodowisko do nauki PTC cz. 2"
  git remote add origin <URL_TWOJEGO_REPO_GITHUB>
  git push -u origin main
  ```
- **Prywatne repo (z PDF-ami w środku):** jeśli tworzysz repo **Private** i chcesz mieć w nim PDF-y, usuń/zakomentuj linię `materialy/*.pdf` w `.gitignore` przed `git add .`.
- **Sprawdzenie spójności projektu i historii zmian:**
  ```bash
  python3 narzedzia/check_projekt.py
  git log --oneline
  git diff HEAD~1
  ```
