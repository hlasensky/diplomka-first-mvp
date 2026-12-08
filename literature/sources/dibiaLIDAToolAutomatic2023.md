---
citekey: dibiaLIDAToolAutomatic2023
title: "LIDA: A Tool for Automatic Generation of Grammar-Agnostic Visualizations and Infographics Using Large Language Models"
authors: Dibia, Victor
year: 2023
venue: "Proceedings of the 61st Annual Meeting of the Association for Computational Linguistics (Volume 3: System Demonstrations), pp. 113–126"
kind: conference
status: candidate   # confirmed | candidate | rejected
verified: false     # true = tvrzení ověřená proti PDF mnou
precteno: ne         # ne | abstrakt | uvod-zaver | prolet | cele – jak daleko jsem paper četl (mění jen já)
chapters: []
concepts:
  - nl-to-visualization
  - grammar-of-graphics
  - llm-data-agents
  - llm-hallucination
  - prompt-engineering
  - explainable-ai
uroven: 2
---

PDF: [otevřít v Zoteru](zotero://open-pdf/library/items/UZ6YE6IL)

## TL;DR
LIDA chápe automatickou tvorbu vizualizací jako vícekrokovou generativní úlohu pro LLM: z dat vznikne kompaktní textové shrnutí, z něj cíle analýzy a pro každý cíl LLM doplní předpřipravenou kostru kódu v libovolné vizualizační knihovně, kód se spustí a výsledky se filtrují; volitelně se z grafu difuzním modelem vytvoří infografika. Autor zavádí metriky spolehlivosti (VER – podíl vizualizací s chybou kompilace kódu) a kvality (SEVQ – hodnocení kódu modelem GPT-4) a na 57 datasetech uvádí VER 3,5 %; bez shrnutí dat chybovost vyskočí přes 95 %.

## Klíčová tvrzení
- C1: LIDA má 4 moduly: SUMMARIZER převádí data na bohaté, ale kompaktní shrnutí v přirozeném jazyce, GOAL EXPLORER vyjmenuje vizualizační cíle, VIS GENERATOR generuje, upravuje, spouští a filtruje kód vizualizace a INFOGRAPHER z grafu vytváří stylizovanou infografiku pomocí modelů pro generování obrázků; pro text a kód používá hlavně modely řady OpenAI gpt-3.5-turbo. (s. 1, Abstract; s. 2, obr. 1, §1 pozn. 1)
- C2: Shrnutí dat slouží jako ukotvující kontext proti [[llm-hallucination|halucinacím]]: 1. fáze pravidly (knihovna pandas) zjistí atomické typy, statistiky (min, max, počet unikátních hodnot) a n náhodných neprázdných vzorků každého sloupce, 2. fáze ho volitelně obohatí LLM nebo uživatel o popis datasetu a polí a sémantické typy; GOAL EXPLORER generuje cíl jako JSON s otázkou, vizualizací a zdůvodněním, přičemž požadavek na zdůvodnění podle autora vede k sémanticky smysluplnějším cílům. (s. 4, §3.1; s. 5, §3.1, §3.2, obr. 4)
- C3: VIS GENERATOR má knihovnu koster kódu pro jednotlivé jazyky a gramatiky (např. Matplotlib, GGPlot, Plotly, Altair, Seaborn, Bokeh) – spustitelný program s importy a prázdnou funkcí; LLM v režimu fill-in-the-middle doplní jen vymezenou část (<stub>) a vytvoří n kandidátů, které exekutor zpracuje, spustí (doporučen sandbox) a filtruje: zahodí nekompilující se kandidáty, nebo vybírá sebekonzistencí či podle odhadnuté pravděpodobnosti správnosti (poslední dva způsoby jsou výpočetně drahé a nevhodné pro reálný čas). (s. 5, §3.2.1, obr. 5; s. 5, pozn. 4)
- C4: Metrika VER = E/T · 100 je procento vygenerovaných vizualizací s chybou kompilace kódu; SEVQ je průměr skóre 1–10, která GPT-4 udělí vygenerovanému kódu v 6 dimenzích (přesnost kódu, transformace dat, splnění cíle, typ vizualizace, kódování dat, estetika). Na benchmarku 57 datasetů z vega-datasets (5 cílů a 1 vizualizace na cíl, temperature = 0, n = 1, jediný pokus) je VER = 3,5 %; v ablaci (GPT-3.5, n = 2280) je VER bez shrnutí 95,79 % (Matplotlib) a 99,30 % (Seaborn), se samotnými názvy polí 7,02 % a 9,47 %, se základním shrnutím 5,61 % a 3,51 % a s obohaceným 7,72 % a 3,51 %. (s. 6, §4.1.1, §4.1.2; s. 7, §4.2, §4.3, obr. 6; s. 12, příl. B)
- C5: Omezení podle autora: výkon závisí na tom, jak dobře zná LLM danou vizualizační gramatiku z trénovacích dat (u nástrojů typu Tableau či PowerBI může být omezený); LLM jsou výpočetně drahé; krok spouštění kódu je cenný pro ověření, ale vyžaduje sandbox a zvyšuje složitost nasazení – jako zmírnění navrhuje omezit rozsah programu nebo generovat jen vstupní parametry pro kompilátor gramatiky; systém přebírá problémy s interpretovatelností LLM a přestože nabízí mezivýstupy (vygenerovaný kód, specifikace) a dodatečná vysvětlení kódu, je podle autora potřeba další výzkum vysvětlování chování systému a akční zpětné vazby uživateli. (s. 8, §6)

## Vztah k mé práci


## Citovat pro


## Pozor
- Stránky v tvrzeních jsou stránky PDF (1–14); tištěné stránky ve sborníku jsou 113–126, tj. tištěná = PDF + 112 (např. s. 7 = 119).
- QC fulltextu: s. 11 a 14 (screenshoty UI a infografiky) jsou nahrazeny OCR textem; s. 12 je PAGE_WARN (tabulka 1 s prompty SEVQ a dvousloupcová sazba) – C4 cituje z ní jen větu, že SEVQ je průměr 6 skóre, před citací ověř v PDF.
- Čísla ablace v C4 jsou popisky sloupců obr. 6 (s. 7), ověřená proti vykreslené straně PDF; článek neuvádí, ke které konfiguraci (knihovna, typ shrnutí) se celková hodnota VER = 3,5 % vztahuje.
- Souhrnnou číselnou hodnotu SEVQ na benchmarku článek neuvádí; SEVQ ilustruje jen příkladem (obr. 10, koláčový graf → doporučený sloupcový).
- Podle pozn. 6 (s. 7) lze chybovost teoreticky stlačit k nule opakovaným použitím modulů sebehodnocení a opravy – autor to netestuje.
- Jde o demo článek (System Demonstrations); evaluace nemá uživatelskou studii ani srovnání s jinými systémy, tvrzení o efektivitě oproti state of the art (s. 7, §5) se opírá jen o galerii příkladů.
- Fulltext obsahuje také poznatky o prompt engineeringu (s. 12–13, příl. C.1): few-shot příklady v GOAL EXPLORERu omezují halucinovaná pole a fill-in-the-middle místo volného doplňování vede ke spustitelnému kódu – zatím mimo tvrzení.
