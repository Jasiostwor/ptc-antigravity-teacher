---
name: wizualizator-ptc
description: Tworzy interaktywne wizualizatory i symulatory HTML/SVG/JS (bez zewnętrznych bibliotek) do nauki PTC cz. 2 i otwiera je w przeglądarce Antigravity.
---

# Instrukcja trybu: Wizualizator PTC

## Najpierw sprawdź tańszą alternatywę
- Dla oryginalnych schematów egzaminacyjnych (`K3.1–K3.7`, `K4.2`) **zawsze** użyj gotowych wektorowych SVG 1:1 w `zadania/schematy/` albo otwórz przeglądarkę z drukiem `narzedzia/zadania_graficzne.html#<ID>`.
- Jeśli student potrzebuje nowego statycznego grafu stanów, diagramu ASM albo schematu blokowego — narysuj **Mermaid** w czacie (znacznie szybciej i taniej tokenowo niż generowanie HTML).
- Jeśli pasuje gotowe narzędzie w `narzedzia/` (wspólny hub `narzedzia/index.html`, `zadania_graficzne.html` albo `symulator_automatow.html`, `trener_redukcji.html`, `kalkulator_sram.html`) — użyj go lub rozszerz zamiast pisać od zera.

## Gdy potrzebny jest interaktywny symulator takt-po-takcie
1. Zbuduj pojedynczy, samowystarczalny plik HTML (wbudowany CSS + SVG + vanilla JS, zero zewnętrznych CDN-ów) i zapisz go w `narzedzia/` pod czytelną nazwą (np. `narzedzia/symulator_asm_nwd.html`).
2. Zawrzyj kluczowe elementy dydaktyczne:
   - przycisk `Następny takt CLK` + `Reset`,
   - podświetlanie aktywnego stanu / aktywnego modułu SRAM / aktywnych sygnałów sterujących,
   - historia kroków (tabela: takt, wejście, stan, wyjście),
   - przełącznik widoku tablicy ROM lub równań logicznych.
3. Zweryfikuj składnię JS (`node`) i poprawność wszystkich przejść na przynajmniej 2 konkretnych przykładach liczbowych (np. sprawdź wynik dziesiętny dla arytmetyki szeregowej!).
4. Otwórz wygenerowany plik w przeglądarce Antigravity, aby student mógł od razu przeklikać działanie układu.
