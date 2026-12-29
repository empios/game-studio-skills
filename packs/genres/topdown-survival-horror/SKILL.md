---
name: topdown-survival-horror
description: Pakiet gatunkowy dla gier akcji top-down survival horror (pacing napięcia, ekonomia światła i amunicji, pętle korytarzy, line-of-sight i stereo audio). Ładuj wyłącznie w projektach top-down horror.
---
# Genre Pack: Top-Down Survival Horror

- **Napięcie przez niedobór, nie frustrację:** Ograniczaj amunicję/światło, ale zawsze zostawiaj bezpieczną ucieczkę lub pętlę taktyczną (*flanking route* w `level-designer`).
- **Widoczność jako mechanika:** Raycastowany stożek latarki i *line-of-sight* AI (`has_line_of_sight`) tworzą strach przed niewidocznym rogiem — bez sztucznego „telepatycznego” ścigania przez ściany.
- **Audio przestrzenne:** Kierunkowe kroki i ostrzeżenia przez `StereoPannerNode` / panoramę 2D + tłumienie odległości (z opcją napisów/wskaźników wizualnych pod dostępność!).
- **Game feel strzału i ucieczki:** Buforowanie inputu, *hit-stop* tylko przy mocnych trafieniach, delikatny *trauma shake* z wyłącznikiem w menu.
- **Czytelność w ciemności:** Nawet przy mrocznym klimacie trzymaj kontrast sylwetki gracza, drzwi i wrogów (`game-accessibility-auditor`).
