---
citekey: guHowAnalystsUnderstand2024
title: How Do Analysts Understand and Verify AI-Assisted Data Analyses?
authors: Gu, Ken; Shang, Ruoxi; Althoff, Tim; Wang, Chenglong; Drucker, Steven M.
year: 2024
venue: Proceedings of the CHI Conference on Human Factors in Computing Systems (CHI '24), ACM, s. 1–22
kind: conference
status: confirmed
verified: true
precteno: prolet
chapters: []
concepts:
  - human-ai-interaction
  - llm-data-agents
  - data-provenance
  - llm-hallucination
uroven: 2
---

PDF: [otevřít v Zoteru](zotero://open-pdf/library/items/YNJMFY9C)

## TL;DR
Kvalitativní studie s 22 analytiky zkoumá, jak lidé ověřují analýzy dat vytvořené [[llm-data-agents|asistentem s LLM]]. Analytici nejdřív sledují postup AI (co udělala) a po nalezení problému přecházejí ke kontrole dat (dávají smysl), přičemž oba druhy artefaktů navzájem kombinují. Autoři z toho odvozují doporučení pro návrh nástrojů: propojit data s postupem, sdělovat předpoklady AI a odlišit, co vytvořila AI a co deterministický nástroj ([[data-provenance]], [[human-ai-interaction]]).

## Klíčová tvrzení
- C1: Problém: odpovědi a kód asistentů s LLM mohou neodpovídat záměru analytika nebo vypadat správně a vést k chybným závěrům; autoři postavili sondu s vysvětlením v přirozeném jazyce, kódem, vizualizacemi a interaktivními tabulkami a provedli kvalitativní studii (n = 22). (s. 1, Abstract)
- C2: Analytici obvykle začínali chováním zaměřeným na postup („co AI udělala?“) a po zjištění problému přecházeli k chování zaměřenému na data („dávají výsledná data smysl?“); postup sledovali na začátku ve 41 z 52 průchodů a z 31 případů, kdy si všimli problému bez potvrzené chyby, pokračovali 17krát (15/22 účastníků) kontrolou dat. (s. 3, §1; s. 10, §6.1.1–6.1.2)
- C3: Datové artefakty sloužily jako opora při ověřování postupu (17/22 účastníků, 41/52 průchodů) a artefakty postupu při ověřování dat (10/22 účastníků, 13/52 průchodů). (s. 11, §6.2)
- C4: Doporučení pro návrháře: plynule propojit datové artefakty s artefakty postupu na různých úrovních podrobnosti (např. mezivýsledek s kódem, který ho vytvořil); důsledně sdělovat předpoklady a interpretace dat, protože v úlohách, kde je AI jasně uvedla, účastníci chyby často odhalili rychleji. (s. 14, §7.2.1; s. 15, §7.2.3)
- C5: Analytici mají jasně rozlišit, co vytvořila AI a co nástroj: artefakty z kódu jsou deterministické, výstupy AI stochastické, a znalost jejich původu je důležitá pro posouzení spolehlivosti. (s. 14, §7.1.3)
- C6: Omezení: úlohy byly hlavně posloupnosti transformací dat, vizualizace, statistické modelování ani strojové učení zkoumány nebyly; studie měla malý počet úloh s reálnými odpověďmi nedeterministických modelů, takže složky vysvětlení AI (např. výčet předpokladů) ani konkrétní datové operace nebyly mezi úlohami kontrolovány; účastníci nepsali vlastní prompt, nesbírali data ani nestanovovali cíl analýzy. (s. 15, §7.3; s. 16, §7.3)

## Vztah k mé práci


## Citovat pro


## Pozor
- Strany 2, 6 a 22 nahrazeny OCR (pdftotext horší); s. 2 a 6 jsou převážně obrázky sondy, žádné tvrzení z nich necituje.
- Účastníci z jedné velké softwarové firmy, hodnotili analýzy „stážisty“, ne své vlastní.
- Úroveň 2 zvolena uživatelem 12. 12. 2026; zdroj zatím není v seznam.md (litqc plan: NOT_IN_PLAN).
