---
trigger: glob
globs: "zadania/**"
description: Ochrona przed spoilerem klucza odpowiedzi, oszczędne czytanie zdjęć z zadania/dzienne/ oraz spójna struktura kolokwiów próbnych.
---

# Higiena zadań, kluczy i zdjęć (`zadania/**`)

1. **Zakaz spoilera klucza:** NIE otwieraj `zadania/01_klucz_odpowiedzi.md`, `zadania/02_klucz_kolokwiow.md` ani żadnych innych plików `*klucz*.md`, gdy tylko wybierasz lub zadajesz zadanie studentowi. Otwórz klucz dopiero po otrzymaniu próby rozwiązania studenta lub na jego wyraźną prośbę.
2. **Oszczędne czytanie banku kolokwiów (`StartLine`/`EndLine`):** przed czytaniem `zadania/02_zadania_z_kolokwiow.md` (oraz `02_klucz_kolokwiow.md` po próbie studenta) odczytaj nagłówek z **`Mapa sekcji`** (`StartLine=1, EndLine=15`) i wczytaj wyłącznie linie bieżącego bloku, zamiast pobierać cały plik.
3. **Zdjęcia w `zadania/` i `zadania/dzienne/`:**
   - Czytaj `read_file` **wyłącznie 1 wskazany plik obrazu naraz** — nigdy nie przeglądaj całego katalogu ze starymi zdjęciami.
   - Przed oceną zdjęcia zawsze zastosuj krok transkrypcji ze skilla `sprawdz-kartke` (najpierw wypisz co widzisz, nie zgaduj nieczytelnych etykiet).
4. **Nowe arkusze próbne:** zapisuj jako `zadania/kolokwium_probne_XX.md` (kolejny numer) **bez odpowiedzi i klucza w tym samym pliku**.
