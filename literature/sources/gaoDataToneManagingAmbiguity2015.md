---
citekey: gaoDataToneManagingAmbiguity2015
title: "DataTone: Managing Ambiguity in Natural Language Interfaces for Data Visualization"
authors: Gao, Tong; Dontcheva, Mira; Adar, Eytan; Liu, Zhicheng; Karahalios, Karrie G.
year: 2015
venue: "Proceedings of the 28th Annual ACM Symposium on User Interface Software & Technology (UIST '15), pp. 489–500"
kind: conference
status: candidate   # confirmed | candidate | rejected
verified: false     # true = tvrzení ověřená proti PDF mnou
precteno: ne         # ne | abstrakt | uvod-zaver | prolet | cele – jak daleko jsem paper četl (mění jen já)
chapters: []
concepts:
  - nl-to-visualization
  - ambiguity-resolution
  - grammar-of-graphics
  - text-to-sql
  - conversational-olap
  - usability-evaluation
uroven: 2
---

PDF: [otevřít v Zoteru](zotero://open-pdf/library/items/XSSGHN4S)

## TL;DR
DataTone převádí dotaz v přirozeném jazyce na vizualizaci přes dvě mezivrstvy – datovou specifikaci (DSP, z ní SQL) a vizuální specifikaci (VSP) – a v každém kroku si nejednoznačnost výslovně uchovává jako „prostor nejednoznačnosti“ místo toho, aby ji hned odstranil. Systém volby nejdřív seřadí heuristikami a nejlépe hodnocenou vizualizaci ukáže, uživatel pak rozhodnutí opraví ve widgetech nejednoznačnosti; opravy se ukládají jako měkká omezení pro další dotazy. Ve srovnávací studii s IBM Watson Analytics (16 účastníků) zvládli účastníci s DataTone víc úloh a 14 z 16 ho preferovalo.

## Klíčová tvrzení
- C1: Analyzátor dotazu převádí přirozený jazyk na datovou specifikaci (DSP: atributy, hodnoty, filtry, agregace, řazení, míry a dimenze; pro každou DSP se generuje jeden SQL dotaz) a z ní na vizuální specifikaci (VSP) podle gramatiky grafiky; v každém kroku překladu se nejednoznačnost výslovně zachytí a více interpretací zůstává zachováno jako „ambiguity space“, systém vizualizace seřadí a uživateli vrátí nejvýše hodnocenou. (s. 1, §Introduction; s. 2, §Introduction; s. 4, §DataTone System; s. 5, §Data specification; s. 6, §Database query generation; s. 7, §Visual specification)
- C2: Autoři popisují šest zdrojů nejednoznačnosti (rozpoznání atributů a hodnot; filtry, řazení a agregace; volba dimenzí a měr; volba šablony vizualizace; facety pro small multiples; kódování barvou) a každý se před ukázáním uživateli co nejvíc řeší algoritmicky, např. řazením podle podobnosti frází, přeřazením podle jednoznačných filtrů („unemployment under 5%“ připouští jen unemployment rate) nebo tím, že kategorický sloupec s poměrem unikátních hodnot k počtu řádků nad 0,7 se bere jako míra; nejednoznačnosti se násobí (tři atributy se dvěma možnými sloupci dávají osm a víc DSP). (s. 7, §Resolving ambiguities, obr. 4; s. 8, §Data ambiguities, §Ambiguities in design decisions; s. 9, Source 5, Source 6)
- C3: Místo instanciace všech VSP si DataTone ukládá rozhodovací body a ukazuje je jako dynamicky a „just-in-time“ generované výběrové widgety (rozbalovací nabídky, seznamy) – datové nejednoznačnosti pod polem dotazu, návrhové (typ grafu, dimenze, barva, facety) vlevo od vizualizace; po výběru uživatele se z rozhraní odstraní nejednoznačnosti, které už nejsou možné. (s. 2, §Introduction; s. 9, §Ambiguity widgets)
- C4: Opravy rozhodnutí systému se ukládají jako měkká omezení ovlivňující další vizualizace (po změně typu grafu na stacked bar chart vrátí další dotaz na tržby v čase opět stacked bar chart); systém uchovává zásobník explicitních akcí i implicitních (neměnit rozhodnutí = souhlas) a skóre akce počítá jako výchozí skóre plus součet M·Recency přes n minulých výskytů nejednoznačnosti (M = 0,5); navíc podporuje navazující dotazy (např. jen „sort“) jako rozšíření předchozího dotazu. (s. 2, §Introduction; s. 9, §Past preferences and sessions)
- C5: Srovnávací studie s IBM Watson Analytics (16 účastníků, 3 datové sady, „Jeopardy evaluation“ – účastník dostane fakt a má vytvořit vizualizaci, která ho dokládá; latinský čtverec): s DataTone účastníci zkusili víc faktů (5,56 vs. 2,38, p < 0,01) a víc jich správně splnili (5,43 vs. 2,00, p < 0,01), počet dotazů na fakt se významně nelišil; datové widgety použili v průměru 6×, vizualizační 7×, jen jeden uživatel žádný; 14 z 16 preferovalo DataTone a podle autorů dostupnost opravného rozhraní snížila jejich obavu z nutnosti psát syntakticky správné dotazy. (s. 2, §Introduction; s. 10, §Methodology, §Protocol, §Results; s. 11, §Results, obr. 5)

## Vztah k mé práci


## Citovat pro


## Pozor
- Stránky v tvrzeních jsou stránky PDF (1–12); tištěné stránky ve sborníku jsou 489–500, tj. tištěná = PDF + 488 (např. s. 9 = 497).
- QC fulltextu: žádná strana nenahrazena OCR; s. 3 je PAGE_WARN (obr. 1 a dva sloupce) – tvrzení z ní nejsou citována. Vzorec skóre v C4 je ve fulltextu rozbitý (s. 9), ověřen proti vykreslené straně PDF: Score(action) = DefaultScore(action) + Σ_{i=1}^{n} M · Recency_i(action).
- Systém není založen na LLM: používá n-gramy, lexikon, WordNet, Stanford parser a ručně psané vzory; prahy (τ = 0,8 pro podobnost, 0,7 pro poměr unikátních hodnot, M = 0,5) autoři nastavili kvalitativně/experimentálně.
- Studie je malá (16 účastníků) a srovnává celé systémy holisticky, ne jednotlivé komponenty; autoři sami uvádějí, že Watson je mnohem vyladěnější a přímé srovnání je obtížné (s. 9–10).
- Omezení podle autorů (s. 11, §Discussion and future work) nejsou v tvrzeních: heuristiky ladění experimentálně, nemodeluje se kontext interakce (filtry z výběru v grafu nepřetrvají za další dotaz), jen jedna tabulka, hlasový vstup nebyl hodnocen.
