---
citekey: shenNaturalLanguageInterfaces2023
title: "Towards Natural Language Interfaces for Data Visualization: A Survey"
authors: Shen, Leixian; Shen, Enya; Luo, Yuyu; Yang, Xiaocong; Hu, Xuming; Zhang, Xiongshuai; Tai, Zhiwei; Wang, Jianmin
year: 2023
venue: IEEE Transactions on Visualization and Computer Graphics 29(6)
kind: journal
status: candidate
verified: false
precteno: ne
chapters: []
concepts:
  - nl-to-visualization
  - ambiguity-resolution

uroven: 3
---

PDF: [otevřít v Zoteru](zotero://open-pdf/library/items/QGJY5QCD)

## TL;DR
Přehledový článek o rozhraních v přirozeném jazyce pro vizualizaci dat (V-NLI), tedy systémech, které z dotazu v přirozeném jazyce automaticky vytvoří graf. Autoři roztřídili 57 článků o takových systémech z let 2000–2021 podle klasické pipeline informační vizualizace (Card et al.) rozšířené o vrstvu přirozeného jazyka na sedm fází a u každé shrnují dosavadní přístupy a otevřené problémy. Jako hlavní obtíž návrhu uvádějí nejednoznačnost a neúplnost lidských dotazů, udržení kontextu v konverzaci a to, že uživatel neví, co systém umí.

## Klíčová tvrzení
- C1: Autoři třídí 57 článků o V-NLI podle pipeline informační vizualizace (Card et al.) rozšířené o vrstvu přirozeného jazyka do sedmi fází: interpretace dotazu (sémantická a syntaktická analýza, odvození datových atributů a analytické úlohy, ošetření neúplně zadaných dotazů), transformace dat (všechny operace nad daty, např. agregace), vizuální mapování, transformace pohledu (ve V-NLI zřídka), interakce s uživatelem, řízení dialogu a prezentace; jedna replika může pokrýt více fází a uživatel se k fázím může vracet. (s. 1, abstrakt; s. 3, §2.2, §3, obr. 3; s. 4, §3)
- C2: Návrh V-NLI je podle autorů obtížný kvůli nejednoznačné a neúplně specifikované povaze lidského jazyka, složitosti udržení kontextu v konverzaci a nedostatečné objevitelnosti (co systém umí); nejednoznačnost a neúplnost dotazů se řeší buď odvozením rozumných výchozích hodnot (oblast podle autorů dosud málo prozkoumaná), nebo vrácením rozhodnutí uživateli přes widgety pro nejednoznačnost (poprvé DataTone). (s. 1, §1; s. 7, §4.4; s. 10, §8.1)

## Vztah k mé práci


## Citovat pro


## Pozor
- Stránky v tvrzeních jsou stránky PDF (1–24); tištěné stránky v časopise jsou 3121–3144, tj. tištěná = PDF + 3120 (např. s. 3 = 3123, s. 10 = 3130).
- QC fulltextu: s. 5 je nahrazena OCR textem (pdftotext byl horší); tvrzení z ní nečerpají.
- Přehled pokrývá období 2000–2021 (rukopis přijat v lednu 2022); novější systémy postavené na velkých jazykových modelech v něm proto nejsou.
- Obr. 3 (s. 3) se sedmi fázemi pipeline je jen schéma; popis fází je v textu §3 (s. 3–4).
