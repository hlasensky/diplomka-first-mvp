# How academic LLM data-analysis / insight / data-storytelling systems put numbers into text

Scope: 2022–2026 systems. Each finding is marked as **stated** (in the paper) or **inference** (mine). Page numbers come from the vault fulltexts (`literature/fulltext/<citekey>.txt`, which carry page markers) or from PDFs I extracted. Where I could not get a page, I give the section. Vault status (from `literature/sources/*.md`): ChartInsighter is `confirmed`, `verified: true`, `precteno: prolet`. VOOL, LIDA and DataLab are `candidate`, `verified: false`, `precteno: ne`. Everything else below is **not in the vault or the .bib** and is therefore unverified.

## Q1: Which concrete mechanism does each system use to ground numbers in text?

### Takeaway
The systems fall into five mechanism families:
- **A. Templates filled by code.** Every number comes from a computed insight, and no LLM writes the sentence. Examples: VOOL, QUIS, InsightPilot's engine output, Talk2Data captions.
- **B. Code computes, then an LLM verbalizes the computed facts.** Examples: Satyrn, TaPERA, ChartInsighter's "Numerical Pattern Analysis Module", InsightPilot's final report, Code-Interpreter-style agents (Data-Copilot, TableGPT2, DataLab).
- **C. The LLM writes symbolic references that a parser resolves.** Example: SymGen.
- **D. The LLM reads the raw table and writes the numbers itself.** Examples: DataTales, DataNarrative. Errors here are caught afterwards, by an LLM verifier or by the human with text-to-chart linking.
- **E. Post-hoc verification of the text.** Examples: ChartInsighter's self-consistency test (LLM-based), DataNarrative's evaluator agent (LLM-based), STAT-TO-TEXT (LLM-generated Python checker, executed).

Only C and A guarantee by construction that a printed number equals a computed value. B still lets the LLM copy wrongly or add its own numbers. TaPERA and Satyrn both say so explicitly.

### Cited Findings

**VOOL**: Francia, Gallinucci, Golfarelli, Rizzi. "VOOL: A modular insight-based framework for vocalizing OLAP sessions." *Information Systems* 129 (2025), 102496. DOI 10.1016/j.is.2024.102496. Vault key `franciaVOOLModularInsightbased2025` (candidate, unverified, precteno: ne).
- (stated) Mechanism A, with no LLM at all. "The module-specific grammars used to construct the natural language descriptions of insights, NL(s), are predefined." (§3.1, p. 4). Insights are "self-contained: given an insight s, NL(s) is a selfstanding sentence containing all the information necessary for vocalization" (p. 4). Examples from Table 1 (p. 5): "The average Quantity is 33.2"; "The three facts with highest Quantity are Beer with 80, Wine with 70, and Cola with 30". The final text is the insights' NL strings "concatenated and vocalized" (§3.3, p. 5–6). — [DOI](https://doi.org/10.1016/j.is.2024.102496)
- (stated) Derived and comparative values are produced by dedicated modules, not by free text. The **Assess** module "evaluates the facts resulting from the current query using those of the previous query as a benchmark". After a slice it compares against sibling slices, and after a drill-down against "more aggregated facts". Example: "When compared to the previous query, the quantity of Pizza is 6, tantamount to the average quantity of Food which is 6.3" (§4.3, p. 7). Other modules (correlation before/after slice, domain variance after roll-up/drill-down) likewise compute the derived quantity and verbalize it with a fixed template (p. 7). — [DOI](https://doi.org/10.1016/j.is.2024.102496)
- (stated) Comparison against GPT-4o, "Data Scientist" and "Data Analyst" (ChatGPT apps that generate and execute code), §5.4, pp. 10–11:
  - With the query result pasted in the prompt, "the insights are often quantitatively incorrect, subject to hallucinations, and affected by (biased) knowledge that is not present in the query result". For example, all three said females buy more in "Produce" when the data show the opposite.
  - With a CSV upload, the competitors generate pandas/scikit-learn code, and "the insights (e.g., averages and quantiles computed from the data) are quantitatively correct when the competitors use the outcome of Python code, but still they incorporate hallucinations and errors when the competitors either generate semantically-wrong code or when they freely interpret the result" (p. 10).
  - No error rate is given; the evidence is qualitative, with errors highlighted in red in Table 8. — [DOI](https://doi.org/10.1016/j.is.2024.102496)

**ChartInsighter**: Wang F., Wang B., Shu X., Liu Z., Shao Z., Liu C., Chen S. "ChartInsighter: An Approach for Mitigating Hallucination in Time-Series Chart Summary Generation With a Benchmark Dataset." *IEEE TVCG* 31(6), 2025, pp. 3733–3745. DOI 10.1109/TVCG.2025.3567122. arXiv 2501.09349. Vault key `wangChartInsighterApproachMitigating2025` (confirmed, verified, precteno: prolet).
- (stated) Mechanism B plus E. A deterministic **Numerical Pattern Analysis Module** splits the series into patches at significant extremes, merges low-variance patches, then "calculate[s] key statistics (e.g., max, min, volatility)" per patch. It outputs JSON from which the Uni-Insighter LLM writes one-dimensional trends (§IV-A, pp. 3737–3739).
- (stated) A **Multi-dimensional Relation Analysis Module** checks intersections between series and their rankings. It pinpoints time points by mapping the LLM's temporal expressions back to the computed patches (p. 3739).
- (stated) The Multi-Insighter runs its analysis three times with majority voting (p. 3739). A Writer LLM composes the summary from these insights (§IV-B). — [DOI](https://doi.org/10.1109/TVCG.2025.3567122)
- (stated) Post-hoc step, the **Self-Consistency Test** (§IV-C, p. 3739). It targets only Extremum Error and Proportion Perception Error: "We guide the LLM to identify these potential errors and reanalyze the questionable sentences. Then we instruct LLM to compare the newly generated sentences with the original sentences… if the data insights conveyed in sentences differ, LLM revises the original sentences." In the worked example, "Apple reached a maximum of 1.48" is corrected to 3.38. — [DOI](https://doi.org/10.1109/TVCG.2025.3567122)
- (stated) Text-to-chart linking for human checking: "Sentences containing data references are underlined… when users hover over these sentences, the corresponding portion in the chart is highlighted". This "facilitates checking for any potential hallucinations" (§IV-D, p. 3740). — [DOI](https://doi.org/10.1109/TVCG.2025.3567122)

**LIDA**: Dibia, V. "LIDA: A Tool for Automatic Generation of Grammar-Agnostic Visualizations and Infographics using Large Language Models." *ACL 2023 System Demonstrations*, pp. 113–126. DOI 10.18653/v1/2023.acl-demo.11. Vault key `dibiaLIDAToolAutomatic2023` (candidate, unverified, precteno: ne).
- (stated) Numbers ground the LLM's context, not its answer text. The SUMMARIZER's "Stage 1 - Base summary generation" extracts with pandas "general statistics (min, max, # unique values) and a random non-null list of n samples for each column". Stage 2 is optional LLM enrichment with semantic descriptions (§3.1, p. 116–117 of the proceedings, PDF pp. 4–5).
- (stated) Charts come from LLM-generated code that is executed (VIS GENERATOR).
- (stated) LIDA can also generate "natural language explanations" of visualizations (p. 117–118).
- (inference) The paper describes no mechanism that ties numbers in these explanations to computed values. — [DOI](https://doi.org/10.18653/v1/2023.acl-demo.11)

**DataTales**: Sultanum, N., Srinivasan, A. "DataTales: Investigating the Use of Large Language Models for Authoring Data-Driven Articles." *IEEE VIS 2023 (short paper)*. arXiv 2308.04076.
- (stated) Mechanism D. The prompt is "Write a narrative based on a [chartType] showing the following data: [chartData] on the topic "[chartTitle]" focusing on: [chartAnnotations*]", where chartData is "the data array that is bound to the marks". The model is gpt-3.5-turbo (§3). — [ar5iv](https://ar5iv.labs.arxiv.org/html/2308.04076)
- (stated) Links between text and chart are recovered after generation: "we use a combination of dependency parsing and keyword matching". "DataTales proactively processes the generated story to identify data references" (§3). — [ar5iv](https://ar5iv.labs.arxiv.org/html/2308.04076)
- (stated) Study with 11 data professionals: "a number of inaccuracies… were spotted, prompting them to carefully check generated text for errors". The "text-chart highlights were frequently used for this purpose". Participants reported "objective errors (e.g., such as hallucinations, failure to spot obvious patterns, labeling mix-ups)". No systematic error rate is reported. — [ar5iv](https://ar5iv.labs.arxiv.org/html/2308.04076)

**DataNarrative**: Islam, M. S. and four co-authors (full list not verified here — take from ACL Anthology). "DataNarrative: Automated Data-Driven Storytelling with Visualizations and Texts." *EMNLP 2024 (main)*, pp. 19253–19286. ACL Anthology 2024.emnlp-main.1073. arXiv 2408.05346.
- Only the first author was confirmed in search results, so **take the full author list from the ACL Anthology entry**.
- (stated) Mechanism D plus E (LLM verifier). A Generator agent writes reflection, then outline, then narration directly from the data tables. An Evaluator agent "cross-matches the data description with the data tables and identifies any inconsistencies and factual inaccuracies" and checks that claims are "substantiated by the data tables" (§4.2–4.3). No code execution or calculator is described. — [ar5iv](https://ar5iv.labs.arxiv.org/html/2408.05346)

**InsightPilot**: Ma, P., Ding, R., Wang, S., Han, S., Zhang, D. "InsightPilot: An LLM-Empowered Automated Data Exploration System." *EMNLP 2023 System Demonstrations*, pp. 346–352. DOI 10.18653/v1/2023.emnlp-demo.31. arXiv 2304.00477.
- (stated) Mechanism A, then B. The LLM only selects analysis intents and IQueries. An insight engine "executes analysis action, generates insights, and presents results in natural language", using templates: "We have crafted templates to articulate these insights in user-friendly language". The insight engine provides the LLM with "accurate and reliable insights, avoiding hallucination". At the end, the top-K insights go to the LLM, "which the LLM condenses into a coherent report" (§3–5). — [ar5iv](https://ar5iv.labs.arxiv.org/html/2304.00477); [ACL](https://aclanthology.org/2023.emnlp-demo.31/)

**QUIS**: IBM Research India authors (author list not verified here). "QUIS: Question-guided Insights Generation for Automated Exploratory Data Analysis." *EMNLP 2024 Industry Track* (2024.emnlp-industry.111). Also published in *AAAI* proceedings. arXiv 2410.10270.
- I could not fully verify the author list; check it.
- (stated) Mechanism A. The LLM generates only questions (Insight Cards). Insights are found by statistics and subspace search: Trend uses Mann-Kendall with p<0.05; Outstanding Value uses a ratio of top-1 to top-2 ≥ 1.4; Attribution uses top-1/sum ≥ 0.5; Distribution Difference uses Jensen-Shannon ≥ 0.2. Insights are verbalized with "a predefined template to clearly communicate the key findings" (§3.2.3, App. A).
- (stated) Basic statistics questions are "transformed into SQL, applied to the dataset, and translated into natural language responses" (§3.1.1). — [arXiv HTML](https://arxiv.org/html/2410.10270v1)

**Satyrn**: Sterbentz, M., Barrie, C., Shahi, S., Dutta, A., Hooshmand, D., Pack, H., Hammond, K. J. "Satyrn: A Platform for Analytics Augmented Generation." arXiv 2406.12069 (v2, Oct 2024). Peer-reviewed venue not stated on arXiv; the acknowledgments mention ACL ARR.
- (stated) Mechanism B, with a strict fact set. Deterministic "blueprints" plan analyses as a DAG. The engine fills statement templates with query results, nicenames and units (§2.4.1). "The outputs are formatted as statements and used as input to the LLM", which writes the report. Derived operations such as Percent Change, Subtract, Divide and comparisons to average/median are engine operations (App. D, Table 2). The engine "enables information not already present in the data to be computed at run-time" (§6). — [arXiv HTML](https://arxiv.org/html/2406.12069v2)

**TaPERA**: Zhao, Y., Chen, L., Cohan, A., Zhao, C. "TaPERA: Enhancing Faithfulness and Interpretability in Long-Form Table QA by Content Planning and Execution-based Reasoning." *ACL 2024 (long)*, pp. 12824–12840. DOI 10.18653/v1/2024.acl-long.692.
- (stated) Mechanism B with a plan:
  1. The planner decomposes the question into sub-questions.
  2. The execution-based table reasoner writes a Python program per sub-question.
  3. "We first execute the generated Python program over the table to produce short-form answers, then we prompt answer generator to generate a sentence-long answer."
  4. The final answer is written from the plan and the sub-answers.
- (stated) Design principle: "The design principle of answer generator is not to perform new reasoning over tables, which may introduce hallucinations. Instead, we focus on transforming the output from table reasoner into an long-form answer… ensuring the content consistency between the program and the long-form answer" (§4.3, p. 12829). — [ACL PDF](https://aclanthology.org/2024.acl-long.692.pdf)

**SymGen**: Torroba Hennigen, L., Shen, S., Nrusimha, A., Gapp, B., Sontag, D., Kim, Y. "Towards Verifiable Text Generation with Symbolic References." arXiv 2311.09188 (v2, 15 Apr 2024). The arXiv page lists no venue. I believe it appeared at COLM 2024, but this is **unverified**; check it.
- (stated) Mechanism C. The LLM is prompted to "use {{ field }} to refer to a field in the data" (Jinja syntax), e.g. `{{ data.box_score.shabazz_napier.fgm }}`. "The references are then rendered using a parser." Unresolvable references render as "undefined". A total parse failure gives "The text is not available." (§2, §3.1). — [arXiv HTML](https://arxiv.org/html/2311.09188v2)

**Code-executing agents (Code Interpreter style)**
- (stated) Data-Copilot (Zhang, W., Shen, Y., Lu, W., Zhuang, Y. arXiv 2306.07209, v8 May 2025):
  - The LLM designs reusable interfaces offline. At runtime it outputs a JSON workflow of interface calls.
  - For uncovered requests it "would generate raw code directly or generate a combination of raw code and interfaces" (§2.2).
  - Output: "graphics, tables, and descriptive text" plus "a comprehensive summary of the entire workflow" (App. A).
  - The paper does not say how numbers in the descriptive text are tied to interface outputs. — [arXiv HTML](https://arxiv.org/html/2306.07209v8)
- (stated) TableGPT2 (Zhejiang Univ. et al., author list not verified here; arXiv 2411.02059, Nov 2024):
  - The agent generates "SQL queries to fetch the data and Python code to process or visualize it", executed in an iPython sandbox (§6, §6.3).
  - It "continues the workflow based on the returned results" (§6).
  - No dedicated step for formatting the final answer and no numeric-hallucination check is described. — [arXiv HTML](https://arxiv.org/html/2411.02059v3)
- (stated) DataLab (Weng, L. et al. *ICDE 2025*, pp. 4346–4359. DOI 10.1109/ICDE65448.2025.00326. Vault key `wengDataLabUnifiedPlatform2025`, candidate, unverified, precteno: ne):
  - Not a text-grounding mechanism per se. Agents pass results in a **structured information unit**: "Data Source, Role, Action, Description, Content, and Timestamp".
  - Motivation: "the data retrieved by a SQL writing agent must be accurately conveyed to a chart generation agent", and unstructured NL "can lead to distortions" (pp. 4347, 4352 of the proceedings; vault PDF pp. 2, 7). — [DOI](https://doi.org/10.1109/ICDE65448.2025.00326)

**Other relevant systems (light coverage)**
- (stated) Talk2Data (Tongji Univ.; author list not verified here; arXiv 2107.14420). Pre-LLM. Decomposes a question into sub-questions, searches for "data facts", and shows each as a chart with "an automatically generated caption" (mechanism A). Note that a different 2025 "Talk2Data" (arXiv 2511.18405) is an unrelated multimodal LLM agent. — [arXiv](https://arxiv.org/pdf/2107.14420)
- (stated) Narrative Player (Shao, Z., Shen, L., Li, H., Shan, Y., Qu, H., Wang, Y., Chen, S. *IEEE TVCG*, 2025. arXiv 2410.03268. DOI per OpenAlex 10.1109/TVCG.2025.3530512, unverified). Works in the reverse direction: it takes an existing narrative and its table, and uses LLMs and embeddings to *extract* data facts from the text for visualization. It does not generate numbers. — [arXiv](https://arxiv.org/abs/2410.03268v2)
- (stated) InsightLens (Weng, L. et al., arXiv 2404.01644). An LLM agent "extracts insights from LLMs' raw responses, and associates them with relevant evidence" (code, data, charts) in conversational analysis. It is a provenance/navigation layer, not a number-grounding mechanism. — [arXiv](https://arxiv.org/html/2404.01644v2)
- (stated) Data Formulator 2 (Wang, C., Lee, B., Drucker, S., Marshall, D., Gao, J. *CHI 2025*. arXiv 2408.16119). The AI "only needs to generate data transformation code". Output is charts, not narrative text, so no number-in-text mechanism applies. — [arXiv](https://arxiv.org/abs/2408.16119v2)
- (stated) InsightBench / AgentPoirot (Sahu, G. et al. *ICLR 2025*. arXiv 2407.06423). A benchmark of 100 datasets. The baseline agent asks questions, generates code to answer them, and summarizes findings. I did not verify how its numbers are grounded. — [arXiv](https://arxiv.org/html/2407.06423v4)

### Inferences
- (inference) Every system that reports measured gains in numeric faithfulness either (a) never lets the LLM produce a number (VOOL, QUIS, SymGen-rendered fields), or (b) gives the LLM pre-computed facts and instructs it only to verbalize (Satyrn, TaPERA, ChartInsighter). None of the "LLM reads raw table" systems (DataTales, DataNarrative) reports a measured numeric error rate low enough to rely on.
- (inference) Template systems (VOOL, QUIS, Talk2Data) are the extreme of mechanism A. They are fully faithful but rigid; the LLM-era variants add the LLM only as a stylistic rewriter (InsightPilot report, Satyrn), and that is where errors re-enter.

### Gaps
- DataNarrative: the exact prompt format of tables is not specified in the paper (per the fetch).
- InsightPilot: the paper does not say whether the LLM sees the numeric values when writing the report.
- Data-Copilot and TableGPT2: the papers do not describe how numbers in the final prose are tied to execution outputs. Only the GitHub code could answer this, and I did not inspect repos.
- I found no academic paper describing a "Text2Insight" or "NL2Insight" system specifically. "NL2Insight" appears as a *task name* in DataLab and InsightBench.
- I did not cover AutoDDG (dataset description generation) for lack of tool budget.

## Q2: Does any system let the LLM request a new computation (e.g. a difference of two values) during narration, and how?

### Takeaway
Yes, in three styles:
1. **Re-invoking analysis modules during iterative writing** (ChartInsighter Refining loop, TaPERA plan refinement). The writer's need triggers another module or program run.
2. **Expressions inside symbolic references** (SymGen, via Jinja variable assignment).
3. **Generating and executing code at any time** (Data-Copilot hybrid code, TableGPT2, Code Interpreter).

In Satyrn and VOOL, derived values are computed only if the engine's operation catalogue or modules include them, before writing. The narrator cannot ask for more.

### Cited Findings
- (stated) ChartInsighter, Refining step (§IV-B, p. 3739): the Writer drafts. Multi-Insighter "reanalyzes the insights and uses majority voting to confirm additional findings". "The system calls Multi-dimensional Relation Analysis Module again, which pinpoints the timeline to January 2008." The loop continues "until Multi-Insighter determines that no new insights remain uncovered". Maximum 5 iterations, typically 2–3 (p. 3743). — [DOI](https://doi.org/10.1109/TVCG.2025.3567122)
- (stated) TaPERA (§4.1–4.3): after each round of sub-answers, CoT prompting asks the LLM to decide whether the plan is final or to "refine and generate a revised plan". New sub-questions lead to new Python programs executed over the table. In effect, each derived value the narrative needs becomes a sub-question answered by code. — [ACL PDF](https://aclanthology.org/2024.acl-long.692.pdf)
- (stated) SymGen: "can also transform existing variables (e.g., adding up two numbers…) to create unavailable data in the source, while preserving references to the original variables" (Fig. 2 caption). "The syntax we use (Jinja) allows the creation of variables… and performing computation by referencing existing variables" (§5.2). Per the fetch, this is shown in the GSM8K math setup as separate assignment steps. — [arXiv HTML](https://arxiv.org/html/2311.09188v2)
- (stated) Data-Copilot: "would generate raw code directly or generate a combination of raw code and interfaces" for requests the interface library does not cover (§2.2). — [arXiv HTML](https://arxiv.org/html/2306.07209v8)
- (stated) Satyrn: derived values (Percent Change, Subtract, Divide, comparisons to average/median) are part of the analysis engine's operations, selected by blueprint before generation (App. D, Table 2). — [arXiv HTML](https://arxiv.org/html/2406.12069v2)
- (stated) VOOL: change between consecutive queries is computed by operator-specific modules (Assess, slice correlation, domain variance) (§4.3–4.7, p. 7). — [DOI](https://doi.org/10.1016/j.is.2024.102496)

### Inferences
- (inference) No paper I found has the narrating LLM issue a *typed* computation request (e.g. a tool call `diff(a, b)`) in the middle of a sentence, with the result inserted back. SymGen's Jinja expressions come closest: the computation is written inline and evaluated by the renderer. TaPERA's sub-question → program loop is the closest planned equivalent.
- (inference) Trend-direction words ("increased/decreased") are handled best when computed deterministically: ChartInsighter's patch segmentation, QUIS's Mann-Kendall trend test, VOOL's Assess labels. ChartInsighter's own taxonomy shows trend direction is the most frequent LLM error class (22.1%, see Q4).

### Gaps
- I did not verify whether SymGen allows arithmetic directly inside `{{ }}` in the data-to-text experiments, as opposed to only in the GSM8K setup.

## Q3: Does any system restrict the text to a precomputed set of facts and drop what is not supported?

### Takeaway
Several systems restrict by construction (VOOL, QUIS, Talk2Data, and Satyrn's fact list). Only some *check and repair* the text afterwards (ChartInsighter, DataNarrative, and STAT-TO-TEXT with executable checkers). None that I found automatically drops unsupported LLM sentences. Repair (ChartInsighter, DataNarrative) or human inspection (DataTales, ChartInsighter linking, SymGen) is the norm.

### Cited Findings
- (stated) VOOL selects a subset of precomputed insights under a word or time budget, using cost/interest/coverage optimization. Only their NL strings are vocalized (§3.2–3.3, pp. 4–6). Nothing else can enter the text. — [DOI](https://doi.org/10.1016/j.is.2024.102496)
- (stated) Satyrn defines a factual claim as one that "can be directly inferred from the facts in the context via an unambiguous analytic process". Claims are classed as factual, refuted, or confabulated. This is an evaluation rubric, not a runtime filter. — [arXiv HTML](https://arxiv.org/html/2406.12069v2)
- (stated) ChartInsighter's Self-Consistency Test revises sentences whose re-analysis disagrees. It does not drop them, and it covers only two error types (p. 3739). — [DOI](https://doi.org/10.1109/TVCG.2025.3567122)
- (stated) DataNarrative's evaluator produces a "revision plan" that the generator uses to "revise" or "further refine" (§4.2–4.3). — [ar5iv](https://ar5iv.labs.arxiv.org/html/2408.05346)
- (stated) STAT-TO-TEXT. Eida, M. M., Anand, G., Singh, A., Maskharashvili, A. (UIUC). "From Tables to Quantified Statements: Evaluating LLM Inference Generation through Executable Verification." arXiv 2609.23966, 21 Sep 2026, preprint.
  - LLMs generate quantified statements from statistical tables. "An LLM generated Python checker code which when executed verifies the corresponding truth conditions against the table" (Abstract).
  - The authors used it as an evaluation filter, reporting metrics "after Python-based verification" (Table 2). — [arXiv PDF](https://arxiv.org/pdf/2609.23966)
- (stated) TaPERA's answer generator is instructed not to reason anew. It does not filter, and the authors concede it "is based on prompting LLMs and cannot avoid hallucination in theory" (Limitations, pp. 12832–12833). — [ACL PDF](https://aclanthology.org/2024.acl-long.692.pdf)

### Inferences
- (inference) A design that both restricts and verifies would combine two parts, and no reviewed paper does both. First, a fixed set of computed facts, as in Satyrn or VOOL. Second, a cheap deterministic check that every number in the output matches a fact or reference, as in SymGen's renderer, which fails visibly with "undefined".

### Gaps
- I found no paper that reports a "drop unsupported sentence" policy with numbers.

## Q4: What evidence (numbers) exists that each mechanism reduces numeric hallucination?

### Takeaway
The strongest quantitative evidence for "compute first, LLM only verbalizes" comes from four papers:
- **Satyrn**: 86–89% factual claims, against 57.0% for GPT-4 Code Interpreter and 47.7% for plain GPT-4.
- **ChartInsighter**: hallucination rate of 0.14 per sentence, against 0.48 for GPT-4 and 1.63 for VL2NL.
- **TaPERA**: faithfulness 4.18/4.01 against at most 3.92/3.76, with only 12 of 234 errors caused by the answer generator.
- **SymGen**: references are 99.5–99.8% accurate, and verification takes 20% less time. Error detection does *not* improve: 80.83% with annotations vs. 80.00% without.

As a baseline, plain LLM data-to-text has an INCORRECT (contradicts data) error in 38–54% of outputs by human annotation (Kasner & Dušek).

### Cited Findings
- (stated) **Satyrn** (Table 1, §3.2). About 200 reports, over 3,200 claims, 8 domains. Two annotators, Krippendorff's α = 0.86.

  | Setup | Factual claims |
  |---|---|
  | Satyrn, Mistral-7B | 89.1% |
  | Satyrn, Mixtral-8x7B (4-bit) | 86.3% |
  | Satyrn, GPT-4 | 86.3% |
  | GPT-4 Code Interpreter (5 of 8 domains only) | 57.0% (33.7% refuted, 9.3% confabulated) |
  | Unaugmented GPT-4 | 47.7% (41.6% confabulated) |
  | Ablation "Satyrn-Table" (raw table instead of fact statements), Mistral-7B | 54.8% |
  | Ablation "Satyrn-Table", Mixtral | 62.8% |
  | Ablation "Satyrn-Table", GPT-4 | 83.2% |

  Code Interpreter "is often unable to correctly derive information from the data". — [arXiv HTML](https://arxiv.org/html/2406.12069v2)
- (stated) **ChartInsighter** (Table I, p. 3742). Hallucination rate is hallucinations per sentence. Semantic richness is the share of L2+L3 sentences. Human rating is on a 1–5 scale.

  | System | Hallucination rate (↓) | Semantic richness | Human rating |
  |---|---|---|---|
  | ChartInsighter | 0.14 | 0.75 | 3.79 |
  | GPT-4 (base model) | 0.48 | 0.74 | 2.86 |
  | VL2NL | 1.63 | 0.33 | 1.70 |

  VL2NL "frequently makes calculation errors when performing statistical operations (e.g., maxima, minima, medians), resulting in Numerical Value Error" (p. 3742). — [DOI](https://doi.org/10.1109/TVCG.2025.3567122)
- (stated) **ChartInsighter error taxonomy** (§III-C, pp. 3736–3737). 199 hallucination instances, from GPT-4, Claude-3, GPT-4o and LLaMA-3.1-70B on 20 real charts:

  | Error type | Share |
  |---|---|
  | Trend Direction Error | 22.1% |
  | Detail Omission | 22.1% |
  | Extremum Error | 12.6% |
  | Multidimensional Trend Error | 10.0% |
  | Proportion Perception Error | 9.1% |
  | Range Error | 4.0% |
  | Cyclicality Error | 3.5% |
  | Numerical Value Error | 3.0% |
  | Stability Error | 1.5% |

  The authors explain the low Numerical Value Error share: "The rarity of this error stems not from the fact that the LLM has strong numerical computation capabilities, but from the fact that it rarely includes insights that require numerical calculations in its summaries" (p. 3737). — [DOI](https://doi.org/10.1109/TVCG.2025.3567122)
- (stated) **TaPERA** (Table 2; page not pinned). Human Likert faithfulness on FeTaQA / QTSumm, 8 evaluators, 250 predictions per system, gpt-3.5-turbo-1106:

  | System | Faithfulness (FeTaQA / QTSumm) |
  |---|---|
  | TaPERA | 4.18 / 4.01 |
  | 0-shot | 3.84 / 3.37 |
  | Dater (best baseline) | 3.92 / 3.76 |
  | Ablation without Table Reasoner (no code execution) | 4.11 / 3.82 |
  | Ablation without Iterative Plan Refinement | 3.95 / 3.74 |

  Error attribution on 234 low-scored QTSumm outputs out of 1,078: 180 traced to the table reasoner, 77 to the content planner, and "only 12" to the answer generator. Swapping in a GPT-4 reasoner fixed 82 of the 180 (§6, pp. 12831–12832). — [ACL PDF](https://aclanthology.org/2024.acl-long.692.pdf)
- (stated) **SymGen** (§4.1–4.2, Table 7). 60 Prolific annotators in the human study.

  | Measure | SymGen | Baseline |
  |---|---|---|
  | Reference accuracy, GPT-3.5-16K | 99.77% | 35.40% (regex baseline) |
  | Reference accuracy, GPT-4-32K | 99.52% | 46.10% (regex baseline) |
  | Time to verify | 1.98 min | 2.50 min (−20%) |
  | Error-detection accuracy | 80.83% | 80.00% |
  | Confidence (1–5) | 4.63 | 4.44 |

  The authors note "it cannot completely ensure the avoidance of hallucinations" in the surrounding text. — [arXiv HTML](https://arxiv.org/html/2311.09188v2)
- (stated) **DataNarrative**:
  - Ablation (Table 7, 100 stories, Gemini-1.5-pro judge): "w/o Verification" loses 73%, wins 22%, ties 5% against the full framework.
  - Human Factual Correctness, Agentic vs. Direct (GPT-4o): 75% / 11% / 14% (Table 5; the fetch did not label which is win/loss/tie, so check the table).
  - No numeric error rate is given. The authors report residual factual errors, e.g. a value of "42%" where the table has 59%, and an average of 55% where it should be 53.8%. They say "most factual error occurs in the 'Visualization Specifications'" (§5.5, App. D). — [ar5iv](https://ar5iv.labs.arxiv.org/html/2408.05346)
- (stated) **DataLab** inter-agent communication ablation (Table III, 100 Tencent questions):

  | Setting | Accuracy | Success rate |
  |---|---|---|
  | Full (S3) | 84% | 92% |
  | Unstructured NL messages (S2) | 79% | 85% |
  | No information-sharing protocol (S1) | 56% | 73% |

  — [DOI](https://doi.org/10.1109/ICDE65448.2025.00326)
- (stated) **Data-Copilot** answer-table accuracy, judged by GPT-4o against human-labelled tables, with gpt-3.5-turbo: Direct-Code 28.5 ±2.1 vs. Data-Copilot 70.2 ±2.5 (Table 3). With GPT-4o: 73.6 vs. 77.9 (Table 2). This measures dataframe correctness, not prose numbers. — [arXiv HTML](https://arxiv.org/html/2306.07209v8)
- (stated) **STAT-TO-TEXT** (Table 3, 30 tables per model). Checker-measured accuracy against human-annotated accuracy:

  | Model | Checker | Human | Agreement |
  |---|---|---|---|
  | LLaMA-3.1-8B | 46.67% | 56.33% | 79.67% |
  | LLaMA-3.1-70B | 68.33% | 75.33% | 91.67% |
  | GPT-OSS-20B | 89.00% | 92.33% | 96.00% |
  | GPT-OSS-120B | 94.33% | 96.50% | 97.50% |
  | Overall | 74.58% | 80.13% | 91.21% |

  This shows executable verification tracks human judgement well, but statement accuracy depends heavily on model size. — [arXiv PDF](https://arxiv.org/pdf/2609.23966)
- (stated) **Baseline LLM data-to-text error rates.** Kasner, Z., Dušek, O. "Beyond Traditional Benchmarks: Analyzing Behaviors of Open LLMs on Data-to-Text Generation." *ACL 2024 (long)*, ACL Anthology 2024.acl-long.651. arXiv 2401.10186. (Czech authors, ÚFAL MFF UK.)
  - Word-level error annotation by humans and a GPT-4 metric. Category INCORRECT means "The fact in the text contradicts the data."
  - Share of outputs with at least one INCORRECT error, by human annotation: Llama 2 53.2%, Mistral 53.6%, Zephyr 46.8%, GPT-3.5 38.0%.
  - Over 80% of open-LLM outputs contain some semantic error.
  - No separate analysis of numeric or calculation errors. — [arXiv HTML](https://arxiv.org/html/2401.10186v3); [ACL Anthology](https://preview.aclanthology.org/setup/2024.acl-long.651)
- (stated) **VOOL vs. ChatGPT apps**: qualitative only (errors highlighted in red in Table 8). With code execution, averages and quantiles were correct, but "free interpretation" still produced errors (pp. 10–11). — [DOI](https://doi.org/10.1016/j.is.2024.102496)

### Inferences
- (inference) Three results together suggest the dominant residual error source is *what to compute* (wrong program or plan), not *copying computed numbers into prose*:
  - Satyrn: 86–89% factual with fact statements vs. 54.8–83.2% with a raw table, same models.
  - TaPERA: only 12 of 234 errors from the answer generator.
  - VOOL: code execution makes averages and quantiles correct.
- (inference) The ChartInsighter taxonomy implies that LLMs avoid computing and hallucinate *qualitative* derived claims instead. Trend direction and extrema together account for 34.7% of errors. This argues for computing trend labels and extremum flags deterministically, not just numbers.
- (inference) SymGen's null result on error detection (80.83% vs. 80.00%) means reference annotation mainly saves verification time. It does not make users catch more errors.

### Gaps
- No reviewed paper isolates the error rate of *derived numbers* (differences, percentages) computed by the LLM vs. by code. Satyrn notes the absence explicitly in its evaluation design (per the fetch).
- InsightPilot, QUIS, Data Formulator 2, TableGPT2 and LIDA report no numeric-faithfulness metric for generated text.
- DataNarrative reports no hallucination counts in its error analysis of 100 stories.
- Venues to confirm in Zotero: SymGen (COLM 2024?), Satyrn (arXiv only?), QUIS (EMNLP Industry 2024 vs. AAAI version), and the author lists of DataNarrative and QUIS.
