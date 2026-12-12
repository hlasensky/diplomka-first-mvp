---
type: qc
generated: 2026-12-12
---

> Generováno `literature/tools/litqc.py`, needitovat ručně.

# QC amershiGuidelinesHumanAIInteraction2019

Zdroj: [[amershiGuidelinesHumanAIInteraction2019]]

**QC: PASS s varováními** – 0 chyb, 1 varování

| úroveň | kód | nález |
|---|---|---|
| WARN | PAGE_WARN | s. 8: shoda s OCR recall 0.81, pořadí 0.70, PUA 0, rozpalovaná slova 0 (tabulka/vzorec/sloupce?) – ověř v PDF, než z ní cituješ |

### Fulltext vs. OCR

13 stran PDF, 12 bez nálezu. recall = podíl slov z OCR, která jsou ve fulltextu; pořadí = shoda dvojic slov.

| strana | stav | slov ft | slov OCR | recall | precision | pořadí | slovník ft | slovník OCR | cid+�/PUA/r o z p a l |
|---|---|---|---|---|---|---|---|---|---|
| 8 | WARN | 62 | 77 | 0.81 | 1.00 | 0.70 | 1.00 | 0.82 | 0/0/0 |

### Claims

| claim | verdikt | strany důkazů | citace ve fulltextu | min. shoda s OCR | poznámka ověřovatele |
|---|---|---|---|---|---|
| C1 | supported | 3, 4 | 3/3 | 1.00 |  |
| C2 | supported | 3 | 4/4 | 1.00 |  |
| C3 | supported | 4, 6, 11 | 4/4 | 0.90 |  |
| C4 | supported | 7 | 3/3 | 0.83 |  |
| C5 | supported | 9 | 2/2 | 1.00 |  |
| C6 | supported | 11 | 4/4 | 0.86 |  |

