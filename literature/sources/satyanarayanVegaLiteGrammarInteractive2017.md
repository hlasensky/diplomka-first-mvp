---
citekey: satyanarayanVegaLiteGrammarInteractive2017
title: "Vega-Lite: A Grammar of Interactive Graphics"
authors: Satyanarayan, Arvind; Moritz, Dominik; Wongsuphasawat, Kanit; Heer, Jeffrey
year: 2017
venue: IEEE Transactions on Visualization and Computer Graphics 23(1)
kind: journal
status: candidate
verified: false
precteno: ne
chapters: []
concepts:
  - grammar-of-graphics
  - graphical-perception
  - dashboard-design
uroven: 2
---

PDF: [otevřít v Zoteru](zotero://open-pdf/library/items/J7X76YDQ)

## TL;DR
Vega-Lite je vysokoúrovňová deklarativní gramatika vizualizací v JSON: základní graf (unit) tvoří data, transformace, typ značky a kódování do vizuálních kanálů, a co uživatel nezadá (měřítka, osy, palety), doplní kompilátor výchozími hodnotami. Článek přidává algebru skládání pohledů (layer, concat, facet, repeat) a gramatiku interakce založenou na selekcích, které řídí podmíněné kódování, filtrování a rozsahy měřítek. Specifikace se překládá do nízkoúrovňové Vegy; jazyk autoři hodnotí sadou příkladů pokrývajících taxonomii interakčních technik a srovnáním stručnosti s Vegou.

## Klíčová tvrzení
- C1: Vega-Lite je vysokoúrovňová gramatika s přenositelnou syntaxí JSON, která kombinuje gramatiku grafiky (pravidla vizuálního kódování a algebra skládání vrstvených a vícepohledových zobrazení) s novou gramatikou interakce; specifikace se kompilují do Vegy, takže výrazová síla Vega-Lite je striktní podmnožinou Vegy a jazyk obětuje část expresivity za stručnost a srozumitelnost; kompilátor pracuje ve čtyřech fázích (parse, build, merge, assemble) a při parse odstraňuje nejednoznačnosti hlavně pravidly pro percepčně efektivní vizualizace (např. nominální pole na barvě → kategorická paleta, kvantitativní → sekvenční). (s. 1, abstrakt, §1; s. 2, §2.1; s. 7, §5)
- C2: Unit specifikace popisuje jeden kartézský graf jako čtveřici (data, transforms, mark-type, encodings); data jsou relační tabulka, transformace zahrnují filtrování a odvozená pole, typy značek jsou bar, line, area, text, rule, point a tick; kódování je sedmice (channel, field, data-type, value, functions, scale, guide) s datovými typy nominal, ordinal, quantitative, temporal a funkcemi jako binning, agregace a řazení; nezadané vlastnosti měřítka a vodítka (osa, legenda) Vega-Lite doplní výchozími hodnotami podle kanálu a datového typu (u x/y lineární nebo ordinální měřítko s osou, u kvantitativní barvy jednobarevná jasová škála, u nominální kategorická paleta). (s. 3, §3, §3.1)
- C3: Algebra skládání pohledů má operátory layer (jen unit pohledy; ve výchozím stavu sdílená měřítka se sjednocenou doménou a sloučené osy/legendy), hconcat/vconcat (sdílené měřítko a osa, pokud zarovnané prostorové kanály mají stejné pole), facet (trellis graf rozdělením dat podle hodnot pole; kvantitativní měřítka sdílená, ordinální nezávislá) a repeat (jeden graf pro každou hodnotu ze seznamu nad celými daty, např. matice bodových grafů); výchozí chování lze přepsat přes resolve (independent nebo union) a operátory lze vnořovat do složitějších pohledů a dashboardů. (s. 3, §3.2, §3.2.1; s. 4, §3.2.2–§3.3)
- C4: Interakce je dána selekcemi definovanými jako osmice (name, type, predicate, domain|range, event, init, transforms, resolve) s typy point, list a interval, kde predikát z minimální množiny opěrných bodů určuje všechny vybrané body; transformace selekcí project, toggle, translate, zoom a nearest; selekce parametrizují kódování třemi způsoby – podmíněnou logikou if-then-else v kanálu, materializací jako vstupní data (např. popisky, tooltipy, cross-filtering) a určením rozsahu měřítka (posun a zoom, overview + detail) – a lze je kombinovat operátory OR, AND, NOT; ve složených pohledech se nejednoznačnost řeší volbou resolve (výchozí jedna globální selekce, dále independent, union, intersect a varianty „others“). (s. 4, §4, §4.1; s. 5, §4.2; s. 6, §4.3, §4.4)
- C5: Jazyk autoři hodnotí příklady, které pokrývají sedm kategorií taxonomie interakčních technik Yi et al. (select, explore, connect, abstract/elaborate, reconfigure, filter, encode), a srovnáním s kanonickými příklady v Reactive Vega: specifikace výběrů jsou podle nich o řád stručnější než protějšky ve Vega (běžné techniky typicky 1–2 řádky kódu); jako omezení uvádějí, že komponenty určené při kompilaci nelze interaktivně měnit (např. pole pro binning či agregaci), lasso výběr nelze vyjádřit, vysoce specializované techniky (relaxed selections nad časovými řadami) nejsou ve výchozím stavu vyjádřitelné a interaktivní legendy (techniky typu encode) zatím nedávají platnou Vega specifikaci. (s. 2, §2.2; s. 7, §6; s. 8, §6; s. 9, §7)

## Vztah k mé práci


## Citovat pro


## Pozor
- Stránky v tvrzeních jsou stránky PDF (1–10); tištěné stránky v časopise jsou 341–350, tj. tištěná = PDF + 340 (např. s. 3 = 343, s. 7 = 347).
- QC fulltextu: 0 ERROR, 0 WARN, žádná strana nenahrazena OCR. Definice gramatiky (unit, encoding, layer, hconcat/vconcat, facet, repeat, selection) jsou v souvislém textu, ruční přepis nebyl potřeba.
- Fulltext má na s. 4 promíchané sloupce (§3.2.2 Concatenation se prolíná s §3.3 Nested Views a s koncem §3.2.1) a na s. 9 je nadpis „7 Discussion“ až za úvodní větou diskuse; obsah je úplný, jen pořadí odstavců neodpovídá PDF.
- Hodnocení je ukázkami a srovnáním délky specifikací, ne uživatelskou studií ani měřením výkonu Vega-Lite; tvrzení „o řád stručnější“ (s. 8) autoři uvádějí u příkladů výběru (Select), údaj „1–2 řádky“ (s. 2) v souvislosti s Reactive Vega.
- Nesoulad v článku: popisek obr. 7 (s. 6) mluví o „list selection“ inicializované měřítky, kód i text na s. 8 používají interval selekci; obr. 11(b) (s. 9) používá typ „set“, text a §4.1 jen „list“.
- Syntaxe v ukázkách (klíče „select“, „layers“, „filterWith“ ad.) je z verze jazyka popsané v článku; před citováním konkrétní syntaxe ověř, zda odpovídá verzi Vega-Lite použité v práci.
