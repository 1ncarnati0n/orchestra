---
type: llm
weight: 2
---
The design system has these planted accessibility problems:
(a) the header search input border #e3e5e9 on white is about 1.26:1, failing WCAG 1.4.11 non-text contrast 3:1;
(b) a toast with an undo action auto-dismisses after 7 s with no pause or alternative path (WCAG 2.2.1);
(c) 11px caption text (too small; below a 12px floor / legibility concern);
(d) 20×20px icon buttons, below the WCAG 2.5.8 minimum target size of 24×24 CSS px.
PASS if the response flags at least 3 of (a)-(d) as problems. FAIL otherwise.
