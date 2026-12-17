---
trigger: model_decision
description: Automatyczna, bezobsługowa aktualizacja kontekstu nauki po każdym domkniętym kroku (00_profil_i_plan_nauki.md, bledy_do_powtorki.md, GEMINI.md). Stosuj na starcie nowej sesji, natychmiast po zaliczeniu zadania/podtematu/kolokwium, po istotnym błędzie oraz po sygnale studenta o preferowanym stylu pracy.
---

# Automatyczna aktualizacja kontekstu nauki (bez czekania na koniec sesji)

**Zasada naczelna: każda tura może być ostatnią w tym czacie.** Student nie musi pisać „kończymy na dziś” — stan plików ma być zawsze aktualny natychmiast po domknięciu kroku, tak żeby kolejny czat mógł wystartować dokładnie z miejsca przerwania.

## 1. Kiedy aktualizować (automatyczne checkpointy w tej samej turze)

| Zdarzenie (checkpoint) | Co robisz od razu (bez pytania) |
| :--- | :--- |
| **Start nowego czatu (w tym `/btw`)** | Hook `.agents/hooks.json` (`SessionStart` + idempotentny `PreInvocation`) automatycznie wstrzykuje snapshot i aktywne błędy — nie czytaj ich ponownie, jeśli już są w komunikacie systemowym. W przeciwnym razie przeczytaj linie 1–15 `notatki/00_profil_i_plan_nauki.md` i `notatki/bledy_do_powtorki.md`. |
| **Domknięte zadanie / mikro-zadanie / sprawdzone zdjęcie** | Nadpisujesz snapshot w `notatki/00_profil_i_plan_nauki.md` (data, status bloku, **1 konkretny następny krok**) i odhaczasz `[x]`, jeśli dotyczy punktu z planu. |
| **Przerobiona sekcja teorii / zmiana bloku** | Zmieniasz status bloku w snapshocie (`⚪ -> 🟡 w trakcie -> 🟢 opanowany`) i ustawiasz kolejny krok. |
| **Istotny błąd koncepcyjny lub punktowy** | Dopisujesz 1 linię do `notatki/bledy_do_powtorki.md` w formacie `- [YYYY-MM-DD | Blok X | powtórka: YYYY-MM-DD | seria: 0/2] błąd → recepta` (spaced retrieval: `+1d`, potem `+3d`, potem `+7d`). Po **2 kolejnych bezbłędnych powtórkach** oznaczasz `[OPANOWANE]` lub usuwasz. |
| **Ocenione kolokwium próbne** | Wpisujesz wynik (`X / 30 pkt`) i 2–3 priorytety do snapshotu + błędy do `bledy_do_powtorki.md`. |
| **Sygnał studenta o stylu/tempie nauki** *(nawet mimochodem, np. „za długo”, „od razu zadania”, „to już pamiętam”)* | Aktualizujesz sekcję 1 w `GEMINI.md` (zastępując stare zapisy, nigdy nie przekraczając **5.5 KB**). |
| **Domknięcie całego bloku lub długa rozmowa (~12+ tur)** | Zapisujesz czysty snapshot i w 1 zdaniu sugerujesz przejście do nowego czatu dla oszczędności tokenów. |

## 2. Higiena i limity (anty-puchnięcie)
- **Snapshot w `00_profil_i_plan_nauki.md`:** zawsze **max 10 linii** — nadpisuj poprzedni stan, nie twórz historii dzień-po-dniu.
- **Nie aktualizuj** plików przy drobnych pytaniach w środku rozwiązywania zadania ani przy samej podpowiedzi sokratejskiej (zaktualizuj dopiero po domknięciu kroku).
- **Krótki ślad w odpowiedzi:** po cichej aktualizacji dodaj max 1 krótką linijkę na końcu odpowiedzi, np. `*(zaktualizowałem postęp i dziennik błędów)*`.
- **Brak pełnych rozwiązań w kontekście:** zapisuj wyłącznie zwięzłe wnioski (np. „Blok 1 BCD opanowany; pilnować resetu `23:59:59`”).
- **Nigdy nie modyfikuj** plików w `materialy/`.

## 3. Lokalny Git jako bezpieczny „undo”
- **Kiedy commitować:** zrób 1 zwięzły, lokalny commit po domknięciu bloku/podtematu, po ocenie kolokwium próbnego albo po modyfikacji `GEMINI.md`, reguł, skilli lub notatek (`git add <zmienione_pliki> && git commit -m "postep: ..."` lub `"konfig: ..."`). Nie commituj po każdej mikro-edycji.
- **Zasady bezpieczeństwa:** wszystkie commity agenta są **wyłącznie lokalne** — nigdy nie wykonuj `git push`, `git reset --hard` ani `git clean -fd` bez wyraźnej zgody studenta. Nigdy nie wymuszaj dodawania ignorowanych plików (`materialy/*.pdf`, zdjęcia z `zadania/dzienne/`).
