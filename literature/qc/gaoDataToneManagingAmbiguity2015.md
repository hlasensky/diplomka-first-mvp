---
type: qc
generated: 2026-12-08
---

> Generováno `literature/tools/litqc.py`, needitovat ručně.

# QC gaoDataToneManagingAmbiguity2015

Zdroj: [[gaoDataToneManagingAmbiguity2015]]

**QC: PASS s varováními** – 0 chyb, 1 varování

| úroveň | kód | nález |
|---|---|---|
| WARN | PAGE_WARN | s. 3: shoda s OCR recall 0.81, pořadí 0.80, PUA 0, rozpalovaná slova 0 (tabulka/vzorec/sloupce?) – ověř v PDF, než z ní cituješ |

### Fulltext vs. OCR

12 stran PDF, 11 bez nálezu. recall = podíl slov z OCR, která jsou ve fulltextu; pořadí = shoda dvojic slov.

| strana | stav | slov ft | slov OCR | recall | precision | pořadí | slovník ft | slovník OCR | cid+�/PUA/r o z p a l |
|---|---|---|---|---|---|---|---|---|---|
| 3 | WARN | 473 | 585 | 0.81 | 1.00 | 0.80 | 0.94 | 0.92 | 0/0/0 |

### Claims

| claim | verdikt | strany důkazů | citace ve fulltextu | min. shoda s OCR | poznámka ověřovatele |
|---|---|---|---|---|---|
| C1 | supported | 1, 2, 4, 5, 6, 7 | 6/6 | 1.00 |  |
| C2 | supported | 7, 8, 9 | 5/5 | 1.00 |  |
| C3 | supported | 2, 9 | 4/4 | 1.00 |  |
| C4 | supported | 2, 9 | 4/4 | 1.00 |  |
| C5 | supported | 2, 10, 11 | 4/4 | 1.00 |  |

