---
type: qc
generated: 2026-12-11
---

> Generováno `literature/tools/litqc.py`, needitovat ručně.

# QC dibiaLIDAToolAutomatic2023

Zdroj: [[dibiaLIDAToolAutomatic2023]]

**QC: PASS s varováními** – 0 chyb, 1 varování

| úroveň | kód | nález |
|---|---|---|
| WARN | PAGE_WARN | s. 12: shoda s OCR recall 0.76, pořadí 0.71, PUA 0, rozpalovaná slova 0 (tabulka/vzorec/sloupce?) – ověř v PDF, než z ní cituješ |
| INFO | PAGE_OCR | strany z OCR: 11, 14 |

### Fulltext vs. OCR

14 stran PDF, 13 bez nálezu. recall = podíl slov z OCR, která jsou ve fulltextu; pořadí = shoda dvojic slov.

| strana | stav | slov ft | slov OCR | recall | precision | pořadí | slovník ft | slovník OCR | cid+�/PUA/r o z p a l |
|---|---|---|---|---|---|---|---|---|---|
| 12 | WARN | 299 | 392 | 0.76 | 0.99 | 0.71 | 0.92 | 0.91 | 0/0/0 |

### Claims

| claim | verdikt | strany důkazů | citace ve fulltextu | min. shoda s OCR | poznámka ověřovatele |
|---|---|---|---|---|---|
| C1 | supported | 1, 2 | 3/3 | 0.86 |  |
| C2 | supported | 4, 5 | 4/4 | 1.00 |  |
| C3 | supported | 5 | 4/4 | 1.00 |  |
| C4 | supported | 6, 7, 12 | 4/4 | 1.00 |  |
| C5 | supported | 8 | 4/4 | 1.00 |  |

