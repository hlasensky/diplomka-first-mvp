# NLP methods for generating text whose numbers are faithful to structured data and computed results

Scope: generation-side methods, 2017–2026. Status labels used below:
- **[verified]**: bibliographic details and quoted claims were checked against the primary page (arXiv abstract, ACL Anthology, ar5iv full text) in this session.
- **[unverified]**: the work is relevant and is cited from background knowledge, but its details were NOT checked in this session. It must be checked before it goes into the thesis.

Vault/bib status (checked by grep of `thesis/projekt-20-literatura-bibliography.bib`): of the works below, only ReAct (`yaoReActSynergizingReasoning2023a`) and ChartInsighter (`wangChartInsighterApproachMitigating2025`) are already in the bib. Every other work is new. If adopted, each needs a source note with `status: candidate`, `verified: false`.

---

## Q0 (Objective 1). How often do neural and LLM data-to-text systems get numbers wrong?

### Takeaway
Numbers are the most frequent single error type in neural data-to-text. On RotoWire, human annotation found about 20 accuracy errors per ~289-word story, and 184 of the 418 errors were NUMBER errors. Fluent zero-shot open LLMs (7B) still produced a semantic error in about 80% of outputs. On every benchmark covered here (ToTTo, SciGen, numericNLG, Chart-to-Text, TaTa), outputs are far less faithful than human references. The more reasoning a benchmark demands (arithmetic, comparisons, trends), the larger the gap.

### Cited Findings
**RotoWire (sports summaries; pre-LLM neural systems)**
- [verified] Thomson, C. & Reiter, E. (2020). "A Gold Standard Methodology for Evaluating Accuracy in Data-To-Text Systems." *Proc. INLG 2020*, pp. 158–168. DOI 10.18653/v1/2020.inlg-1.22, arXiv:2011.03992.
  - Quote: "We found a total of 418 accuracy errors in the 21 stories." By type: NUMBER 184, NAME 105, WORD 80, CONTEXT 19, NOT_CHECKABLE 6, OTHER 3, no majority 21. NUMBER is the largest category. — [ar5iv 2011.03992](https://ar5iv.labs.arxiv.org/html/2011.03992); [ACL Anthology](https://aclanthology.org/2020.inlg-1.22)
  - Per-system errors per story (Table 2): Wiseman et al. (2017) total 20.3 / number 9.3 / word 5.0; Puduppully et al. (2019) total 20.9 / number 10.9 / word 4.0; Rebuffel et al. (2020) total 15.0 / number 6.0 / word 2.6. The authors warn that the systems were run on different games, so the table is not a valid ranking. — [ar5iv 2011.03992](https://ar5iv.labs.arxiv.org/html/2011.03992)
  - Quote: "the number of accuracy errors made by all three systems is far higher than would be acceptable in a published sports story". An acceptable rate "almost certainly would need to be less than one error per story." — [ar5iv 2011.03992](https://ar5iv.labs.arxiv.org/html/2011.03992)
  - WORD-error examples (from the paper's constructed Figure 1, not from the study data): "strong" when the team did not do well, "out-scored" when the opponent had the higher score, "leading" when the player did not lead. These are the "correct number, wrong evaluative or comparative word" failure. — [ar5iv 2011.03992](https://ar5iv.labs.arxiv.org/html/2011.03992)
  - Follow-up: Thomson, Reiter & Sundararajan, "Evaluating factual accuracy in complex data-to-text," *Computer Speech & Language* (2023), [author manuscript](https://abdn.elsevierpure.com/files/225283176/Thomson_etal_CSL_Evaluating_factual_accuracy_AAM.pdf). Its numbers were not extracted in this session.

**Open LLMs, zero-shot (2024)**
- [verified] Kasner, Z. & Dušek, O. (2024). "Beyond Traditional Benchmarks: Analyzing Behaviors of Open LLMs on Data-to-Text Generation." *ACL 2024* (long), arXiv:2401.10186. The authors used Quintd to collect fresh structured data from public APIs, which avoids training-data contamination. They tested Llama 2, Mistral and Zephyr (7B).
  - v1 abstract: "80% of outputs of open LLMs contain a semantic error according to human annotators (91% according to GPT-4)". Outputs were fluent; semantic accuracy was the main problem. — [arXiv 2401.10186](https://www.arxiv.org/abs/2401.10186). Caveat: the search summary could not confirm that the ACL camera-ready keeps the same percentages.

**ToTTo (controlled table-to-text)**
- [verified, blog-level] Parikh et al. (2020), ToTTo, EMNLP 2020, arXiv:2004.14373.
  - The Google Research blog says the top baseline "appears to hallucinate information ~20% of the time". Its table lists faithfulness of 93.6 for expert references vs 76.2 for BERT-to-BERT overall, and 91.4 vs 74.2 on the challenge set. The paper's human evaluation rates 500 outputs per model and counts a sentence as faithful only if all information is supported. — [Google blog](https://ai.googleblog.com/2021/01/totto-controlled-table-to-text.html); [arXiv 2004.14373](https://arxiv.org/pdf/2004.14373)

**SciGen (scientific tables, arithmetic reasoning)**
- [verified, abstract-level] Moosavi, Rücklé, Roth & Gurevych (2021). "SciGen: a Dataset for Reasoning-Aware Text Generation from Scientific Tables." *NeurIPS 2021 Datasets & Benchmarks*, arXiv:2104.08296.
  - Descriptions "require arithmetic reasoning". Adding high-quality unsupervised data "improves the correctness and reduces the hallucination ... however, the ability of state-of-the-art models is still severely limited". Common metrics cannot "properly discriminate the outputs of reasoning-aware text generation." — [NeurIPS virtual](https://neurips.cc/virtual/2021/29913); [arXiv](https://arxiv.org/abs/2104.08296v1)

**numericNLG (analytical table descriptions)**
- [verified, abstract-level] Suadaa, Kamigaito, Funakoshi, Okumura & Takamura (2021). "Towards Table-to-Text Generation with Numerical Reasoning." *ACL-IJCNLP 2021*, pp. 1451–1465. DOI 10.18653/v1/2021.acl-long.115.
  - They fine-tune a pretrained LM with a copy mechanism that uses general placeholders to reduce hallucination. The abstract concedes the model still lacks full fidelity to the table. — [ACL Anthology](https://aclanthology.org/2021.acl-long.115/)

**Chart-to-Text**
- [verified, snippet-level] Kantharaj et al. (2022). "Chart-to-Text: A Large-Scale Benchmark for Chart Summarization." *ACL 2022*, arXiv:2203.06486.
  - The best models are fluent with reasonable BLEU "they also suffer from hallucinations and factual errors" and have trouble explaining complex trends. Human evaluation covered 150 Statista charts. — [ACL Anthology](https://aclanthology.org/2022.acl-long.277/)
  - Follow-up (INLG 2023, "Tackling Hallucinations in Neural Chart Summarization"): in a manual check of 50 summaries from a T5 model, 4 had intrinsic and 11 had extrinsic hallucinations. — [ar5iv 2308.00399](https://ar5iv.labs.arxiv.org/html/2308.00399)

**TaTa (multilingual, reasoning-heavy)**
- [verified, snippet-level] Gehrmann et al. (2023). "TaTA: A Multilingual Table-to-Text Dataset for African Languages." *Findings of EMNLP 2023*, arXiv:2211.00142.
  - Over 70% of references require reasoning. Fewer than half of the mT5-XXL outputs were judged acceptable in human evaluation. — [ACL Anthology](https://aclanthology.org/2023.findings-emnlp.118); [arXiv](https://arxiv.org/pdf/2211.00142)

**LogicNLG (logically entailed statements; superlatives and comparisons)**
- [verified] Chen, W., Chen, J., Su, Y., Chen, Z. & Wang, W. Y. (2020). "Logical Natural Language Generation from Open-Domain Tables." *ACL 2020*, arXiv:2004.10404.
  - Findings: "Pre-Trained LM can significantly boost both the fluency and logical fidelity metrics" and "RL and Adversarial Training are trading fluency for fidelity". Coarse-to-fine generation partly alleviates the problem. The task "poses challenges to the existing monotonic generation frameworks" because logical order differs from word order. — [arXiv 2004.10404](https://arxiv.org/abs/2004.10404)
- [verified, abstract-level] Zhao, Y., Zhang, H., Si, S., Nan, L., Tang, X. & Cohan, A. (2023). "Investigating Table-to-Text Generation Capabilities of LLMs in Real-World Information Seeking Scenarios." *EMNLP 2023 Industry Track*, arXiv:2305.14987.
  - GPT-4 "can effectively serve as a table-to-text generator, evaluator, and feedback generator". Open models (Tulu, LLaMA-2) trail by a significant margin. Benchmarks: LogicNLG, LoTNLG, FeTaQA, F2WTQ. — [arXiv 2305.14987](https://arxiv.org/abs/2305.14987)
- [verified, abstract-level] Eida, Anand, Singh & Maskharashvili (2026). "From Tables to Quantified Statements: Evaluating LLM Inference Generation through Executable Verification." *INLG 2026*, pp. 351–368 (Anthology ID 2026.inlg-long.19), arXiv:2609.23966.
  - LLM outputs "may remain logically unsupported". An LLM-generated Python checker verifies the truth conditions of each quantified statement against the table, and it "closely aligns with human judgments". GPT-OSS-120B was the most faithful of four open-weight models. — [ACL Anthology](https://aclanthology.org/2026.inlg-long.19/); [arXiv](https://arxiv.org/abs/2609.23966)

**Numbers as a hallucination class in general LLMs**
- [snippet-level] HALoGEN (ACL 2025): even the best models produce hallucinations in up to 86% of atomic facts, depending on domain. — [ACL Anthology 2025.acl-long.71](https://aclanthology.org/2025.acl-long.71/)
- [snippet-level] A hallucination taxonomy (Findings EMNLP 2023) lists a "Numeric Nuisance" type: wrong dates, ages, monetary values. — [2023.findings-emnlp.182](https://aclanthology.org/2023.findings-emnlp.182.pdf)
- [snippet-level] "Verbatim Data Transcription Failures in LLM Code Generation" (arXiv:2601.03640): LLMs do not reliably copy exact numeric data. The authors recommend that the LLM plan while deterministic tools emit and verify exact values. — [arXiv 2601.03640](https://arxiv.org/pdf/2601.03640)

### Inferences
- Error counts in the 20-per-story range, plus about 80% of open-LLM outputs containing an error, mean that "ask the LLM to restate numbers from context" cannot be used where users must verify results. Thomson & Reiter's acceptability bar is under 1 error per text.
- The WORD category is not negligible: 80 of 418 errors, about 19%. Even if every digit were guaranteed correct, about a fifth of the observed errors (wrong comparative or evaluative words) would remain.

### Gaps
- I did not extract numeric human-evaluation tables for Chart-to-Text, SciGen, numericNLG (the PDF was not readable via fetch), LogicNLG (SP-Acc/NLI-Acc), or LoTNLG.
- I found no study that isolates number-error rates for frontier LLMs (GPT-4-class) on RotoWire-style long data-to-text using the Thomson & Reiter protocol in this session.

---

## Q1. Which method best guarantees that no number in the text is computed by the LLM, while still allowing derived values?

### Takeaway
Two things combined give the strongest guarantee in the literature. (1) The surface text references values symbolically, through templates, placeholders or copy slots, and deterministic code fills them. (2) Every derived value comes from deterministic execution: either pre-executed operations or a program or logical form that the LLM writes or selects and the engine runs. Template distillation reduced unfaithfulness from 83% to 0% out of domain. Program- and solver-based reasoning (PAL, PoT, Faithful CoT, TaPERA) moves computation out of the LLM with large accuracy gains. None of these alone guarantees that the final prose does not retype or alter a number. That requires placeholder substitution plus a post-hoc check.

### Cited Findings
**Template and placeholder generation (value-level guarantee)**
- [verified] Zhang, T., Lee, M., Li, L., Shen, E. & Hashimoto, T. B. (2022). "TempLM: Distilling Language Models into Template-Based Generators." arXiv:2205.11055 (preprint; no peer-reviewed venue on the arXiv page).
  - Template systems give "strong guarantees of faithfulness at the cost of fluency". TempLM "reduces a finetuned BART model's unfaithfulness rate from 83% to 0%" in an out-of-domain evaluation (E2E, SynthBio). — [arXiv 2205.11055](https://arxiv.org/abs/2205.11055)
- [verified] Wiseman, S., Shieber, S. M. & Rush, A. M. (2018). "Learning Neural Templates for Text Generation." *EMNLP 2018*, arXiv:1808.10122.
  - An HSMM decoder learns discrete latent templates, which makes generation interpretable and controllable, with performance close to encoder-decoder baselines. — [arXiv 1808.10122](https://arxiv.org/abs/1808.10122)
- [verified, abstract-level] numericNLG (Suadaa et al., 2021): a copy mechanism with "general placeholders" to reduce hallucinated content; fidelity is still incomplete. — [ACL Anthology](https://aclanthology.org/2021.acl-long.115/)
- [snippet-level] Template-constrained decoding (alternating forced template text with free slots) guarantees structure, but placeholders "can still be filled with wrong content". — [arXiv 2606.09395](https://arxiv.org/html/2606.09395v1). This is a software-engineering structured-output study, not data-to-text.

**Deterministic computation of derived values**
- [verified] Gao, L., Madaan, A., Zhou, S., Alon, U., Liu, P., Yang, Y., Callan, J. & Neubig, G. (2022/2023). "PAL: Program-aided Language Models." arXiv:2211.10435. The arXiv page lists no venue; ICML 2023 is [unverified].
  - PAL with Codex achieves state-of-the-art few-shot GSM8K, "surpassing PaLM-540B which uses chain-of-thought by absolute 15% top-1". Evaluated across 13 BIG-Bench Hard tasks and others. — [arXiv 2211.10435](https://arxiv.org/abs/2211.10435)
- [verified] Chen, W., Ma, X., Wang, X. & Cohen, W. W. (2023). "Program of Thoughts Prompting: Disentangling Computation from Reasoning for Numerical Reasoning Tasks." *TMLR 2023*, arXiv:2211.12588.
  - Evaluated on GSM, AQuA, SVAMP, TabMWP, MultiArith, FinQA, ConvFinQA and TATQA: "PoT can show an average performance gain over CoT by around 12% across all the evaluated datasets." — [arXiv 2211.12588](https://arxiv.org/abs/2211.12588)
- [verified] Lyu, Q., Havaldar, S., Stein, A., Zhang, L., Rao, D., Wong, E., Apidianaki, M. & Callison-Burch, C. (2023). "Faithful Chain-of-Thought Reasoning." *IJCNLP-AACL 2023*, arXiv:2301.13379.
  - Two stages: the LM translates the query into a symbolic chain, and a deterministic solver executes it. Faithful CoT beats CoT on 9 of 10 benchmarks, with relative gains of 6.3% (math word problems), 3.4% (planning), 5.5% (multi-hop QA) and 21.4% (relational inference). The motivation: "the generated reasoning chain does not necessarily reflect how the model arrives at the answer." — [arXiv 2301.13379](https://arxiv.org/abs/2301.13379)
- [verified, abstract-level] Zhao, Y., Chen, L., Cohan, A. & Zhao, C. (2024). "TaPERA: Enhancing Faithfulness and Interpretability in Long-Form Table QA by Content Planning and Execution-based Reasoning." *ACL 2024*, pp. 12824–12840. DOI 10.18653/v1/2024.acl-long.692.
  - A QA-based content planner decomposes the question. An execution-based reasoner writes Python per sub-question. An answer generator writes the paragraph from the program outputs. On QTSUMM it significantly improves accuracy and truthfulness, and long-form answers stay consistent with program outputs. Users can edit content plans. — [ACL Anthology](https://aclanthology.org/2024.acl-long.692)
  - This is the closest published analogue to "LLM plans → engine computes → text uses results".

### Inferences
- The guarantee "no number in the text is computed by the LLM" is structural only if the LLM's output channel cannot contain numerals. That means a placeholder or reference syntax that code fills, plus a validator that rejects stray digits. Program-aided methods (PAL, PoT, TaPERA) guarantee the computation but not the transcription: their answer generator still writes numbers as text. TempLM's 83%→0% shows that removing value generation from the model is what closes the gap.
- The strongest design combines the two lines. The LLM selects or writes the computation (an operation from a fixed vocabulary, or a validated program), the engine executes it, and the final text cites results by ID, with code substituting the values.

### Gaps
- I found no peer-reviewed LLM-era (2023–2026) paper that evaluates "LLM writes `{ref}` placeholders, code fills values" specifically for data-to-text or analytical answers, with error rates. Two targeted searches on ACL Anthology and arXiv returned nothing direct. This looks like a real gap in the literature, or at least it is not indexed under these terms.
- TaPERA's exact numbers (accuracy/truthfulness on QTSUMM) were not extracted.

---

## Q2. How are derived values handled: precomputed exhaustively, computed by an LLM-written program, or by a fixed operation vocabulary that the LLM selects and the engine executes?

### Takeaway
All three strategies appear in the literature:
- **Pre-executed operations** (OpAtt; numericNLG placeholders; RotoWire-style content selection over records).
- **Free programs written by the LLM**: PAL, PoT, Binder, TaPERA, with DATER/TabSQLify as [unverified] examples.
- **A fixed operation vocabulary or logical-form language** that the model emits and an executor runs:
  - FinQA DSL: 10 operations.
  - Logic2Text and LogicNLG logical forms.
  - Chain-of-Table: 5 table operations.
  - Automatic logical forms (TlT): +30 fidelity points.

The fixed vocabulary trades coverage for verifiability. Free programs trade verifiability for coverage.

### Cited Findings
**(a) Precomputed / pre-executed operations**
- [verified] Nie, F., Wang, J., Yao, J.-G., Pan, R. & Lin, C.-Y. (2018). "Operation-guided Neural Networks for High Fidelity Data-To-Text Generation." *EMNLP 2018*, pp. 3879–3889. DOI 10.18653/v1/D18-1422.
  - Motivation: inconsistency is "especially problematic in domains requiring inference or calculations". OpAtt uses pre-executed symbolic operations, gating and a quantization module for operation results. It "improves the fidelity of the generated texts to the input structured data" on two sports datasets. Exact numbers are not on the abstract page. — [ACL Anthology](https://aclanthology.org/D18-1422/)
- [unverified] Puduppully, R., Dong, L. & Lapata, M. (2019). "Data-to-Text Generation with Content Selection and Planning." *AAAI 2019*, arXiv:1809.00582. The model selects records and orders a content plan, then generates. Thomson & Reiter's numbers show it still made about 10.9 number errors per story (see Q0).
- [unverified] Wiseman, S., Shieber, S. M. & Rush, A. M. (2017). "Challenges in Data-to-Document Generation." *EMNLP 2017*, arXiv:1707.08052. Introduces RotoWire and the extractive metrics (relation generation, content selection, content ordering). It uses copy-attention.

**(b) LLM-written programs, executed**
- [verified] PAL, PoT, Faithful CoT and TaPERA (see Q1).
- [verified] Cheng, Z., Xie, T., Shi, P., Li, C., Nadkarni, R., Hu, Y., Xiong, C., Radev, D., Ostendorf, M., Zettlemoyer, L., Smith, N. A. & Yu, T. (2023). "Binding Language Models in Symbolic Languages" (Binder). *ICLR 2023*, arXiv:2210.02875.
  - Codex is "both the program parser and the underlying model called by the API during execution". It places LM API calls inside SQL/Python where the symbolic language cannot answer alone. It uses "dozens of annotations as in-context exemplars without any training." — [arXiv 2210.02875](https://arxiv.org/abs/2210.02875)
  - Note: Binder deliberately lets the LM compute or extract values inside the program through API calls. That breaks the "no LLM-computed number" property unless those calls are restricted.
- [unverified] DATER (Ye et al., SIGIR 2023, arXiv:2301.13808): decomposes evidence and questions, with SQL for sub-answers. TabSQLify (Nahid & Rafiei, NAACL 2024): an SQL-based table decomposition before answering. Chain of Code (Li et al., ICML 2024, arXiv:2312.04474): code with LM-emulated execution of non-executable lines.

**(c) Fixed operation vocabulary / logical forms**
- [verified] Chen, Z., Chen, W., Smiley, C., Shah, S., Borova, I., Langdon, D., Moussa, R., Beane, M., Huang, T.-H., Routledge, B. & Wang, W. Y. (2021). "FinQA: A Dataset of Numerical Reasoning over Financial Data." arXiv:2109.00122. EMNLP 2021 is [unverified]; ar5iv shows no venue.
  - DSL: "There are 6 mathematical operations: add, subtract, multiply, divide, greater, exp" and "4 table aggregation operations table-max, table-min, table-sum, table-average."
  - Execution accuracy: FinQANet (RoBERTa-large) 61.24, human experts 91.16, general crowd 50.68. — [ar5iv 2109.00122](https://ar5iv.labs.arxiv.org/html/2109.00122)
- [verified] Chen, Z., Chen, W., Zha, H., Zhou, X., Zhang, Y., Sundaresan, S. & Wang, W. Y. (2020). "Logic2Text: High-Fidelity Natural Language Generation from Logical Forms." *Findings of EMNLP 2020*, arXiv:2004.14579.
  - 10,753 descriptions paired with logical forms. Text is generated from executable logical forms over table rows rather than from the raw table. — [arXiv 2004.14579](https://arxiv.org/abs/2004.14579)
  - The logic-type list (count, superlative, comparative, aggregation, majority, unique, ordinal) is [unverified]: it was not shown on the abstract page.
- [verified] Alonso, I. & Agirre, E. (2024). "Automatic Logical Forms improve fidelity in Table-to-Text generation." *Expert Systems with Applications* 238(D), 121869, arXiv:2310.17279.
  - Pipeline: table + selected content → automatic logical forms → text. Reports "an increase in fidelity of 30 points over a comparable system not using LFs". Remaining challenges, in order of impact: automatic content selection, then Logic-to-Text generation, then (less) Table-to-Logic parsing. — [arXiv 2310.17279](https://arxiv.org/abs/2310.17279)
- [verified] Wang, Z., Zhang, H., Li, C.-L., Eisenschlos, J. M., Perot, V., Wang, Z., Miculicich, L., Fujii, Y., Shang, J., Lee, C.-Y. & Pfister, T. (2024). "Chain-of-Table: Evolving Tables in the Reasoning Chain for Table Understanding." *ICLR 2024*, arXiv:2401.04398.
  - Five atomic operations: f_add_column, f_select_row, f_select_column, f_group_by, f_sort_by. Quote: "f_add_column() adds a new column to the table to store intermediate reasoning or computational results."
  - Accuracy (Table 1):

    | Method | PaLM 2 TabFact | PaLM 2 WikiTQ | GPT-3.5 TabFact | GPT-3.5 WikiTQ |
    |---|---|---|---|---|
    | Chain-of-Table | 86.61 | 67.31 | 80.20 | 59.94 |
    | Dater | 84.63 | 61.48 | 78.01 | 52.81 |
    | Binder | 76.98 | 54.88 | 79.17 | 56.74 |

    — [ar5iv 2401.04398](https://ar5iv.labs.arxiv.org/html/2401.04398)
- [unverified] TAT-QA (Zhu et al., ACL 2021, arXiv:2105.07624): hybrid table-text financial QA with arithmetic answer derivation. TAPEX (Liu et al., ICLR 2022, arXiv:2107.07653): pretrains by learning a neural SQL executor. In TAPEX the model emulates execution, so numbers are again LM-produced.

**Content planning (choosing which values and operations appear)**
- [verified] Su, Y., Vandyke, D., Wang, S., Fang, Y. & Collier, N. (2021). "Plan-then-Generate: Controlled Data-to-Text Generation via Planning." *Findings of EMNLP 2021*, arXiv:2108.13740.
  - The model "is able to control both the intra-sentence and inter-sentence structure of the generated output" (ToTTo, WebNLG) and improves quality and diversity. — [arXiv 2108.13740](https://arxiv.org/abs/2108.13740)

### Inferences
- **Fixed vocabulary.** Every result is auditable: the operation name and arguments are the provenance. On FinQA, Chain-of-Table and TlT, constraining reasoning to a small typed operation set already matches or beats free-form approaches. The cost is coverage: anything outside the vocabulary needs a fallback.
- **Free programs.** These give the largest coverage gains (PoT about +12% over CoT; PAL +15 points absolute on GSM8K). They need sandboxing and validation, and some variants (Binder, Chain of Code, TAPEX, Chain-of-Table's f_add_column if its values are LM-filled) re-introduce LM-computed values.
- **Exhaustive precomputation** (OpAtt style). It only scales when the space of derived values is small, as with fixed sports-stat differences. For an OLAP setting it becomes content selection over a combinatorial space; Alonso & Agirre rank content selection as the hardest remaining problem.

### Gaps
- Whether Chain-of-Table's f_add_column values are filled by the LLM or by code was not verified in this session. Read Appendix A of arXiv:2401.04398.
- I found no head-to-head study that compares the three strategies on the same data-to-text benchmark with number-level error rates.

---

## Q3. What are the known failure modes of each approach?

### Takeaway
- **Wrong number** is fixed by symbolic substitution and execution.
- **Wrong words around correct numbers** (direction, comparatives, evaluations, context) remain. They were about 19% of RotoWire errors.
- **Wrong slot or wrong content in a slot**: placeholders constrain form, not which value goes where.
- **Wrong program or logical form**: FinQA execution accuracy is 61 vs 91 for experts.
- **Content-selection errors**: choosing the wrong facts to verbalize.
- **Fluency loss**: templates, and RL trading fluency for fidelity.
- **Ordering problems**: monotonic generation vs logical order.
- **Attribution that does not match the answer.**

### Cited Findings
**Correct number, wrong word**
- [verified] WORD errors: 80 of 418, and CONTEXT errors: 19 of 418 in RotoWire outputs. Examples include "out-scored", "leading" and "strong" used incorrectly. — [ar5iv 2011.03992](https://ar5iv.labs.arxiv.org/html/2011.03992)

**Template and placeholder pitfalls**
- [verified] Templates are faithful but less fluent: "strong guarantees of faithfulness at the cost of fluency" (TempLM). — [arXiv 2205.11055](https://arxiv.org/abs/2205.11055)
- [snippet-level] Template-constrained decoding: output matches the pattern, but "placeholders can still be filled with wrong content". — [arXiv 2606.09395](https://arxiv.org/html/2606.09395v1)
- [verified, abstract-level] numericNLG still lacks full fidelity even with placeholder copying. — [ACL Anthology](https://aclanthology.org/2021.acl-long.115/)

**Program and logical-form pitfalls**
- [verified] Wrong programs: FinQANet execution accuracy is 61.24 vs 91.16 for human experts. — [ar5iv 2109.00122](https://ar5iv.labs.arxiv.org/html/2109.00122)
- [verified] Error budget in an LF pipeline: content selection matters most, then Logic-to-Text, then Table-to-Logic. — [arXiv 2310.17279](https://arxiv.org/abs/2310.17279)
- [verified] Binder executes LM calls inside programs, which is a route for LM-computed values. — [arXiv 2210.02875](https://arxiv.org/abs/2210.02875)
- [verified] CoT text can diverge from the actual computation ("does not necessarily reflect how the model arrives at the answer"). That is the motivation for solver-executed chains. — [arXiv 2301.13379](https://arxiv.org/abs/2301.13379)

**Generation-order and training trade-offs**
- [verified] LogicNLG: monotonic generation struggles when logical order differs from word order. "RL and Adversarial Training are trading fluency for fidelity." — [arXiv 2004.10404](https://arxiv.org/abs/2004.10404)

**Decoding-time mitigation**
- [snippet-level] Critic-driven decoding (EMNLP 2023, arXiv:2310.16964) uses a text-matching classifier to steer generation toward the input. It limited hallucinations on WebNLG and OpenDialKG without hurting other metrics, but it reduces errors rather than preventing them. — [ACL Anthology 2023.emnlp-main.172](https://aclanthology.org/2023.emnlp-main.172.pdf)

**Tool use during writing**
- [verified, abstract-level] Schick et al. (2023). "Toolformer: Language Models Can Teach Themselves to Use Tools." arXiv:2302.04761. NeurIPS 2023 is [unverified]; the arXiv page lists no venue.
  - Tools include "a calculator, a Q&A system" and others. It "achieves substantially improved zero-shot performance". The abstract gives no calculator-specific numbers. — [arXiv 2302.04761](https://arxiv.org/abs/2302.04761)
  - Failure mode (inference from the design): the model decides when to call the tool. When it does not call it, the number is LM-generated, and nothing guarantees coverage.
- ReAct (already in the vault as `yaoReActSynergizingReasoning2023a`) interleaves reasoning and tool calls. The same coverage caveat applies. Check the vault note's claims before citing.

**Attribution / cited generation applied to tables and numbers**
- [snippet-level] MATSA / TabCite (EMNLP 2024 demo): 8.5K table-QA pairs with row/column-level attribution annotations. — [2024.emnlp-demo.26](https://aclanthology.org/2024.emnlp-demo.26.pdf)
- [snippet-level] TraceBack / CITEBench (arXiv:2602.13059, 2026): phrase-to-cell attribution annotations over ToTTo, FeTaQA and AITQA, and a FairScore metric. — [arXiv 2602.13059](https://arxiv.org/abs/2602.13059)
- [snippet-level] ViTaB-A (arXiv:2602.15769, 2026): QA accuracy is about 48–55% while attribution accuracy is "often below 30%, and near random for JSON inputs". Models can answer without being able to point to the supporting cells. — [arXiv 2602.15769](https://arxiv.org/html/2602.15769)
- [snippet-level] TANQ (TACL 2025): releases source attribution for every cell of answer tables. — [2025.tacl-1.23](https://aclanthology.org/2025.tacl-1.23)
- [unverified] ALCE (Gao, Yen, Yu & Chen, EMNLP 2023, arXiv:2305.14627): a benchmark for citation-augmented generation over text passages. It is not number-specific.

### Inferences
- A fix for wrong direction words is suggested by the data but not tested in any paper found: have the engine also emit categorical labels (sign of the difference, rank, "max"/"min", trend class) as referenceable values. The LLM's verb then has a deterministic counterpart that a checker can compare.
- The ViTaB-A result implies that asking the LLM to cite its own sources is unreliable as a guarantee. Attribution is more trustworthy when it comes from execution provenance (operation/program → result ID) than when the LLM generates it.
- Post-hoc executable verification (Eida et al. 2026 checkers; TaPERA's consistency with program outputs) is the natural complement to placeholder generation for catching the residual errors: wrong slot, wrong word, wrong quantifier.

### Gaps
- I found no paper that quantifies "wrong slot chosen" rates for LLM placeholder generation.
- I found no number-specific results for attributed generation, for example per-number citation precision.
- The ToTTo, Chart-to-Text and TaTa human evaluations do not separate number errors from other errors in the material retrieved.
- Surveys requested in the brief were not fetched in this session and are [unverified]: Ji et al. (2023), "Survey of Hallucination in Natural Language Generation," *ACM Computing Surveys*, arXiv:2202.03629; Li et al. (2022), "Faithfulness in Natural Language Generation: A Systematic Survey of Analysis, Evaluation and Optimization Methods," arXiv:2203.05227.
