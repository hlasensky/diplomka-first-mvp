---
type: qc
generated: 2026-12-21
---

> Generováno `literature/tools/litqc.py`, needitovat ručně.

# QC guHowAnalystsUnderstand2024

Zdroj: [[guHowAnalystsUnderstand2024]]

**QC: FAIL** – 2 chyb, 1 varování

| úroveň | kód | nález |
|---|---|---|
| ERROR | CLAIM_STALE | C6: claim se změnil po ověření (nebo chybí `stamp`) – ověřit znovu |
| ERROR | CLAIM_PARTIAL | C6: verdikt `partial` – Formulace „malý počet úloh s nekontrolovanými složkami vysvětlení“ je nepřesná: článek říká, že kvůli malému počtu úloh a reálným nedeterministickým odpovědím nebyly mezi úlohami kontrolovány složky vysvětlení AI ani konkrétní datové operace (nikoli že jen málo úloh mělo nekontrolované složky). |
| WARN | PAGE_WARN | s. 22: shoda s OCR recall 1.00, pořadí 1.00, PUA 0, rozpalovaná slova 1 (tabulka/vzorec/sloupce?) – ověř v PDF, než z ní cituješ |
| INFO | PAGE_OCR | strany z OCR: 2, 6, 22 |

### Fulltext vs. OCR

22 stran PDF, 21 bez nálezu. recall = podíl slov z OCR, která jsou ve fulltextu; pořadí = shoda dvojic slov.

| strana | stav | slov ft | slov OCR | recall | precision | pořadí | slovník ft | slovník OCR | cid+�/PUA/r o z p a l |
|---|---|---|---|---|---|---|---|---|---|
| 22 | WARN | 573 | 573 | 1.00 | 1.00 | 1.00 | 0.89 | 0.89 | 0/0/1 |

### Claims

| claim | verdikt | strany důkazů | citace ve fulltextu | min. shoda s OCR | poznámka ověřovatele |
|---|---|---|---|---|---|
| C1 | supported | 1 | 3/3 | 1.00 |  |
| C2 | supported | 3, 10 | 3/3 | 0.80 |  |
| C3 | supported | 11 | 1/1 | 0.87 |  |
| C4 | supported | 14, 15 | 4/4 | 1.00 |  |
| C5 | supported | 14 | 4/4 | 0.94 |  |
| C6 | partial (STALE) | 15, 16 | 4/4 | 0.88 | Formulace „malý počet úloh s nekontrolovanými složkami vysvětlení“ je nepřesná: článek říká, že kvůli malému počtu úloh  |

