---
citekey: sterbentzSatyrnPlatformAnalytics2024a
title: "Satyrn: A Platform for Analytics Augmented Generation"
authors: "Sterbentz, Marko; Barrie, Cameron; Shahi, Shubham; Dutta, Abhratanu; Hooshmand, Donna; Pack, Harper; Hammond, Kristian J."
year: 2024
venue: "Proceedings of the 2024 Conference on Empirical Methods in Natural Language Processing (EMNLP 2024), ACL, s. 6360–6385"
kind: conference   # journal | conference | preprint | book | misc
status: candidate   # confirmed | candidate | rejected
verified: false     # true = tvrzení ověřená proti PDF mnou
precteno: ne         # ne | abstrakt | uvod-zaver | prolet | cele – jak daleko jsem paper četl (mění jen já)
chapters: []
concepts: [data-narration, llm-hallucination, llm-data-agents]
uroven: 2
---

PDF: [otevřít v Zoteru](zotero://open-pdf/library/items/9US5P2AA)

## TL;DR
Satyrn odděluje analýzu dat od psaní textu: deterministicky naplánované dotazy nad relační databází vrátí výsledky, které se šablonou převedou na krátké věty s fakty, a teprve z nich jazykový model napíše zprávu ([[data-narration]]). Ve zprávách z osmi oblastí bylo fakticky správných 86–89 % tvrzení, u GPT-4 Code Interpreteru, který si kód píše sám, jen 57 % ([[llm-hallucination]], [[llm-data-agents]]). Výhoda vět s fakty proti surovým tabulkám je největší u malého modelu Mistral-7B.

## Klíčová tvrzení
- C1: Problém: přístupy, v nichž LLM sám volá nástroje a píše dotazy pro získání informací ze strukturovaných dat (např. OpenAI Code Interpreter), jsou podle autorů nedeterministické, a proto mohou být nespolehlivé při získávání informací pro zprávu; Satyrn proto odděluje analýzu od generování jazyka. (s. 1, §1)
- C2: Metoda: šablona zprávy (report blueprint) deterministicky vytvoří plány analýzy v jazyce SQR (orientovaný acyklický graf analytických operací), analytický engine je převede na SQL a provede; výsledky se doplní do šablon vět s názvy a jednotkami jako fakta v přirozeném jazyce, protože surové n-tice výsledku jsou pro LLM obtížně zpracovatelné, a fakta se vloží do promptu, podle kterého LLM napíše zprávu. (s. 1, §1; s. 4, §2.2, §2.4.1; s. 5, obr. 4)
- C3: Vyhodnocení: tři typy zpráv (pořadí, srovnání dvou období, srovnání s referenční hodnotou) v osmi oblastech; přesnost = podíl tvrzení podložených daty, ručně klasifikovaných jako faktická, vyvrácená nebo smyšlená; každou zprávu hodnotili dva autoři a shoda anotátorů počítaná z podílu faktických tvrzení na všech tvrzeních dosáhla Krippendorffova α = 0,86; Code Interpreter dostal přístup ke stejným datům, kvůli omezení počtu a velikosti souborů byl ale vyhodnocen jen v pěti z osmi oblastí. (s. 6, §3, §3.1, §3.2; s. 7, tab. 1)
- C4: Výsledky (podíl faktických tvrzení): Satyrn 0,891 (Mistral-7B), 0,863 (Mixtral-8x7B) a 0,863 (GPT-4); Code Interpreter 0,570; GPT-4 bez dat 0,477; ablace Satyrn-Table, kde LLM místo vět dostane tabulky výsledků SQL, 0,548 (Mistral-7B), 0,628 (Mixtral-8x7B) a 0,832 (GPT-4). Věty s fakty nejvíc pomohly Mistral-7B (o 34 bodů proti ablaci) a rozdíl mezi malými a velkými modely zmizel. (s. 6, §4.1; s. 7, tab. 1)
- C5: Code Interpreter často nedokázal z dat správně odvodit informaci, takže jeho nepodložená tvrzení jsou hlavně vyvrácená (0,337 všech tvrzení, smyšlená 0,093), kdežto nepodložená tvrzení GPT-4 bez dat jsou hlavně smyšlená (0,416 všech tvrzení, vyvrácená 0,108). Omezení podle autorů: vstupem je strukturovaný požadavek, ne přirozený jazyk; strukturu zprávy určuje LLM; přesnost se hodnotila ručně a automatické ověřování tvrzení zůstává otevřené. (s. 7, §4.3, tab. 1; s. 9, Limitations)

## Vztah k mé práci


## Citovat pro


## Pozor
- Tištěné stránky = PDF strana + 6359 (PDF s. 1 = tišt. 6360). Odkazy v tvrzeních jsou PDF strany.
- Zpracována verze z EMNLP 2024 (Zotero příloha 9US5P2AA); u položky je i starší arXiv verze (S5GRZEMF, arXiv:2406.12069v2) s jiným stránkováním – necitovat podle ní.
- Citační klíč má příponu `a` (Better BibTeX), pravděpodobně kvůli původní arXiv položce; pokud se v Zoteru změní, poznámku přejmenovat.
- „86 %“ v abstraktu = nejnižší z výsledků Satyrnu (Mixtral-8x7B a GPT-4), Mistral-7B 89,1 %; 57 % Code Interpreteru je jen z pěti z osmi oblastí, tedy na menší a jiné sadě zpráv než ostatní režimy.
- Úroveň 2 zvolena uživatelem 21. 12. 2026; zdroj zatím není v seznam.md (litqc plan: NOT_IN_PLAN).
- Na s. 2 se text míchá s obrázkem 1 (pdftotext); žádné tvrzení odtud necituje.
