---
citekey: ollamaToolsModels
title: "Tools models"
authors: "Ollama"
year:
venue: "Ollama (webová stránka)"
kind: misc   # journal | conference | preprint | book | misc
status: candidate   # confirmed | candidate | rejected
verified: false     # true = tvrzení ověřená proti PDF mnou
precteno: ne         # ne | abstrakt | uvod-zaver | prolet | cele – jak daleko jsem paper četl (mění jen já)
chapters: []
concepts: [llm-model-selection]
uroven: nastroje
---

## TL;DR
Knihovna Ollama filtrovaná na modely s podporou volání nástrojů; u modelů velikost ke stažení, délka kontextu a schopnosti (tools, thinking, vision). Zdroj údajů pro tabulku 5.3.

## Klíčová tvrzení
- Úroveň „nástroje a data“: bez tvrzení. Pokud se v textu bude citovat konkrétní vlastnost zdroje, doplnit tvrzení a nechat je ověřit.

## Vztah k mé práci


## Citovat pro


## Pozor
- URL: https://ollama.com/search?c=tools – přístup 3. 12. 2026.
- Velikost ke stažení a kontext odpovídají výchozí kvantizaci a nastavení v Ollamě, ne původnímu modelu.
- Licence a přesné počty parametrů jsou z Hugging Face API (karty modelů) – karty jednotlivých modelů zatím nejsou v Zoteru; doplnit po finálním výběru lokálních modelů (podle GPU).
- BBT exportuje URL do `howpublished` a datum přístupu do `urldate`; styl czplain čte `url` a `cited` – viz otevřený bod v docs/fit-pozadavky.md / poznámka k exportu.
