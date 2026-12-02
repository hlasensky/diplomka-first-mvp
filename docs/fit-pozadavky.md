# Požadavky FIT VUT na diplomovou práci

Staženo 5. 11. 2026 z webu FIT. Jde o výtah, závazné jsou směrnice uvedené na konci. Položky označené ⚠ nebyly ověřeny proti zdroji.

Zdroje:
- https://www.fit.vut.cz/study/theses/master-theses/.cs (EN verze bez `.cs`)
- https://www.fit.vut.cz/study/theses/schedule/ (harmonogram)
- https://www.fit.vut.cz/study/theses/citations/ (citace)
- https://www.fit.vut.cz/study/theses/theses-advice/ (rady k sazbě a normostraně)
- https://www.fit.vut.cz/study/study-rules/ (seznam předpisů)

## Termíny 2026/2027

| co | kdy |
|---|---|
| schválené zadání v IS | začátek listopadu 2026 (bez schváleného zadání po 1. 11. kontaktovat vedoucího) |
| semestrální projekt (technická zpráva, cca polovina rozsahu DP) | první dny zkouškového období zimního semestru, leden 2027; v IS modul „Moje závěrečná práce“, typ souboru „Semestrální část práce“; nejméně týden před obhajobou SP |
| obhajoba semestrálního projektu | od zhruba poloviny 2. týdne zkouškového do poloviny posledního týdne; termíny zveřejněny kolem poloviny prosince ⚠ (stránka uvádí „ne dříve než 12. 1. 2026“, zřejmě neaktualizováno) |
| žádost o odklad zveřejnění | nejméně měsíc před odevzdáním (duben) |
| žádost o pozdější odevzdání | nejméně 2 týdny před termínem |
| text vedoucímu | nejméně 1–2 týdny před odevzdáním; méně než cca 3 dny předem vedoucí uvede v posudku a sníží to hodnocení |
| **odevzdání DP** | **do 19. 5. 2027** (elektronicky v IS i tištěně; práce je odevzdaná až po obojím) |
| státní závěrečná zkouška (MIT) | 18.–24. 6. 2027 |

Vazbu objednat 3–7 dní předem.

## Rozsah

- Minimum 50, obvykle 80–100, maximálně 120 normostran.
- 1 normostrana = 1800 znaků včetně mezer.
- Počítá se jen jádro práce. Nepočítá se abstrakt, klíčová slova, prohlášení, obsah, literatura ani přílohy. Obrázky se odhadují podle plochy.
- Kontrola: `make normostrany` v `thesis/`, nebo https://app.fit.vut.cz/theses-checker.
- Semestrální projekt má zhruba polovinu rozsahu DP.

## Formální úprava (rady, ne závazná pravidla)

- A4, zpravidla jednostranně (oboustranně lze s různými okraji).
- Základní písmo 11 pt, řádkování 120 %; v LaTeXu ponechat výchozí nastavení šablony.
- Nejvýše tři úrovně nadpisů pod kapitolou; nadpisy malými písmeny kromě prvního.
- Obrázky a tabulky číslované po kapitolách (např. 2.7), rovnice v závorce u pravého okraje.
- Pomlčky: spojovník „Brno-město“, rozsah `23--25`, vsuvka `---`.
- Doporučen seznam zkratek a symbolů.
- Uvádět původ faktů a jasně oddělit vlastní přínos. Ich-forma je přípustná pro vymezení vlastní práce, ale ne nadužívat; „my“ je v pořádku.
- Šablona: https://www.fit.vut.cz/study/theses/sablona.zip (repo ji používá: `thesis/fitthesis.cls`).

## Citace

- Norma ČSN ISO 690:2022, číselné odkazy v hranatých závorkách [1], seznam literatury na konci práce.
- Online zdroje s datem citace (BibTeX `cited = {yyyy-mm-dd}`, typ `@website`/`@webpage`). Články z časopisů a konferencí citovat jako články, ne jako elektronické zdroje.
- Citovat vše použité, jen skutečně použité, primární zdroje, přesně.
- Krátké citace v uvozovkách, dlouhé odsazeným blokem; jinak raději parafráze s odkazem. Převzatou podkapitolu lze označit větou „Tato podkapitola je převzata z [1].“
- Převzaté úryvky kódu uvést i v textu práce, ne jen ve zdrojovém souboru.
- Porušení pravidel citování má na hodnocení výrazně horší dopad než formální nedostatky.

## Odevzdání

Tištěně:
- jeden výtisk s podepsaným prohlášením a vloženým zadáním (PDF z IS), pevná vazba, kterou nelze rozebrat;
- odevzdává se v kanceláři C208, až po elektronickém odevzdání.

Elektronicky (IS VUT, modul „Moje závěrečná práce“):
- text práce v PDF (velikost v jednotkách MB; desítky MB značí chybu, obvykle obrázky);
- abstrakt a klíčová slova česky (nebo slovensky) i anglicky;
- po zaškrtnutí finálního odevzdání už nelze nic měnit.

NextCloud FIT (https://nextcloud.fit.vutbr.cz/, odkaz se vloží do formuláře v IS):
- zdrojové texty práce se vším potřebným k vytvoření PDF;
- kompletní dokumentace (instalační a uživatelský manuál);
- zdrojové kódy programů (binárky musí jít sestavit ze zdrojů);
- programy ve spustitelné podobě.

Bez těchto součástí se práce nepovažuje za odevzdanou. Programy by měly jít přeložit a spustit v prostředí CVT FIT; pokud to není možné (např. chybí SW nebo HW), je nutné funkční řešení předvést oponentovi.

Odklad zveřejnění (až 5 let, se souhlasem proděkana): plná verze navíc na nepřepisovatelném médiu (CD-R/DVD-R v ISO9660 nebo UDF, případně SD karta) s loginem nebo jménem.

## Obhajoba a SZZ

- SZZ má dvě ústní části: obhajobu DP a zkoušku z tematických okruhů. Okruhy pro MITAI vyhlašuje fakulta každý rok (pro 2025/26: https://www.fit.vut.cz/fit/info/rozhodnuti/2026/rd13-260402.pdf ⚠ nestaženo).
- Prezentace DP **8 minut**, pak diskuse.
- Úvodní slajd: jméno, název práce, vedoucí. Číslování slajdů „aktuální/celkem“. Video vložit přímo do prezentace.
- Prezentaci přinést na flashce, ideálně ve složce pojmenované loginem.
- Šablony prezentace: LaTeX https://www.fit.vut.cz/study/theses/Sablona_prezentace_2024.zip, PowerPoint https://www.fit.vut.cz/study/theses/Sablona_prezentace_pptx_2022.zip (jiné jsou povoleny).
- Termín, místo a komise nejpozději týden předem v IS, modul „Moje komise“.
- Při neúspěšné obhajobě se neopakují předměty, jen se práce znovu odevzdá a obhajuje.

## Přednáška „Tao diplomky – Psaní technické zprávy“ (10. 3. 2026)

Zdroj: nahrávka v `~/Downloads/` (102 min), přepis Whisperem vedle ní (`… – přepis.txt`, časové značky v hranatých závorkách). Přepis je strojový, jména a termíny mohou být zkomolené. Jsou to rady přednášejícího, ne předpis; kde se liší od formálních rad výše, je to vyznačeno.

**Proces psaní** [0:02–0:13, 0:24–0:33]
- Pořadí: hlavní sdělení práce → hrubá osnova (kapitoly, podkapitoly) → rozšířený abstrakt na 2–3 strany → podrobná osnova (zhruba polovina rozsahu výsledného textu, klidně odrážky a útržky) → teprve pak text, ideálně „na jeden zátah“. Průběžně zpětná vazba a opravy.
- Čtení zdrojů do nejlepší části dne, psaní a úpravy na později.
- Užitečné: hodinový rozhovor o práci (nebo o kapitole Návrh) s vedoucím či chytrým kolegou, nahrát přepis a dát ho jazykovému modelu jako podklad; model si pak nevymýšlí obecné bláboly. Bez partnera: nechat model položit „5 otázek, co v popisu práce chybí“.
- Shrnutí práce na 2–3 strany (plain text) jednou za čas znovu dát modelu do nové konverzace (krátké kontextové okno).
- S asistentem pracovat po odstavcích, ne „uprav mi 50 stran“.

**Role autora a jazykového modelu** [0:08–0:23, 1:35–1:38]
- Autor je „arbitr“: každé písmeno musí vidět a zaručit; za blábol odpovídá autor, ne model. Psaní textu může dělat asistent, úkolem autora je čtení a přemýšlení.
- Dvě hlavní chyby modelů: **plky** (prázdné fráze, opakování, věty navíc) a **nepravdy / nepochopení práce**. Text nesmí obsahovat nic navíc a nic špatně. Pokud se zdá, že model napsal všechno dobře, autor je pravděpodobně v roli „slabšího“.
- Použití AI uvést v poděkování (nová šablona na to má vzor), ne jako citaci; navržená věta zhruba: „Myšlenky popsané v textu jsou moje, při formulování textu jsem použil velký jazykový model XY.“ Pokyny VUT zatím hledají cestu – ověřit aktuální znění (viz Neověřeno).

**Pro koho psát: „Franta“** [0:33–0:37, 1:13–1:15]
- Čtenář = průměrný student téže fakulty, ale jiné specializace, který bude v práci příští rok pokračovat.
- Kompas: kdybyste měli s Frantou dvě hodiny a pak odjeli, co byste mu řekli a nakreslili, to do zprávy patří; co byste mu neříkali, nepatří.
- Nevysvětlovat obecné pojmy (počítač, RGB, „mobilní“, „aplikace“), vysvětlit specifické knihovny a nástroje (např. Torch, Lightning) a nestandardní věci, které použil (formát dat, triky v kódu).
- Totéž platí pro přílohy a obsah paměťového média.

**Struktura a nadpisy** [0:42–0:48, 1:20–1:21]
- Obvyklá kostra: úvod, uvedení do problematiky, přehled nástrojů a technik, **návrh** (nejpodstatnější, s obrázky), implementace, vyhodnocení, závěr.
- Názvy kapitol a podkapitol specifické pro práci, 6–8 klíčových slov, bez plků; struktura použitelná pro libovolnou práci (i „dojivost krav“) je špatně. Úvod a Závěr jednoslovně.
- Bez zkratek v nadpisech (kromě notoricky známých); obecně zkratky skoro nepoužívat.
- Obsah jen do dvou úrovní, má se vejít na stranu a sám vyprávět příběh práce.
- Pod-pod-kapitoly jsou v pořádku, pokud dávají smysl, ale nečíslované. (Formální rady výše: nejvýše tři úrovně pod kapitolou.)

**Úvod, závěr a úvody kapitol** [0:48–0:56]
- Úvod = přivítání hostitele u dveří, závěr = rozloučení; ne „úvod do problematiky“.
- Žádné prázdné první věty typu „V současné době je na silnicích čím dál víc aut“ / „Zrak patří mezi nejcennější smysly“. Když nevím, jak začít: „Cílem této práce je …“, pak co jsem použil, zkoušel, změřil.
- Krátké průvodcovské texty i na začátku kapitol: co čtenář bude číst a proč; nestandardní pojetí kapitoly zdůvodnit („po konzultaci s vedoucím jsem se rozhodl …“). Ne otrocky „V této kapitole popíšu …“.

**Obrázky** [0:56–1:13]
- Odborný text komunikuje hlavně obrázky a tabulkami, ideálně na každé straně nějaký vizuál. Barvy, tloušťky a styly čar nevadí, pomáhají a dá se na ně odkazovat z textu.
- Popisky (caption) dlouhé a vysvětlující (klidně 4–8 řádků, s matematikou a citací), obrázek s popiskem musí fungovat sám o sobě; popisek není nadpis.
- Žádné dekorativní ilustrace ani diagramy „vstup → můj systém → výstup“; diagram má být mapa řešení.
- Umístění vždy nahoře stránky (`[t]`), až na výjimky.
- Text v obrázku zhruba stejně velký jako text práce; šířka relativně (`\linewidth`, 100 % nebo část), ne absolutně; ořezat bílé okraje (pdfcrop, nástroj figurio).
- Snímky UI s realistickými daty (skutečná jména, ne „full name“).
- **Seznam obrázků nevkládat** – nikdo ho nepoužívá.

**Citace** [1:15–1:22]
- Citace průběžně od začátku, ne „až to napíšu“; chybějící citace označit příkazem `\TODO` ze šablony (svítí červeně).
- **Nikdy citace na konci odstavce.** Citace patří k místu, kde se poprvé objeví pojem nebo myšlenka (např. „monolitické repozitáře [7]“); znamená „co dále píšu o tomto, mám odtud“ a platí i pro následující text – není nutné ji opakovat u každé věty.
- Věta nesmí být jen citace bez slov.
- Více zdrojů jedním `\cite{a,b}`; před `\cite` a `\ref` nezlomitelná mezera (`~`).

**Typografie a drobnosti** [1:20–1:30]
- Pomlčka v textu, ne spojovník; české uvozovky `\uv{}`; rozměry `32\times32`; poznámka pod čarou hned za slovem; odkazy (URL) vizuálně jako odkazy.
- Odkaz vždy s typem: „kapitola 3.4“, „obrázek 3.4“, nikdy holé „3.4“.
- Odstavec = jedna větší myšlenka, ne jednověté odstavce.
- Kód jako výpis (`minted`/`listings`, „Výpis 5.1“), vektorově, ne jako obrázek; jen kód, který by se ukázal Frantovi.
- Test textu: dá se číst nahlas?

**Ich-forma** [1:27–1:29]
- První osoba je vítaná pro vlastní rozhodnutí a činnosti („rozhodl jsem se“, „nasbíral jsem data“, „spustil jsem testy“), je čtivější než trpný rod.
- Nepoužívat ji pro popis algoritmu nebo práce s aplikací („získám kontakt“, „nastavím čítač“) – to dělá algoritmus, ne autor.

**Anglické termíny** [1:38–1:40]
- Kde existuje vžitý český ekvivalent, použít ho (příznakový vektor, extraktor příznaků). Anglické termíny kurzívou, při prvním výskytu přeložit nebo vysvětlit v závorce. Pokud anglický termín ponechávám, jednou větou zdůvodnit („ponechávám v angličtině, protože český ekvivalent není vžitý“).

**Vedoucí, oponent, odevzdání** [0:38–0:42, 1:30–1:34]
- Vedoucí je užitečný na začátku (hlavní sdělení, osnova, co psát a co ne), ne týden před odevzdáním.
- Projekt v Overleafu sdílený s vedoucím pojmenovat „Diplomová práce – jméno – název“.
- Na médium/cloud dát to, co by Franta potřeboval (vlastní data ano, veřejně stažitelné knihovny ne); obsah média popsat tak podrobně, jak by ho potřeboval.
- Oponenta (znám zhruba od května) je dobré kontaktovat a nabídnout předvedení práce.

## Neověřeno ⚠

- **Směrnice děkana č. 7/2018** (úprava, odevzdání a zveřejnění prací na FIT): PDF se nepodařilo přečíst. Pravidla pro používání AI nástrojů a kritéria hodnocení mohou být tam; na webových stránkách nejsou.
- **Směrnice č. 2/2026 Závěrečné práce na VUT** (struktura, desky, titulní list) a **Směrnice č. 2/2023 Pravidla pro SZZ na FIT**: nestaženo.
- Články studijního a zkušebního řádu VUT k SZZ: EN verze uvádí čl. 23–27, CZ verze čl. 22–27.

## Předpisy

- Směrnice rektora č. 72/2017 – Úprava, odevzdávání a zveřejňování závěrečných prací
- Směrnice děkana č. 7/2018 – totéž pro FIT: https://www.fit.vut.cz/fit/info/smernice/2018/sm2018-07-uz-4-en.pdf
- Směrnice č. 2/2026 – Závěrečné práce na VUT
- Směrnice č. 2/2023 – Pravidla pro SZZ v bakalářském a magisterském studiu na FIT VUT
- Směrnice č. 13/2018 – Pravidla organizace studia na FIT (čl. 12 a 12a k SZZ)
- Studijní a zkušební řád VUT

## Otevřené body v `thesis/projekt.tex`

- `title.en={Thesis title}` – doplnit anglický název podle zadání.
- Prohlášení obsahuje šablonový text o ChatGPT a Copilotu s „[konkretizujte a upravte podle skutečnosti]“ – upravit podle skutečného použití nástrojů.
