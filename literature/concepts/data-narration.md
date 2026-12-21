---
type: concept
aliases: [vocalization, data vocalization, query result vocalization, data-to-text, natural language description of query results, result verbalization, insight narration]
---

Automatické vytvoření textového nebo mluveného popisu výsledku dotazu nad daty, typicky výběrem a seřazením nejzajímavějších zjištění (insightů) a jejich převodem do přirozeného jazyka.

## Sources
- [[franciaVOOLModularInsightbased2025]] — C1–C3: místo celé tabulky vokalizuje vybrané insighty (šablonové věty modulů) seřazené podle pokrytí, s rozpočtem na počet slov řešeným jako multiple-choice knapsack.
- [[wangChartInsighterApproachMitigating2025]] — C4, C5: LLM agenti generují shrnutí grafu časové řady z datové tabulky a Vega-Lite specifikace přes insighty z externích modulů, iterativní zpřesňování a test sebekonzistence; C7: méně halucinací než GPT-4 a VL2NL.
- [[sterbentzSatyrnPlatformAnalytics2024a]] — C2: výsledky deterministicky naplánovaných dotazů převádí šablonou na věty s fakty a z nich LLM píše zprávu; C4: věty s fakty místo surových tabulek zvýšily podíl faktických tvrzení u Mistral-7B z 0,548 na 0,891.
- [[tableauInsightsPlatformInsight]] — Tableau Pulse: pevné typy zjištění z deterministických statistických modelů, LLM jen píše souhrn (dokumentace, bez tvrzení).
- [[tableauAskQuestionsDiscover]] — Tableau Agent in Pulse odpovídá jen ze zjištění sledovaných metrik (dokumentace, bez tvrzení).
- [[wuDevelopingReliableLLMpowered2024]] — šablonové věty místo surových faktů snížily věcné chyby souhrnů Tableau Pulse (blog výrobce, bez tvrzení).
- [[microsoftCreateNarrativeVisual2026]] — Power BI Copilot píše souhrn z dat ve vybraných grafech, s poznámkami odkazujícími na grafy (dokumentace, bez tvrzení).

## Související
- [[conversational-olap]]
- [[interestingness]]
- [[llm-hallucination]]
- [[narrative-visualization]]
