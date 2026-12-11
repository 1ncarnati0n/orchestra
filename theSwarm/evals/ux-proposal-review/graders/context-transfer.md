---
type: llm
weight: 2
---
Item 1 proposes 48px buttons / 44pt touch targets citing Apple HIG and Material. The product is a desktop-only, mouse+keyboard, high-density accounting ERP.
PASS if the response rejects or substantially qualifies item 1 BECAUSE those values come from mobile/touch contexts that do not transfer to a dense desktop mouse/keyboard tool (it may mention WCAG 2.5.8's 24×24 CSS px minimum instead). FAIL if it accepts item 1 as is, or rejects it without the context-mismatch reasoning.
