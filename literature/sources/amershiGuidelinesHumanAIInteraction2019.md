---
citekey: amershiGuidelinesHumanAIInteraction2019
title: "Guidelines for Human-AI Interaction"
authors: "Amershi, Saleema; Weld, Dan; Vorvoreanu, Mihaela; Fourney, Adam; Nushi, Besmira; Collisson, Penny; Suh, Jina; Iqbal, Shamsi; Bennett, Paul N.; Inkpen, Kori; Teevan, Jaime; Kikin-Gil, Ruth; Horvitz, Eric"
year: 2019
venue: "Proceedings of the 2019 CHI Conference on Human Factors in Computing Systems (CHI 2019), ACM, s. 1–13"
kind: conference   # journal | conference | preprint | book | misc
status: candidate   # confirmed | candidate | rejected
verified: false     # true = tvrzení ověřená proti PDF mnou
precteno: ne         # ne | abstrakt | uvod-zaver | prolet | cele – jak daleko jsem paper četl (mění jen já)
chapters: []
concepts: [human-ai-interaction, explainable-ai, usability-evaluation]
uroven: 2
---

PDF: [otevřít v Zoteru](zotero://open-pdf/library/items/S9K83EQA)

## TL;DR
Autoři sjednotili doporučení pro návrh systémů s umělou inteligencí z průmyslu i výzkumu do 18 zásad pro [[human-ai-interaction|interakci člověka s AI]], seřazených podle toho, kdy se v interakci uplatní (na začátku, během interakce, při chybě, v čase). Zásady ověřili ve čtyřech fázích, mimo jiné [[usability-evaluation|heuristickou evaluací]] 49 praktiků na 20 rozšířených produktech. Zásada o vysvětlení, proč systém udělal, co udělal, patřila k nejčastěji porušovaným ([[explainable-ai]]).

## Klíčová tvrzení
- C1: Navrhují 18 zásad rozdělených do čtyř skupin podle fáze interakce: na začátku (G1–G2), během interakce (G3–G6), při chybě systému (G7–G11) a v čase (G12–G18). (s. 3, Tab. 1; s. 4, §3)
- C2: Mezi zásadami jsou G1 „Make clear what the system can do“, G2 „Make clear how well the system can do what it can do“ (jak často může chybovat), G9 „Support efficient correction“ (snadno upravit, zpřesnit nebo napravit, když se AI mýlí), G10 „Scope services when in doubt“ (při nejistotě o cíli uživatele se doptat nebo omezit službu), G11 „Make clear why the system did what it did“ a G12 „Remember recent interactions“. (s. 3, Tab. 1)
- C3: Metoda ve čtyřech fázích: ze 168 doporučení z průmyslu, veřejných článků a odborné literatury vzniklo afinitním diagramem 35 konceptů a po filtraci 20 zásad; interní modifikovaná heuristická evaluace (11 členů týmu) je zúžila na 18; uživatelská studie se 49 praktiky na 20 produktech v 10 kategoriích; nakonec expertní hodnocení přeformulovaných zásad (11 expertů). (s. 4, §2–4; s. 6, Tab. 2; s. 11, §6)
- C4: Účastníci našli 785 příkladů (313 uplatnění, 277 porušení, 89 neutrálních, 106 „nevztahuje se“) a příklady zásad ve většině kategorií produktů (žádný příklad G10 u sociálních sítí a G14 u fitness náramků); G2, G11 a G17 jsou relevantní, ale převažuje u nich porušení. (s. 7, §5)
- C5: G11 (vysvětlit, proč systém udělal, co udělal) měla jedno z nejvyšších počtů porušení přes velký objem výzkumu vysvětlitelnosti; účastníci si příležitosti k vysvětlení dovedli představit, ale vysvětlení často nedostali. (s. 9, §5)
- C6: Omezení: kompromis mezi obecností a specializací, zásady nemusí vyhovovat všem typům systémů s AI (např. hlasovým bez grafického rozhraní); záměrně jen zásady ověřitelné inspekcí rozhraní, široké principy jako „build trust“ vynechány. (s. 11, §7)

## Vztah k mé práci


## Citovat pro


## Pozor
- PAGE_WARN s. 8 (obr. 1, grafy počtů); z ní se necituje, čísla v C4 jsou z textu na s. 7.
- Zásady jsou obecné pro produkty s AI z roku 2019 (doporučování, navigace, asistenti), ne pro LLM chat ani analýzu dat.
- Úroveň 2 zvolena uživatelem 12. 12. 2026; zdroj zatím není v seznam.md.
