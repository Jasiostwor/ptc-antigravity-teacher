---
trigger: always_on
description: Automatyczna, bezobsługowa aktualizacja stanu nauki studenta wyłącznie w ignorowanym przez Git folderze postep/ (profil.md, plan_nauki.md, bledy_do_powtorki.md), z zachowaniem bezkonfliktowego git pull. Stosuj na starcie nowej sesji, po zaliczeniu zadania/podtematu/kolokwium, po istotnym błędzie oraz po sygnale studenta o preferowanym stylu pracy.
---

# Automatyczna aktualizacja stanu nauki (`postep/`, bez konfliktów przy `git pull`)

**Zasada naczelna 1: każda tura może być ostatnią w tym czacie.** Student nie musi pisać „kończymy na dziś” ani „zapisz postęp” — stan w `postep/` ma być zawsze aktualny natychmiast po domknięciu kroku lub wykryciu istotnego błędu, **bez pytania o pozwolenie** (użytkownik z góry i na stałe zatwierdził automatyczny zapis w `postep/` podczas nauki, również w wątkach pobocznych `/btw`).
**Zasada naczelna 2: bezkonfliktowe `git pull`.** Podczas nauki zapisuj **wyłącznie w `postep/`** (oraz arkusze próbne w `zadania/kolokwium_probne_XX.md` — oba ignorowane w `.gitignore`). **NIE edytuj** trackowanych plików repo (`GEMINI.md`, `.agents/`, `notatki/`, `szablony/`, `narzedzia/`, `materialy/`) i **NIE rób commitów postępu na `main`**, żeby każdy student mógł w każdej chwili zrobić czyste `git pull` po aktualizacjach repozytorium!

## 1. Kiedy aktualizować (automatyczne checkpointy w tej samej turze)

| Zdarzenie (checkpoint) | Co robisz od razu (bez pytania) |
| :--- | :--- |
| **Start nowego czatu (w tym `/btw`)** | Hook `.agents/hooks.json` (`SessionStart` + idempotentny `PreInvocation`) automatycznie tworzy brakujące pliki w `postep/` z `szablony/` i wstrzykuje `postep/profil.md`, snapshot z `postep/plan_nauki.md` oraz aktywne błędy z `postep/bledy_do_powtorki.md`. Nie czytaj ich ponownie, jeśli już są w komunikacie systemowym. |
| **Domknięte zadanie / mikro-zadanie / `quiz` / sprawdzone zdjęcie** | Nadpisujesz snapshot w `postep/plan_nauki.md` (realna data, dzień nauki, szacunek gotowości `X/70 pkt`, **1 konkretny następny krok**, **plan na kolejny dzień**) i odhaczasz `[x]`, jeśli dotyczy punktu z planu. |
| **Domknięty cały temat / wyprzedzenie harmonogramu** | „Dzień nauki” wynika wyłącznie z realnej daty (`dzisiaj` z hooka), nigdy z numeru kolejnego tematu! Jeśli student robi kolejny temat w tym samym dniu, odhacz temat z dzisiejszą datą (`[x]`), **przesuń pozostałe nieukończone tematy robocze o 1 dzień roboczy wcześniej** (z poszanowaniem dni wolnych i stałego `14.01`), a uwolniony dzień dopisz do buforów / Fazy 4. W odpowiedzi zawsze wypisz krótki blok: co dziś domknięto (w tym tempo, np. `+1 temat do przodu`) oraz **jaki jest teraz plan na kolejny dzień nauki (`DD.MM`)**. |
| **Przerobiona sekcja teorii / zmiana bloku** | Aktualizujesz szacunek gotowości w snapshocie `postep/plan_nauki.md` i ustawiasz kolejny krok. |
| **Istotny błąd koncepcyjny lub punktowy** | Dopisujesz 1 linię do `postep/bledy_do_powtorki.md` w formacie `- [YYYY-MM-DD | Blok X | powtórka: YYYY-MM-DD | seria: 0/2] błąd → recepta` (spaced retrieval: `+1d`, potem `+3d`, potem `+7d`). Po **2 kolejnych bezbłędnych powtórkach** oznaczasz `[OPANOWANE]` lub usuwasz. |
| **Ocenione kolokwium próbne** | Wpisujesz wynik (`X / 70 pkt`) i 2–3 priorytety do snapshotu w `postep/plan_nauki.md` + błędy do `postep/bledy_do_powtorki.md`. |
| **Sygnał studenta o stylu/tempie nauki** *(nawet mimochodem, np. „za długo”, „od razu zadania”, „to już pamiętam”)* | Aktualizujesz **wyłącznie `postep/profil.md`** (zastępując stare zapisy, docelowo **max 6 niepustych linii**, żeby mieścił się w oknie hooka). Nigdy nie edytuj `GEMINI.md`! |
| **Domknięcie całego bloku lub długa rozmowa (~12+ tur)** | Zapisujesz czysty snapshot w `postep/plan_nauki.md` i w 1 zdaniu sugerujesz przejście do nowego czatu dla oszczędności tokenów. |

## 2. Higiena i twarde zakazy
- **Snapshot w `postep/plan_nauki.md`:** zawsze **max 10 linii** — nadpisuj poprzedni stan, nie twórz historii dzień-po-dniu.
- **Nie aktualizuj** plików przy drobnych pytaniach w środku rozwiązywania zadania ani przy samej podpowiedzi sokratejskiej (zaktualizuj dopiero po domknięciu kroku).
- **Krótki ślad w odpowiedzi:** po cichej aktualizacji dodaj max 1 krótką linijkę na końcu odpowiedzi, np. `*(zaktualizowałem postep/plan_nauki.md i postep/bledy_do_powtorki.md)*`.
- **Brak pełnych rozwiązań w kontekście:** zapisuj wyłącznie zwięzłe wnioski (np. „Blok 1 BCD opanowany; pilnować resetu `23:59:59`”).
- **Ochrona repo i materiałów:** nigdy nie modyfikuj `materialy/`, nie commituj postępów studenta na `main` i nigdy nie wykonuj `git push`, `git reset --hard` ani `git clean -fd` bez wyraźnej zgody użytkownika.
