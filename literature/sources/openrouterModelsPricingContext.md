---
citekey: openrouterModelsPricingContext
title: "Models: Pricing, Context & Benchmarks"
authors: "OpenRouter"
year:
venue: "OpenRouter (webová stránka)"
kind: misc   # journal | conference | preprint | book | misc
status: candidate   # confirmed | candidate | rejected
verified: false     # true = tvrzení ověřená proti PDF mnou
precteno: ne         # ne | abstrakt | uvod-zaver | prolet | cele – jak daleko jsem paper četl (mění jen já)
chapters: []
concepts: [llm-model-selection]
uroven: nastroje
---

## TL;DR
Katalog modelů služby OpenRouter: ceny za milion tokenů, délka kontextu a podporované parametry (tools, structured_outputs, reasoning). Strojově přes API /api/v1/models.

## Klíčová tvrzení
- Úroveň „nástroje a data“: bez tvrzení. Pokud se v textu bude citovat konkrétní vlastnost zdroje, doplnit tvrzení a nechat je ověřit.

## Vztah k mé práci


## Citovat pro


## Pozor
- URL: https://openrouter.ai/models – přístup 3. 12. 2026.
- Ceny a kontext v tabulce 5.4 jsou z API https://openrouter.ai/api/v1/models, staženo 3. 12. 2026; ceny se mění a liší podle poskytovatele (endpointu).
- Dávkové endpointy (:batch) mají poloviční cenu – tabulka uvádí ceny bez slev.
- BBT exportuje URL do `howpublished` a datum přístupu do `urldate`; styl czplain čte `url` a `cited` – viz otevřený bod v docs/fit-pozadavky.md / poznámka k exportu.
