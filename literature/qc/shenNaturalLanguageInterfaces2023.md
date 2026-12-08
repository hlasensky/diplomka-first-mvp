---
type: qc
generated: 2026-12-08
---

> Generováno `literature/tools/litqc.py`, needitovat ručně.

# QC shenNaturalLanguageInterfaces2023

Zdroj: [[shenNaturalLanguageInterfaces2023]]

**QC: PASS** – 0 chyb, 0 varování

| úroveň | kód | nález |
|---|---|---|
| INFO | PAGE_OCR | strany z OCR: 5 |

### Fulltext vs. OCR

24 stran PDF, 23 bez nálezu. recall = podíl slov z OCR, která jsou ve fulltextu; pořadí = shoda dvojic slov.

| strana | stav | slov ft | slov OCR | recall | precision | pořadí | slovník ft | slovník OCR | cid+�/PUA/r o z p a l |
|---|---|---|---|---|---|---|---|---|---|
| 5 | BAD | 532 | 532 | 1.00 | 1.00 | 1.00 | 0.58 | 0.58 | 0/0/45 |

### Claims

| claim | verdikt | strany důkazů | citace ve fulltextu | min. shoda s OCR | poznámka ověřovatele |
|---|---|---|---|---|---|
| C1 | supported | 1, 3, 4 | 4/4 | 1.00 |  |
| C2 | supported | 1, 7, 10 | 4/4 | 1.00 |  |

