---
type: qc
generated: 2026-12-01
---

> Generováno `literature/tools/litqc.py`, needitovat ručně.

# QC knaflicStorytellingDataData2015

Zdroj: [[knaflicStorytellingDataData2015]]

**QC: PASS s varováními** – 0 chyb, 3 varování

| úroveň | kód | nález |
|---|---|---|
| WARN | PAGE_WARN | s. 9: shoda s OCR recall 1.00, pořadí 0.52, PUA 0, rozpalovaná slova 0 (tabulka/vzorec/sloupce?) – ověř v PDF, než z ní cituješ |
| WARN | PAGE_WARN | s. 49: shoda s OCR recall 0.77, pořadí 0.76, PUA 0, rozpalovaná slova 0 (tabulka/vzorec/sloupce?) – ověř v PDF, než z ní cituješ |
| WARN | PAGE_WARN | s. 158: shoda s OCR recall 0.71, pořadí 0.70, PUA 0, rozpalovaná slova 0 (tabulka/vzorec/sloupce?) – ověř v PDF, než z ní cituješ |

### Fulltext vs. OCR

284 stran PDF, 281 bez nálezu. recall = podíl slov z OCR, která jsou ve fulltextu; pořadí = shoda dvojic slov.

| strana | stav | slov ft | slov OCR | recall | precision | pořadí | slovník ft | slovník OCR | cid+�/PUA/r o z p a l |
|---|---|---|---|---|---|---|---|---|---|
| 9 | WARN | 49 | 49 | 1.00 | 1.00 | 0.52 | 0.92 | 0.92 | 0/0/0 |
| 49 | WARN | 121 | 158 | 0.77 | 1.00 | 0.76 | 0.99 | 0.83 | 0/0/0 |
| 158 | WARN | 136 | 192 | 0.71 | 1.00 | 0.70 | 0.96 | 0.97 | 0/0/0 |

### Claims

| claim | verdikt | strany důkazů | citace ve fulltextu | min. shoda s OCR | poznámka ověřovatele |
|---|---|---|---|---|---|
| C1 | supported | 82, 83 | 4/4 | 0.86 |  |
| C2 | supported | 77, 79, 80 | 4/4 | 1.00 |  |
| C3 | supported | 87, 88, 114 | 4/4 | 1.00 |  |
| C4 | supported | 121, 122, 133, 134 | 4/4 | 1.00 |  |
| C5 | supported | 136, 137 | 4/4 | 1.00 |  |
| C6 | supported | 183, 187, 189, 190 | 4/4 | 1.00 |  |

