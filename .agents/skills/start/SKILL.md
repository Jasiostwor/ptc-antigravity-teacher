---
name: start
description: Interaktywny onboarding i planowanie nauki PTC cz. 2 (współpracuje z /plan i ask_question). Sprawdza środowisko, dobiera tryb planu (Pełny/Intensywny/Ratunkowy) z wbudowanym interleavingiem i zapisuje profil wyłącznie w postep/.
---

# Instrukcja trybu: Start i personalizacja planu nauki (`/start` + `/plan`)

Uruchamiaj przy pierwszym otwarciu projektu (gdy w `postep/profil.md` jest `[DO UZUPEŁNIENIA NA STARCIE]`) albo gdy student poprosi o ponowne rozplanowanie nauki.

## Krok 1: Ciche sprawdzenie środowiska (nie edytuj trackowanych plików!)
1. Sprawdź system operacyjny, obecność `python3` (lub `python` na Windows) i uruchom `python3 narzedzia/check_projekt.py`.
2. Przetestuj narzędzie PDF (`swift narzedzia/pdf_slajd.swift search "GCS"` na macOS lub `python3 narzedzia/pdf_slajd.py search "GCS"` na Windows/Linux). Jeśli brakuje biblioteki lub PDF-ów w `materialy/`, zanotuj 1 krótką wskazówkę do pokazania na końcu.
3. Upewnij się, że istnieją pliki w ignorowanym folderze `postep/` (`profil.md`, `plan_nauki.md`, `bledy_do_powtorki.md` — jeśli nie, skopiuj brakujące z `szablony/`). **Nigdy nie edytuj `GEMINI.md` ani `.agents/hooks.json`**, żeby `git pull` zawsze działał bez konfliktów.

## Krok 2: Krótki wywiad przez `ask_question` (1 wywołanie, 4 pytania)
Użyj narzędzia `ask_question`, aby zebrać 4 odpowiedzi bez zmuszania studenta do pisania ściany tekstu:
1. **Dostępny czas i termin startu** (opcje: start dzisiaj — pełny tryb ≥ 14 dni / start w kolejnym tygodniu — tryb intensywny 6–13 dni / mało czasu ≤ 5 dni — tryb ratunkowy na pewne zaliczenie).
2. **Co z PTC cz. 1 sprawia Ci największy kłopot?** (`is_multi_select: true`: poziomy aktywne zerem `'` i bramka AND, zatrzask RS / skracanie zakresu, liczniki synch. vs asynch., wagi argumentów przy `Σ(...)` / Karnaugh, kody NKB/U2/BCD).
3. **Preferowany styl nauki** (opcje: krótka teoria + zadanie na kartce (Zalecane) / od razu zadania bez teorii / więcej 10-minutowych sprintów pod presją czasu).
4. **Czy chcesz, abym próbował odzywać się stylem profesora?** (opcje: `(Zalecane) Tak — lekki ton akademicki i okazjonalna anegdota z bazy` / `Nie — w pełni neutralny styl korepetytora`).

*(Jeśli student chce doprecyzować konkretne dni wolne / zajęcia, dopytaj krótko w 1 zdaniu).*

## Krok 3: Zbuduj spersonalizowany plan (oparty na zasadach nauki z kontekstu)
Policz liczbę dni pozostałych do **15.01.2027** i dobierz strukturę planu:
- **Tryb pełny (≥ 14 dni, cel 55–70 pkt):** Faza 1 (Blok 1 + Blok 4 — szybkie punkty) → Faza 2 (Blok 2: Automaty + redukcja + ROM) → Faza 3 (Blok 3: ASM/RTL + 1 z N + ROM) → Faza 4 (**3 próbne kolokwia po 1,5 h / 70 pkt** + 2 dni buforowe + lekki dzień 14.01 bez nowego materiału).
- **Tryb intensywny (6–13 dni, cel 45–58 pkt):** skondensowane 4 bloki + codzienne 10-min sprinty + **2 próbne kolokwia po 1,5 h / 70 pkt** + 1 dzień buforowy.
- **Tryb ratunkowy (≤ 5 dni, cel 40–48 pkt — pewne zaliczenie):** priorytet na najbardziej schematyczne punkty: Blok 1 (zegar BCD/NKB) + Blok 4 (SRAM + przeplot) + redukcja tablicą i ROM z Bloku 2 + kodowanie `1 z N` z Bloku 3 + **1 próbne kolokwium (1,5 h / 70 pkt)**.

W każdy plan **obowiązkowo wbuduj**:
- 2-minutowe rozgrzewki *interleaving* na starcie każdej sesji z nowego bloku,
- rytm powtórek błędów *spaced retrieval* (`+1d / +3d / +7d`),
- 10-minutowe sprinty ze schematycznych zadań oraz próbne kolokwia **1,5 h (90 min)** na kartce długopisem,
- dzień 14.01 zarezerwowany na lekką powtórkę i komendę `ściąga` (bez nowego materiału).

## Krok 4: Zapis wyłącznie w `postep/` i gotowość do startu
1. Jeśli sesja jest w trybie `/plan`, przedstaw gotowy harmonogram do zatwierdzenia, a po akceptacji zapisz go do `postep/plan_nauki.md` (z sekcją `## Aktualny status` max 10 linii i linią `Gotowość (szacunek): 0/70 pkt`).
2. Zapisz zwięzły profil studenta w `postep/profil.md` (**dokładnie max 6 niepustych linii**, w tym `- **Styl profesora:** TAK / NIE`, żeby cały profil mieścił się bez ucinania w oknie hooka, i usuń znacznik `[DO UZUPEŁNIENIA NA STARCIE]`).
3. Wypisz krótkie podsumowanie stanu środowiska (OS, PDF, check), przypomnij jednosłowne komendy (`dalej`, `quiz`, `egzamin`, `status`) i zaproponuj przez `ask_question`, czy od razu zaczynamy pierwszy blok, czy kończymy konfigurację.
