# Rozhodnutí

Stručný log rozhodnutí. Data jsou popsaná v [data.md](data.md).

## 2026-10-05

1. **Data: jádro tvoří IoT senzory z úlů (BeeObserver, Německo).** Zadání chce OLAP nad časovými řadami z chytrých zařízení. US Bee OLAP (USDA statistiky) odpadá, protože to nejsou IoT data a srovnatelná US senzorová data nejsou veřejně dostupná. Vedoucí souhlasí.
2. **Rozsah dat se nezužuje** (doporučení vedoucího). Ke kontextu patří počasí, fenologie, vegetace, plodiny a makro data, každé jako samostatný fakt. Metodiku slučování (grainy, constellation, neaditivní metriky) přebíráme z US návodu.
3. **Přínos práce: LLM jako orchestrátor analýzy.**
   - Anomálie detekuje deterministický algoritmus.
   - LLM vybírá, co zkoumat, plánuje drill-down, hledá souvislosti v jiných faktech a vysvětluje.
   - Semantic layer zaručuje, že čísla jsou spočítaná správně.
   - Každé tvrzení v odpovědi má provenance (dotaz, který ho podložil).
4. **Proaktivita:** anomálie hlásí systém sám. Hledá kontextově, tedy pod aktuálním řezem a vedle něj, a hlásí nejvýš 1–2 upozornění na odpověď, seřazená podle zajímavosti a relevance k otázce.
5. **Vysvětlení má dvě části:**
   - *kde*: rozpad změny přes dimenze ve stylu DIFF,
   - *proč*: souvislosti v jiných faktech přes sdílené dimenze. Kandidáty vybere semantic layer, hypotézy LLM, ověří je statistika (včetně zpoždění).
   - Formulace „souvisí s“, ne „způsobilo“.
6. **UI stack zatím nerozhodnutý.** Nejdřív vznikne API hranice (FastAPI) kolem agenta. Chainlit nad ní poběží dál a stack se vybere později.
7. **Literární kotvy (vault):**
   - Sarawagi 1998: proaktivní výjimky,
   - Sarawagi 1999: DIFF,
   - Vassiliadis 2019: intentional analytics, subjektivní zajímavost,
   - Francia 2024: operátor explain.

**Otevřené:**
- volba UI stacku,
- MSPB jako ground truth pro evaluaci anomálií,
- nový dataset pack, nebo rozšíření `senger`.

## 2026-10-07 – ověření dat před packem `multi-senger`

1. **Časy BeeObserveru jsou v UTC** (naivní timestamp, bez letního času).
   - Denní minimum `t_o` v červnu je v 03:30, ERA5 `t2m` (UTC) v 03:00, kolem východu slunce.
   - Zpoždění mezi `t_o` a ERA5 je v létě i v zimě stejné (±0,35 h), takže posun o hodinu kvůli letnímu času tam není.
   - Počasí z Open-Meteo (UTC) se dá spojit přímo.
2. **Chyba v den jarní změny času** (29. 3. 2020, 28. 3. 2021, 27. 3. 2022):
   - Minuty 02:00–02:59 mají v datech časovou značku 01:xx, takže vzniklo 3 440 duplicitních dvojic (klíč, čas).
   - Druhý blok podle pořadového sloupce `X` je ve skutečnosti 02:xx.
   - Hodinová data `senger` tu chybu přebírají: hodina 01 je průměr ze 120 minut a hodina 02 chybí.
   - **Opraveno** v `datasets/multi-senger/build.sql`, sekce 1a. Raw CSV zůstávají beze změny.
     - Řádek z hodiny 01 v den změny se posune o +1 h, pokud mu podle `X` předchází řádek se stejnou nebo pozdější minutou (čas se vrátil zpět).
     - Posunuto je 3 490 řádků: 3 440 duplicit a 50 minut, jejichž protějšek v prvním bloku chybí. Hlídací dotaz 1b shodí build, kdyby nějaká duplicita zbyla.
   - Hodinová data se proto počítají z opravených minut.
3. **Hodinová data = průměr minut**, i pro `weight_delta`, tedy průměr na minutu, ne změna za hodinu.
   - Agregace minut na hodiny dává totéž co `senger` (638 412 hodin, rozdíl < 1e-5).
   - 15,6 % hodin má méně než 60 minut a 4,2 % méně než 30. Do faktu přidat `n_minutes`.
   - Některé sloupce jsou v jednom CSV celé `NA`, proto je třeba explicitní převod na `DOUBLE`.
4. **Lokace jsou zaokrouhlené na 0,1°** (asi 5–7 km).
   - Každý klíč má jedinou lokaci, shodnou s `locations.csv`. Je 34 buněk.
   - 27 z 34 buněk leží do 7 km od hranice okresu.
   - U 7 buněk spadne bod do jiného okresu, než který pokrývá většinu čtverce zaokrouhlení (např. 48.9_8.3: bod je v okrese Karlsruhe, ale 62 % plochy připadá na Rastatt).
   - Buňka 49.2_6.9 leží bodem ve Francii a 35 % jejího čtverce připadá na Regionalverband Saarbrücken.
   - **Rozhodnutí:** místo jednoho okresu na buňku použít bridge tabulku buňka × okres s váhou podle podílu plochy (čtverec ±0,05°, předpoklad zaokrouhlení na nejbližší hodnotu, ve VG250 v EPSG:25832).
   - Spolková země: u 5 buněk čtverec zasahuje do dvou zemí (Hamburg, Bremen, Berlin).
5. **VG250 a Regionalstatistik:**
   - VG250 má 400 okresů (`vg250_krs`, `GF=4`).
   - CSV mají 472 pětimístných kódů:
     - 73 z nich jsou zaniklé okresy s prázdnými řádky,
     - Eisenach (16056) má data, ale od roku 2021 je součástí 16063,
     - Berlin a Hamburg mají jen dvoumístný kód (`11`, `02`), který je třeba mapovat na `11000` a `02000`.
   - Značky: `-` = nic (0), `.` = neznámé nebo utajené, `/` = nespolehlivé. Poslední dvě převést na NULL a zachovat příznak.
   - Plochy jsou podle sídla podniku (Betriebssitzprinzip). Výnosy v Porýní-Falci mají krajská města započtená do okolních okresů. Pro Berlin, Bremen a Hamburg výnosy nejsou.
   - Pokrytí řepky v okolí úlů (podle váhy plochy):
     - plocha 2020: úplné u 17 z 34 buněk, žádné u 5,
     - výnos 2020: úplné u 14 z 34, žádné u 9.

## 2026-10-07 – pack `multi-senger` postavený

6. **Minutová data jsou tabulka přímo v DuckDB** (`fact_hive_minute`), ne Parquet s view.
   - Relativní cesta ve view se vyhodnocuje vůči složce, ze které se program spouští, a ta se u buildu a aplikace liší.
   - Databáze má 0,94 GB. Kdyby to vadilo, minuty se přesunou do Parquetu a cestu nastaví aplikace při startu.
7. **Přiřazení buňky k okresům přes bridge tabulku s váhami** (`bridge_cell_district`).
   - `dim_cell` a `dim_colony` nesou hlavní okres a spolkovou zemi podle největšího podílu.
   - Kontext plodin pro lokalitu je předpočítaný a vážený v `agg_cell_crop`, takže LLM nemusí psát vážené dotazy.
8. **Fenologie:** pozorování s QB 1, 2 a 3 (bez námitky, opraveno, námitka zamítnuta). Hodnotu pro buňku dává medián přes stanice do 25 km.
   - Pokrytí v letech 2019–2022: pampeliška, akát a lípa u všech 34 buněk, řepka u 30–31.
9. **Eurostat `ef_lsk_bees` se nepoužívá:** z období dat má jen rok 2020 a FAOSTAT pokrývá totéž ročně.
10. **Zimní ztráty** jsou v buildu zapsané ručně (`fact_winter_loss`). U každého čísla je `citekey` a `evidence` (claim nebo strana). Primární míra je `loss_pct_pooled` (ztracená / zazimovaná včelstva, jako u COLOSS).
11. **Změny v kódu aplikace:**
    - Validátor povoluje `corr` u všech měr, stejně jako `count`: korelace dvou řad nic neagreguje nesprávně.
    - Prompt vypisuje spojení faktů přes sdílenou dimenzi i s podmínkou `ON`.
12. **Národní data jsou napojená přes zmenšené dimenze** `dim_country`, `dim_year` a `dim_bee_winter` (shrunken rollup dimension).
    - `dim_time` má jeden řádek na hodinu, takže fakty na grainu rok nebo zima se na něj nesmí napojit přímo. `dim_time` se na nové dimenze jen roluje nahoru (`year`, `bee_winter`).
    - Plodiny, fenologie a národní fakty mají `year` → `dim_year` a `bee_winter` → `dim_bee_winter`.
    - Schéma je v `docs/multi-senger_schema.puml`, povolená spojení faktů v `docs/multi-senger_joins.puml` (obojí vykreslené jako `.svg` a `.png`).
13. **`dim_date` pro denní grain.** Každý fakt se teď napojuje na časovou dimenzi svého grainu (pravidlo R7):

    | Fakty | Časová dimenze |
    |---|---|
    | hodinové | `dim_time` |
    | denní (`agg_colony_daily`, `agg_weather_daily`, `fact_vegetation`) a data událostí | `dim_date` |
    | roční | `dim_year` |
    | zimní | `dim_bee_winter` |

    - Hierarchie: `dim_time` → `dim_date` → `dim_year` a `dim_bee_winter`.
    - Odpadla vazba 1:N mezi denními fakty a hodinovým `dim_time`, kde hrozil fan trap.

## 2026-10-30 – jak LLM používá OLAP engine

1. **LLM nepíše SQL ani Ibis.** Pro dotazy nad kostkou vyplní strukturovaný `CubeQuery` (engage) nebo volání operátoru nad aktuálním dotazem session (navigate). Ibis je jen uvnitř `engine/compiler.py` (balíček `ibis-framework[duckdb]`, ne `ibis`).
   - Model nevolí tabulky ani joiny, jen míru, agregaci, úrovně a hodnoty. Ty jsou ve schématu nástroje jako enum vygenerovaný z YAML, takže s constrained decoding neexistující entitu nevygeneruje.
   - `check_query` vrací konkrétní `Issue.message`, kterou model dostane jako zpětnou vazbu na opravu.
   - Výchozím bodem je dnešní `Filters`, který je skoro `CubeQuery`.
2. **Hybridní graf** (`docs/proposed_graph_engine.dot`, vykreslený jako `.svg` a `.png`):
   - Hlavní odpověď jde pevným pipeline: `classify_intent` → `build_query` / `apply_operator` → `check_query` → `run_query` → `update_session`.
   - Vyšetřování anomálií je omezená smyčka volání nástrojů `investigate ↔ engine_tools` (diff, explain_by_context, find_anomalies, compare, drill_down). Tady LLM orchestruje.
   - Odpověď vzniká z claimů: `build_claims` → `narrate` → `claim_check`. Číslo, které neodpovídá žádnému claimu, je chyba.
   - Volné SQL s `semantic_validator` zůstává jako fallback při `PlanningError`.
3. **Kde modely selžou a jak to omezit:**
   - Rozlišení engage a navigate („a co v roce 2021?“ je slice, ne nový dotaz) usnadní kontext `session.current.describe()` v promptu a příklady.
   - Vícekrokové volání nástrojů je nejtěžší pro malé lokální modely a podpora tool-callingu se v Ollamě liší podle modelu. Model, který tool-calling neumí nebo opakovaně selže, smyčku `investigate` přeskočí a dostane deterministický `proactive_scan` + diff/relate. Odpověď je chudší, ale správná.
   - Kolem 5 nástrojů, každý se 2–4 parametry. Pevný rozpočet: max. 4 volání nástrojů a 2 opravy po `check_query`.
   - Příklady (`examples`) v YAML převést z SQL na volání enginu.
   - Formulaci hlídá `claim_check`. Podpora v literatuře: LLM s daty v promptu dávají kvantitativně chybné insighty, s čísly z provedeného kódu správná (`franciaVOOLModularInsightbased2025` C8, zatím candidate, neověřeno).
4. **Evaluace modelů** se stejnými nástroji a stejným rozpočtem pro všechny modely:
   - podíl platných volání,
   - počet oprav po `check_query`,
   - počet kroků v `investigate`,
   - přesnost určení engage a navigate,
   - čísla bez claimu.

   Baseline: cesta s volným SQL a validátorem. Měří, o kolik engine pomáhá, hlavně malým modelům.

**Otevřené:**
- velikost rozpočtu smyčky `investigate`,
- `ask_user` přes LangGraph `interrupt`, nebo konec turnu,
- specifikace grafu od LLM, nebo odvozená deterministicky z tvaru dotazu.

## 2026-11-13 – nezávislost na typu databáze

1. **Platforma nesmí být omezená na typ databáze, ve které jsou data.** Hlavní cesta zůstává SQL, ale musí jít dotazovat i jiné typy databází, hlavně databáze časových řad.
   - LLM dál nepíše dotazovací jazyk databáze. Vyplní `CubeQuery` a engine ho přeloží přes Ibis do dialektu backendu.
   - Výchozí backend je DuckDB (SQL). Další backendy se přidávají změnou dialektu nebo konektoru, ne změnou agenta.
2. **Ověřeno pro InfluxDB 3:**
   - InfluxDB 3 používá jako dotazovací engine Apache DataFusion, takže jeho SQL je dialekt DataFusion. Hotový Ibis backend pro InfluxDB neexistuje.
   - Postup: `ibis.to_sql(expr, dialect="datafusion")` a poslat SQL klientem `influxdb3-python`. Ibis 12 to přeloží (filtr, `GROUP BY`, `DATE_TRUNC`).
   - **ASOF join nefunguje.** Ibis ho pro DataFusion vygeneruje jako `ASOF LEFT JOIN`, ale DataFusion 55 ho odmítne (`ParserError: Expected: JOIN, found: LEFT`).
   - Funkce specifické pro InfluxDB (gap-filling `date_bin_gapfill`, `locf`, `interpolate`, selectory) v Ibisu nejsou. Řešení: builtin UDF v Ibisu, nebo kus SQL přes `.sql(...)`.
   - Verze DataFusion v InfluxDB se může lišit od té, na kterou cílí Ibis. Neobvyklé konstrukce je třeba otestovat.
   - InfluxQL Ibis negeneruje.
3. **Priorita podle vedoucího (13. 11.):**
   - V analýze uvést dvě možnosti: monolitická databázová vrstva, nebo vrstva, která odstíní sémantickou vrstvu od interního uložení (napsat, nebo převzít).
   - Návrh se dvěma databázemi (relační + nerelační) může zůstat, ale implementace se deprioritizuje. Nejdřív vysvětlení a myšlenkový postup agenta nad jednou databází (DuckDB).
   - Když jde jen o výměnu backendu v Ibisu, změna se má projevit jen v načítání dat a ve vrstvě, která Ibis používá.

**Otevřené:**
- jak engine pozná, co backend umí (ASOF join, ROLLUP, speciální funkce), a co udělá, když to neumí: náhradní SQL, výpočet v DuckDB, nebo chyba pro uživatele,
- kterou databázi časových řad použít (InfluxDB 3, TimescaleDB, nebo jen DuckDB) a co v ní bude: jen surová minutová data, nebo i kontext,
- jak se tvoří schéma tabulek pro Ibis u databáze bez Ibis backendu (ručně v sémantické vrstvě, nebo z `information_schema.columns`).

## 2026-11-13 – dotazy specifické pro časové řady a rozdělení dat

1. **LLM smí v krajním případě psát i dotaz pro konkrétní databázi.** Upřesňuje bod 1 předchozího záznamu („LLM nepíše dotazovací jazyk databáze“): platí pro hlavní cestu, ne absolutně. Žebříček eskalace, každý další stupeň jen když předchozí selže:
   1. `CubeQuery` (engage) nebo operátor nad session (navigate),
   2. operátor enginu pro časové řady (bod 2),
   3. volné SQL s `semantic_validator` (dnešní fallback),
   4. jednoduchý nativní výběr z databáze časových řad (míra, interval, tagy) a výpočet v enginu nebo DuckDB,
   5. volný nativní dotaz (`run_native_query`). Slabý model tento nástroj nedostane.
   - Nativní dotaz: token jen pro čtení, povinný časový rozsah, limit řádků a času; uložit jako provenance.
   - U InfluxDB 3 cílit na SQL (DataFusion), ne na InfluxQL nebo Flux.
2. **Operátory pro časové řady patří do enginu** (staví uživatel): převzorkování (`resample`), doplnění mezer (`gapfill`), zpoždění (`lag`), rychlost změny (`rate`), případně klouzavé okno. Engine je přeloží podle toho, co backend umí; co backend neumí, spočítá v DuckDB.
3. **Rozdělení dat mezi dvě databáze, pokud to nebude moc práce:** minutová data (`fact_hive_minute`, 36 mil. řádků; surová data 5–10 s nejsou stažena) v databázi časových řad, hodinové a hrubší agregáty a kontext v DuckDB.
   - Sémantická vrstva musí u každé tabulky uvést backend; engine podle toho směruje dotaz.
   - Spojení přes obě databáze: nejdřív agregace v databázi časových řad, pak spojení v DuckDB.
   - Priorita podle vedoucího zůstává: až po vysvětlení a myšlenkovém postupu agenta nad DuckDB.
4. **Evaluace:** jak často a na který stupeň žebříčku agent eskaluje, úspěšnost na každém stupni, podíl claimů z nativních dotazů.

**Otevřené:**
- míra důvěry claimů podle zdroje (engine / volné SQL / nativní dotaz): zobrazit v UI, nebo jen v provenance (návrh: v UI jako nenápadné označení, sedí to na hlavní myšlenku ověřitelnosti),
- jestli sqlglot umí dialekt DataFusion (ověřit),
- jak popsat databázi časových řad v sémantické vrstvě (measurement, tagy, fields → dimenze a míry).
- surová data BeeObserver (5–10 s, nestažená): kandidát pro databázi časových řad, kde by ukázala její přínos oproti DuckDB; rozhodnout po přidání InfluxDB (do té doby je práce v sekci Nepoužitá data nezmiňuje).

## 2026-11-14 – více operátorů v jednom tahu

1. **`apply_operator` přijme posloupnost 1–3 operátorů.** Složené zadání („a co v roce 2021 po okresech?“ = slice + drill-down) model vyplní jedním voláním nástroje se seznamem.
   - Engine je aplikuje postupně: `reduce(lambda q, op: op(q), ops, session.current)`; operátory jsou čisté funkce `CubeQuery -> CubeQuery`.
   - `check_query` kontroluje jen výsledný dotaz, mezikrok smí být neplatný.
   - Pořadí určí model; engine smí srovnat jen nezávislé kroky (filtry před změnou úrovní).
   - `OperatorError` nese index operátoru, který selhal, aby model opravil jen ten.
   - Session uloží jeden krok se seznamem operátorů: zpět i provenance po celých tazích.
   - Víc než 3 operátory -> engage (nový `CubeQuery` s aktuálním dotazem jako kontextem).
2. **Hranice vůči `investigate`:** posloupnost operátorů je jedno zadání o více částech; smyčka je pro postup, který předem neznáme.
3. **Evaluace:** přesnost navigace na úrovni celé posloupnosti (správné operátory i pořadí).

## 2026-11-15 – jabloň ve fenologii a oprava dne v roce

1. **Jabloň je v `multi-senger` jako dvě rostliny:** `apple (early ripening)` (DWD 311) a `apple (late ripening)` (DWD 313). Obecná řada jabloně (310) končí rokem 2016, takže pro roky úlů 2019–2022 nemá data.
   - Fáze 5 (začátek kvetení) má u ovoce stejný kód jako u ostatních druhů. Původní poznámka „ovoce má jiné kódy fází“ byla mylná.
   - Odrůdové řady se neslučují: grain stanice × rok × rostlina zůstává a model porovnává vždy jednu rostlinu. Raná odrůda kvete v mediánu o 3–5 dní dřív.
   - Pokrytí 2019–2022: obě řady u všech 34 buněk (136/136 buňka × rok do 25 km), ~760 a ~850 stanic za rok.
   - `scripts/fetch_multi_senger.py` stahuje oba soubory z `fruit/historical` (výjimka z pravidla skillu, se souhlasem uživatele); opraven i popis (Sommer-Linde = large-leaved lime).
2. **`bloom_doy` se počítá z data**, ne ze sloupce DWD `Jultag`, který vynechává 29. únor a v přestupných letech je po něm o 1 menší (všechny řádky 2016 a 2020).
   - Změnilo to `agg_cell_bloom.bloom_date` za rok 2020 o +1 den (na skutečné datum) a výsledek příkladu EX6: přírůstek po začátku kvetení řepky +0,371 kg/den (dříve +0,359), před ním −0,017 (dříve −0,016). Golden snapshot EX6 aktualizován se souhlasem uživatele.
3. **Nové kontroly v sekci 99:** grain `fact_bloom_phenology` a `agg_cell_bloom`, cizí klíč na `dim_plant`, každá rostlina má data, `bloom_date` odpovídá `bloom_doy`.

## 2026-11-21 – knihovna pro grafy v platformě

1. **Grafy v platformě: Vega-Lite (v Pythonu přes Altair).**
   - Specifikace grafu je JSON, který vzniká deterministicky v kódu z výsledku `CubeQuery`, ne od jazykového modelu. Je čitelná (pole na osách, agregace), takže ji lze ukázat v provenance a ověřit ve vyhodnocení.
   - Výběry (`params`) vrací hodnoty dimenzí; z nich se sestaví navazující operátor nad aktuálním dotazem (interakce s grafem převedená na dotaz v kostce).
   - Typ grafu vybírá pravidlo podle typu dimenze a míry (čas -> čára, kategorie -> sloupce, srovnání s kontextem -> small multiples místo dvou os Y); opora Cleveland a McGill 1984, Munzner 2014, Isenberg 2011 (seznam 115, 116, 118).
2. **Zobrazení v Chainlitu:** vlastní element (custom JSX) s vega-embed; výběr pošle zpět do Pythonu jako akci.
3. **Plotly (už v závislostech) jen jako záloha**, kdyby vlastní element nešel udělat: `cl.Plotly` funguje hned, ale kliknutí zpět do Pythonu jde špatně (neověřeno v kódu).
4. **Obrázky do textu práce:** grafy z dat matplotlib -> PDF (vektor), diagramy PlantUML / Graphviz, snímky platformy jako PNG.
5. Literatura: Satyanarayan et al. 2017 (Vega-Lite) přidán do `literature/seznam.md` jako položka 122.

**Otevřené:** ověřit, že custom element v použité verzi Chainlitu umí poslat akci zpět (`callAction`).

## 2026-11-22 – návrh ablačního vyhodnocení postupu agenta

Návrh, zatím neimplementováno. Otázka: pomáhá postup brainstorm -> OLAP -> refine -> OLAP nebo test k lepším výsledkům?

1. **Varianty** (stejné otázky, model, nástroje; liší se o jeden krok):
   - A: OLAP -> odpověď (základ),
   - B: volná smyčka se stejným rozpočtem dotazů jako E (kontrola: odděluje přínos struktury od přínosu většího počtu dotazů),
   - C: brainstorm -> OLAP -> odpověď,
   - D: C + refine -> OLAP,
   - E: D + test.
2. **Otázky se známou odpovědí** (současných 17 případů v `eval.yaml` kontroluje jen záměr dotazu):
   - vložené anomálie v kopii databáze (hlavní zdroj, známé místo i příčina, automatické hodnocení),
   - reálné události z `fact_event` (25 rojení, 8 úhynů, 165 medobraní); záznamy jsou neúplné, takže jen recall, ne falešné nálezy,
   - 10–15 otevřených otázek se seznamem očekávaných zjištění sepsaným před spuštěním.
3. **Metriky:** míra halucinací (nepodložená tvrzení na větu, čísla automaticky proti provenance), pokrytí očekávaných zjištění, nalezení příčiny mezi prvními *k* vysvětleními, vliv testu (opravené chyby / pokažené správné odpovědi), cena (dotazy, tokeny, čas).
4. **Platnost:**
   - otázky rozdělit na vývojové a testovací, prompty ladit jen na vývojových,
   - aspoň 30–40 testovacích otázek, každá 3–5×,
   - párové testy: Wilcoxon pro míry, McNemar pro nalezeno/nenalezeno, Holmova korekce,
   - ruční hodnocení naslepo vůči variantě.
5. **Očekávání:** čísla počítá engine, takže numerické halucinace budou nízké nejspíš ve všech variantách. Hlavní hypotézu stavět na pokrytí a nalezení příčiny.
6. **Vztah k literatuře:** ChartInsighter porovnává celý postup se samotným GPT-4 (míra halucinací 0,14 proti 0,48, C7). Hledáním v plném textu (`ablation`, `without the`, `w/o`) se ablace po krocích nenašla; ověřit při čtení článku.

**Otevřené:** jak varianty namapovat na graf agenta (`investigate`), velikost rozpočtu dotazů, realistický způsob vkládání anomálií, kolik modelů experiment pokryje.

## 2026-12-01 – rozhodnutí pro kapitolu Návrh

Uzavírá otevřené body ze záznamů 2026-11-13 (dva záznamy), 2026-11-21 a z poznámek v kapitole Návrh.

1. **Databáze časových řad: InfluxDB 3.**
   - Minutová data (`fact_hive_minute`, 36 mil. řádků) v InfluxDB 3, hodinové a hrubší agregáty, dimenze a kontext v DuckDB.
   - Důvody: nerelační databáze časových řad vedle relační DuckDB (zadání, vedoucí), BeeObserver sám ukládal do InfluxDB (Senger 2024 C3), úspora místa proti PostgreSQL (John C3: 69 vs. 787 MB).
   - TimescaleDB zamítnuto: je to rozšíření relační databáze (PostgreSQL), takže by nevznikla dvojice relační + nerelační.
   - Priorita beze změny: implementace až po agentovi nad DuckDB.
2. **Když backend operaci neumí, engine ji dopočítá v DuckDB.**
   - Každý backend má v kódu tabulku schopností (např. ASOF join, ROLLUP, doplnění mezer, selektory).
   - Engine před překladem zkontroluje, zda backend potřebné operace umí. Pokud ne, vytáhne z backendu jen filtrovaný a agregovaný výběr a zbytek spočítá v DuckDB.
   - Provenance uvádí, která část dotazu běžela ve kterém backendu.
3. **Schéma tabulek pro Ibis u InfluxDB 3 se načte z `information_schema.columns`.** Sémantická vrstva u tabulky uvádí jen backend, typy sloupců se nepíší dvakrát.
4. **UI: Chainlit připojený do FastAPI aplikace** (jeden proces). API zůstává pro evaluační skripty a další klienty; graf jako vlastní element s Vega-Lite (viz 2026-11-21).
5. **Rozpočet smyčky vyšetřování: 6 volání nástrojů a 2 opravy.** Konfigurační parametr, stejný pro všechny modely; výslednou hodnotu určí měření (ablační vyhodnocení používá stejný rozpočet pro varianty B–E).
6. **Míra ověření tvrzení se zobrazí v UI nenápadným označením** (ikona nebo barva podle zdroje: engine / volné SQL / nativní dotaz); detail dotazu v provenance po rozkliknutí.
7. **Doptání uživatele ve třech úrovních podle typu nejednoznačnosti** (upraveno týž den po rešerši; vzor COOL, Francia et al. 2022 C5):
   - **Implicitně:** existuje jediné možné řešení (ze sémantické vrstvy nebo z předchozího dotazu session), agent ho použije bez ptaní.
   - **Neblokující doptání:** existuje rozumná výchozí hodnota (např. časový rozsah, varianta míry, granularita podle délky období). Agent pokračuje, předpoklad uvede v odpovědi i v provenance a nabídne alternativy jako tlačítka (`cl.Action` -> operátor nad session). Vzor DataTone (Gao et al. 2015): volba systému viditelná u grafu, oprava uživatele jako omezení pro další dotazy.
   - **Blokující doptání: přerušení grafu (LangGraph `interrupt`).** Bez odpovědi nelze sestavit správný dotaz: chybí povinná část bez výchozí hodnoty, název odpovídá více členům, pojem odpovídá více mírám s různým významem, agregace by porušila sumarizovatelnost. Graf se zastaví a po odpovědi pokračuje ze stejného místa (`Command(resume=...)`); checkpointer už v `graph.py` je (`InMemorySaver`).
   - **O úrovni rozhoduje typ chyby z validace enginu, ne jazykový model.** Opakovatelné a férové pro srovnání modelů; model jen formuluje otázku. Opora: modely nejednoznačnost samy špatně rozpoznávají (AMBROSIA, Saparina & Lapata 2024) a samy se skoro nedoptávají (CLAM, Kuhn et al. 2023); dialog jen u klíčových nejistot kvůli ceně vyrušení (Horvitz 1999).
   - **Nový dotaz místo odpovědi na doptání:** uzel po obnovení ověří, zda odpověď nejednoznačnost řeší; pokud ne, přerušení zahodí a zprávu zpracuje jako nový tah.
   - **Dopad na kontrakt:** výchozí hodnoty v sémantické vrstvě (časový rozsah, výchozí varianta míry) = změna `schema.py` a testů (kód uživatele). Odhad implementace celkem 3–4 dny.
   - **Evaluace:** podíl blokujících doptání, kolikrát byl předpoklad správný a kolikrát ho uživatel opravil (COOL C7: 79 % nejednoznačností vyřešeno automaticky správně).
   - Literatura: Horvitz 1999 a DataTone přidány do `literature/seznam.md` (125, 126); Setlur et al. 2019, CLAM, Zhang & Choi 2025, AMBROSIA jen zmíněny, ve vaultu nejsou.
8. **Specifikace grafu:** potvrzeno rozhodnutí 2026-11-21, vzniká deterministicky z výsledku dotazu, ne od jazykového modelu.

**Otevřené:** jestli sqlglot umí dialekt DataFusion (ověřit); jak popsat InfluxDB 3 v sémantické vrstvě (measurement, tagy, fields → dimenze a míry); výčet typů nejednoznačností a jejich přiřazení k úrovni (v enginu).

## 2026-12-03 – výběr jazykových modelů a rozsah vyhodnocení

1. **12 modelů, 6 lokálních a 6 cloudových, v obou skupinách od slabších po silnější** (tabulky v sekci 5.6 práce, `sec:analyza-modelu`). Údaje staženy 3. 12. 2026 z knihovny Ollama, Hugging Face API a OpenRouter API (`/api/v1/models`).
   - Lokální (upraveno týž den podle Artificial Analysis Intelligence Index a podle hardwaru): modely poběží na fakultním clusteru https://pcknot9.fit.vut.cz/kntop/ (uzly s RTX 4090 / 3090 / A5000 24 GB, jedna RTX 5090 32 GB na pcknot18, dvojice 2× 24 GB na athena20–22). Vybrány jen modely, které se vejdou do jedné karty s 24 GB; index ~2–20:
     Nemotron 3 Nano 4B (1,8), LFM3 1.7B (6,0), Qwen3.8 27B vypnuté uvažování (10,0), Qwen3.8 27B low (15,7), Inkling 2 Mini 26B-A5B (20,1), Qwen3.8 27B xhigh (20,1).
     Qwen3.8 27B třikrát se stejnými vahami → přímé měření přínosu uvažování; Inkling 2 Mini vs. Qwen3.8 xhigh při stejném indexu → vliv rodiny.
     Vypadly Nemotron 3.5 Super (80 GB) a Qwen3.8-Flash-Next (105 GB; NVFP4 jen Blackwell) – nevejdou se ani do 2× 24 GB; s přesunem do RAM (athena22, 1,48 TB) by šly, ale řádově pomaleji.
     Původní výběr podle velikosti (Llama 3.2 3B, Qwen3 8B, Gemma 4 12B, gpt-oss 20B/120B) nahrazen: velikost o síle moc neříká (gpt-oss-120b má index 3,8, Gemma 4 31B 4,4).
     Prakticky: všechny lokální konfigurace pouštět na stejném typu karty (např. RTX 4090) kvůli srovnatelné latenci; uzly mají různé verze Ollamy (0.21 vs 0.40.x), nové modely nejspíš vyžadují novou – ověřit; na pcknot18 (5090) Ollama není; cluster je sdílený (athena21 obsazená cizím vLLM) – naplánovat okno.
   - Cloudové (upraveno týž den, výběr podle dostupnosti v OpenRouteru a Artificial Analysis Intelligence Index, https://artificialanalysis.ai/leaderboards/models, 3. 12. 2026; skóre rovnoměrně ~10–60, různí výrobci; všechny `tools` + `structured_outputs`):
     Gemini 3.5 Flash-Lite (11,7; 0,30 / 2,50 USD), GPT-6 Luna high (21,5; 0,10 / 0,50), DeepSeek V4.1 Flash 1017 max (32,4; 0,02 / 0,20), Qwen4 Max (42,8; 1,43 / 4,28), Claude Sonnet 5.5 max (54,7; 2 / 10), Gemini 4 Neon xhigh (61,5; 3 / 15).
   - **Úroveň uvažování** je součást konfigurace: index platí jen pro uvedenou úroveň, ve vyhodnocení použít stejnou. Vyšší úroveň = víc výstupních tokenů = vyšší cena (odhad ceny přepočítat).
   - Původní výběr (Haiku 5.5, Gemini 3.8 Flash, Opus 5.5 místo Astry) nahrazen; GPT-6.2 Astra i Claude Opus 5.5 vypadly – Gemini 4 Neon má vyšší index za nižší cenu.
   - Srovnání uvnitř rodiny: Qwen3.8 27B se třemi úrovněmi uvažování (lokální), Gemini 3.5 Flash-Lite / Gemini 4 Neon (cloud).
   - Pořadí podle síly je předpoklad (velikost, cena); skutečné pořadí určí vyhodnocení.
   - Výchozí modely v `src/diplomka/config.py` (`qwen2.5:14b`, `claude-haiku-4-5`, `openai/gpt-4o-mini`) zatím odpovídají starému stavu; přepnout podle tohoto seznamu.
2. **Rozsah vyhodnocení podle ceny:**
   - srovnání modelů: všech 12, jen plná varianta postupu agenta (např. 40 testovacích otázek × 3 opakování),
   - ablační vyhodnocení postupu (varianty A–E, záznam 2026-11-22): jen 3–4 modely (slabý lokální, silný lokální, střední cloudový, případně horní cloudový).
   - Úspory u cloudových modelů: dávkové endpointy OpenRouteru (`:batch`, poloviční cena) a cache promptu pro stálou část (systémový prompt, výřez sémantické vrstvy).
   - Hrubý odhad (před změnou výběru): celé cloudové srovnání 30–60 USD; horní model jen ve srovnání ~10–15 USD. Pro Gemini 4 Neon (3 / 15 USD) a vysoké úrovně uvažování přepočítat podle naměřených tokenů. Předpoklad ~20 tis. tokenů vstupu a ~2 tis. výstupu na běh – ověřit měřením na prvních bězích.
3. **Fixace poskytovatele v OpenRouteru:** jeden model může běžet u různých poskytovatelů s jinou kvantizací, kontextem a podporou nástrojů (např. DeepSeek V4.1 Flash má desítky endpointů). Pro opakovatelnost u každého modelu zafixovat poskytovatele, vypnout přepínání na záložní a poskytovatele logovat u každého požadavku; v práci uvést. Názvy parametrů API ověřit v dokumentaci OpenRouteru.
4. **Router `openrouter/auto` jen jako volitelná 13. konfigurace**, ne v hlavním srovnání:
   - vybírá model u každého požadavku zvlášť (v jednom běhu agenta může odpovídat více modelů), pravidla se v čase mění, cena je nepředvídatelná → nelze přiřadit výsledek modelu ani zopakovat běh,
   - pokud se použije: jen ve srovnání, ne v ablaci; u každého požadavku logovat skutečně použitý model; otázka „dosáhne router kvality horních modelů za nižší cenu?“; v textu uvést jako omezení,
   - jinak zmínit v Návrhu nebo budoucí práci jako možnost úspory nákladů v provozu.

**Otevřené:** citace zdrojů typu nástroj pro tabulky modelů (stránky modelů, katalogy, Artificial Analysis) do Zotera; konkrétní počet testovacích otázek a opakování; které 3–4 modely půjdou do ablace.

## 2026-12-03 – nástroje na obrázky do práce

Upřesňuje bod 4 záznamu 2026-11-21 („diagramy PlantUML / Graphviz“).

1. **Architektura a schémata s pevným rozložením: TikZ** – zdroj `thesis/figures-src/<název>.tex` (třída `standalone`, Latin Modern 11 pt, šířka do 15,2 cm = `\textwidth` práce), výstup se kopíruje do `thesis/obrazky-figures/<název>.pdf`. Písmo i velikost textu odpovídají textu práce (rada z přednášky 10. 3. 2026), výstup je vektorový bez bílých okrajů.
2. **Grafy toků a stavů (např. graf agenta v LangGraphu): Graphviz** – rozložení počítá sám, na takové grafy se hodí.
3. **Grafy z dat: matplotlib → PDF** (beze změny, např. `figures-src/zaokrouhlene_souradnice.py`).
4. **Ověřeno srovnáním na diagramu architektury (obrázek v sekci 6.1):** Graphviz skládal vrstvy do „schodů“ (~40 cm šířky, po zmenšení nečitelné), pořadí kroků se nepodařilo udržet ani neviditelnými hranami a pevnými řadami a Latin Modern z TeX Live přes Pango nenačetl (náhradní Liberation). TikZ verze: vrstvy pod sebou, 14,4 cm, stejné písmo jako práce. Nevýhoda TikZ: úpravy ručně v souřadnicích.
5. V `thesis/.gitignore` jsou výstupy překladu LaTeXu (i ve `figures-src/`) a PDF ze `figures-src/` – do gitu jde jen zdroj a hotový obrázek v `obrazky-figures/`.


## 2026-12-08 – graf agenta v4 a grafy v odpovědi

Upřesňuje záznamy 2026-11-21 (knihovna pro grafy) a 2026-12-01 (body 7 a 8). Graf agenta: `docs/proposed_graph_v4.dot`.

1. **`docs/proposed_graph_v4.dot` je výchozí návrh agenta.** Obrázky do práce (`thesis/figures-src/agent-*.tex`) a text sekce Návrh agenta z něj vycházejí. Smí zjednodušovat, ale nepřidávají kroky, které v4 nemá. Změna návrhu nejdřív ve v4.
2. **Model vyplňuje dotaz v samostatném kroku `fill_query`.** Podle záměru vyplní strukturovaný dotaz, nebo zvolí 1–3 operátory, a to schématem s výčty ze sémantické vrstvy. `build_query` / `apply_operator` (engine) z výstupu sestaví dotaz. Opravy po kontrole dotazu i po chybě operátoru se vracejí do `fill_query`.
3. **Hledání hodnot filtrů patří do kontroly dotazu.** Hodnota mimo doménu se vyhledá sémanticky (embeddingy a synonyma z glosáře). Jedna jasná shoda se doplní implicitně, víc kandidátů je nejednoznačnost, žádná shoda vede k blokujícímu doptání. Samostatná cesta `complex_query` → `embedding_lookup` → `improve_prompt` odpadá.
4. **Eskalace začíná i chybou „nelze vyjádřit strukturovaným dotazem“** po vyčerpání oprav, nejen chybou plánu (`PlanningError`).
5. **Akce v rozhraní jdou bez modelu.** Klik v grafu, návrh, volba alternativy a vysvětlení upozornění vedou rovnou na operátor nebo krok grafu. Krok z historie nastaví aktuální krok relace.
6. **Upozornění se v odpovědi oznámí zvlášť od odpovědi.** Vysvětlení (smyčka vyšetřování) se spustí samo jen u záměru vysvětlení, jinak až na klik „vysvětlit“ (text 6.4: „nabídne vysvětlení“; VOOL: další insighty na vyžádání).
7. **Kontrola čísel v odpovědi:** nejvýš 3 opravy formulace, potom se vypustí věty s čísly, která neodpovídají žádnému tvrzení.
8. **Grafy v odpovědi** (mění 2026-11-21 „specifikace grafu vzniká deterministicky, ne od LLM“):
   - čísla v grafu jsou vždy z výsledku dotazu, data do specifikace vkládá kód, statistiky (kvantily, regrese, očekávaný rozsah) počítá engine, ne transformace grafu;
   - výchozí graf je šablona v kódu podle druhu analýzy (operátor nebo nástroj enginu), jinak podle typu dimenze a míry;
   - model smí napsat omezenou podmnožinu Vega-Lite (značka, kódování s poli a typy z výsledku a sémantické vrstvy, skládání, škála, titulek), a to jen při požadavku uživatele na graf, nebo když šablona chybí;
   - validátor: vynucená pravidla (schéma, pole, typy, žádné výpočetní transformace, zakázané typy dvě osy Y a koláč → povolená náhrada) a doporučení (sloupce od nuly, čas na ose x, nejvýš ~7 barev, rozdíl dvou řad zvlášť); nejvýš 2 opravy, pak šablona;
   - požadavek uživatele na graf je změna zobrazení nad stejným výsledkem; když potřebuje jiná data, jde jako úprava dotazu; volba se ukládá do relace;
   - opora: LIDA (Dibia 2023, C4, C5: bez souhrnu dat přes 95 % chybných grafů, doporučuje generovat jen parametry pro kompilátor gramatiky), Vega-Lite (Satyanarayan et al. 2017), DataTone (Gao et al. 2015), Shen et al. 2023; vše candidate.
   - Analýza (požadavky na vizualizaci) upravena: model smí nejvýš navrhnout vizuální kódování, platforma ho ověří.
9. **Obrázky do práce kreslit v TikZ, i grafy toků a stavů** (mění bod 2 záznamu 2026-12-03). Graphviz zůstává pro pracovní grafy v `docs/`. Důvod: u grafu agenta se v Graphvizu znovu nepodařilo udržet šířku a písmo (viz bod 4 téhož záznamu).

**Otevřené:** přesný výčet statistických operátorů (např. rozdělení, sezónní rozklad); propsat bod 8 (šablona nebo kódování od modelu s validátorem, požadavek uživatele na graf) do obrázků agenta v práci a do věty v 6.1 „Graf vzniká ze stejného výsledku bez účasti modelu“.

## 2026-12-10 – obrázky agenta v práci přímo z v4 (Graphviz)

1. **Graf agenta v práci = abstrahovaná v4 + rozpis sekcí, v Graphvizu** (mění bod 9 záznamu 2026-12-08 pro graf agenta). Přehled `thesis/figures-src/agent-v4-prehled.dot`: každý rámeček z `docs/proposed_graph_v4.dot` sloučený do jednoho uzlu (Engine OLAP, Požadavek na graf, Blokující doptání, Eskalační žebřík, Insights, Graf), ostatní uzly zůstávají. Rozpis: `agent-v4-engine`, `-eskalace`, `-doptani`, `-pozadavek`, `-insights`, `-graf`. Důvod: TikZ zjednodušení se od v4 vzdalovala a nelíbila se; obrázky mají v4 odpovídat uzel po uzlu.
2. **Popisky:** identifikátor uzlu z v4 (strojopis) + krátký český popis. Text práce se může odkazovat na názvy uzlů.
3. **Skoky:** čárkované bílé uzly = okolí sekce nebo skok; barevná značka s písmenem jako ve v4 (A `classify_intent`, B `fill_chart_encoding`, C `update_session`, D `fill_query`, E `ask_user`, F `ui_event`).
4. **Písmo a šířka:** Latin Modern přes `thesis/figures-src/fonts.conf` (název fontu `LMRoman10`/`LMMono10`, ne „LM Roman 10“), `pdfcrop` odřízne okraj; překlad `thesis/figures-src/agent-v4.sh`. Nejširší obrázek 551 pt, po zmenšení na `\textwidth` nejmenší písmo 6,65 pt. Tím padá problém s písmem z bodu 4 záznamu 2026-12-03.
5. Ostatní obrázky (architektura, proaktivní hledání) zůstávají v TikZ. Při změně v4 upravit nejdřív v4, pak přehled a dotčenou sekci.
6. **Úplná v4 v češtině:** `thesis/figures-src/agent-v4-cely.dot` (překlad v4 uzel po uzlu, kanonická zůstává anglická v `docs/`), v práci jako příloha A (`pril:agent-graf`). Na stránku se vejde jen zmenšená na písmo kolem 2 pt, čitelná je jen zvětšením v PDF; v textu slouží přehled a rozpis sekcí (6.5).

## 2026-12-11 – čísla v odpovědi jako odkazy na tvrzení

Mění bod 7 záznamu 2026-12-08 (co kontroluje `claim_check`), počet oprav zůstává.

1. **Model čísla do textu odpovědi nepíše.** Na jejich místo vloží odkaz na tvrzení (např. `{t3}`) a kód ho nahradí naformátovanou hodnotou z tvrzení.
2. **`claim_check` nehledá čísla v textu.** Ověří jen, že každý odkaz vede na existující tvrzení a že v textu není číslice mimo odkaz. Při chybě model text přepíše, nejvýš 3×, potom se vypustí věty, které kontrolou neprošly.
3. **Číslo, které v tvrzeních není** (rozdíl, procento), model napsat nemůže. Nabídne ho jako další krok (`suggest_next`), engine ho spočítá novým dotazem, např. operátorem srovnání. Žádné šablony ani dopočet při psaní textu (rešerše `reports/Čísla v odpovědi LLM agenta.md`: odvozená čísla vždy počítá engine; nástroj pro dopočet během psaní nemá žádný systém).
4. Důvod: hledání čísel v hotovém textu je křehké (formáty „0,2“ / „0,20 kg“ / „20 %“, čísla slovy, roky a hodnoty z dotazu, tolerance zaokrouhlení). Odkazy dělají čísla správná z principu a drží „model nic nepočítá“.
5. Propsáno do `docs/proposed_graph_v4.dot` (`narrate`, `claim_check`), `thesis/figures-src/agent-v4-prehled.dot`, `agent-v4-cely.dot` a do textu 6.1 a 6.5.6.

## 2026-12-11 – záloha grafu po opravách

1. **Po dvou neúspěšných opravách kódování od modelu se použije šablona, a když žádná neodpovídá, zobrazí se výsledek jako tabulka.** Řeší rozpor ve v4: `chart_spec` pošle modelu i případ „chybí šablona“, takže po opravách nemusí být šablona k dispozici. Tabulka jde vždy.
2. Propsáno do `docs/proposed_graph_v4.dot` (hrana `validate_chart -> assemble_chart`), `thesis/figures-src/agent-v4-graf.dot`, `agent-v4-cely.dot` a do textu 6.5.7.

## 2026-12-11 – požadavek na graf: pole určí záměr

1. **`classify_intent` u záměru „chart“ vrátí i požadovaná pole** (úrovně, míry). Model se při určení záměru volá stejně, nový krok nepřibývá.
2. **`check_chart_request` (bez modelu) jen porovná požadovaná pole se sloupci výsledku.** Všechna jsou ve výsledku → změní se jen podoba grafu; nějaké chybí → úprava dotazu (navigate). Důvod: kód sám z věty („ukaž to po okresech“) nepozná, o která pole jde.
3. **Validátor grafu zakazuje výpočty i v kódování** (`aggregate`, `bin`, `timeUnit` v `encoding`), nejen `transform`. Patří do pravidel v 6.6.
4. **Profil modelu v konfiguraci uvádí, zda model spolehlivě volá nástroje** (`capability_gate` ve v4 jen čte příznak). Příznak se nastaví podle podpory nástrojů v API a podle podílu platných volání z měření.

## 2026-12-12 – bez propojení tvrzení se značkami grafu

1. **Tvrzení se se značkami grafu nepropojují** (ani interaktivně najetím myší, ani statickým číslováním v textu a v grafu). Důvody: tvrzení o průměru za období, rozdílu, trendu nebo souvislosti nemají v grafu jednu značku; u kódování od modelu se skládanými grafy by anotace musela trefit správný dílčí graf; jediná opora (ChartInsighter, wang C10) je tvrzení autorů bez měření.
2. **Ověření zajistí jiné prvky:** zdroj a dotaz u tvrzení, čísla jako odkazy na tvrzení, tabulka s přesnými hodnotami, zvýrazněná anomálie a postup v rozhraní (graf patří ke kroku relace). Analytici ověřují podle postupu i podle dat (gu C2, C3), k tomu propojení se značkami potřeba není.
3. Propsáno do `docs/proposed_graph_v4.dot` (`assemble_chart`), `thesis/figures-src/agent-v4-graf.dot`, `agent-v4-cely.dot`, do požadavků na vizualizaci (5.x) a do 6.5.7; poznámka k uživatelskému testování v kap. 7 označena k přepracování.

## 2026-12-16 – regrese ve vysvětlení „proč“

Upřesňuje bod 5 záznamu 2026-10-05 (*proč*: ověří statistika včetně zpoždění).

1. **`explain_by_context` počítá vedle korelace se zpožděním i jednoduchou lineární regresi** pro zvolený posun. Sklon dává efekt v jednotkách míry („1 mm srážek navíc ↔ přírůstek nižší o x kg“), což se v tvrzení ověřuje snáz než ρ. Korelace to neumí. Rozdíl korelace a R² důvodem není: u jednoduché lineární regrese na stejných datech platí R² = ρ². Francia 2024 (C4, s. 8) srovnává korelaci s R² míry použité *přímo* jako náhrada druhé, bez fitu (opraveno týž den, původně chybně uvedeno jako důvod).
2. **Vícenásobná lineární regrese přes několik kontextových měr najednou** oddělí podíl souvisejících měr (srážky a teplota). Kandidátní míry vybírá model ze sémantické vrstvy, fituje engine nad výsledkem dotazu. Pravidlo „one in ten“: aspoň 10 pozorování na parametr (Francia 2024 C2), jinak engine počet měr omezí nebo regresi vynechá.
3. **Jen tokové míry** (přírůstek, `rate`), ne stavová váha: dvě řady s trendem dávají falešně vysoké R². Zdroj k „spurious regression“ ve vaultu chybí.
4. **Zajímavost:** u jednoduché souvislosti |ρ| (R² = ρ² nic nového nepřidá), u vícenásobné regrese R²; dva modely se stejnou informací se nezobrazí oba (Francia 2024 C4, pravidla dominance). Tvrzení: sklon, R², počet dnů a úlů, formulace „souvisí s“.
5. **Graf:** šablona „lag correlation + scatter“ s regresní přímkou, kterou spočítá engine (bod 8 záznamu 2026-12-08).
6. **Ne:** polynomiální regrese (na krátkých řadách přeučuje, hůř se vysvětluje). Regrese jako očekávaná hodnota pro detekci anomálií (reziduum po očištění o počasí) zůstává možné rozšíření, ne jádro.
7. Opora: Francia 2024 (candidate, neověřeno, nepřečteno), Vassiliadis 2019 C6 (candidate). Propsáno do `docs/proposed_graph_v4.dot` (`engine_tools`, šablona grafu).

## 2026-12-17 – audit sémantické vrstvy `multi-senger` a typ míry

Audit podle upraveného skillu `semantic-layer` (požadavky enginu a nástrojů pro anomálie, `references/modeling.md` sekce 8).

1. **Každá míra má klíč `kind`:** `flow`, `stock`, `value_per_unit`, `completeness` nebo `sample`. Typy podle Lenz 1997 (tabulka typů měr v práci) a dva navíc pro nástroje: čítač úplnosti a velikost vzorku průzkumu se nikdy neanalyzují jako řada. Regrese a DIFF berou tokové míry (2026-12-16 bod 3).
   - Rozhodnuto uživatelem: `n_hours`, `n_minutes` = `completeness` (aditivita beze změny); `area_ha` = `stock`, přes čas přidán `last`; `colonies_wintered`, `colonies_lost` = `sample` (jen přes metriku `winter_loss_rate`).
   - Podle stejného principu `completeness` i `n_stations`, `share_coverage`, `yield_coverage`.
   - Výsledek: 29 `value_per_unit`, 8 `flow`, 5 `completeness`, 3 `stock`, 2 `sample`.
   - **Změna kontraktu (kód uživatele):** `schema.py` klíč nečte, zůstává v `layer.raw`. Načtení do `Measure` a docstring doplní uživatel. Test `tests/test_schema.py` (area_ha přes čas) čeká `{avg, min, max}` a s `last` selže – upravit očekávání.
2. **Nové spojení `daily_crop`** (`drill_across` `agg_colony_daily` → `agg_cell_crop` přes buňku a rok, `requires_filter: [crop]`, `optional`, `many_to_many` jako `daily_bloom`, protože test duplicit nečte `requires_filter`). Bez něj nástroj pro „proč“ kontext plodin nenabídl. Doplněno do R8.
3. **Hledání hodnot:** synonyma pro spolkové země (Bavaria, Lower Saxony, North Rhine-Westphalia, Rhineland-Palatinate, Baden-Wurttemberg) a „rapeseed bloom“ → rostlina `winter oilseed rape`. Poznámka u okresu: hlavní okres buňky vs. vážení přes `bridge_cell_district`.
4. **Oprava textu:** výnosy chybí jen pro Hamburk (Berlín 5, Brémy 54 hodnot).
5. **Příklady EX11–EX14** (most s váhami, range na zimu, hodinové počasí, hodinové ASOF na rojení), každý ověřený nezávislým výpočtem; golden snapshoty EX1–EX10 beze změny. Eval: 23 nových případů (pokrytí všech 47 měr a metriky `winter_loss_rate`) a případ navigate (slice + drill-down).
6. **`check_pack.py`** kontroluje i `label`/`unit`, `kind` proti aditivitě, nečitelný typ a čítače úplnosti (dotaz na uživatele), fakty bez spojení pro vysvětlení, ASOF nad tabulkou > 10 mil. řádků a id pravidel z kódu enginu.

**Otevřené:** `senger` klíč `kind` nemá (lint hlásí `n_hours`); `tests/test_golden.py::test_verified_numbers` čeká u EX6 −0,0157, od 2026-11-15 je −0,0172 (selhává už dřív, test je kód uživatele).
