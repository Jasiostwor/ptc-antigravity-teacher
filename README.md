# PTC część 2 — Środowisko do nauki z agentem AI (WI PP, 15.01.2027)

Gotowe, zoptymalizowane pod kątem oszczędności tokenów środowisko przygotowawcze do sprawdzianu **„PTC część 2”** (dr Rafał Walkowiak): kompendia ze wszystkich 4 bloków, indeks 557 stron slajdów, 3 interaktywne symulatory HTML, zestaw zadań z chronionym kluczem, 5 skilli egzaminacyjnych, 3 reguły oraz automatyczne hooki Antigravity (działające także w `/btw`).

Architektura repozytorium **rozdziela wspólne ustawienia od Twoich prywatnych postępów (`postep/` w `.gitignore`)**, więc w trakcie nauki możesz w dowolnym momencie zrobić czyste **`git pull`**, aby pobrać nowe poprawki, notatki czy narzędzia **bez żadnych konfliktów i bez utraty swoich postępów**.

---

## 1. Wymagania (co trzeba mieć pobrane)

| Narzędzie | Status | Po co? | Skąd pobrać / jak zainstalować |
| :--- | :--- | :--- | :--- |
| **Google Antigravity** | **Wymagane** | Aplikacja z agentem AI uruchamiająca projekt (`GEMINI.md`, hooki, reguły, skille). | Aplikacja Google Antigravity |
| **Python 3** | **Wymagane** | Uruchamia automatyczne hooki (`.agents/hooks.json`), cichą weryfikację obliczeń binarnych/ROM/SRAM, `check_projekt.py` oraz `pdf_slajd.py` na Windows/Linux. | **macOS:** `brew install python` lub [python.org](https://www.python.org/downloads/)<br>**Windows:** [python.org](https://www.python.org/downloads/) *(zaznacz „Add python.exe to PATH”)*<br>**Linux:** `sudo apt install python3` |
| **Git** | **Zalecane** | Klonowanie repozytorium i bezkonfliktowe pobieranie aktualizacji przez `git pull`. | **macOS:** wbudowany (`xcode-select --install`)<br>**Windows:** [git-scm.com](https://git-scm.com/downloads)<br>**Linux:** `sudo apt install git` |
| **Biblioteka PDF dla Pythona** *(tylko Windows / Linux)* | *Opcjonalne na macOS* | Na **macOS** działa wbudowany `swift` (`narzedzia/pdf_slajd.swift`) bez żadnej instalacji. Na **Windows/Linux** pozwala `narzedzia/pdf_slajd.py` wyciągać i renderować pojedyncze slajdy PDF. | **Windows / Linux:** `pip install pymupdf` *(pełna obsługa: tekst + wyszukiwanie + render PNG)* lub lekko `pip install pypdf` *(tylko tekst)*. |

---

## 2. Jak uruchomić projekt (wybierz swój wariant)

### Wariant A: Klonujesz projekt z GitHuba *(zalecane — daje łatwe `git pull`)*
1. Sklonuj repozytorium:
   ```bash
   git clone https://github.com/Jasiostwor/ptc-antigravity-teacher.git
   ```
2. **Wrzuć pliki PDF z wykładów i ćwiczeń do `materialy/`** *(w publicznym repozytorium PDF-y są domyślnie ignorowane przez `.gitignore` ze względów licencyjnych)*:
   - **Obowiązujące do PTC cz. 2 (8 plików):** `liczniki.pdf`, `PTCw3_25.pdf`, `PTCW4_26.pdf`, `automaty.pdf`, `ptc_w5_26swp.pdf`, `ptc_cw5-6_26.pdf`, `ptcw_14_25v.pdf`, `PTCw_pamiec_25.pdf`.
   - *(Opcjonalnie z cz. 1: `ptc1_25.pdf`, `PTCw2_25.pdf`, `funkcje_boolowskie_25_26.pdf`, `liczby_binarna_26_27.pdf`, `przyklady_25_cw1.pdf` — nie są wymagane).*
3. **Otwórz folder** `ptc-antigravity-teacher` w **Google Antigravity** jako projekt (`Projects`).

### Wariant B: Dostałeś gotową paczkę ZIP (razem z PDF-ami)
1. **Rozpakuj** archiwum w wygodnym miejscu (np. `Dokumenty/PTC_Kolokwium_2`) — PDF-y są już w `materialy/`.
2. **Otwórz rozpakowany folder** w **Google Antigravity** jako projekt (`Projects`).

> **Tip oszczędnościowy:** jeśli masz w Antigravity włączone pluginy programistyczne niezwiązane z PTC (np. Expo, Firebase, Mobbin), wyłącz je tymczasowo w **Plugins Manager** — odzyskasz ok. 3–4 tys. tokenów na każdym zapytaniu.

---

## 3. Automatyczna konfiguracja przez agenta (1 prompt)

Otwórz pierwszy czat w tym projekcie i **wklej ten prompt**:

```text
Zainicjalizuj dla mnie ten projekt do nauki PTC cz. 2 automatycznie:
1. Sprawdź mój system operacyjny oraz obecność: python3 (lub python na Windows) i narzędzia PDF (`pdf_slajd.swift` na macOS lub `pdf_slajd.py` na Windows/Linux). Jeśli czegoś brakuje, podaj 1 krótką komendę instalacji. NIE edytuj trackowanych plików repo (np. GEMINI.md ani .agents/hooks.json), żeby działało bezkonfliktowe `git pull`.
2. Uruchom `python3 narzedzia/check_projekt.py` (lub `python`) i potwierdź stan środowiska oraz obecność PDF-ów w `materialy/`.
3. Upewnij się, że istnieją moje prywatne pliki w ignorowanym folderze `postep/` (`profil.md`, `plan_nauki.md`, `bledy_do_powtorki.md` — skopiowane z `szablony/`), a potem zadaj mi 3 krótkie pytania onboardingowe i zapisz profil wyłącznie w `postep/profil.md`.
```

> **Uwaga dla Windows (jeśli `python3` otwiera Microsoft Store zamiast Pythona):** wyłącz w Windows alias sklepu (*Ustawienia → Aplikacje → Aliasy wykonywania aplikacji → wyłącz `python3.exe`*) lub utwórz kopię `python.exe` jako `python3.exe` w katalogu Pythona. Jeśli wolisz zmienić `python3` na `python` w `.agents/hooks.json`, od razu uruchom `git update-index --skip-worktree .agents/hooks.json`, żeby nie blokować przyszłych `git pull`.

---

## 4. Jak działają aktualizacje (`git pull` bez konfliktów)

- Wszystko, co należy do Ciebie (Twój profil `postep/profil.md`, plan i checkboxy `postep/plan_nauki.md`, dziennik błędów `postep/bledy_do_powtorki.md`, próbne kolokwia `zadania/kolokwium_probne_*.md`, zdjęcia z `zadania/dzienne/` oraz `materialy/*.pdf`), jest **ignorowane przez `.gitignore`**.
- Agent podczas nauki zapisuje **wyłącznie w `postep/`** i nie dotyka plików wspólnych (`GEMINI.md`, `.agents/`, `notatki/`, `narzedzia/`, `szablony/`).
- Dzięki temu, gdy w repozytorium pojawią się poprawki notatek, nowe zadania, ulepszone symulatory HTML albo aktualizacje reguł/skilli, wystarczy uruchomić w folderze projektu:
  ```bash
  git pull
  ```
  Aktualizacja wejdzie czysto (`Fast-forward`), a Twój cały folder `postep/` pozostanie w 100% nietknięty.

---

## 5. Struktura projektu

| Ścieżka | Status w Git | Zawartość |
| :--- | :--- | :--- |
| `GEMINI.md` | Trackowany (statyczny) | Stałe zasady projektu (budżet ≤ 5.5 KB): zakres, wykluczenia (bez VHDL, PLD, DRAM, Cache, mikrokodu), hierarchia źródeł i zasady dydaktyczne. |
| `szablony/` | Trackowany (wzory) | Czyste wzory: `profil.md`, `plan_nauki.md`, `bledy_do_powtorki.md` (kopiowane automatycznie raz do `postep/` przy pierwszym starcie). |
| `postep/` | **Ignorowany (Twój stan)** | Twój prywatny `profil.md`, `plan_nauki.md` (snapshot + checkboxy) i `bledy_do_powtorki.md` (*spaced retrieval* `+1d/+3d/+7d`). |
| `materialy/` | PDF-y ignorowane | `zakres1.md`, `zakres2.md` oraz pliki PDF wykładowe/ćwiczeniowe (tylko do odczytu — chronione hookiem). |
| `notatki/` | Trackowany | 4 kompendia (`01..04`: Liczniki/zegary, Automaty + wielowejściowe/ROM, ASM/RTL, SRAM + czasy cykli) oraz `indeks_slajdow.md`. |
| `zadania/` | Próbne/zdjęcia ignorowane | `01_zestaw_startowy.md` (9 zadań), `01_klucz_odpowiedzi.md` (chroniony przed spoilerem), `dzienne/` na zdjęcia z kartki. |
| `narzedzia/` | Trackowany | `pdf_slajd.swift` (macOS), `pdf_slajd.py` (cross-platform), `check_projekt.py` oraz **3 symulatory HTML** (otwórz w przeglądarce):<br>• `symulator_automatow.html` (U2/UZ/NKB + `ROM1`/`ROM2` i wariant 2),<br>• `trener_redukcji.html` (tablica równoważności + propagacja `X1 → X2 → X3`),<br>• `kalkulator_sram.html` (macierz SRAM, `GCS'`, przeplot i klikane własne linie do demuxa). |
| `.agents/hooks.json` | Trackowany | `SessionStart` + `/btw`-safe `PreInvocation` (auto-bootstrap `postep/` + wstrzykiwanie profilu/snapshotu/błędów) oraz `PreToolUse` blokujący pełne PDF-y i zapis w `materialy/`. |
| `.agents/rules/` | Trackowany | 3 reguły: automatyczny zapis w `postep/`, weryfikacja obliczeń w `python3`, higiena zadań/zdjęć. |
| `.agents/skills/` | Trackowany | 5 trybów: `/trener-ptc`, `/sprawdz-kartke`, `/sprawdz-kolokwium`, `/wizualizator-ptc`, `/pdf-materialy`. |

---

## 6. Codzienna praca — ściąga

- **1 czat = 1 blok lub 1 kolokwium próbne.** Stan w `postep/` zapisuje się automatycznie po każdym domkniętym kroku (nie trzeba pisać „kończymy na dziś”).
- **Zasada „najpierw Twoja próba” + rozgrzewka *interleaving*:** agent nie daje gotowca przed Twoją próbą i na starcie nowej sesji wrzuca 1 szybkie pytanie ze starszego bloku lub `postep/bledy_do_powtorki.md`.
- **Rysowanie na kartce:** zdjęcia pionowo, wykadrowane do rysunku → wrzuć do `zadania/dzienne/` (np. `b1_zegar.jpg`) i wywołaj `/sprawdz-kartke`.
- **Dobór modelu:** lżejszy model do szybkich powtórek; mocniejszy do zdjęć schematów, trudnych zadań ASM/redukcji i próbnych kolokwiów.

### Gotowe komendy (skille) i przykładowe prompty
- `/trener-ptc` — nauka sokratejska krok po kroku + 8-minutowe sprinty pod tempo kolokwium (43 min):
  > *„Uruchom `/trener-ptc` — przeróbmy Blok 1 (zegar obcej planety w BCD) i daj mi 8-minutowy sprint na kartce.”*
- `/sprawdz-kartke` — ocena zdjęcia z kartki (najpierw transkrypcja pisma, dopiero potem błędy):
  > *„Wrzuciłem `zadania/dzienne/b1_zegar.jpg` — sprawdź przez `/sprawdz-kartke`.”*
- `/sprawdz-kolokwium` — symulacja pełnego arkusza (43 min, 30 pkt, 4 zadania) z surową oceną:
  > *„Uruchom `/sprawdz-kolokwium` — wygeneruj próbne kolokwium na 30 pkt.”*
- `/pdf-materialy` — podgląd 1 konkretnego slajdu dr. Walkowiaka bez zapychania kontekstu:
  > *„Pokaż mi przez `/pdf-materialy` schemat synchronicznego zegara BCD ze slajdów z ćwiczeń.”*
- `/wizualizator-ptc` — otwieranie gotowych symulatorów z `narzedzia/` lub generowanie nowych.

### Sanity-check projektu
```bash
python3 narzedzia/check_projekt.py
```
