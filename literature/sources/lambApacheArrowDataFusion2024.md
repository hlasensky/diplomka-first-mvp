---
citekey: lambApacheArrowDataFusion2024
title: "Apache Arrow DataFusion: A Fast, Embeddable, Modular Analytic Query Engine"
authors: "Lamb, Andrew; Shen, Yijie; Heres, Daniël; Chakraborty, Jayjeet; Kabak, Mehmet Ozan; Hsieh, Liang-Chi; Sun, Chao"
year: 2024
venue: "Companion of the 2024 International Conference on Management of Data (SIGMOD Companion), ACM, s. 5–17"
kind: conference   # journal | conference | preprint | book | misc
status: candidate   # confirmed | candidate | rejected
verified: false     # true = tvrzení ověřená proti PDF mnou
precteno: ne         # ne | abstrakt | uvod-zaver | prolet | cele – jak daleko jsem paper četl (mění jen já)
chapters: []
concepts: [database-abstraction, time-series-database]
uroven: 3
---

PDF: [otevřít v Zoteru](zotero://open-pdf/library/items/WE7UQ7L2)

## TL;DR
Článek popisuje Apache Arrow DataFusion, rychlý, vestavitelný a rozšiřitelný dotazovací engine v Rustu s paměťovým modelem Apache Arrow, a jeho architekturu, optimalizace a rozhraní pro rozšíření. Autoři ukazují, že na DataFusion staví řada specializovaných databází, mj. databáze časových řad InfluxDB 3.0, a výkon srovnávají s DuckDB. V práci opora pro to, že InfluxDB 3 používá SQL z DataFusion ([[database-abstraction]]).

## Klíčová tvrzení
- C1: DataFusion je rychlý, vestavitelný a rozšiřitelný dotazovací engine napsaný v Rustu, který jako paměťový model používá Apache Arrow; článek popisuje jeho funkce, optimalizace, architekturu a rozhraní pro rozšíření a výkon srovnává sérií experimentů s DuckDB. (s. 1, Abstract)
- C2: DataFusion se používá mj. v databázových systémech pro specifické domény, jako jsou databáze časových řad (např. InfluxDB 3.0 a Coralogix), jako běhové prostředí pro specializované dotazovací jazyky (mj. InfluxQL) a v nástrojích, které využívají jeho SQL parser a plánovač; autoři to přirovnávají k LLVM – databázové systémy (InfluxDB 3.0, GreptimeDB, Coralogix) sdílejí jeden modulární backend DataFusion ([[time-series-database]]). (s. 3, §3, §4.1)

## Vztah k mé práci


## Citovat pro


## Pozor
- První autor (Andrew Lamb) je uveden s afiliací InfluxData – článek o vlastní technologii, popis využití v InfluxDB berou autoři z vlastní zkušenosti; pro fakt „InfluxDB 3 používá SQL z DataFusion“ citovat spolu s dokumentací InfluxDB ([[influxdataSQLReferenceDocumentation]]).
- Fulltext QC: 13 stran, 0 ERROR, 0 WARN.
- Článek je z roku 2024 (InfluxDB 3.0); aktuální verze InfluxDB 3 Core používá podle dokumentace stále DataFusion, verze DataFusion se ale mezi vydáními liší (viz poznámka o kompatibilitě s Ibisem v docs/decisions.md 2026-11-13).
