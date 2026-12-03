# Gap search 2026-11-19 … 2026-12-03 (PROPOSED, unreviewed)

Every row is a CANDIDATE: lexical match on title + abstract, read depth SNIPPET/ABSTRACT,
so CANDIDATE is the ceiling. Order within a gap (declared sort key, not relevance): basis
queries_en before term_set, then match strength PHRASE_IN_TITLE > ALL_IN_TITLE >
PHRASE_IN_ABSTRACT > ALL_IN_TITLE_PLUS_ABSTRACT. Audit decides FILLED / PARTIAL / reject (with reason) in
`search/audit.jsonl`; this file is never edited by the loop. A gap with nothing found is
still OPEN: "searched {langs, venues, date}", never "no evidence exists".

```
records 120 · jobs 1768 · saved 1674 · NOT_RUN 94 · returned 15154 · matched 1395 · candidates 238 on 38 records · TERM_ONLY 5286 (term_only.json)
removed {"NO_MATCH": 12965, "NO_TITLE": 783, "OUT_OF_WINDOW": 11, "SEEN_IN_EARLIER_RUN": 132}
language states {"CANDIDATES": 26, "CANDIDATES_PARTIAL": 30, "NOT_RUN": 51, "SEARCHED_NONE_FOUND": 33, "UNSEARCHED-RELIABLY": 431}
OpenAlex RUN
```

## NOT_RUN (run failed)

- `openalex` en "historic fill": OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached; not sent
- `openalex` en "Causal Discovery for time series from multiple datasets with latent contexts replication": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "bathymetric survey": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "From Causal Factor Investing to Causal Factor Discovery: Evolving a Neuro-symbolic World Model of the Market replication": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "LNML-based Causal Discovery with Latent Confounders: Theory and Experiments": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "bridge seismic retrofit status NMSZ": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "Causal discovery for time series with latent confounders": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "epsilon-machine": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "Semantic Validation Gates: A Computable, Statistically Calibrated Framework for Runtime Verification of Langua replication": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "Hallucination as output-boundary misclassification: a composite abstention architecture for language models replication": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "From Calibrated Confidence to Calibrated Reliance: Human-Aware Confidence Communication for AI-Assisted Decisi replication": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "airfield fuel farm earthquake": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "illustrative table values computed from stipulated error rates; recomputation reproduces two of four rows (R1)": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "Thwaites seismicity detection threshold network change": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "SearchJev: A Fast and Calibrated System-1 Model for Search Agents": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "cave rescue integration": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "Entropy Rate Estimation for English via a Large Cognitive Experiment Using Mechanical Turk replication": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "storage rack seismic collapse": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "liquefaction": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "underground storage mine seismic stability limestone": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "LLM reporting checklist model version": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "causal discovery latent confounders": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "cross-discipline rescue": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "sand boils": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "The Good Algorithmic Regulator Theorem: Model It, Transmit It, or Leave It in the World replication": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "navigation channel earthquake river bed deformation": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "NBI NID cross reference dual function": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "XChronos OS as a Temporal-operating Layer: Architecture, Falsifiable Hypotheses, and an Experimental Program f": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "Calibrated Per-Carrier Confidence and Certified Pruning for Gaussian-Splat Assets replication": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "cave survey database": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "Explicit Abstention Knobs for Predictable Reliability in Video Question Answering": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "Calibrated Per-Carrier Confidence and Certified Pruning for Gaussian-Splat Assets": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "observing system redundancy funding gap Antarctic": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "cave survey database emergency response": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "Using Domain Knowledge to Overcome Latent Variables in Causal Inference from Time Series replication": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "The Good Algorithmic Regulator Theorem: Model It, Transmit It, or Leave It in the World": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "Addressing Information Asymmetry: Deep Temporal Causality Discovery for Mixed Time Series replication": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "What-If World: A Causal Benchmark for General World Models in Embodied Scenarios": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "simultaneous multimodal transport failure earthquake": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "mine opening dynamic stability": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "Addressing Information Asymmetry: Deep Temporal Causality Discovery for Mixed Time Series": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "MameLoshnLM: Yiddish Language Model and Evaluation Benchmark": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "Explicit Abstention Knobs for Predictable Reliability in Video Question Answering replication": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "Semantic Validation Gates: A Computable, Statistically Calibrated Framework for Runtime Verification of Langua": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "graduated response fabrication disaster": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "Calibrating the Confidence of Large Language Models by Eliciting Fidelity replication": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "navigation channel post-earthquake": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "retrofit compliance": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "railway embankment seismic fragility": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "underground space seismic": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "MICE for CATs: Model-Internal Confidence Estimation for Calibrating Agents with Tools": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "Memphis aquifer breach liquefaction": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "aquitard breach": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "observing system redundancy": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "Causal discovery for time series with latent confounders replication": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "network design": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "intermodal terminal disaster staging": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "I-CALM: Incentivizing Confidence-Aware Abstention for LLM Hallucination Mitigation": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "liquefaction groundwater quality": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "reservoir sedimentation": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "negotiation concession timing coding scheme": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "seismic retrofit compliance unreinforced masonry Memphis": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "consent under pressure mediation measurement": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "veterinary analgesia guidelines ovariohysterectomy": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "cesium lead dating floodplain deposition": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "The Calibration Gap: Model-Specific Confidence Thresholds for Reliable Customer Service LLMs": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "earthquake sequence": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "multimodal transport redundancy": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "I-CALM: Incentivizing Confidence-Aware Abstention for LLM Hallucination Mitigation replication": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "APEX-EM: Non-Parametric Online Learning for Autonomous Agents via Structured Procedural-Episodic Experience Re replication": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "per-turn belief state": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "Thwaites borehole basal water pressure": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "pre-event agreements private firms disaster": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "Calibrating the Confidence of Large Language Models by Eliciting Fidelity": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "disaster support agreements": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "hazard chain": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "NMSZ responder training ground failure": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "mediation coercion rate settlement": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "consent under pressure": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "Evidence and Conclusion Ontology": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "Requisite Variety For Ai Security replication": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "Confidence Comes from Experience: Experiential Confidence Estimation from Reasoning to Agents": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "mediator competency assessment": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "detection threshold": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "The Calibration Gap: Model-Specific Confidence Thresholds for Reliable Customer Service LLMs replication": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "On Verbalized Confidence Scores for LLMs replication": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "APEX-EM: Non-Parametric Online Learning for Autonomous Agents via Structured Procedural-Episodic Experience Re": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "A Capacity-Based Theory of Complexity Control in Megaprojects: Structural Demands, Regulatory Capacity, and As": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "surge manufacturing": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "Confidence and Calibration of Activation Oracles for Reliable Interpretation of Language Model Internals": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "power grid earthquake cascade": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "NMSZ grid interdependency": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "national screening landslide tsunami potential DEM": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "mainshock-aftershock": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached

## Candidates per gap

### CAP-02-CAPABILITY-ON-RAMP
applies_to G-c343a45ae60c · gap OPEN · TERM_ONLY 11 more in term_only.json

CANDIDATES_PARTIAL en: 3 candidate(s); sources run arxiv, crossref, europepmc, openalex; jobs NOT_RUN on openalex (incomplete, see NOT_RUN)

- [Managing loss-averse supplier defaults in production capacity reserves for emergency supplies via government penalty](https://doi.org/10.1051/ro/2026127) · 2026-12-03 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route WATCH · crossref · `C-532ef1e13188`
  query [en] "emergency production capacity"
  > Production capacity reserves for emergency supplies under public-private framework agreements (PPFAs) are critical to enhancing emergency response capacity.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Supplier-led or retailer-led supply chains: emergency supplies pre-positioning under option contracts and corporate social responsibility](https://doi.org/10.1093/imaman/dpag041) · 2026-11-24 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-55d0ec506527`
  query [en] "emergency production capacity"
  > Effective emergency supplies pre-positioning is critical for mitigating disaster losses, but government-managed reserves face persistent shortages and waste.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Boundary ChildGuard Omega v6.0 — Universal Child Protection Meta-Q Superarchitecture: Recursive Safeguarding, Digital Safety, Emergency Response, Protection Cor](https://doi.org/10.5281/zenodo.24566871) · 2026-11-26 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-928f75cac807`
  query [en] "emergency production capacity"
  > Boundary ChildGuard Omega v6.0 presents a unified, recursive, cross-domain child-protection, safeguarding, emergency response, institutional accountability and recoverability-constrained governance architecture within the Continuity Science and Recoverability-Constrained Systems corpus developed by Noelia Sofía Sánchez.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CAP-03-GRADUATED-FABRICATION-RESPONSE
applies_to G-890b01039c33 · gap OPEN · TERM_ONLY 12 more in term_only.json

CANDIDATES_PARTIAL en: 2 candidate(s); sources run arxiv, crossref, europepmc, openalex; jobs NOT_RUN on openalex (incomplete, see NOT_RUN)

- [Boundary ChildGuard Omega v6.0 — Universal Child Protection Meta-Q Superarchitecture: Recursive Safeguarding, Digital Safety, Emergency Response, Protection Cor](https://doi.org/10.5281/zenodo.24566871) · 2026-11-26 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-e080ffabb0c4`
  query [en] "emergency production capacity"
  > Boundary ChildGuard Omega v6.0 presents a unified, recursive, cross-domain child-protection, safeguarding, emergency response, institutional accountability and recoverability-constrained governance architecture within the Continuity Science and Recoverability-Constrained Systems corpus developed by Noelia Sofía Sánchez.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Supplier-led or retailer-led supply chains: emergency supplies pre-positioning under option contracts and corporate social responsibility](https://doi.org/10.1093/imaman/dpag041) · 2026-11-24 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-ee486e6f1883`
  query [en] "emergency production capacity"
  > Effective emergency supplies pre-positioning is critical for mitigating disaster losses, but government-managed reserves face persistent shortages and waste.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CAP-04-RESPONDER-SCENARIO-MISMATCH
applies_to G-7b27f6d79b75 · gap OPEN · TERM_ONLY 24 more in term_only.json

CANDIDATES_PARTIAL en: 5 candidate(s); sources run arxiv, crossref, europepmc, openalex; jobs NOT_RUN on openalex (incomplete, see NOT_RUN)

- [Allocation under scarce capacity: Equity-aware routing for urban food rescue in New York city](https://doi.org/10.7490/f1000research.1120719.1) · 2026-11-28 · lang en · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-0587f56c005b`
  query [en] "humanitarian logistics"
  > The proposed framework makes distributional tradeoffs explicit and offers a decision-support tool for resource-constrained humanitarian logistics.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Mobile service unit deployment for periodic demand in post-disaster logistics](https://doi.org/10.1016/j.trb.2026.103645) · 2026-11-20 · lang en · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-2e7deac658d7`
  query [en] "humanitarian logistics"
  > The existing humanitarian logistics literature distinguishes demand types, but it does not explicitly consider their frequency patterns.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [IVU-M DEMATEL-TOPSIS: ferramenta para o Índice de Vulnerabilidade Urbana Microterritorial / tool for the Micro-territorial Urban Vulnerability Index](https://doi.org/10.5281/zenodo.24750460) · 2026-12-02 · lang pt · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-8e1d132b14dd`
  query [en] "humanitarian logistics" (+1 more)
  > Desenvolvida a partir da dissertação de mestrado de Priscila Duarte Sartor Martins no Programa de Pós-Graduação em Engenharia Urbana (PEU) da Universidade Estadual de Maringá, no âmbito do grupo de pesquisa GLHUD – Gestão da Logística Humanitária, Urbana e de [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Preparedness and Response Strategies and Emergency Healthcare Service Delivery in Conflict-Affected Settings: Evidence from CIDO Mobile Health Clinic in Akobo C](https://doi.org/10.51244/ijrsi.2026.1311000006) · 2026-11-21 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-88918cc36482`
  query [en] "humanitarian logistics"
  > Emergency healthcare service delivery in fragile and conflict-affected settings depends heavily on the ability of health facilities and humanitarian actors to anticipate, absorb, and respond to recurrent shocks.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [WFSA Anesthesia Disaster Preparedness Field Manual](https://doi.org/10.5281/zenodo.24664662) · 2026-11-29 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-d04d0d23e1cc`
  query [en] "humanitarian logistics"
  > McIsaac, MD, MS, MBA, CPE, FASA, and colleagues, is a comprehensive international educational resource designed to prepare anesthesiologists, perioperative physicians, healthcare professionals, hospital leaders, and humanitarian medical responders for disasters and public health emergencies.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### SCR-02-HAZARD-CLASS-CURRENCY
applies_to G-7d62d5686c51 · gap OPEN · TERM_ONLY 87 more in term_only.json

- [Utilização de Automação no Monitoramento e na Segurança de Barragens: uma revisão sistemática de literatura Use of Automation in Dam Monitoring and Safety: a sy](https://doi.org/10.26848/rbgf.v19.05.p4454-4473) · 2026-11-30 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · crossref+openalex · `C-db4d6fb867f8`
  query [en] "dam safety" (+2 more)
  > Este estudo apresenta uma revisão sistemática da literatura sobre o uso de tecnologias inteligentes no monitoramento e segurança de barragens, considerando publicações científicas que abordam Internet das Coisas (IoT), Inteligência Artificial (IA), aprendizado de máquina e gêmeos digitais.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [FUNDAÇÕES EM BARRAGENS: ASPECTOS GEOTÉCNICOS, ESTABILIDADE E SEGURANÇA ESTRUTURAL](https://doi.org/10.56579/7cs10b12) · 2026-12-02 · lang pt · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · crossref+openalex · `C-3fd0d029c057`
  query [pt] "segurança de barragens" (+1 more)
  > As fundações de barragens constituem elemento crítico para a segurança e o desempenho de estruturas hidráulicas, uma vez que transferem cargas elevadas e devem resistir à percolação, à erosão interna e a esforços sísmicos.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Rehausse de barrages existants : Les enjeux de sécurité – retours d’expérience des DREAL Occitanie et AURA](https://doi.org/10.24346/cfbr_colloque_2026_t3_07) · 2026-12-01 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · openalex · `C-490ebe926e57`
  query [fr] "sécurité des barrages"
  > A la lumière de dossiers de demande de rehausse et d’un retour d’expérience sur des rehausses effectives, cette contribution (i) précise l'encadrement réglementaire, (ii) met en avant les principaux enjeux en termes de sécurité des dossiers de demande de rehausse, [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [La seguridad hídrica de la finca se dimensiona con un balance y no con una obra: en Kenia, el 83 % de las presas de arena entregó menos de 1.000 m³ de agua](https://doi.org/10.5281/zenodo.24386648) · 2026-11-20 · lang es · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · openalex · `C-6a8c1b859c3a`
  query [es] "seguridad de presas"
  > La seguridad hídrica de una finca no se compra con una obra: se dimensiona con un balance que ordena primero la demanda por uso y por mes, después la oferta que la captación realmente entrega y solo entonces el tamaño [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Barragens como fontes de degradação na bacia do rio doce](https://openalex.org/W7237314272) · 2026-11-19 · lang pt · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · openalex · `C-2893a23aec2b`
  query [pt] "segurança de barragens"
  > Metodologia: Pesquisa bibliográfica e documental, utilizando informações de órgãos oficiais como Sistema Nacional de Informações sobre Segurança de Barragens (SNISB), Agência Nacional de Águas (ANA), IBAMA e Secretaria de Meio Ambiente de Minas Gerais (SEMAD).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Stockage d’eau potable et protection contre les crues par les barrages de Saint-Etienne Métropole : des enjeux d’hier et de demain](https://doi.org/10.24346/cfbr_colloque_2026_t1_01) · 2026-12-01 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · openalex · `C-0069decde810`
  query [fr] "sécurité des barrages"
  > En réponse à ces enjeux contradictoires, les communes qui constituent la Métropole de Saint-Étienne se sont dotées d'un patrimoine exceptionnel de douze barrages, construits sur plus d’un siècle et répondant initialement à des vocations multiples : alimentation en eau potable, [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Rôle des barrages vis-à-vis des sécheresses : réflexions le long d’un méridien Nord-Sud, du Royaume-Uni au Maroc, en passant par la France et l’Espagne](https://doi.org/10.24346/cfbr_colloque_2026_t1_09) · 2026-12-01 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · openalex · `C-0af3365c7d5d`
  query [fr] "sécurité des barrages"
  > Aujourd'hui, l'enjeu est de maintenir en service et en sécurité plus de 1 200 grands barrages espagnols.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Un système résilient et à faible impact environnemental pour la réalisation de nouveaux aménagements](https://doi.org/10.24346/cfbr_colloque_2026_p_12) · 2026-12-01 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · openalex · `C-13576ee71344`
  query [fr] "sécurité des barrages"
  > Les exigences primordiales de ces infrastructures sont la sécurité et la durabilité.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Eau et Civilisation au Maroc : Entre tradition et modernité - La gestion sociale de l’eau et la politique des barrages comme exemple](https://doi.org/10.24346/cfbr_colloque_2026_p_07) · 2026-12-01 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · openalex · `C-2dabc3fd5461`
  query [fr] "sécurité des barrages"
  > Aujourd’hui, la communauté internationale se mobilise à travers l’approche actuelle multidimensionnelle, et la coopération environnementale internationale, pour repenser les difficultés environnementales et la transition écologique, la politique des barrages, plus la question hydraulique, comme un enjeu de sécurité locale, régionale, [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Réflexion pour l’exploitation future du réservoir de Kariba prenant en compte le changement climatique](https://doi.org/10.24346/cfbr_colloque_2026_p_13) · 2026-12-01 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · openalex · `C-44758491712e`
  query [fr] "sécurité des barrages"
  > Ce mode de gestion uniforme, s’il va dans le sens de la sécurité, est aujourd’hui réexaminé alors que des incertitudes se font jour : (i) les deux études hydrologiques les plus récentes, réalisées en 1997 (Tractebel) et 2019 (MMD), ont [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Gestion Multi-usage de l'eau en Provence - Rôle des barrages réservoirs de la chaîne Durance Verdon](https://doi.org/10.24346/cfbr_colloque_2026_t3_01) · 2026-12-01 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · openalex · `C-469c55d77100`
  query [fr] "sécurité des barrages"
  > Composée de barrages (dont trois barrages réservoirs de tête Serre-Ponçon, Castillon, Sainte-Croix), d’usines enchaînées d’amont en aval et de canaux de dérivation, sa particularité est d’avoir été conçue pour répondre à trois usages : régulariser la Durance, sécuriser l’approvisionnement en [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Prevención de riesgos y responsabilidad en los procesos industriales](https://doi.org/10.53673/th.v6i4.687) · 2026-11-26 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · openalex · `C-59af7e53fec9`
  query [es] "seguridad de presas"
  > La seguridad de quienes participan en esa red no puede depender únicamente de que cada trabajador recuerde una instrucción.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Arquitectura Oncológica Inmuno-Preservadora sin Quimioterapia ni Radioterapia: Integración Proteica y Celular de Amplificación de la Red TP53, Control Teloméric](https://doi.org/10.5281/zenodo.24495715) · 2026-11-24 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · openalex · `C-87394d3224a6`
  query [es] "rotura en cascada"
  > A nivel molecular, dosis de radiación tan bajas como 0,5 a 1,5 Gy activan la cascada ATM-p53-PUMA en linfocitos circulantes e inducen apoptosis masiva, mientras que los citotóxicos clásicos agotan las células madre hematopoyéticas y provocan linfopenia grave de grado [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Enjeux de la gestion de la retenue du barrage de Vinca (66) multifonctions, face aux défis futurs](https://doi.org/10.24346/cfbr_colloque_2026_t1_10) · 2026-12-01 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · openalex · `C-87aeab4a60a6`
  query [fr] "sécurité des barrages"
  > Dans un contexte méditerranéen marqué par l’alternance entre sécheresse sévères et crues intenses, cette double fonction place l’ouvrage au cœur des arbitrages entre sécurité des biens et des personnes, satisfaction des usages, préservation des milieux aquatiques et acceptabilité territoriale.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Arquitectura Oncológica Inmuno-Preservadora sin Quimioterapia ni Radioterapia: Integración Proteica y Celular de Amplificación de la Red TP53, Control Teloméric](https://doi.org/10.6084/m9.figshare.35104411) · 2026-11-24 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · openalex · `C-9b680b42683d`
  query [es] "rotura en cascada"
  > A nivel molecular, dosis de radiación tan bajas como 0,5 a 1,5 Gy activan la cascada ATM-p53-PUMA en linfocitos circulantes e inducen apoptosis masiva, mientras que los citotóxicos clásicos agotan las células madre hematopoyéticas y provocan linfopenia grave de grado [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Figari, E Cotule : Adaptation de barrages existants pour pérenniser la ressource en eau en Corse](https://doi.org/10.24346/cfbr_colloque_2026_t3_02) · 2026-12-01 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · openalex · `C-bfabe2ac342c`
  query [fr] "sécurité des barrages"
  > L’Office d’Equipement Hydraulique de Corse (OEHC) est le gestionnaire de onze barrages classés de l’ile à destination de l’irrigation et/ou pour la production d’eau potable.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Rehausse du barrage du Lac de la Ganne : adaptation fonctionnelle d’un ouvrage de classe B pour renforcer la résilience territoriale](https://doi.org/10.24346/cfbr_colloque_2026_p_16) · 2026-12-01 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · openalex · `C-eac7bb277704`
  query [fr] "sécurité des barrages"
  > La réhausse du barrage, réalisée sous la maîtrise d’œuvre d’EGIS entre 2023 et 2024, avait pour objectif principal d’augmenter la capacité de stockage du plan d’eau tout en garantissant la sécurité de l’ouvrage face aux sollicitations hydrauliques extrêmes, dans un [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Safer Hydropower Development in High mountain Asia (Integrating Hazard and Exposure Assessment)](https://doi.org/10.60566/5q9r9-2wj72) · 2026-12-02 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route LOOKUP · openalex · `C-eedd4bcf2822`
  query [en] "hazard classification"
  > The central aim of this work is to establish a practical, multi-hazard and exposure-integrated risk assessment framework that bridges Earth observation data, geotechnical and numerical modeling, and stakeholder decision-making, enabling safer site selection, resilient engineering design, and proactive operational management [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Soixante ans d’histoire des barrages français au travers du filtre du CTPBOH](https://doi.org/10.24346/cfbr_colloque_2026_cs) · 2026-12-01 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · openalex · `C-f35427fdb4c9`
  query [fr] "sécurité des barrages"
  > Saisi systématiquement depuis 1966 sur les principaux projets de barrages qui ont équipé le pays, et depuis 2008, sur les ouvrages de protection contre les inondations, le comité est un témoin privilégié des diverses dynamiques qui ont affecté le parc [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### SCR-03-IMPOUNDMENT-STORAGE-LOSS
applies_to G-d20d753eddc2 · gap OPEN · TERM_ONLY 78 more in term_only.json

CANDIDATES_PARTIAL en: 2 candidate(s); sources run arxiv, crossref, europepmc, openalex; jobs NOT_RUN on openalex (incomplete, see NOT_RUN)

- [WEAP МОДЕЛИ ЗАИЛЕНИЯ ВОДОХРАНИЛИЩ: НА ПРИМЕРЕ ТУЯМУЮНСКОГО ГИДРОУЗЛА](https://doi.org/10.5281/zenodo.24694790) · 2026-11-30 · lang ru · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP,REANALYSIS · openalex · `C-c6383af6d755`
  query [ru] "заиление водохранилищ"
  > В статье рассматриваются режимы работы водохранилищ Туямуюнского гидроузла на основе WEAP моделирования при различных сценариях, как заиление чаши Руслового водохранилища, сокращение притока в гидроузел.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Spatio-temporal evolution, driving mechanisms and multi-scenario simulation of terrestrial carbon storage in the southern Greater Khingan Mountains: A case stud](https://doi.org/10.1371/journal.pone.0363355) · 2026-12-01 · lang eng · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route LOOKUP,REANALYSIS · europepmc · `C-2b65b444b6f5`
  query [en] "storage loss"
  > An integrated analytical framework consisting of the InVEST carbon storage model, PLUS land-use dynamic simulation model and interpretable XGBoost-SHAP machine learning approach was constructed to systematically explore spatiotemporal differentiation characteristics of terrestrial ecosystem carbon storage and quantify the carbon budget [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Barragens como fontes de degradação na bacia do rio doce](https://openalex.org/W7237314272) · 2026-11-19 · lang pt · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP,REANALYSIS · openalex · `C-78099a740a6a`
  query [pt] "assoreamento de reservatórios"
  > A formação dos reservatórios causa o alagamento de extensas áreas, resultando na perda de vegetação nativa e na redução da fauna local.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Coordinated assessment of heat recovery and CO2 storage in supercritical CO2 geological thermal energy storage](https://doi.org/10.1016/j.jrmge.2026.10.007) · 2026-12-01 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route LOOKUP,REANALYSIS · openalex · `C-f64fabf7cfd3`
  query [en] "storage loss"
  > The supercritical CO 2 geological thermal energy storage (CGTES) system provides a promising approach for integrating large-scale seasonal heat storage with operational CO 2 storage.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### SCR-04-COMPOUND-DESIGN-CASE
applies_to G-d783804623a9 · gap OPEN · TERM_ONLY 127 more in term_only.json

CANDIDATES_PARTIAL en: 16 candidate(s); sources run arxiv, crossref, europepmc, openalex; jobs NOT_RUN on openalex (incomplete, see NOT_RUN)

- [Designing a National Multi-Hazard Early Warning System for Weather Hazards in Palestine: A Multi-Stakeholder Adaptive Framework.](https://doi.org/10.21608/ijesr.2026.542966) · 2026-12-03 · lang VOID · ABSTRACT · queries_en · PHRASE_IN_TITLE · gate PASS · route REANALYSIS · crossref+openalex · `C-a4c02059d4ca`
  query [en] "multi-hazard" (+2 more)
  > The research problem is that Palestine lacks a centralized and integrated multi-hazard early warning system, despite the growing exposure to droughts, heat waves, and flash floods.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [INTERNATIONAL CLIMATE FINANCE AND INSTITUTIONAL READINESS FOR GREEN GROWTH IN UZBEKISTAN Evidence from Multi Hazard Early Warning Systems](https://doi.org/10.5281/zenodo.24707235) · 2026-12-01 · lang en · ABSTRACT · queries_en · ALL_IN_TITLE · gate PASS · route REANALYSIS · openalex · `C-d6e617f8182b`
  query [en] "multi-hazard" (+1 more)
  > It uses climate information and multi hazard early warning systems as a strategic case because they connect adaptation investment, public infrastructure, regional cooperation and the protection of productive assets.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Algorithmic management in food delivery work: a modifiable digital determinant of health](https://doi.org/10.3389/fpubh.2026.2007706) · 2026-12-02 · lang en · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-22dfcd8f29e2`
  query [en] "multi-hazard design standard"
  > The five steps are: (1) screen the system, affected groups and hazards; (2) appraise risks with workers using confidential surveys, interviews, operational records and environmental data; (3) assess exposures and outcomes by gender, location, work pattern and multi-apping; (4) recommend [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Climate‐Driven Compound Flood Potential and Uncertainty in the Southwest Ganges Delta of Bangladesh](https://doi.org/10.1111/jfr3.70282) · 2026-11-30 · lang en · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-4ab206a9d2ad`
  query [en] "compound event joint probability design"
  > In a high‐emission climate, the joint exceedance surface presents higher compound flood likelihood around 350 mm rainfall and 4 m water level.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Participatory action research for a comprehensive multi-level assessment of heat-related illness among Florida’s farmworkers](https://doi.org/10.3389/fpubh.2026.2002896) · 2026-11-25 · lang en · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-7a23e5e4ef2f`
  query [en] "multi-hazard design standard"
  > Introduction Heat-related illness (HRI) is a recurring occupational hazard for farmworkers performing demanding outdoor labor.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Development of a Quantum LSTM-Based Multi-Hazard Early Warning Framework for Climate-Resilient Smart Power Systems](https://doi.org/10.70917/ijcisim-2026-3578) · 2026-12-02 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route REANALYSIS · crossref · `C-1e32ca53f44c`
  query [en] "multi-hazard"
  > This paper proposes a Quantum Long Short-Term Memory (Q-LSTM)-Based Multi-Hazard Early Warning Framework for climate-resilient smart power systems to address these limitations.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Copula-Based Assessment of Compound Hydroclimatic Extremes and Multi-Hazard Occurrence Across India](https://doi.org/10.3390/w18233032) · 2026-12-02 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route REANALYSIS · crossref+openalex · `C-3c6254650a4d`
  query [en] "multi-hazard" (+1 more)
  > To address this gap, this study formulates an integrated multi-hazard occurrence system for India spanning 1999 to 2024.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Compound Hazard Dependence and the Limits of Independence-Based Physical Climate Risk Assessment: Evidence from Open-Source Multi-Hazard Modelling](https://doi.org/10.22541/essoar.15012727/v1) · 2026-11-25 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route REANALYSIS · crossref+openalex · `C-49cd3dc8c576`
  query [en] "multi-hazard" (+2 more)
  > Physical climate risk assessment frameworks, including those developed in accordance with the recommendations of the Task Force on Climate-related Financial Disclosures, rely on the independent-hazard survival rule to aggregate annual loss estimates across multiple hazards.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Reproducibility Package for Evidence-Grounded Bayesian Networks for Urban Multi-Hazard Assessment in Tehran: From Spatial Data to Probabilistic Inference](https://doi.org/10.5281/zenodo.24570966) · 2026-11-26 · lang en · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route REANALYSIS · openalex · `C-9eacb1214b2f`
  query [en] "multi-hazard"
  > This reproducibility package accompanies the study entitled “Evidence-Grounded Bayesian Networks for Urban Multi-Hazard Assessment in Tehran: From Spatial Data to Probabilistic Inference.” The package provides the computational resources, processed datasets, aggregated expert judgments, complete conditional probability tables (CPTs), Bayesian network [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Data for: Does the Leading Hazard Hold? A Weighted-Maximum Multi-Hazard Index with a Stability Test, Demonstrated on 44 Heritage Locations on Mount Hymettus, At](https://doi.org/10.5281/zenodo.24593998) · 2026-11-27 · lang en · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route REANALYSIS · openalex · `C-b12a82c0b08a`
  query [en] "multi-hazard"
  > Per-location tables, configuration and class lookups supporting a weighted-maximum multi-hazard index applied to 44 cultural heritage locations and 22 caves on Mount Hymettus, Attica.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [A kinematic rupture generator for multi-segment fault geometries](http://arxiv.org/abs/2611.40280v1) · 2026-11-30 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · arxiv · `C-21f90c88a91b`
  query [en] "multi-hazard"
  > The developed multi-segment rupture generator requires no information beyond the participating fault geometries, the total magnitude, and a hypocenter, and is therefore applicable without modification to contemporary seismic source models used, with the 2022 New Zealand National Seismic Hazard Model [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Le projet de Vouglans Saut-Mortier : une optimisation d’ouvrages existants au service de la démultiplication des fonctionnalités de gestion de l’eau et de l’éne](https://doi.org/10.24346/cfbr_colloque_2026_t2_02) · 2026-12-01 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-3f2483a11b2e`
  query [fr] "multi-aléas"
  > La vallée de l’Ain est un condensé des multi-fonctionnalités offertes par une chaîne de barrages hydroélectriques puisqu’elle permet une production de pointe saisonnalisée, l’ensemble des services systèmes, du stockage d’énergie par la T/P de Vouglans, du soutien d’étiage d’espèces protégées [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Safer Hydropower Development in High mountain Asia (Integrating Hazard and Exposure Assessment)](https://doi.org/10.60566/5q9r9-2wj72) · 2026-12-02 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-4bc421b75bcd`
  query [en] "cascading hazards"
  > Crucially, the third stage evaluates hazard interactions, distinguishing between single hazards acting alone, cumulative hazards acting independently and adding up, and cascading chains in which one trigger initiates a sequence of downstream disasters, such as a rock-ice avalanche causing lake [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Global tropical cyclone–driven compound flood inundation at coastal region](https://doi.org/10.5281/zenodo.23309777) · 2026-11-30 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-5ba4fd45e979`
  query [en] "compound events"
  > This dataset provides tropical cyclone-driven nearshore water-level and compound coastal flood products for historical conditions and three future scenarios: SSP1-2.6, SSP2-4.5 and SSP3-7.0.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Mountain carbon budgets miss cryosphere hazard events](https://doi.org/10.3389/fenvs.2026.2008881) · 2026-11-19 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-736bf2fee0d6`
  query [en] "cascading hazards"
  > These hazards mobilize large stores of carbon as well as rock, ice and water.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Compounded resilience: strengthening societies for interconnected hazards](https://doi.org/10.1057/s41599-026-09655-x) · 2026-11-28 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-903a7e806dc0`
  query [en] "cascading hazards" (+1 more)
  > Hazards and crises increasingly occur as interconnected, cascading, and compounding events driven by climate change, digitalisation, socio-economic transformation, and other factors.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Infrastructure Cascade Modeling in Riverine Networks Post-Oil Blowout: A Resilience Framework for Opu-Nembe, Nigeria](https://doi.org/10.5281/zenodo.24432962) · 2026-12-01 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-e6c3f5c50fb3`
  query [en] "cascading hazards"
  > This study models the cascading network failures triggered within isolated riverine communities following a major industrial infrastructure shock.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### SCR-05-CASCADING-PROCESS-CHAIN-CLASSIFICATION
applies_to G-676a4f9f45fd · gap OPEN · TERM_ONLY 124 more in term_only.json

CANDIDATES_PARTIAL en: 10 candidate(s); sources run arxiv, crossref, europepmc, openalex; jobs NOT_RUN on openalex (incomplete, see NOT_RUN)

- [Safer Hydropower Development in High mountain Asia (Integrating Hazard and Exposure Assessment)](https://doi.org/10.60566/5q9r9-2wj72) · 2026-12-02 · lang en · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-00cede81cedb`
  query [en] "cascading hazards" (+1 more)
  > Crucially, the third stage evaluates hazard interactions, distinguishing between single hazards acting alone, cumulative hazards acting independently and adding up, and cascading chains in which one trigger initiates a sequence of downstream disasters, such as a rock-ice avalanche causing lake [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Development of a Probabilistic Risk Assessment Method for Combined External Hazards: Modeling Frameworks and Application Examples for Multi-Hazard Events](https://doi.org/10.3390/jne7040071) · 2026-12-02 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route ASSEMBLY · crossref+openalex · `C-38fa139c865d`
  query [en] "multi-hazard" (+2 more)
  > The Fukushima Daiichi Nuclear Power Plant accident highlighted the importance of developing safety assessment methods that explicitly consider multi-hazard events, such as simultaneous earthquake shaking and tsunami submersion.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Adoption of blockchain technology and quality testing in agricultural supply chains: addressing cascade threat and moral hazard](https://doi.org/10.1080/00207543.2026.2764957) · 2026-11-21 · lang en · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route ASSEMBLY · openalex · `C-3f88d83cce1a`
  query [en] "cascading hazards"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Multi-timescale coupling for dynamic assessment of potential landslide–debris-flow cascading hazard in mountainous regions](https://doi.org/10.5281/zenodo.24709959) · 2026-12-01 · lang en · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route ASSEMBLY · openalex · `C-91fcbfe4ad14`
  query [en] "cascading hazards"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Source data for "Quantifying the heterogeneous propagation and cascading economic footprints of natural hazards on global supply chains"](https://doi.org/10.5281/zenodo.24458969) · 2026-11-23 · lang en · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route ASSEMBLY · openalex · `C-b69e33635816`
  query [en] "cascading hazards"
  > This dataset contains the source data supporting the figures and analyses in “Quantifying the heterogeneous propagation and cascading economic footprints of natural hazards on global supply chains”.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Global tropical cyclone–driven compound flood inundation at coastal region](https://doi.org/10.5281/zenodo.23309777) · 2026-11-30 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-125db5f90155`
  query [en] "compound events"
  > This dataset provides tropical cyclone-driven nearshore water-level and compound coastal flood products for historical conditions and three future scenarios: SSP1-2.6, SSP2-4.5 and SSP3-7.0.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Le projet de Vouglans Saut-Mortier : une optimisation d’ouvrages existants au service de la démultiplication des fonctionnalités de gestion de l’eau et de l’éne](https://doi.org/10.24346/cfbr_colloque_2026_t2_02) · 2026-12-01 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route ASSEMBLY · openalex · `C-1c6ff0e16a08`
  query [fr] "multi-aléas"
  > La vallée de l’Ain est un condensé des multi-fonctionnalités offertes par une chaîne de barrages hydroélectriques puisqu’elle permet une production de pointe saisonnalisée, l’ensemble des services systèmes, du stockage d’énergie par la T/P de Vouglans, du soutien d’étiage d’espèces protégées [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Deconstructing the 2024 Chooralmala Multihazard Cascade.](https://doi.org/10.21203/rs.3.rs-11917943/v1) · 2026-12-01 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-6cb27b498b49`
  query [en] "cascading hazards"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Cascading natural and socioeconomic impacts of Canadian wildfires](https://doi.org/10.1139/er-2026-0138) · 2026-11-25 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-700086bea43d`
  query [en] "cascading hazards"
  > Wildfires alter the physical, chemical, and biological properties of ecosystems, potentially triggering cascading natural and socioeconomic consequences within burned areas and in surrounding (downstream/downslope) unburned environments.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Mountain carbon budgets miss cryosphere hazard events](https://doi.org/10.3389/fenvs.2026.2008881) · 2026-11-19 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-72b17abc0a50`
  query [en] "cascading hazards"
  > These hazards mobilize large stores of carbon as well as rock, ice and water.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Compounded resilience: strengthening societies for interconnected hazards](https://doi.org/10.1057/s41599-026-09655-x) · 2026-11-28 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-d385b78116c2`
  query [en] "cascading hazards" (+1 more)
  > Hazards and crises increasingly occur as interconnected, cascading, and compounding events driven by climate change, digitalisation, socio-economic transformation, and other factors.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### STR-01-SEQUENCE-VS-EVENT
applies_to G-0123e8edea19 · gap OPEN · TERM_ONLY 132 more in term_only.json

CANDIDATES_PARTIAL en: 7 candidate(s); sources run arxiv, crossref, europepmc, openalex; jobs NOT_RUN on openalex (incomplete, see NOT_RUN)

- [Safer Hydropower Development in High mountain Asia (Integrating Hazard and Exposure Assessment)](https://doi.org/10.60566/5q9r9-2wj72) · 2026-12-02 · lang en · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-c110cd925091`
  query [en] "dam seismic evaluation earthquake sequence cumulative damage" (+1 more)
  > Furthermore, this vulnerability is global rather than uniquely Asian, as demonstrated by the May 2014 rock-ice avalanche on the Kazbegi Massif in Georgia's Greater Caucasus that severely damaged the Dariali Powerplant, and by the Beauregard Dam in the Italian Alps, [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Contar 20 plantas dentro de una franja no da 20 repeticiones: con las submuestras contadas como réplicas, entre el 32 % y el 40 % de los ensayos sin efecto «enc](https://doi.org/10.5281/zenodo.24580591) · 2026-11-27 · lang es · ABSTRACT · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-5b200b55d1ae`
  query [es] "réplicas"
  > En el estudio, tratar las observaciones internas de la franja como réplicas independientes produjo falsos positivos en el 32–40 % de los ensayos nulos, frente al 5 % nominal de los análisis que respetan la unidad experimental, y añadir el [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Secuencia sísmica de Santa María de Jesús–Palín (julio 2025): implicaciones para la tectónica activa y el campo de esfuerzos local: Santa María de Jesús–Palín s](https://openalex.org/W7240825267) · 2026-11-27 · lang es · ABSTRACT · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-68177be14080`
  query [es] "secuencia sísmica"
  > En la región de Santa María de Jesús, Sacatepéquez, Guatemala, a partir del 8 de julio de 2025 se registró una secuencia sísmica caracterizada por un evento premonitor de magnitud ML 4.8, seguido por un sismo principal de Mw 5.7 [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Probar un consorcio en finca sin engañarse: testigo de portador esterilizado, 4–6 réplicas y clasificación por tríos](https://doi.org/10.5281/zenodo.24676867) · 2026-11-30 · lang es · ABSTRACT · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-68b23ca068f5`
  query [es] "réplicas"
  > El método para probar un consorcio en finca sin engañarse: tres testigos (sin nada, portador solo y portador con consorcio esterilizado), réplicas de 4 a 6 sorteadas en bloques según la guía de investigación en finca de SARE, medición mínima [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Estadística esencial con inteligencia artificial para experimentar en microbiología y agronomía: diseño experimental desde cero, réplicas verdaderas y potencia,](https://doi.org/10.5281/zenodo.24667282) · 2026-11-29 · lang es · ABSTRACT · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-70cbcaddb287`
  query [es] "réplicas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Utilização de Automação no Monitoramento e na Segurança de Barragens: uma revisão sistemática de literatura Use of Automation in Dam Monitoring and Safety: a sy](https://doi.org/10.26848/rbgf.v19.05.p4454-4473) · 2026-11-30 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · crossref+openalex · `C-e5d30f1b0c0d`
  query [en] "dam safety" (+2 more)
  > Este estudo apresenta uma revisão sistemática da literatura sobre o uso de tecnologias inteligentes no monitoramento e segurança de barragens, considerando publicações científicas que abordam Internet das Coisas (IoT), Inteligência Artificial (IA), aprendizado de máquina e gêmeos digitais.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Investigación teórico-práctica: dinámica sísmica y probabilidad de réplicas del terremoto de Junín del 20 de noviembre de 2026](https://doi.org/10.5281/zenodo.24410078) · 2026-11-20 · lang es · ABSTRACT · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-ec995bbf0d69`
  query [es] "réplicas"
  > Este artículo presenta un análisis teórico-práctico de la dinámica sísmica y la probabilidad de réplicas del terremoto de magnitud 6.7 ocurrido en Junín (Perú) el 20 de noviembre de 2026, a una profundidad de 129 km.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [La réplica de Unihue: a 140.000–210.000 plantas/ha, un equipo independiente cosechó 23–25 t/ha de maíz, poco más de la mitad de lo declarado por Cruz González](https://doi.org/10.5281/zenodo.24597179) · 2026-11-27 · lang es · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-2c0352e37920`
  query [es] "réplicas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [La agenda colombiana del intestino: cinco huecos con diseño de réplica](https://doi.org/10.5281/zenodo.24527399) · 2026-11-25 · lang es · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-3116641cbd88`
  query [es] "réplicas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Un solo reglamento europeo rige el muestreo de micotoxinas desde el 1 de abril de 2024: qué derogó, cómo se estructura y de dónde sale la réplica del exportador](https://doi.org/10.5281/zenodo.24681879) · 2026-11-30 · lang es · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-34b6f9ba4f8b`
  query [es] "réplicas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [160,0 mg/L de fúlvico en 30 minutos y 255,6 mg/L de húmico en 3 horas: rendimiento por fracción y tiempo en leonardita, sin réplica](https://doi.org/10.5281/zenodo.24707602) · 2026-12-01 · lang es · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-4c0c68651b0f`
  query [es] "réplicas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Café irrigado en el Cerrado: el extracto de Ascophyllum rindió +37 % a +70 % en dos cosechas, sin réplica independiente (Fernandes & Silva, 2011)](https://doi.org/10.5281/zenodo.24576617) · 2026-11-27 · lang es · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-566556992371`
  query [es] "réplicas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Rehausse de barrages existants : Les enjeux de sécurité – retours d’expérience des DREAL Occitanie et AURA](https://doi.org/10.24346/cfbr_colloque_2026_t3_07) · 2026-12-01 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-5a1d4b622a3b`
  query [fr] "sécurité des barrages"
  > A la lumière de dossiers de demande de rehausse et d’un retour d’expérience sur des rehausses effectives, cette contribution (i) précise l'encadrement réglementaire, (ii) met en avant les principaux enjeux en termes de sécurité des dossiers de demande de rehausse, [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Una hectárea no es una réplica: B. velezensis a escala comercial y el +20–25 % sin prueba de significancia](https://doi.org/10.5281/zenodo.24488398) · 2026-11-24 · lang es · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-6d46e2f0c04d`
  query [es] "réplicas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [La seguridad hídrica de la finca se dimensiona con un balance y no con una obra: en Kenia, el 83 % de las presas de arena entregó menos de 1.000 m³ de agua](https://doi.org/10.5281/zenodo.24386648) · 2026-11-20 · lang es · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-6f06f1358ab2`
  query [es] "seguridad de presas"
  > La seguridad hídrica de una finca no se compra con una obra: se dimensiona con un balance que ordena primero la demanda por uso y por mes, después la oferta que la captación realmente entrega y solo entonces el tamaño [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Patrones de Invocación de Herramientas en GitHub Agentic Workflows — Paquete de réplica](https://doi.org/10.5281/zenodo.24706396) · 2026-12-01 · lang es · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-9669795adca0`
  query [es] "réplicas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Réplica colombiana en suelo: ácidos húmicos de carbón elevan el área foliar y la superficie radicular del maíz ICA V-109 en casa de malla (Valledupar, 2016)](https://doi.org/10.5281/zenodo.24573986) · 2026-11-27 · lang es · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-c4af8c05a6c1`
  query [es] "réplicas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Un positivo de campo en un perenne tropical, de un solo equipo y sin réplica: cacao CCN-51 con 2,23 t/ha bajo silicio frente a 0,78 t/ha del testigo](https://doi.org/10.5281/zenodo.24574606) · 2026-11-27 · lang es · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-cc9c0bdb891c`
  query [es] "réplicas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [FUNDAÇÕES EM BARRAGENS: ASPECTOS GEOTÉCNICOS, ESTABILIDADE E SEGURANÇA ESTRUTURAL](https://doi.org/10.56579/7cs10b12) · 2026-12-02 · lang pt · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · crossref+openalex · `C-ce8060d4cad0`
  query [pt] "segurança de barragens" (+1 more)
  > As fundações de barragens constituem elemento crítico para a segurança e o desempenho de estruturas hidráulicas, uma vez que transferem cargas elevadas e devem resistir à percolação, à erosão interna e a esforços sísmicos.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [En Latacunga, a 2.750 m, la mezcla artesanal de fibra y cáscara de coco 3:1 rindió 26 frutos y 155,3 g por planta de 'Biloxi': la única primaria tropical de alt](https://doi.org/10.5281/zenodo.24662888) · 2026-11-29 · lang es · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-e3d325d6b2c6`
  query [es] "réplicas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Criterio bayesiano de suficiencia de datos para estimación de amortiguamiento estructural: calibración sintética reproducible y caso operacional externo](https://doi.org/10.36561/ing.31.11) · 2026-12-02 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-22ba480063ae`
  query [es] "réplicas"
  > La calibración sintética usa un modelo de un grado de libertad (SDOF) completamente especificado y 100 réplicas por combinación de ventanas y prior, con los mismos registros compartidos entre priors.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [El patrón gana tiempo frente al HLB en Tahití, sin curarlo: menor severidad acumulada en Flying Dragon, Davis A y Swingle (Brasil)](https://doi.org/10.5281/zenodo.24661779) · 2026-11-29 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-264c0c2d1cef`
  query [es] "réplicas"
  > (2014), el patrón modula la velocidad del HLB en Tahití sin curarlo: menor área bajo la curva de severidad en Flying Dragon, Davis A y Swingle en Bebedouro, con réplicas qPCR-positivas en los ocho patrones; se declara el levantamiento de [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Barragens como fontes de degradação na bacia do rio doce](https://openalex.org/W7237314272) · 2026-11-19 · lang pt · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-67f7b8802a03`
  query [pt] "segurança de barragens"
  > Metodologia: Pesquisa bibliográfica e documental, utilizando informações de órgãos oficiais como Sistema Nacional de Informações sobre Segurança de Barragens (SNISB), Agência Nacional de Águas (ANA), IBAMA e Secretaria de Meio Ambiente de Minas Gerais (SEMAD).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Valledupar todavía no tiene resultados: la propuesta de sustancias húmicas y compost para un suelo salino-sódico es un diseño en futuro, no evidencia de eficaci](https://doi.org/10.5281/zenodo.24708182) · 2026-12-01 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-709585e55c13`
  query [es] "réplicas"
  > El documento de Aguirre Pérez, Lara Pereira y Bolaño Murgas (2024) sobre sustancias húmicas y compost en un suelo salino-sódico de Valledupar está redactado enteramente en futuro: plantea un experimento exploratorio de laboratorio con tres réplicas y una batería de [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Changes in growth kinetics and anionic protein fractions of Salmonella enterica subsp. enterica serovar Enteritidis cultured in peptone water and Rappaport-Vass](https://openalex.org/W7240743822) · 2026-11-27 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-96eb4f508a2e`
  query [es] "réplicas"
  > enteritidis (ATCC 13076) fueron cultivadas en microplacas de fondo redondo durante 48 horas a 37°C y 41°C, con dos réplicas biológicas y tres réplicas técnicas, las curvas de crecimiento se ajustaron al modelo de SGompertz para identificar cambios en la [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Heladas repetidas y calor en el cuajado, no el mal manejo: qué enciende la alternancia en el Hass y cómo no confundirla con un año malo](https://doi.org/10.5281/zenodo.24586540) · 2026-11-27 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-9abd839ec682`
  query [es] "daño acumulado"
  > (2015): los años de baja producción los iniciaron eventos climáticos adversos —heladas de 1990-91, 1998-99 y 2006-07 y calor excesivo durante el cuajado en 2008-09— y no el mal manejo, con solo 2 % de árboles encadenando dos años por [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [COGNITIVA-IA: simulaciones computacionales del modelo de medición de la capacidad de desempeño independiente bajo asistencia generativa](https://doi.org/10.5281/zenodo.24751909) · 2026-12-02 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-bac89d1d14f5`
  query [es] "réplicas"
  > Paquete reproducible con protocolo y criterios de aceptación congelados antes de la ejecución (SHA-256 ac0deef5e589c5b505c85736f0e36aefae674d991bdc2e5bd0abf32d5ba532e1), código, réplicas e informe de las simulaciones del modelo de teoría de respuesta al ítem con la asistencia generativa como faceta (capacidad independiente y propensión [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Efecto de un pipeline de preprocesamiento de imágenes intraorales sobre la segmentación de caries dentales condicionada por prompt mediante SAM 2](https://doi.org/10.61616/rvdc.v7i3.1991) · 2026-12-02 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-bcb737b699f7`
  query [es] "réplicas"
  > En Dice, la diferencia fue negativa en las tres réplicas, y el signo coincidió entre réplicas en diez de las once métricas.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [La rehabilitación por tala baja no superó al testigo sin podar: en el ensayo cubano la diferencia grande la puso el cultivar, no la poda](https://doi.org/10.5281/zenodo.24659895) · 2026-11-29 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-d6ec0c2816c4`
  query [es] "réplicas"
  > (2011), leído a texto completo: con bloques al azar, cuatro réplicas y cinco años, la rehabilitación por tala a 0,95–1,00 m de aguacates antillanos no superó al testigo sin podar ('José Antonio': acumulado 145,6 contra 142,7 kg/árbol, sin diferencia significativa; [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Parámetros de calidad seminal en zánganos y prolificidad de abejas reinas en colonias de Apis mellifera según época y tipo de fecundación](https://doi.org/10.5281/zenodo.24706263) · 2026-11-28 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-ea596df3f739`
  query [es] "réplicas"
  > Los datos corresponden a 10 colmenas con seis réplicas por colmena y época.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Réflexion pour l’exploitation future du réservoir de Kariba prenant en compte le changement climatique](https://doi.org/10.24346/cfbr_colloque_2026_p_13) · 2026-12-01 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-0db44a401e73`
  query [fr] "sécurité des barrages"
  > Ce mode de gestion uniforme, s’il va dans le sens de la sécurité, est aujourd’hui réexaminé alors que des incertitudes se font jour : (i) les deux études hydrologiques les plus récentes, réalisées en 1997 (Tractebel) et 2019 (MMD), ont [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [El doble estrés salino y su costo: dos fases, un umbral por cultivo y la ventana de arranque](https://doi.org/10.5281/zenodo.24575689) · 2026-11-26 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-14776227039b`
  query [es] "daño acumulado"
  > La salinidad cobra dos veces: primero como agua que la raíz no puede tomar — el efecto osmótico de la concentración total — y después como iones acumulados que queman la hoja vieja y recortan el área que fotosintetiza; las [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Rôle des barrages vis-à-vis des sécheresses : réflexions le long d’un méridien Nord-Sud, du Royaume-Uni au Maroc, en passant par la France et l’Espagne](https://doi.org/10.24346/cfbr_colloque_2026_t1_09) · 2026-12-01 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-173680379570`
  query [fr] "sécurité des barrages"
  > Aujourd'hui, l'enjeu est de maintenir en service et en sécurité plus de 1 200 grands barrages espagnols.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [CORDAP R&D Technology Roadmap: CARIBBEAN CORAL REEF EMERGENCY RESPONSE PLAN: A regional framework for preparedness, rapid response, recovery, and adaptive manag](https://doi.org/10.25781/kaust-six4x) · 2026-11-25 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-2303feb5fe35`
  query [en] "emergency action plan"
  > The Caribbean Coral Reef Emergency Response Plan (Plan) is a regional, operational framework designed to help governments, marine protected area (MPA) managers, restoration practitioners, and their partners prepare for, respond to, and recover from coral reef emergencies across the Wider [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Static and Dynamic Responses of a Valley-Type Ash Storage Dam After Intense Rainfall](https://doi.org/10.3390/app162311779) · 2026-11-27 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-269104beb501`
  query [en] "dam safety"
  > The static factor of safety of the starter dam decreased by approximately 20%.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Gestion Multi-usage de l'eau en Provence - Rôle des barrages réservoirs de la chaîne Durance Verdon](https://doi.org/10.24346/cfbr_colloque_2026_t3_01) · 2026-12-01 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-2713a832ea09`
  query [fr] "sécurité des barrages"
  > Composée de barrages (dont trois barrages réservoirs de tête Serre-Ponçon, Castillon, Sainte-Croix), d’usines enchaînées d’amont en aval et de canaux de dérivation, sa particularité est d’avoir été conçue pour répondre à trois usages : régulariser la Durance, sécuriser l’approvisionnement en [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Figari, E Cotule : Adaptation de barrages existants pour pérenniser la ressource en eau en Corse](https://doi.org/10.24346/cfbr_colloque_2026_t3_02) · 2026-12-01 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-4719d9c89b9b`
  query [fr] "sécurité des barrages"
  > L’Office d’Equipement Hydraulique de Corse (OEHC) est le gestionnaire de onze barrages classés de l’ile à destination de l’irrigation et/ou pour la production d’eau potable.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Soixante ans d’histoire des barrages français au travers du filtre du CTPBOH](https://doi.org/10.24346/cfbr_colloque_2026_cs) · 2026-12-01 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-60c2d43c2ba5`
  query [fr] "sécurité des barrages"
  > Saisi systématiquement depuis 1966 sur les principaux projets de barrages qui ont équipé le pays, et depuis 2008, sur les ouvrages de protection contre les inondations, le comité est un témoin privilégié des diverses dynamiques qui ont affecté le parc [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Sobre el daño foliar observado en quillay.](https://doi.org/10.52904/0718-4646.2026.673) · 2026-12-01 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · crossref · `C-6770dd90c957`
  query [es] "daño acumulado"
  > En observaciones de terreno realizadas en las regiones del Biobío y Ñuble, se ha detectado daño foliar caracterizado por manchas, lesiones, alteraciones de coloración, necrosis y pérdida prematura de hojas.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Intelligent Circular Embankment Dams: Integrating Waste‐Derived Materials, Self‐Healing Functions, Water Purification, and Sediment Management](https://doi.org/10.1002/eng2.71165) · 2026-11-26 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-75ab65cc52a3`
  query [en] "dam safety"
  > Embankment dams offer opportunities for material recovery and environmental services, but these functions must preserve containment, filtration, and drainage.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [El Andisol alofánico acidificado acumula en el trigo sarraceno el mismo aluminio que el no alofánico: 2,7–4,0 frente a 2,6–4,3 mg g⁻¹](https://doi.org/10.5281/zenodo.24687338) · 2026-11-30 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-7fd6c8820033`
  query [es] "daño acumulado"
  > (2011) muestran que el daño ácido de los Andosoles es toxicidad de aluminio en ambos tipos de suelo: el Al acumulado fue 2,6–4,3 mg g⁻¹ en los no alofánicos (pH en agua 4,4–4,7), apenas 0,4–1,4 mg g⁻¹ en los alofánicos [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Arquitectura Oncológica Inmuno-Preservadora sin Quimioterapia ni Radioterapia: Integración Proteica y Celular de Amplificación de la Red TP53, Control Teloméric](https://doi.org/10.6084/m9.figshare.35104411) · 2026-11-24 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-81565e74e4d2`
  query [es] "rotura en cascada"
  > A nivel molecular, dosis de radiación tan bajas como 0,5 a 1,5 Gy activan la cascada ATM-p53-PUMA en linfocitos circulantes e inducen apoptosis masiva, mientras que los citotóxicos clásicos agotan las células madre hematopoyéticas y provocan linfopenia grave de grado [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Stockage d’eau potable et protection contre les crues par les barrages de Saint-Etienne Métropole : des enjeux d’hier et de demain](https://doi.org/10.24346/cfbr_colloque_2026_t1_01) · 2026-12-01 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-85524e056016`
  query [fr] "sécurité des barrages"
  > En réponse à ces enjeux contradictoires, les communes qui constituent la Métropole de Saint-Étienne se sont dotées d'un patrimoine exceptionnel de douze barrages, construits sur plus d’un siècle et répondant initialement à des vocations multiples : alimentation en eau potable, [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Arquitectura Oncológica Inmuno-Preservadora sin Quimioterapia ni Radioterapia: Integración Proteica y Celular de Amplificación de la Red TP53, Control Teloméric](https://doi.org/10.5281/zenodo.24495715) · 2026-11-24 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-87d05756f8af`
  query [es] "rotura en cascada"
  > A nivel molecular, dosis de radiación tan bajas como 0,5 a 1,5 Gy activan la cascada ATM-p53-PUMA en linfocitos circulantes e inducen apoptosis masiva, mientras que los citotóxicos clásicos agotan las células madre hematopoyéticas y provocan linfopenia grave de grado [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Data and code for: Attributing damage in recorded earthquake sequences – counterfactual and state-dependent analyses of the building stock around six stations o](https://doi.org/10.5281/zenodo.24494055) · 2026-11-24 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-8d846d55b542`
  query [en] "aftershock fragility"
  > The archive contains the OpenSeesPy archetype models; the outcomes, hinge outputs and response histories of the mainshock, sequence and second-event-alone analyses; building- and station-level collapse and damage probabilities and the counterfactual attribution; the demand-scaled event pairs, the Nurdağı aftershock and [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Enjeux de la gestion de la retenue du barrage de Vinca (66) multifonctions, face aux défis futurs](https://doi.org/10.24346/cfbr_colloque_2026_t1_10) · 2026-12-01 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-c4f11d939f63`
  query [fr] "sécurité des barrages"
  > Dans un contexte méditerranéen marqué par l’alternance entre sécheresse sévères et crues intenses, cette double fonction place l’ouvrage au cœur des arbitrages entre sécurité des biens et des personnes, satisfaction des usages, préservation des milieux aquatiques et acceptabilité territoriale.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Eau et Civilisation au Maroc : Entre tradition et modernité - La gestion sociale de l’eau et la politique des barrages comme exemple](https://doi.org/10.24346/cfbr_colloque_2026_p_07) · 2026-12-01 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-d4f6e01d0b25`
  query [fr] "sécurité des barrages"
  > Aujourd’hui, la communauté internationale se mobilise à travers l’approche actuelle multidimensionnelle, et la coopération environnementale internationale, pour repenser les difficultés environnementales et la transition écologique, la politique des barrages, plus la question hydraulique, comme un enjeu de sécurité locale, régionale, [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Clasificador automático multilabel de electrocardiogramas de 12 derivaciones mediante redes neuronales convolucionales profundas](https://doi.org/10.5281/zenodo.24685215) · 2026-11-30 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-da6819879f3c`
  query [es] "réplicas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Rehausse du barrage du Lac de la Ganne : adaptation fonctionnelle d’un ouvrage de classe B pour renforcer la résilience territoriale](https://doi.org/10.24346/cfbr_colloque_2026_p_16) · 2026-12-01 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-e998446429f7`
  query [fr] "sécurité des barrages"
  > La réhausse du barrage, réalisée sous la maîtrise d’œuvre d’EGIS entre 2023 et 2024, avait pour objectif principal d’augmenter la capacité de stockage du plan d’eau tout en garantissant la sécurité de l’ouvrage face aux sollicitations hydrauliques extrêmes, dans un [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Prevención de riesgos y responsabilidad en los procesos industriales](https://doi.org/10.53673/th.v6i4.687) · 2026-11-26 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-fb50deb0d423`
  query [es] "seguridad de presas"
  > La seguridad de quienes participan en esa red no puede depender únicamente de que cada trabajador recuerde una instrucción.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Un système résilient et à faible impact environnemental pour la réalisation de nouveaux aménagements](https://doi.org/10.24346/cfbr_colloque_2026_p_12) · 2026-12-01 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-fd3b7c7c73f2`
  query [fr] "sécurité des barrages"
  > Les exigences primordiales de ces infrastructures sont la sécurité et la durabilité.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Seepage Failure Mechanism of the Shaidham Concrete-Face Random-Fill Dam During Reservoir Water Infiltration](https://doi.org/10.3390/infrastructures11120436) · 2026-11-22 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-fe3f0ccd244a`
  query [en] "dam safety"
  > The available evidence associates the damage mainly with concentrated infiltration along the right and left abutments and high hydraulic gradients through the dam body, reflecting insufficient characterization of the site geology, deficiencies in planning, engineering design and maintenance, and the [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### STR-02-BASIN-CASCADE-AGGREGATION
applies_to G-d8454b450e03 · gap OPEN · TERM_ONLY 217 more in term_only.json

CANDIDATES_PARTIAL en: 9 candidate(s); sources run arxiv, crossref, europepmc, openalex; jobs NOT_RUN on openalex (incomplete, see NOT_RUN)

- [Safer Hydropower Development in High mountain Asia (Integrating Hazard and Exposure Assessment)](https://doi.org/10.60566/5q9r9-2wj72) · 2026-12-02 · lang en · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-822f554a5e46`
  query [en] "cascading hazards" (+2 more)
  > Crucially, the third stage evaluates hazard interactions, distinguishing between single hazards acting alone, cumulative hazards acting independently and adding up, and cascading chains in which one trigger initiates a sequence of downstream disasters, such as a rock-ice avalanche causing lake [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Afetin İzinde: A Multi-Hazard Disaster Risk Analysis and Decision Support Software System](https://doi.org/10.5281/zenodo.24514466) · 2026-11-24 · lang en · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route WATCH · openalex · `C-8c3d5906e6c0`
  query [en] "multi-hazard"
  > In this study, we present Afetin İzinde (On the Trail of Disaster), an integrated multi-hazard disaster risk analysis and spatial decision support software system designed to evaluate regional vulnerability and enhance pre-disaster preparedness.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Utilização de Automação no Monitoramento e na Segurança de Barragens: uma revisão sistemática de literatura Use of Automation in Dam Monitoring and Safety: a sy](https://doi.org/10.26848/rbgf.v19.05.p4454-4473) · 2026-11-30 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · crossref+openalex · `C-a3722d8b13be`
  query [en] "dam safety" (+2 more)
  > Este estudo apresenta uma revisão sistemática da literatura sobre o uso de tecnologias inteligentes no monitoramento e segurança de barragens, considerando publicações científicas que abordam Internet das Coisas (IoT), Inteligência Artificial (IA), aprendizado de máquina e gêmeos digitais.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Reproducibility Package for Evidence-Grounded Bayesian Networks for Urban Multi-Hazard Assessment in Tehran: From Spatial Data to Probabilistic Inference](https://doi.org/10.5281/zenodo.24570966) · 2026-11-26 · lang en · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route WATCH · openalex · `C-b7cf44f43134`
  query [en] "multi-hazard"
  > This reproducibility package accompanies the study entitled “Evidence-Grounded Bayesian Networks for Urban Multi-Hazard Assessment in Tehran: From Spatial Data to Probabilistic Inference.” The package provides the computational resources, processed datasets, aggregated expert judgments, complete conditional probability tables (CPTs), Bayesian network [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Development of a Probabilistic Risk Assessment Method for Combined External Hazards: Modeling Frameworks and Application Examples for Multi-Hazard Events](https://doi.org/10.3390/jne7040071) · 2026-12-02 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route WATCH · crossref+openalex · `C-f615a46e05e8`
  query [en] "multi-hazard" (+3 more)
  > The Fukushima Daiichi Nuclear Power Plant accident highlighted the importance of developing safety assessment methods that explicitly consider multi-hazard events, such as simultaneous earthquake shaking and tsunami submersion.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Rehausse de barrages existants : Les enjeux de sécurité – retours d’expérience des DREAL Occitanie et AURA](https://doi.org/10.24346/cfbr_colloque_2026_t3_07) · 2026-12-01 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · openalex · `C-c0bae2346dab`
  query [fr] "sécurité des barrages"
  > A la lumière de dossiers de demande de rehausse et d’un retour d’expérience sur des rehausses effectives, cette contribution (i) précise l'encadrement réglementaire, (ii) met en avant les principaux enjeux en termes de sécurité des dossiers de demande de rehausse, [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [FUNDAÇÕES EM BARRAGENS: ASPECTOS GEOTÉCNICOS, ESTABILIDADE E SEGURANÇA ESTRUTURAL](https://doi.org/10.56579/7cs10b12) · 2026-12-02 · lang pt · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · crossref+openalex · `C-cb944b5acbba`
  query [pt] "segurança de barragens" (+1 more)
  > As fundações de barragens constituem elemento crítico para a segurança e o desempenho de estruturas hidráulicas, uma vez que transferem cargas elevadas e devem resistir à percolação, à erosão interna e a esforços sísmicos.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [La seguridad hídrica de la finca se dimensiona con un balance y no con una obra: en Kenia, el 83 % de las presas de arena entregó menos de 1.000 m³ de agua](https://doi.org/10.5281/zenodo.24386648) · 2026-11-20 · lang es · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · openalex · `C-f9cf5ec9a432`
  query [es] "seguridad de presas"
  > La seguridad hídrica de una finca no se compra con una obra: se dimensiona con un balance que ordena primero la demanda por uso y por mes, después la oferta que la captación realmente entrega y solo entonces el tamaño [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Barragens como fontes de degradação na bacia do rio doce](https://openalex.org/W7237314272) · 2026-11-19 · lang pt · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · openalex · `C-0c7d52e443f1`
  query [pt] "segurança de barragens"
  > Metodologia: Pesquisa bibliográfica e documental, utilizando informações de órgãos oficiais como Sistema Nacional de Informações sobre Segurança de Barragens (SNISB), Agência Nacional de Águas (ANA), IBAMA e Secretaria de Meio Ambiente de Minas Gerais (SEMAD).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Arquitectura Oncológica Inmuno-Preservadora sin Quimioterapia ni Radioterapia: Integración Proteica y Celular de Amplificación de la Red TP53, Control Teloméric](https://doi.org/10.5281/zenodo.24495715) · 2026-11-24 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · openalex · `C-186e1dadf5b5`
  query [es] "rotura en cascada"
  > A nivel molecular, dosis de radiación tan bajas como 0,5 a 1,5 Gy activan la cascada ATM-p53-PUMA en linfocitos circulantes e inducen apoptosis masiva, mientras que los citotóxicos clásicos agotan las células madre hematopoyéticas y provocan linfopenia grave de grado [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Soixante ans d’histoire des barrages français au travers du filtre du CTPBOH](https://doi.org/10.24346/cfbr_colloque_2026_cs) · 2026-12-01 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · openalex · `C-19dc56a994e6`
  query [fr] "sécurité des barrages"
  > Saisi systématiquement depuis 1966 sur les principaux projets de barrages qui ont équipé le pays, et depuis 2008, sur les ouvrages de protection contre les inondations, le comité est un témoin privilégié des diverses dynamiques qui ont affecté le parc [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Réflexion pour l’exploitation future du réservoir de Kariba prenant en compte le changement climatique](https://doi.org/10.24346/cfbr_colloque_2026_p_13) · 2026-12-01 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · openalex · `C-2237e7421ed1`
  query [fr] "sécurité des barrages"
  > Ce mode de gestion uniforme, s’il va dans le sens de la sécurité, est aujourd’hui réexaminé alors que des incertitudes se font jour : (i) les deux études hydrologiques les plus récentes, réalisées en 1997 (Tractebel) et 2019 (MMD), ont [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Rehausse du barrage du Lac de la Ganne : adaptation fonctionnelle d’un ouvrage de classe B pour renforcer la résilience territoriale](https://doi.org/10.24346/cfbr_colloque_2026_p_16) · 2026-12-01 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · openalex · `C-42e261d84829`
  query [fr] "sécurité des barrages"
  > La réhausse du barrage, réalisée sous la maîtrise d’œuvre d’EGIS entre 2023 et 2024, avait pour objectif principal d’augmenter la capacité de stockage du plan d’eau tout en garantissant la sécurité de l’ouvrage face aux sollicitations hydrauliques extrêmes, dans un [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [CORDAP R&D Technology Roadmap: CARIBBEAN CORAL REEF EMERGENCY RESPONSE PLAN: A regional framework for preparedness, rapid response, recovery, and adaptive manag](https://doi.org/10.25781/kaust-six4x) · 2026-11-25 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-4635d04da897`
  query [en] "emergency action plan"
  > The Caribbean Coral Reef Emergency Response Plan (Plan) is a regional, operational framework designed to help governments, marine protected area (MPA) managers, restoration practitioners, and their partners prepare for, respond to, and recover from coral reef emergencies across the Wider [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Mountain carbon budgets miss cryosphere hazard events](https://doi.org/10.3389/fenvs.2026.2008881) · 2026-11-19 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-5ae0bdd03b60`
  query [en] "cascading hazards"
  > These hazards mobilize large stores of carbon as well as rock, ice and water.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Gestion Multi-usage de l'eau en Provence - Rôle des barrages réservoirs de la chaîne Durance Verdon](https://doi.org/10.24346/cfbr_colloque_2026_t3_01) · 2026-12-01 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · openalex · `C-976ada508dd2`
  query [fr] "sécurité des barrages"
  > Composée de barrages (dont trois barrages réservoirs de tête Serre-Ponçon, Castillon, Sainte-Croix), d’usines enchaînées d’amont en aval et de canaux de dérivation, sa particularité est d’avoir été conçue pour répondre à trois usages : régulariser la Durance, sécuriser l’approvisionnement en [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Un système résilient et à faible impact environnemental pour la réalisation de nouveaux aménagements](https://doi.org/10.24346/cfbr_colloque_2026_p_12) · 2026-12-01 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · openalex · `C-ae1745362a04`
  query [fr] "sécurité des barrages"
  > Les exigences primordiales de ces infrastructures sont la sécurité et la durabilité.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Stockage d’eau potable et protection contre les crues par les barrages de Saint-Etienne Métropole : des enjeux d’hier et de demain](https://doi.org/10.24346/cfbr_colloque_2026_t1_01) · 2026-12-01 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · openalex · `C-b1f19a0cec0e`
  query [fr] "sécurité des barrages"
  > En réponse à ces enjeux contradictoires, les communes qui constituent la Métropole de Saint-Étienne se sont dotées d'un patrimoine exceptionnel de douze barrages, construits sur plus d’un siècle et répondant initialement à des vocations multiples : alimentation en eau potable, [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Arquitectura Oncológica Inmuno-Preservadora sin Quimioterapia ni Radioterapia: Integración Proteica y Celular de Amplificación de la Red TP53, Control Teloméric](https://doi.org/10.6084/m9.figshare.35104411) · 2026-11-24 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · openalex · `C-bc4f03b39c8a`
  query [es] "rotura en cascada"
  > A nivel molecular, dosis de radiación tan bajas como 0,5 a 1,5 Gy activan la cascada ATM-p53-PUMA en linfocitos circulantes e inducen apoptosis masiva, mientras que los citotóxicos clásicos agotan las células madre hematopoyéticas y provocan linfopenia grave de grado [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Seepage Failure Mechanism of the Shaidham Concrete-Face Random-Fill Dam During Reservoir Water Infiltration](https://doi.org/10.3390/infrastructures11120436) · 2026-11-22 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-c0ff19b1e093`
  query [en] "dam safety"
  > The available evidence associates the damage mainly with concentrated infiltration along the right and left abutments and high hydraulic gradients through the dam body, reflecting insufficient characterization of the site geology, deficiencies in planning, engineering design and maintenance, and the [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Prevención de riesgos y responsabilidad en los procesos industriales](https://doi.org/10.53673/th.v6i4.687) · 2026-11-26 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · openalex · `C-c47ab4963a95`
  query [es] "seguridad de presas"
  > La seguridad de quienes participan en esa red no puede depender únicamente de que cada trabajador recuerde una instrucción.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Figari, E Cotule : Adaptation de barrages existants pour pérenniser la ressource en eau en Corse](https://doi.org/10.24346/cfbr_colloque_2026_t3_02) · 2026-12-01 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · openalex · `C-c7468e74e71a`
  query [fr] "sécurité des barrages"
  > L’Office d’Equipement Hydraulique de Corse (OEHC) est le gestionnaire de onze barrages classés de l’ile à destination de l’irrigation et/ou pour la production d’eau potable.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Eau et Civilisation au Maroc : Entre tradition et modernité - La gestion sociale de l’eau et la politique des barrages comme exemple](https://doi.org/10.24346/cfbr_colloque_2026_p_07) · 2026-12-01 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · openalex · `C-cf85570e024e`
  query [fr] "sécurité des barrages"
  > Aujourd’hui, la communauté internationale se mobilise à travers l’approche actuelle multidimensionnelle, et la coopération environnementale internationale, pour repenser les difficultés environnementales et la transition écologique, la politique des barrages, plus la question hydraulique, comme un enjeu de sécurité locale, régionale, [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Infrastructure Cascade Modeling in Riverine Networks Post-Oil Blowout: A Resilience Framework for Opu-Nembe, Nigeria](https://doi.org/10.5281/zenodo.24432962) · 2026-12-01 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-d908beab19eb`
  query [en] "cascading hazards"
  > This study models the cascading network failures triggered within isolated riverine communities following a major industrial infrastructure shock.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Enjeux de la gestion de la retenue du barrage de Vinca (66) multifonctions, face aux défis futurs](https://doi.org/10.24346/cfbr_colloque_2026_t1_10) · 2026-12-01 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · openalex · `C-dc8e71d404cb`
  query [fr] "sécurité des barrages"
  > Dans un contexte méditerranéen marqué par l’alternance entre sécheresse sévères et crues intenses, cette double fonction place l’ouvrage au cœur des arbitrages entre sécurité des biens et des personnes, satisfaction des usages, préservation des milieux aquatiques et acceptabilité territoriale.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Rôle des barrages vis-à-vis des sécheresses : réflexions le long d’un méridien Nord-Sud, du Royaume-Uni au Maroc, en passant par la France et l’Espagne](https://doi.org/10.24346/cfbr_colloque_2026_t1_09) · 2026-12-01 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · openalex · `C-e550c24fc607`
  query [fr] "sécurité des barrages"
  > Aujourd'hui, l'enjeu est de maintenir en service et en sécurité plus de 1 200 grands barrages espagnols.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Le projet de Vouglans Saut-Mortier : une optimisation d’ouvrages existants au service de la démultiplication des fonctionnalités de gestion de l’eau et de l’éne](https://doi.org/10.24346/cfbr_colloque_2026_t2_02) · 2026-12-01 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · openalex · `C-ea11423b6f5f`
  query [fr] "multi-aléas"
  > La vallée de l’Ain est un condensé des multi-fonctionnalités offertes par une chaîne de barrages hydroélectriques puisqu’elle permet une production de pointe saisonnalisée, l’ensemble des services systèmes, du stockage d’énergie par la T/P de Vouglans, du soutien d’étiage d’espèces protégées [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### STR-03-DUAL-FUNCTION-STRUCTURES
applies_to G-24b76f98f703 · gap OPEN · TERM_ONLY 31 more in term_only.json

CANDIDATES_PARTIAL en: 4 candidate(s); sources run arxiv, crossref, europepmc, openalex; jobs NOT_RUN on openalex (incomplete, see NOT_RUN)

- [Safer Hydropower Development in High mountain Asia (Integrating Hazard and Exposure Assessment)](https://doi.org/10.60566/5q9r9-2wj72) · 2026-12-02 · lang en · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY,REANALYSIS · openalex · `C-01606812d9cf`
  query [en] "bridge on dam inventory" (+1 more)
  > To anchor the framework in an active multi-hazard setting, the project examines Nepal's Dudh Koshi Basin, mapping proposed dam sites alongside regional landslide risk zoning (with susceptibility values spanning from roughly 0.03 to 0.94) and a dense inventory of glacial [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Using Specify in Broader Science Infrastructure](https://doi.org/10.3897/biss.10.224087) · 2026-11-30 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY,REANALYSIS · openalex · `C-32a3b5254d9b`
  query [en] "bridge-dam" (+1 more)
  > Extension via a "Bystander" Application To bridge operational gaps where Specify’s native features do not align with our specific institutional workflows, we developed a specialised "bystander" application.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Geo (Territorial GeoSpatial SuperData): Measured Layers of the U.S. Virgin Islands, Early Release (December 2026)](https://doi.org/10.5281/zenodo.24729936) · 2026-12-01 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY,REANALYSIS · openalex · `C-86a861f72bb8`
  query [en] "bridge-dam"
  > Virgin Islands' ground so far, from the USGS lidar surveys of 2018 and 2024-25: where the ground was built up or dug out between them, the places guts meet roads (gut-road crossings) and the roads that act as dams, land [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Image-Based Measurement of Sub-pixel Concrete Crack Widths at Long Distance without In-Image References](https://doi.org/10.5281/zenodo.24439636) · 2026-11-22 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY,REANALYSIS · openalex · `C-bcf5f447e377`
  query [en] "bridge-dam"
  > Yet conventional crack gauges are of limited accuracy and need physical access to the surface, which is costly and hazardous on bridges, dams, retaining walls and other elevated structures.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### SUB-01-FILL-INVENTORY
applies_to G-67d4f63c7ffc · gap OPEN · TERM_ONLY 55 more in term_only.json

CANDIDATES_PARTIAL en: 2 candidate(s); sources run arxiv, crossref, europepmc, openalex; jobs NOT_RUN on openalex (incomplete, see NOT_RUN)

- [GO-KGC: Grounded, Ontology-based Knowledge Graph Construction](https://doi.org/10.5281/zenodo.24691469) · 2026-11-30 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-37d4c1797cce`
  query [en] "made ground"
  > Contents Folder Contents data/ train.jsonl (7,080), dev.jsonl (990), test.jsonl (2,101): one record per text, with the text, the category's ontology, the grounded anchors, the gold triples and the linked entities documents/ multi-sentence documents for end-to-end evaluation (733 train, 124 dev, [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Axiom-Grounded AI Alignment Framework (AGAF): Open Research Package — Experimental Evidence, Cross-Platform Ablation Studies, Validation and Replication Materia](https://doi.org/10.5281/zenodo.24699363) · 2026-11-30 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-6d7006f922f6`
  query [en] "made ground"
  > Axiom-Grounded AI Alignment Framework (AGAF) — Open Research Package This supplementary research package supports the Axiom-Grounded AI Alignment Framework (AGAF), an openly available research initiative investigating whether axiom-grounded reasoning can improve artificial intelligence reliability, truthfulness, coherence and alignment, with the [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### SUB-02-DEPOSITION-DEPTH
applies_to G-051390b91902 · gap OPEN · TERM_ONLY 56 more in term_only.json

CANDIDATES_PARTIAL en: 1 candidate(s); sources run arxiv, crossref, europepmc, openalex; jobs NOT_RUN on openalex (incomplete, see NOT_RUN)

- [GIS-Based Geomorphological Mapping for Hydrogeomorphic Characterization and Groundwater Potential Assessment in Laveru Catchment, Srikakulam District, Andhra Pr](https://doi.org/10.22214/ijraset.2026.85942) · 2026-11-30 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-e3eaac25d764`
  query [en] "artificial fill mapping"
  > The integration of geomorphological mapping with hydrogeological interpretation provides a framework for identifying vulnerable zones and prioritizing sustainable groundwater management and artificial recharge interventions.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### SUB-03-PAVEMENT-AS-CRUST
applies_to G-b3eb0e121a41 · gap OPEN · TERM_ONLY 43 more in term_only.json

CANDIDATES_PARTIAL en: 2 candidate(s); sources run arxiv, crossref, europepmc, openalex; jobs NOT_RUN on openalex (incomplete, see NOT_RUN)

- [Regional Variations in Earthquake-Induced Liquefaction Characteristics of Saturated Loess](https://doi.org/10.3390/app162311962) · 2026-12-02 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route ASSEMBLY · crossref+openalex · `C-e50a7487b756`
  query [en] "liquefaction" (+1 more)
  > Earthquake-induced liquefaction of saturated loess is among the most destructive geological hazards in loess regions and frequently results in large-scale slope instability and long-runout flowslides.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [SPT-CPT-VS-DPT VERİTABANLARINA DAYALI SİSMİK ZEMİN SIVILAŞMASI BAŞLANGICI VE YÜZEY BELİRTİ ŞİDDETİNİN BİRLEŞİK DEĞERLENDİRİLMESİ](https://openalex.org/W7240827214) · 2026-11-27 · lang en · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-053b924d3efa`
  query [en] "excess pore pressure"
  > Seismic soil liquefaction is defined as the loss of shear strength and stiffness resulting from the buildup of excess pore pressure during intense ground shaking.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Modelagem da dinâmica de deslizamentos: o papel do coeficiente de atrito e da mecânica dos solos na prevenção de desastres urbano](https://openalex.org/W7237320152) · 2026-11-19 · lang pt · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route ASSEMBLY · openalex · `C-ac2a7d3cba48`
  query [pt] "poropressão"
  > A coleta focou em trabalhos sobre o critério de Mohr-Coulomb, a influência da poropressão e os Métodos de Equilíbrio Limite.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### SUB-04-CAPPING-PRESSURE-REDIRECT
applies_to G-ec4486dc84b7 · gap OPEN · TERM_ONLY 100 more in term_only.json

- [Investigación teórico-práctica: dinámica sísmica y probabilidad de réplicas del terremoto de Junín del 20 de noviembre de 2026](https://doi.org/10.5281/zenodo.24410078) · 2026-11-20 · lang es · ABSTRACT · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-6de7608da14f`
  query [es] "réplicas"
  > Este artículo presenta un análisis teórico-práctico de la dinámica sísmica y la probabilidad de réplicas del terremoto de magnitud 6.7 ocurrido en Junín (Perú) el 20 de noviembre de 2026, a una profundidad de 129 km.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Secuencia sísmica de Santa María de Jesús–Palín (julio 2025): implicaciones para la tectónica activa y el campo de esfuerzos local: Santa María de Jesús–Palín s](https://openalex.org/W7240825267) · 2026-11-27 · lang es · ABSTRACT · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-7070a0e72407`
  query [es] "secuencia sísmica"
  > En la región de Santa María de Jesús, Sacatepéquez, Guatemala, a partir del 8 de julio de 2025 se registró una secuencia sísmica caracterizada por un evento premonitor de magnitud ML 4.8, seguido por un sismo principal de Mw 5.7 [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Estadística esencial con inteligencia artificial para experimentar en microbiología y agronomía: diseño experimental desde cero, réplicas verdaderas y potencia,](https://doi.org/10.5281/zenodo.24667282) · 2026-11-29 · lang es · ABSTRACT · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-7e5f7e70036c`
  query [es] "réplicas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Probar un consorcio en finca sin engañarse: testigo de portador esterilizado, 4–6 réplicas y clasificación por tríos](https://doi.org/10.5281/zenodo.24676867) · 2026-11-30 · lang es · ABSTRACT · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-9b27b70b64fe`
  query [es] "réplicas"
  > El método para probar un consorcio en finca sin engañarse: tres testigos (sin nada, portador solo y portador con consorcio esterilizado), réplicas de 4 a 6 sorteadas en bloques según la guía de investigación en finca de SARE, medición mínima [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Contar 20 plantas dentro de una franja no da 20 repeticiones: con las submuestras contadas como réplicas, entre el 32 % y el 40 % de los ensayos sin efecto «enc](https://doi.org/10.5281/zenodo.24580591) · 2026-11-27 · lang es · ABSTRACT · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-e57b86f4c9c5`
  query [es] "réplicas"
  > En el estudio, tratar las observaciones internas de la franja como réplicas independientes produjo falsos positivos en el 32–40 % de los ensayos nulos, frente al 5 % nominal de los análisis que respetan la unidad experimental, y añadir el [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [En Latacunga, a 2.750 m, la mezcla artesanal de fibra y cáscara de coco 3:1 rindió 26 frutos y 155,3 g por planta de 'Biloxi': la única primaria tropical de alt](https://doi.org/10.5281/zenodo.24662888) · 2026-11-29 · lang es · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-039cf70e2334`
  query [es] "réplicas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Un solo reglamento europeo rige el muestreo de micotoxinas desde el 1 de abril de 2024: qué derogó, cómo se estructura y de dónde sale la réplica del exportador](https://doi.org/10.5281/zenodo.24681879) · 2026-11-30 · lang es · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-13657d541044`
  query [es] "réplicas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [La réplica de Unihue: a 140.000–210.000 plantas/ha, un equipo independiente cosechó 23–25 t/ha de maíz, poco más de la mitad de lo declarado por Cruz González](https://doi.org/10.5281/zenodo.24597179) · 2026-11-27 · lang es · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-44c137019191`
  query [es] "réplicas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Una hectárea no es una réplica: B. velezensis a escala comercial y el +20–25 % sin prueba de significancia](https://doi.org/10.5281/zenodo.24488398) · 2026-11-24 · lang es · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-48cc9f5ac133`
  query [es] "réplicas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Patrones de Invocación de Herramientas en GitHub Agentic Workflows — Paquete de réplica](https://doi.org/10.5281/zenodo.24706396) · 2026-12-01 · lang es · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-4ff62a12840b`
  query [es] "réplicas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [160,0 mg/L de fúlvico en 30 minutos y 255,6 mg/L de húmico en 3 horas: rendimiento por fracción y tiempo en leonardita, sin réplica](https://doi.org/10.5281/zenodo.24707602) · 2026-12-01 · lang es · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-59ef3baaaa48`
  query [es] "réplicas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Café irrigado en el Cerrado: el extracto de Ascophyllum rindió +37 % a +70 % en dos cosechas, sin réplica independiente (Fernandes & Silva, 2011)](https://doi.org/10.5281/zenodo.24576617) · 2026-11-27 · lang es · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-6668714b847a`
  query [es] "réplicas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [La agenda colombiana del intestino: cinco huecos con diseño de réplica](https://doi.org/10.5281/zenodo.24527399) · 2026-11-25 · lang es · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-b53cad62bb00`
  query [es] "réplicas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Un positivo de campo en un perenne tropical, de un solo equipo y sin réplica: cacao CCN-51 con 2,23 t/ha bajo silicio frente a 0,78 t/ha del testigo](https://doi.org/10.5281/zenodo.24574606) · 2026-11-27 · lang es · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-b5bd36c49ea1`
  query [es] "réplicas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Réplica colombiana en suelo: ácidos húmicos de carbón elevan el área foliar y la superficie radicular del maíz ICA V-109 en casa de malla (Valledupar, 2016)](https://doi.org/10.5281/zenodo.24573986) · 2026-11-27 · lang es · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-e71060c3cf7b`
  query [es] "réplicas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Heladas repetidas y calor en el cuajado, no el mal manejo: qué enciende la alternancia en el Hass y cómo no confundirla con un año malo](https://doi.org/10.5281/zenodo.24586540) · 2026-11-27 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-04d62125f29d`
  query [es] "daño acumulado"
  > (2015): los años de baja producción los iniciaron eventos climáticos adversos —heladas de 1990-91, 1998-99 y 2006-07 y calor excesivo durante el cuajado en 2008-09— y no el mal manejo, con solo 2 % de árboles encadenando dos años por [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Modelagem da dinâmica de deslizamentos: o papel do coeficiente de atrito e da mecânica dos solos na prevenção de desastres urbano](https://openalex.org/W7237320152) · 2026-11-19 · lang pt · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-12917f8b2cd1`
  query [pt] "poropressão"
  > A coleta focou em trabalhos sobre o critério de Mohr-Coulomb, a influência da poropressão e os Métodos de Equilíbrio Limite.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [COGNITIVA-IA: simulaciones computacionales del modelo de medición de la capacidad de desempeño independiente bajo asistencia generativa](https://doi.org/10.5281/zenodo.24751909) · 2026-12-02 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-3986216e30ea`
  query [es] "réplicas"
  > Paquete reproducible con protocolo y criterios de aceptación congelados antes de la ejecución (SHA-256 ac0deef5e589c5b505c85736f0e36aefae674d991bdc2e5bd0abf32d5ba532e1), código, réplicas e informe de las simulaciones del modelo de teoría de respuesta al ítem con la asistencia generativa como faceta (capacidad independiente y propensión [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Changes in growth kinetics and anionic protein fractions of Salmonella enterica subsp. enterica serovar Enteritidis cultured in peptone water and Rappaport-Vass](https://openalex.org/W7240743822) · 2026-11-27 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-3c5840aa54d9`
  query [es] "réplicas"
  > enteritidis (ATCC 13076) fueron cultivadas en microplacas de fondo redondo durante 48 horas a 37°C y 41°C, con dos réplicas biológicas y tres réplicas técnicas, las curvas de crecimiento se ajustaron al modelo de SGompertz para identificar cambios en la [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [El patrón gana tiempo frente al HLB en Tahití, sin curarlo: menor severidad acumulada en Flying Dragon, Davis A y Swingle (Brasil)](https://doi.org/10.5281/zenodo.24661779) · 2026-11-29 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-87ac11db571e`
  query [es] "réplicas"
  > (2014), el patrón modula la velocidad del HLB en Tahití sin curarlo: menor área bajo la curva de severidad en Flying Dragon, Davis A y Swingle en Bebedouro, con réplicas qPCR-positivas en los ocho patrones; se declara el levantamiento de [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Efecto de un pipeline de preprocesamiento de imágenes intraorales sobre la segmentación de caries dentales condicionada por prompt mediante SAM 2](https://doi.org/10.61616/rvdc.v7i3.1991) · 2026-12-02 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-bcd797b83433`
  query [es] "réplicas"
  > En Dice, la diferencia fue negativa en las tres réplicas, y el signo coincidió entre réplicas en diez de las once métricas.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Criterio bayesiano de suficiencia de datos para estimación de amortiguamiento estructural: calibración sintética reproducible y caso operacional externo](https://doi.org/10.36561/ing.31.11) · 2026-12-02 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-d8ae102ac473`
  query [es] "réplicas"
  > La calibración sintética usa un modelo de un grado de libertad (SDOF) completamente especificado y 100 réplicas por combinación de ventanas y prior, con los mismos registros compartidos entre priors.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [La rehabilitación por tala baja no superó al testigo sin podar: en el ensayo cubano la diferencia grande la puso el cultivar, no la poda](https://doi.org/10.5281/zenodo.24659895) · 2026-11-29 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-ded0b137fcc6`
  query [es] "réplicas"
  > (2011), leído a texto completo: con bloques al azar, cuatro réplicas y cinco años, la rehabilitación por tala a 0,95–1,00 m de aguacates antillanos no superó al testigo sin podar ('José Antonio': acumulado 145,6 contra 142,7 kg/árbol, sin diferencia significativa; [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Valledupar todavía no tiene resultados: la propuesta de sustancias húmicas y compost para un suelo salino-sódico es un diseño en futuro, no evidencia de eficaci](https://doi.org/10.5281/zenodo.24708182) · 2026-12-01 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-e44a278c1019`
  query [es] "réplicas"
  > El documento de Aguirre Pérez, Lara Pereira y Bolaño Murgas (2024) sobre sustancias húmicas y compost en un suelo salino-sódico de Valledupar está redactado enteramente en futuro: plantea un experimento exploratorio de laboratorio con tres réplicas y una batería de [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Parámetros de calidad seminal en zánganos y prolificidad de abejas reinas en colonias de Apis mellifera según época y tipo de fecundación](https://doi.org/10.5281/zenodo.24706263) · 2026-11-28 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-eb260d8ab721`
  query [es] "réplicas"
  > Los datos corresponden a 10 colmenas con seis réplicas por colmena y época.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [El doble estrés salino y su costo: dos fases, un umbral por cultivo y la ventana de arranque](https://doi.org/10.5281/zenodo.24575689) · 2026-11-26 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-174b24593596`
  query [es] "daño acumulado"
  > La salinidad cobra dos veces: primero como agua que la raíz no puede tomar — el efecto osmótico de la concentración total — y después como iones acumulados que queman la hoja vieja y recortan el área que fotosintetiza; las [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Sobre el daño foliar observado en quillay.](https://doi.org/10.52904/0718-4646.2026.673) · 2026-12-01 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · crossref · `C-1ed7d8729370`
  query [es] "daño acumulado"
  > En observaciones de terreno realizadas en las regiones del Biobío y Ñuble, se ha detectado daño foliar caracterizado por manchas, lesiones, alteraciones de coloración, necrosis y pérdida prematura de hojas.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [El Andisol alofánico acidificado acumula en el trigo sarraceno el mismo aluminio que el no alofánico: 2,7–4,0 frente a 2,6–4,3 mg g⁻¹](https://doi.org/10.5281/zenodo.24687338) · 2026-11-30 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-9e0a57fb684e`
  query [es] "daño acumulado"
  > (2011) muestran que el daño ácido de los Andosoles es toxicidad de aluminio en ambos tipos de suelo: el Al acumulado fue 2,6–4,3 mg g⁻¹ en los no alofánicos (pH en agua 4,4–4,7), apenas 0,4–1,4 mg g⁻¹ en los alofánicos [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Clasificador automático multilabel de electrocardiogramas de 12 derivaciones mediante redes neuronales convolucionales profundas](https://doi.org/10.5281/zenodo.24685215) · 2026-11-30 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-a1c0c232942b`
  query [es] "réplicas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### THW-01
applies_to G-52f22a6c5c04, G-7d4aba8dbaa3, G-19b777db53ef, G-63399a8badfb, G-0ddc36630ad0, G-5331338c0fe0 · gap OPEN · TERM_ONLY 17 more in term_only.json

- [Spatial Distribution of Particulate Matter and Public Health Exposure in a Coal Port-Influenced Coastal Community of the Colombian Caribbean: A Receptor–Referen](https://doi.org/10.3390/environments13110634) · 2026-11-19 · lang en · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route WATCH · openalex · `C-3fa216dec315`
  query [en] "coastal design standard"
  > Coal handling port terminals are a recognized source of particulate matter (PM) in tropical coastal settings, where the exposure of nearby communities is a growing environmental justice concern.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Editorial](https://doi.org/10.66563/n95v1033) · 2026-11-27 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-0032061c76e9`
  query [en] "coastal design standard"
  > EDITORIAL How African Places Work: Infrastructure, Everyday Life and Environmental Change Welcome to Volume 21, Issue 4 of Africa Habitat Review, the journal of the Faculty of the Built Environment and Design at the University of Nairobi.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Exploring the use of Digital Twins to mitigate environmental risks of offshore wind farms through stakeholder consultations in Nova Scotia](https://openalex.org/W7240129003) · 2026-11-25 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-1631c434434f`
  query [en] "coastal design standard"
  > Offshore wind projects may interact with marine habitats, species, fisheries, coastal communities, Indigenous and cultural values, and existing or proposed Marine Protected Areas (MPAs).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [From Site Selection to Deployment: Technology, Infrastructure, and Policy Requirements for Offshore Wind in Türkiye](https://doi.org/10.3390/oceans7060098) · 2026-11-19 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-39999f868cd2`
  query [en] "coastal design standard"
  > The methods are standard; the missing pieces are measured site data and worked designs at the candidate sites.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [NADI GHAT: Comprehensive Eco-Label & Socio-Environmental Audit Framework for Inland Freshwater Rivers and Cultural Ghats](https://doi.org/10.5281/zenodo.24741845) · 2026-12-02 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-7807996c2a92`
  query [en] "coastal design standard"
  > While coastal beach ecosystems benefit from standardized global monitoring programs such as the FEE Blue Flag certification, India’s vital inland freshwater river basins and historic cultural ghats lack a unified, citizen-facing eco-certification matrix.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Fine-scale measurements in the coastal region of the northwestern Sea of Japan during the summer 2025 marine heatwave](https://doi.org/10.3389/fmars.2026.2023008) · 2026-12-01 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-952fbb1bf386`
  query [en] "coastal design standard"
  > To investigate the fine-scale subsurface features of the coastal zone in the northwestern Sea of Japan, we utilize a novel profiling system designed to resolve high-vertical-resolution-water-column structures.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [HCTGS v52 Brazil — Potash, Fresh Water and Power from the Sea](https://doi.org/10.5281/zenodo.24497039) · 2026-11-24 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-9dd415bd36bc`
  query [en] "sea-level rise design basis"
  > A livestock water profile is proposed as a design basis for dairy cattle, beef cattle, sheep and goats (magnesium 40–150 mg/L by species, sulfate below 100 mg/L, iron close to zero, copper supplied through species-specific mineral salt), to be set [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Non-stationary typhoon wave climate can amplify design-life exceedance risk in the northern South China Sea](https://doi.org/10.3389/fmars.2026.2014757) · 2026-12-02 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-cdb036ca1001`
  query [en] "coastal design standard"
  > In typhoon-prone seas, tropical cyclone waves shape long-return-period design conditions, yet conventional standards assume a stationary wave climate.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### THW-02
applies_to G-1217aa4445bd, G-9f6cccdb4839, G-56bc4e1dc239, G-7972b069d88c, G-0fe44cfb219c, G-0bc3d55857e1 · gap OPEN · TERM_ONLY 68 more in term_only.json

CANDIDATES_PARTIAL en: 3 candidate(s); sources run arxiv, crossref, europepmc, openalex; jobs NOT_RUN on openalex (incomplete, see NOT_RUN)

- [Seasonal biases induced by illumination changes and shadow casting in remote sensing derived glacier flow velocities](https://doi.org/10.5194/tc-20-6767-2026) · 2026-11-20 · lang en · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-9eb5dc8ae09a`
  query [en] "subglacial hydrology"
  > Sub-annual glacier surface velocity time series are receiving increasing attention as they provide critical information on subglacial hydrology, glacier and ice-sheet instabilities, and responses to external forcing.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [An antiplane shear model for evaluating shear-margin stability (Ortholine v1.0)](https://doi.org/10.5194/gmd-19-11041-2026) · 2026-11-19 · lang en · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-e73277bfd024`
  query [en] "subglacial hydrology"
  > Numerous englacial and subglacial processes may contribute, including shear heating, fabric development, basal topography, lithology, and hydrology.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Nonsteady basal hydrology inferred from seismicity near the grounding line of Rutford Ice Stream](https://doi.org/10.1017/aog.2026.10063) · 2026-11-30 · lang en · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-f0faef0160e3`
  query [en] "icequake" (+1 more)
  > Considered together, these seismic behaviors and their limited external modulation suggest that most of the variability is dominated by internally generated processes associated with subglacial hydrology.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### THW-03
applies_to G-1abc63b6e2e7, G-4ca523b7b3a8, G-7b46011264a6, G-87e5f073b209, G-2e82732dacd0, G-83302b9cbd95 · gap OPEN · TERM_ONLY 67 more in term_only.json

CANDIDATES_PARTIAL en: 3 candidate(s); sources run arxiv, crossref, europepmc, openalex; jobs NOT_RUN on openalex (incomplete, see NOT_RUN)

- [Nonsteady basal hydrology inferred from seismicity near the grounding line of Rutford Ice Stream](https://doi.org/10.1017/aog.2026.10063) · 2026-11-30 · lang en · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-750633b86e89`
  query [en] "icequake" (+1 more)
  > Considered together, these seismic behaviors and their limited external modulation suggest that most of the variability is dominated by internally generated processes associated with subglacial hydrology.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [The Lens of Terra: Projective Geometry, Narrative Architecture, Standardized Visual Plate Atlas (Parts I–II), and Multimedia Companion](https://doi.org/10.5281/zenodo.24452596) · 2026-11-23 · lang en · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-a644d2103bc2`
  query [en] "subglacial hydrology"
  > Projective Geometry, Narrative Architecture, and Frontiers of Terra (Part I) — Formulates azimuthal equidistant projection mechanics (scale distortion functions), systems modeling, and empirical Earth-system frontiers (oceanic bathymetry, subglacial hydrology, and subsurface biosphere metrics).3.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [OMFS-Net:An Optimized Shot BoundaryDetection Using Multi-Verse Optimizer andFeedforward Neural Network with Multi-FeatureExtraction](https://doi.org/10.21203/rs.3.rs-9057972/v1) · 2026-12-03 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · europepmc · `C-a6c0676cfa3d`
  query [en] "detection threshold"
  > A FNN is trained to consider decisionmaking that is based on recognition of complex patterns of variation features.The experimental results indicate that the MVO-FNN model is superior to thecommon threshold-based approaches and can get higher precision and recall rates or [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### THW-04
applies_to G-a9f232df1636, G-1d22970a8045, G-7d162eea7485, G-bbeb37c32854, G-d3d3d26ee833, G-3e02dfec7f98 · gap OPEN · TERM_ONLY 77 more in term_only.json

CANDIDATES_PARTIAL en: 9 candidate(s); sources run arxiv, crossref, europepmc, openalex; jobs NOT_RUN on openalex (incomplete, see NOT_RUN)

- [Hybrid Beamforming and Trajectory Design for Multi-static ISAC in Low-Altitude Cell-Free Networks](http://arxiv.org/abs/2612.00934v1) · 2026-12-01 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route WATCH · arxiv · `C-3539a8b634ca`
  query [en] "network design"
  > Motivated by low-altitude vehicular and emergency networking scenarios where fixed terrestrial infrastructure may suffer from blockage, sparse deployment, or temporary malfunction, this paper investigates a cell-free integrated sensing and communication (ISAC) network supported by multiple unmanned aerial vehicles (UAVs).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Fold Design for Cross-Fitting on Networks and Panels](http://arxiv.org/abs/2612.01764v1) · 2026-12-01 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route WATCH · arxiv · `C-3f295df9ecb4`
  query [en] "network design"
  > On six graphs, including a real social network, the designed split has a smaller fold-mean plug-in variance than all 20,000 sampled random splits; on that network the smoother-aware split lowers the error by up to 18%.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Emotional Appeals and Susceptibility to Online Fraud: An Analytic Thinking Intervention (Raw Dataset)](https://doi.org/10.57760/sciencedb.psych.0013l) · 2026-12-01 · lang zh · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-2aadf5280723`
  query [en] "single point of failure observations"
  > Study 1 employed a single-factor, three-level between-subjects design to compare cognitive appraisals, emotional experiences, and susceptibility to online fraud across gain-oriented, loss-avoidance-oriented, and neutral advertisement conditions.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Filtered Geometric Compactness D: The Vanishing Boundary for Torsion Growth and the Free–Torsion Decomposition of Mixed Towers](https://doi.org/10.5281/zenodo.24616095) · 2026-11-28 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-43677db7ec37`
  query [en] "single point of failure observations"
  > The earlier volumes of this series characterised vanishing and failure onthree separate levels — finite length, integer-coefficient circle towers, tame definablefamilies — and three times registered the same open inference: that torsion in theintegral homology growing without bound with the [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Errors and Fallacies in Traditional Science #14: The Cosmic Inflation Fallacy, Speed of Light Local Clock Horizon, and Deterministic Global Synchronization via ](https://doi.org/10.5281/zenodo.24483680) · 2026-11-23 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-46a71e1d3df8`
  query [en] "single point of failure observations"
  > Standard metric cosmology posits that between t \sim 10^{-36}\text{ s} and t \sim 10^{-32}\text{ s} following an initial singular creation event, an ad-hoc scalar "inflaton" field with an empirically fine-tuned slow-roll potential drove an exponential superluminal expansion of the four-dimensional [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Errors and Fallacies in Traditional Science #10: The Classical Frictionless Empty Vacuum Fallacy, Photonic Substrate Drag Mechanics, and the Deterministic Elimi](https://doi.org/10.5281/zenodo.24481923) · 2026-11-23 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-5c58f2916db2`
  query [en] "single point of failure observations"
  > This geometric maneuver precipitated the most catastrophic quantitative failure in the history of theoretical science: the 120-order-of-magnitude Vacuum Catastrophe (10^{120} discrepancy) between quantum field theoretic zero-point energy density and observational constraints.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [The Frozen Token Under Intermittent Power: A Pre-Registered, On-Silicon Demonstration that a Frozen Single-Token Decision Survives Repeated Power Failure Bit-Ex](https://doi.org/10.5281/zenodo.24374591) · 2026-11-19 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-7927bfc0996c`
  query [en] "single point of failure observations"
  > The Frozen Token Under Intermittent Power: A Pre-Registered, On-Silicon Demonstration that a Frozen Single-Token Decision Survives Repeated Power Failure Bit-Exact by Progress-Free Atomic Re-Execution Randolph James Ferlic, M.D.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Exactly uniform agreement from near-linear samples](https://doi.org/10.5281/zenodo.24669549) · 2026-11-30 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-7a28c331ba16`
  query [en] "single point of failure observations"
  > How many one-way communication bits are needed to agree on exactly uniform bits from a fixed pair of correlated observations?
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [POST-STROKE NEURAL REPAIR AND TRAUMATIC BRAIN INJURY FAMILY 10 · F091–F100 · STARLI · WHITE RAINBOW ERA Neural Regenerative Microenvironments × Nano–Quantum Bio](https://doi.org/10.5281/zenodo.24613006) · 2026-11-28 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-eeb35e274634`
  query [en] "single point of failure observations"
  > Hold out complete source groups; preserve failures, ambiguous objects, and adverse endpoints rather than censoring them to obtain a cleaner narrative.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### TRA-02-RAIL-APPROACH-EMBANKMENT
applies_to G-bd6db5a5520f · gap OPEN · TERM_ONLY 50 more in term_only.json

- [Modelagem da dinâmica de deslizamentos: o papel do coeficiente de atrito e da mecânica dos solos na prevenção de desastres urbano](https://openalex.org/W7237320152) · 2026-11-19 · lang pt · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route STUDY · openalex · `C-67d9c6392cc0`
  query [pt] "poropressão"
  > A coleta focou em trabalhos sobre o critério de Mohr-Coulomb, a influência da poropressão e os Métodos de Equilíbrio Limite.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### TRA-05-STAGING-RING-LOCATION
applies_to G-018eee82f71d · gap OPEN · TERM_ONLY 26 more in term_only.json

CANDIDATES_PARTIAL en: 1 candidate(s); sources run arxiv, crossref, europepmc, openalex; jobs NOT_RUN on openalex (incomplete, see NOT_RUN)

- [IVU-M DEMATEL-TOPSIS: ferramenta para o Índice de Vulnerabilidade Urbana Microterritorial / tool for the Micro-territorial Urban Vulnerability Index](https://doi.org/10.5281/zenodo.24750460) · 2026-12-02 · lang pt · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-3aea84d01340`
  query [en] "humanitarian logistics" (+1 more)
  > Desenvolvida a partir da dissertação de mestrado de Priscila Duarte Sartor Martins no Programa de Pós-Graduação em Engenharia Urbana (PEU) da Universidade Estadual de Maringá, no âmbito do grupo de pesquisa GLHUD – Gestão da Logística Humanitária, Urbana e de [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CFA_008
applies_to G-58a70af60f6b · gap OPEN · TERM_ONLY 54 more in term_only.json

- [SafeCalib: benchmarking security-critical refusal calibration in instruction-tuned language models](https://doi.org/10.1007/s43681-026-01561-x) · 2026-11-24 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-ed71771a7385`
  query [en] "LLM confidence calibration"
  > We state its scope explicitly: a refusal decision carries no confidence score, so CA-ECE is not a probability-calibration error but the fixed-weight average $$\tfrac{1}{2}(\bar{\textrm{URR}}+\bar{\textrm{ORR}})$$, whose neutral value 0.5 is shared by any policy that always refuses or never refuses.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CFA_012
applies_to G-7b6f067ce414 · gap OPEN · TERM_ONLY 50 more in term_only.json

CANDIDATES_PARTIAL en: 3 candidate(s); sources run arxiv, crossref, europepmc, openalex; jobs NOT_RUN on openalex (incomplete, see NOT_RUN)

- [BlinkThink: Training-Free Calibrated Dual-Process Routing for Discrete LLM Decisions](https://doi.org/10.5281/zenodo.24406871) · 2026-11-20 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-83aeb23aee92`
  query [en] "LLM confidence calibration"
  > 79.4%) with a 66.8% latency reduction (57.80 s to 19.16 s, 28.9% escalation) and 39.2% lower Expected Calibration Error (ECE) than CoT; (2) on Qwen3.5-4B, complete cyclic rotation (N = K = 4) neutralizes severe positional bias on MMLU (tau* [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Statistical Inference with LLM-Generated Synthetic Survey Data: A Review of Methods, Challenges, and Future Directions](http://arxiv.org/abs/2611.41006v1) · 2026-11-30 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-9c476f55b52d`
  query [en] "LLM confidence calibration"
  > We compare direct use of generated responses, calibration to population profiles, and estimation that corrects model predictions using observed human outcomes.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Statistical Inference with LLM-Generated Synthetic Survey Data: A Review of Methods, Challenges, and Future Directions](https://doi.org/10.48550/arxiv.2611.41006) · 2026-11-30 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-fa27a6739381`
  query [en] "LLM confidence calibration"
  > We compare direct use of generated responses, calibration to population profiles, and estimation that corrects model predictions using observed human outcomes.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CFA_020
applies_to G-5cacf775656f · gap OPEN · TERM_ONLY 47 more in term_only.json

CANDIDATES_PARTIAL en: 3 candidate(s); sources run arxiv, crossref, europepmc, openalex; jobs NOT_RUN on openalex (incomplete, see NOT_RUN)

- [Trust Calibration Benchmark: Evaluating Communicated Confidence and Behavioral Appropriateness in Large Language Models](https://doi.org/10.5281/zenodo.24760469) · 2026-12-02 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-5b36c7600da8`
  query [en] "LLM confidence calibration"
  > Evaluating large language models (LLMs) in consequential settings requires examining not only what they answer but also how confidently they respond and whether their behavior is appropriate to the situation.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Risk-Aware Validation of LLM-Based Software Testing: Selective Test Acceptance, Metamorphic Relation Validation, and Intelligent Failure Reporting](https://doi.org/10.5281/zenodo.24756355) · 2026-12-02 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-65358a7cf8e3`
  query [en] "LLM confidence calibration"
  > Large language models (LLMs) are increasingly used to generate software tests, interpret execution traces, and summarize failures.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [From model uncertainty to appropriate reliance: A large-scale multi-model evaluation of LLM uncertainty and a simulation of its communication](https://doi.org/10.1016/j.infsof.2026.108405) · 2026-11-23 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-daaa243c9d92`
  query [en] "LLM confidence calibration"
  > Context: Large language models (LLMs) produce fluent answers even when wrong, so their benefit depends less on accuracy than on whether users can tell when to rely on them.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CFA_036
applies_to G-8fb82fbcd9b0 · gap OPEN · TERM_ONLY 52 more in term_only.json

- [Risk-Aware Validation of LLM-Based Software Testing: Selective Test Acceptance, Metamorphic Relation Validation, and Intelligent Failure Reporting](https://doi.org/10.5281/zenodo.24756355) · 2026-12-02 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-979eabe51572`
  query [en] "LLM confidence calibration"
  > Large language models (LLMs) are increasingly used to generate software tests, interpret execution traces, and summarize failures.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CFA_046
applies_to G-8fb82fbcd9b0 · gap OPEN · TERM_ONLY 52 more in term_only.json

- [Risk-Aware Validation of LLM-Based Software Testing: Selective Test Acceptance, Metamorphic Relation Validation, and Intelligent Failure Reporting](https://doi.org/10.5281/zenodo.24756355) · 2026-12-02 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-0ac396059fa7`
  query [en] "LLM confidence calibration"
  > Large language models (LLMs) are increasingly used to generate software tests, interpret execution traces, and summarize failures.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CFA_050
applies_to G-5f49f760af94 · gap OPEN · TERM_ONLY 54 more in term_only.json

CANDIDATES_PARTIAL en: 1 candidate(s); sources run arxiv, crossref, europepmc, openalex; jobs NOT_RUN on openalex (incomplete, see NOT_RUN)

- [Risk-Aware Validation of LLM-Based Software Testing: Selective Test Acceptance, Metamorphic Relation Validation, and Intelligent Failure Reporting](https://doi.org/10.5281/zenodo.24756355) · 2026-12-02 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-ecde0381edbf`
  query [en] "LLM confidence calibration"
  > Large language models (LLMs) are increasingly used to generate software tests, interpret execution traces, and summarize failures.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CFA_053
applies_to G-b73b907467f3 · gap OPEN · TERM_ONLY 54 more in term_only.json

- [Trust Calibration Benchmark: Evaluating Communicated Confidence and Behavioral Appropriateness in Large Language Models](https://doi.org/10.5281/zenodo.24760469) · 2026-12-02 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-030305caab08`
  query [en] "LLM confidence calibration"
  > Evaluating large language models (LLMs) in consequential settings requires examining not only what they answer but also how confidently they respond and whether their behavior is appropriate to the situation.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CSS_001
applies_to G-50c5d26172bc · gap OPEN · TERM_ONLY 116 more in term_only.json

CANDIDATES_PARTIAL en: 2 candidate(s); sources run arxiv, crossref, europepmc, openalex; jobs NOT_RUN on openalex (incomplete, see NOT_RUN)

- [Computational Irreducibility as an Epistemic Horizon: A Synthesis of Complexity, Statistical Physics, and Bounded Cognition in a Conjectured P != NP Universe](https://doi.org/10.5281/zenodo.24659539) · 2026-11-29 · lang en · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route STUDY · openalex · `C-be23beaa53f0`
  query [en] "statistical complexity"
  > Instead, assuming the widely held conjecture P != NP, we synthesize established results from complexity theory, statistical mechanics, mathematical logic, and cognitive science to examine what this conjecture would imply for finite, embedded observers.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Introducing the “ASCENT” EEGLAB Plugin: Aperiodic Signal Complexity Estimation for Neurophysiological Time Series](https://doi.org/10.3390/e28121301) · 2026-11-24 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-180c349e94af`
  query [en] "statistical complexity"
  > Entropy- and complexity-based measures are promising tools used to characterize neural dynamics beyond traditional linear and oscillatory analyses.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### RVC_001
applies_to G-1154ec2f88c4 · gap OPEN · TERM_ONLY 15 more in term_only.json

CANDIDATES_PARTIAL en: 2 candidate(s); sources run arxiv, crossref, europepmc, openalex; jobs NOT_RUN on openalex (incomplete, see NOT_RUN)

- [BOOK XVI: THE BIOLOGICAL INTELLIGENCE ENTITY AND THE HOST PARADOX: The 65-Million-Year Cenozoic Equation, Dual Erasure Protocols, Planetary Incubator Resilience](https://doi.org/10.5281/zenodo.24406066) · 2026-11-20 · lang en · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route STUDY · openalex · `C-ef9d2b30959b`
  query [en] "law of requisite variety"
  > Demonstrates via Ashby’s Law of Requisite Variety and network modularity that intentional systemic disconnectivity renders human biological infrastructure mathematically un-exploitable as disposable host material.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [FEEDBACK LOOPS IN CYBERNETIC LAW AND SELF EVOLVING LEGISLATION FROM STATIC RULES TO LIVING LEGISLATIVE SYSTEMS](https://doi.org/10.5281/zenodo.24485364) · 2026-11-24 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-211cbd3c4b0f`
  query [en] "cybernetic regulation"
  > FEEDBACK LOOPS IN CYBERNETIC LAW AND SELF EVOLVING LEGISLATION: FROM STATIC RULES TO LIVING LEGISLATIVE SYSTEMS This groundbreaking work establishes Cybernetic Legislative Engineering as an entirely new legal science, designed to transform static legal rules into living legislative systems capable [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### RVC_006
applies_to G-704aee5778af · gap OPEN · TERM_ONLY 13 more in term_only.json

CANDIDATES_PARTIAL en: 3 candidate(s); sources run arxiv, crossref, europepmc, openalex; jobs NOT_RUN on openalex (incomplete, see NOT_RUN)

- [BOOK XVI: THE BIOLOGICAL INTELLIGENCE ENTITY AND THE HOST PARADOX: The 65-Million-Year Cenozoic Equation, Dual Erasure Protocols, Planetary Incubator Resilience](https://doi.org/10.5281/zenodo.24406066) · 2026-11-20 · lang en · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route STUDY · openalex · `C-83c41cd01d5c`
  query [en] "law of requisite variety"
  > Demonstrates via Ashby’s Law of Requisite Variety and network modularity that intentional systemic disconnectivity renders human biological infrastructure mathematically un-exploitable as disposable host material.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [The forensic loom: weaving trust and sincerity into the corporation as complex adaptive system](https://doi.org/10.1108/k-04-2026-1060) · 2026-11-23 · lang en · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route STUDY · openalex · `C-b6cc9766b6cc`
  query [en] "law of requisite variety"
  > This claim is grounded in Ashby's Law of Requisite Variety.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Psychology of the Implementation of Islamic Law: Systemic Integrative Approach](https://doi.org/10.31162/2618-9569-2026-19-4-959-998) · 2026-11-30 · lang en · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route STUDY · openalex · `C-e3942d513c3f`
  query [en] "law of requisite variety"
  > Ashby’s Law of Requisite Variety.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### GR-0001
applies_to G-6aad2a9b89cd, G-371f3d752d04 · gap OPEN · TERM_ONLY 16 more in term_only.json

CANDIDATES_PARTIAL en: 1 candidate(s); sources run arxiv, crossref, europepmc, openalex; jobs NOT_RUN on openalex (incomplete, see NOT_RUN)

- [Jacques de Molay and the Delegitimation of the Temple Adaptive evidentiary feedback, closure of alternatives, and collective resistance (1307–1338)](https://doi.org/10.5281/zenodo.24599225) · 2026-11-27 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-f4a43d8372d8`
  query [en] "mediation coercion"
  > At the micro level, custody, coercion, expectations of protection, religious obligations, and the feasible choices of individuals shape testimony and resistance.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### GR-0002
applies_to G-36510434df25, G-915455c2574e · gap OPEN · TERM_ONLY 10 more in term_only.json

CANDIDATES_PARTIAL en: 5 candidate(s); sources run arxiv, crossref, europepmc, openalex; jobs NOT_RUN on openalex (incomplete, see NOT_RUN)

- [Integrating multi-omics and Ayurveda for diminished ovarian reserve: a translational roadmap for precision research](https://doi.org/10.3389/fphar.2026.1930602) · 2026-11-24 · lang en · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-01e52fa74ecc`
  query [en] "One Health pain management standards"
  > Ayurveda attributes ārtavakṣaya to either a qualitative or quantitative reduction of ārtava (Reproductive component), which possesses agneya guna (fire element) and is characterized by yonivedana (vaginal pain), alpata (scanty menstruation/hypomenorrhea), and yadocitakāla adarśana (irregular menstruation/oligomenorrhea).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Artificial Intelligence in Interventional Pain Management: A Review of Practical Implications.](https://europepmc.org/article/MED/43123758) · 2026-12-03 · lang eng · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · europepmc · `C-2110b22571c0`
  query [en] "One Health pain management standards"
  > To review the historical development of AI and its major subtypes, to synthesize current evidence for AI across the diagnostic, procedural, and longitudinal management continuum of interventional pain medicine, and to describe the regulatory, reimbursement, and reporting frameworks that govern [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Accelerating discoveries in pain therapeutics through immersive postdoctoral cross-training in translational research](https://doi.org/10.3389/fmed.2026.1976433) · 2026-11-25 · lang en · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-3b4a5e715d74`
  query [en] "One Health pain management standards"
  > Trainees, mentors, and people with the lived experience of pain identified three additional Because chronic pain remains a pressing public health challenge, new approaches beyond • Orientation to core laboratory equipment and workflows (pipettes, centrifuges, biosafety cabinet, PCR set-up areas; [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Core principles for safe and adaptable management of necrotising otitis externa: a systematic review of published protocols](https://openalex.org/W7239585208) · 2026-11-22 · lang en · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-c749ab686f80`
  query [en] "One Health pain management standards"
  > Necrotising otitis externa (NOE) is an invasive infection arising in the external auditory canal and extending into adjacent soft tissues, the temporal bone or skull base.¹ It occurs predominantly in older people, commonly in association with diabetes mellitus or impaired [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Improving kangaroo mother care coverage in neonatal units](https://doi.org/10.3389/fmed.2026.2008774) · 2026-11-30 · lang en · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-c74ab0a6967a`
  query [en] "One Health pain management standards"
  > One existing strategy, Kangaroo Mother Care (KMC), is recommended by the World Health Organization (WHO) as best practice for all preterm newborns regardless of birth weight, gestational age, or delivery mode.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### GR-0005
applies_to G-2eb619e93385, G-f2c8b7897147 · gap OPEN · TERM_ONLY 48 more in term_only.json

CANDIDATES_PARTIAL en: 1 candidate(s); sources run arxiv, crossref, europepmc, openalex; jobs NOT_RUN on openalex (incomplete, see NOT_RUN)

- [DailySafe: Benchmarking Dynamic Safety Awareness in Everyday Multi-Turn Multimodal Interactions](https://doi.org/10.48550/arxiv.2611.26298) · 2026-11-19 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-a145bb970323`
  query [en] "user modeling multi-turn"
  > In practice, users pursue legitimate goals through multi-turn, multimodal interactions, where seemingly benign requests may become safety-critical when considered alongside earlier actions and visual observations.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### GR-0006
applies_to G-bb84b07b082e, G-f325af65766f · gap OPEN · TERM_ONLY 15 more in term_only.json

CANDIDATES_PARTIAL en: 1 candidate(s); sources run arxiv, crossref, europepmc, openalex; jobs NOT_RUN on openalex (incomplete, see NOT_RUN)

- [PUBLIC INSTITUTIONS, HUMAN RIGHTS & FEDERATED CITY-STATES FAMILIES 31–32 / F151–F160 / INTEGRATED SCIENTIFIC TECHNICAL NOTEBOOK INTERSTELLAR CITY-STATES, QUANTU](https://doi.org/10.5281/zenodo.24542008) · 2026-11-25 · lang en · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route STUDY · openalex · `C-0a316f080321`
  query [en] "mediation coercion"
  > F154 | Conflict Mediation and Judicial Process in Space Cities Primary endpoint: unresolved procedural violations [count].
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### GR-0007
applies_to G-27671be11f1e, G-eb84305e61d0 · gap OPEN · TERM_ONLY 55 more in term_only.json

CANDIDATES_PARTIAL en: 3 candidate(s); sources run arxiv, crossref, europepmc, openalex; jobs NOT_RUN on openalex (incomplete, see NOT_RUN)

- [势形本体论(PFO):动态耦合结构的跨尺度可迁移框架](https://doi.org/10.5281/zenodo.24718442) · 2026-12-01 · lang zh · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route STUDY · openalex · `C-cea61a903359`
  query [zh] "可复现性"
  > 势形本体论(PFO)是跨尺度耦合拓扑结构的候选框架。本记录含定稿论文(45 页)、README、校验清单,以及 11 个内容包 + 2 个资源包,覆盖 E1–E8 与 Z1、Z2 可复现性对照、宇宙学门控、方法论、原生脚本与图件。主稿全部数值均可由包内脚本与数据重算,复现入口与边界登记见 README_Zenodo.md。完整性分三层校验:包内 MANIFEST、包级 PFO_交付包校验_20261201.sha256、顶层 SHA256SUMS.txt(19 项)。
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [JAY201368/codex-castor: Codex Castor v1.2.0](https://doi.org/10.5281/zenodo.24706960) · 2026-12-01 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-773d7060af3e`
  query [en] "silent model updates"
  > Adds a compact Codex status trigger beside the model selector in Antigravity's chat composer (showing a highlighted Fast indicator when enabled).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [FRC 700.000–007 v0.1 — Nested Operational Registers Series (Threshold Papers)](https://doi.org/10.5281/zenodo.24575403) · 2026-11-27 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-c47196795048`
  query [en] "silent model updates"
  > It establishes claim-class discipline (interpretive, formal, model-specific, empirical), a one-way evidence-direction rule, non-reconstruction theorems for noninjective selective interfaces and narrative maps, boundary-indexed whole–unit reindexing, toroidal return as an update into next ground μ0′, a six-system authorial atlas with a preregisterable [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [SYLVA: Self-Correcting Multi-Agent Markets over Frozen LLMs via Escrow Settlement, Step-Level Fault Isolation, and Contextual Routing](https://doi.org/10.48550/arxiv.2611.28148) · 2026-11-19 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-c6a949f1145d`
  query [en] "silent model updates"
  > Open agent standards like the Model Context Protocol (MCP) and Agent2Agent (A2A) connect independent AI tools, yet open multi-agent markets fail under three real-world hazards: local rules shift silently outside pretraining, copycat wrappers and confident hallucinators game ratings, and uniform [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### NF4
applies_to G-4a594d6c20ff · gap OPEN · TERM_ONLY 78 more in term_only.json

CANDIDATES_PARTIAL en: 1 candidate(s); sources run arxiv, crossref, europepmc, openalex; jobs NOT_RUN on openalex (incomplete, see NOT_RUN)

- [CIVIMO-CORE Ontology Specification v0.1 — Civilimology Core Ontology — Knowledge Graph — Formalization](https://doi.org/10.5281/zenodo.24751293) · 2026-12-02 · lang vi · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route STUDY · openalex · `C-08446f3963ba`
  query [en] "PROV-O"
  > Kiến trúc Ontology và Định danh Bất biến: Chuẩn hóa $O_C = (V, R, A, S, P)$ tương thích RDFS, OWL 2, SHACL và PROV-O; quy định C01–C45 là persistent identifiers (tuyệt đối không tái sử dụng ID; khái niệm [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### NF5
applies_to G-ca92400684f7 · gap OPEN · TERM_ONLY 77 more in term_only.json

CANDIDATES_PARTIAL en: 1 candidate(s); sources run arxiv, crossref, europepmc, openalex; jobs NOT_RUN on openalex (incomplete, see NOT_RUN)

- [HistOrniGraph: Bird Observations from Alfred Laubmanns Ornithological Field Journals (1917–1665)](https://doi.org/10.5281/zenodo.24680978) · 2026-11-30 · lang de · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route STUDY · openalex · `C-282b92353cea`
  query [en] "PROV-O"
  > Same graph as laubmann_kg.nt (N-Triples, sorted) and laubmann_kg.jsonld (JSON-LD) laubmann_dwca.zip Complete Event-core Darwin Core Archive: 9,901 events (diary entries), 85,548 occurrences, 232,178 extended measurement-or-fact rows (record type, breeding evidence, call type, evidence kind, count qualifier, movement, time of day, EUNIS [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### NF8
applies_to G-c043c4987135 · gap OPEN · TERM_ONLY 76 more in term_only.json

CANDIDATES_PARTIAL en: 2 candidate(s); sources run arxiv, crossref, europepmc, openalex; jobs NOT_RUN on openalex (incomplete, see NOT_RUN)

- [Quốc gia có thể kiểm chứng: Hạ tầng niềm tin quốc gia cho Việt Nam trong kỷ nguyên ACI và hậu lượng tử (Phần I: Tầm nhìn • Phần II: Đề án triển khai — Phiên bản](https://doi.org/10.5281/zenodo.24660384) · 2026-11-29 · lang vi · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route STUDY · openalex · `C-2a3230752122`
  query [en] "PROV-O"
  > Tách bạch hai rủi ro lượng tử (tính bí mật qua "harvest now, decrypt later" so với tính xác thực của hồ sơ pháp lý dài hạn như văn bằng, đất đai, hợp đồng), chứng minh PKI ≠ Hạ tầng [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [EvidenceAgentBench: rubric-scored evaluation of LLM agents on clinical evidence synthesis](https://doi.org/10.48550/arxiv.2611.37125) · 2026-11-27 · lang en · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route STUDY · openalex · `C-ed97b27dcc82`
  query [en] "GRADE certainty"
  > An agent searches PubMed and Europe PMC and submits a structured answer, which an LLM judge grades criterion by criterion against an item-specific rubric: direction, estimate, GRADE certainty and its wording, harms, and penalties such as unretrieved citations and overclaiming.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

## Searched, nothing found (still OPEN)

- CAP-01-STAGING-AS-PRODUCTION: searched {de:UNSEARCHED-RELIABLY, en:NOT_RUN, es:UNSEARCHED-RELIABLY, ja:UNSEARCHED-RELIABLY, ru:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-19…2026-12-03 · TERM_ONLY 14 (term_only.json)
- CAP-05-CROSS-DISCIPLINE-RESCUE-ROSTER: searched {de:UNSEARCHED-RELIABLY, en:NOT_RUN, es:UNSEARCHED-RELIABLY, fr:UNSEARCHED-RELIABLY, ja:UNSEARCHED-RELIABLY, ru:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-19…2026-12-03 · TERM_ONLY 1 (term_only.json)
- CAP-06-STOCKPILE-FACILITY-SURVIVABILITY: searched {en:NOT_RUN, it:UNSEARCHED-RELIABLY, ja:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-19…2026-12-03
- CAP-07-GRID-COUPLING: searched {en:NOT_RUN, es:UNSEARCHED-RELIABLY, ja:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-19…2026-12-03
- CAP-08-DEBRIS-BURIAL-DENOMINATOR: searched {en:SEARCHED_NONE_FOUND, it:UNSEARCHED-RELIABLY, ja:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-19…2026-12-03 · TERM_ONLY 1 (term_only.json)
- SCR-01-TERRAIN-IMPOUNDMENT-SCREEN: searched {de:UNSEARCHED-RELIABLY, en:NOT_RUN, es:UNSEARCHED-RELIABLY, it:UNSEARCHED-RELIABLY, ja:UNSEARCHED-RELIABLY, no:UNSEARCHED-RELIABLY, ru:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-19…2026-12-03 · TERM_ONLY 29 (term_only.json)
- STR-04-UNDERGROUND-FACILITY-DYNAMICS: searched {de:UNSEARCHED-RELIABLY, en:NOT_RUN, ja:UNSEARCHED-RELIABLY, ru:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-19…2026-12-03
- STR-05-RETROFIT-BASELINE: searched {en:NOT_RUN, es:UNSEARCHED-RELIABLY, it:UNSEARCHED-RELIABLY, ja:UNSEARCHED-RELIABLY, tr:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-19…2026-12-03 · TERM_ONLY 1 (term_only.json)
- SUB-05-AQUIFER-BREACH-COUPLING: searched {en:NOT_RUN, es:UNSEARCHED-RELIABLY, it:UNSEARCHED-RELIABLY, ja:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-19…2026-12-03
- SUB-06-VOID-LOCATION: searched {de:UNSEARCHED-RELIABLY, en:NOT_RUN, es:UNSEARCHED-RELIABLY, fr:UNSEARCHED-RELIABLY, it:UNSEARCHED-RELIABLY, ru:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-19…2026-12-03 · TERM_ONLY 2 (term_only.json)
- TRA-01-MUTUAL-ALTERNATE: searched {en:NOT_RUN, es:UNSEARCHED-RELIABLY, fr:UNSEARCHED-RELIABLY, it:UNSEARCHED-RELIABLY, ja:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-19…2026-12-03 · TERM_ONLY 4 (term_only.json)
- TRA-03-RIVER-CHANNEL-GEOMETRY: searched {en:NOT_RUN, es:UNSEARCHED-RELIABLY, fr:UNSEARCHED-RELIABLY, it:UNSEARCHED-RELIABLY, ja:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-19…2026-12-03 · TERM_ONLY 3 (term_only.json)
- TRA-04-RUNWAY-AND-NODE: searched {en:NOT_RUN, es:UNSEARCHED-RELIABLY, fr:UNSEARCHED-RELIABLY, it:UNSEARCHED-RELIABLY, ja:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-19…2026-12-03 · TERM_ONLY 3 (term_only.json)
- CFA_001: searched {en:NOT_RUN, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-19…2026-12-03 · TERM_ONLY 56 (term_only.json)
- CFA_002: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-19…2026-12-03 · TERM_ONLY 55 (term_only.json)
- CFA_003: searched {en:NOT_RUN, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-19…2026-12-03 · TERM_ONLY 55 (term_only.json)
- CFA_004: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-19…2026-12-03 · TERM_ONLY 55 (term_only.json)
- CFA_005: searched {en:NOT_RUN, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-19…2026-12-03 · TERM_ONLY 55 (term_only.json)
- CFA_006: searched {en:NOT_RUN, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-19…2026-12-03 · TERM_ONLY 55 (term_only.json)
- CFA_007: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-19…2026-12-03 · TERM_ONLY 55 (term_only.json)
- CFA_009: searched {en:NOT_RUN, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-19…2026-12-03 · TERM_ONLY 54 (term_only.json)
- CFA_010: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-19…2026-12-03 · TERM_ONLY 55 (term_only.json)
- CFA_011: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-19…2026-12-03 · TERM_ONLY 55 (term_only.json)
- CFA_013: searched {en:NOT_RUN, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-19…2026-12-03 · TERM_ONLY 55 (term_only.json)
- CFA_014: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-19…2026-12-03 · TERM_ONLY 55 (term_only.json)
- CFA_015: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-19…2026-12-03 · TERM_ONLY 55 (term_only.json)
- CFA_016: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-19…2026-12-03 · TERM_ONLY 55 (term_only.json)
- CFA_017: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-19…2026-12-03 · TERM_ONLY 54 (term_only.json)
- CFA_018: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-19…2026-12-03 · TERM_ONLY 55 (term_only.json)
- CFA_019: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-19…2026-12-03 · TERM_ONLY 55 (term_only.json)
- CFA_021: searched {en:NOT_RUN, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-19…2026-12-03 · TERM_ONLY 55 (term_only.json)
- CFA_022: searched {en:NOT_RUN, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-19…2026-12-03 · TERM_ONLY 55 (term_only.json)
- CFA_023: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-19…2026-12-03 · TERM_ONLY 55 (term_only.json)
- CFA_024: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-19…2026-12-03 · TERM_ONLY 55 (term_only.json)
- CFA_025: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-19…2026-12-03 · TERM_ONLY 55 (term_only.json)
- CFA_026: searched {en:NOT_RUN, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-19…2026-12-03 · TERM_ONLY 55 (term_only.json)
- CFA_027: searched {en:NOT_RUN, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-19…2026-12-03 · TERM_ONLY 55 (term_only.json)
- CFA_028: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-19…2026-12-03 · TERM_ONLY 55 (term_only.json)
- CFA_029: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-19…2026-12-03 · TERM_ONLY 55 (term_only.json)
- CFA_030: searched {en:NOT_RUN, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-19…2026-12-03 · TERM_ONLY 55 (term_only.json)
- CFA_031: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-19…2026-12-03 · TERM_ONLY 55 (term_only.json)
- CFA_032: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-19…2026-12-03 · TERM_ONLY 55 (term_only.json)
- CFA_033: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-19…2026-12-03 · TERM_ONLY 55 (term_only.json)
- CFA_034: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-19…2026-12-03 · TERM_ONLY 55 (term_only.json)
- CFA_035: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-19…2026-12-03 · TERM_ONLY 55 (term_only.json)
- CFA_037: searched {en:NOT_RUN, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-19…2026-12-03 · TERM_ONLY 55 (term_only.json)
- CFA_038: searched {en:NOT_RUN, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-19…2026-12-03 · TERM_ONLY 55 (term_only.json)
- CFA_039: searched {en:NOT_RUN, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-19…2026-12-03 · TERM_ONLY 55 (term_only.json)
- CFA_040: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-19…2026-12-03 · TERM_ONLY 55 (term_only.json)
- CFA_041: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-19…2026-12-03 · TERM_ONLY 55 (term_only.json)
- CFA_042: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-19…2026-12-03 · TERM_ONLY 55 (term_only.json)
- CFA_043: searched {en:NOT_RUN, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-19…2026-12-03 · TERM_ONLY 56 (term_only.json)
- CFA_044: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-19…2026-12-03 · TERM_ONLY 55 (term_only.json)
- CFA_045: searched {en:NOT_RUN, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-19…2026-12-03 · TERM_ONLY 55 (term_only.json)
- CFA_047: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-19…2026-12-03 · TERM_ONLY 55 (term_only.json)
- CFA_048: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-19…2026-12-03 · TERM_ONLY 55 (term_only.json)
- CFA_049: searched {en:NOT_RUN, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-19…2026-12-03 · TERM_ONLY 55 (term_only.json)
- CFA_051: searched {en:NOT_RUN, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-19…2026-12-03 · TERM_ONLY 55 (term_only.json)
- CFA_052: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-19…2026-12-03 · TERM_ONLY 55 (term_only.json)
- CFA_054: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-19…2026-12-03 · TERM_ONLY 55 (term_only.json)
- HVD_001: searched {en:NOT_RUN, ja:UNSEARCHED-RELIABLY, ru:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-19…2026-12-03 · TERM_ONLY 3 (term_only.json)
- HVD_002: searched {en:NOT_RUN, ja:UNSEARCHED-RELIABLY, ru:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-19…2026-12-03 · TERM_ONLY 3 (term_only.json)
- HVD_003: searched {en:NOT_RUN, ja:UNSEARCHED-RELIABLY, ru:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-19…2026-12-03 · TERM_ONLY 3 (term_only.json)
- HVD_004: searched {en:NOT_RUN, ja:UNSEARCHED-RELIABLY, ru:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-19…2026-12-03 · TERM_ONLY 3 (term_only.json)
- HVD_005: searched {en:NOT_RUN, ja:UNSEARCHED-RELIABLY, ru:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-19…2026-12-03 · TERM_ONLY 3 (term_only.json)
- HVD_006: searched {en:NOT_RUN, ja:UNSEARCHED-RELIABLY, ru:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-19…2026-12-03 · TERM_ONLY 3 (term_only.json)
- HVD_007: searched {en:NOT_RUN, ja:UNSEARCHED-RELIABLY, ru:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-19…2026-12-03 · TERM_ONLY 3 (term_only.json)
- HVD_008: searched {en:NOT_RUN, ja:UNSEARCHED-RELIABLY, ru:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-19…2026-12-03 · TERM_ONLY 3 (term_only.json)
- HVD_009: searched {en:NOT_RUN, ja:UNSEARCHED-RELIABLY, ru:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-19…2026-12-03 · TERM_ONLY 3 (term_only.json)
- HVD_010: searched {en:NOT_RUN, ja:UNSEARCHED-RELIABLY, ru:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-19…2026-12-03 · TERM_ONLY 3 (term_only.json)
- HVD_011: searched {en:NOT_RUN, ja:UNSEARCHED-RELIABLY, ru:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-19…2026-12-03 · TERM_ONLY 3 (term_only.json)
- RVC_002: searched {de:UNSEARCHED-RELIABLY, en:NOT_RUN, ja:UNSEARCHED-RELIABLY, ru:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-19…2026-12-03 · TERM_ONLY 17 (term_only.json)
- RVC_003: searched {de:UNSEARCHED-RELIABLY, en:NOT_RUN, ja:UNSEARCHED-RELIABLY, ru:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-19…2026-12-03 · TERM_ONLY 17 (term_only.json)
- RVC_004: searched {de:UNSEARCHED-RELIABLY, en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ru:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-19…2026-12-03 · TERM_ONLY 17 (term_only.json)
- RVC_005: searched {de:UNSEARCHED-RELIABLY, en:NOT_RUN, ja:UNSEARCHED-RELIABLY, ru:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-19…2026-12-03 · TERM_ONLY 17 (term_only.json)
- GR-0003: searched {de:UNSEARCHED-RELIABLY, en:NOT_RUN, es:UNSEARCHED-RELIABLY, fr:UNSEARCHED-RELIABLY, ja:UNSEARCHED-RELIABLY, pt:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-19…2026-12-03 · TERM_ONLY 19 (term_only.json)
- GR-0004: searched {de:UNSEARCHED-RELIABLY, en:NOT_RUN, es:UNSEARCHED-RELIABLY, fr:UNSEARCHED-RELIABLY, ja:UNSEARCHED-RELIABLY, pt:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-19…2026-12-03 · TERM_ONLY 2 (term_only.json)
- NF1: searched {en:NOT_RUN}, window 2026-11-19…2026-12-03 · TERM_ONLY 79 (term_only.json)
- NF2: searched {en:NOT_RUN}, window 2026-11-19…2026-12-03 · TERM_ONLY 79 (term_only.json)
- NF3: searched {en:NOT_RUN}, window 2026-11-19…2026-12-03 · TERM_ONLY 79 (term_only.json)
- NF6: searched {en:SEARCHED_NONE_FOUND}, window 2026-11-19…2026-12-03
- NF7: searched {en:SEARCHED_NONE_FOUND}, window 2026-11-19…2026-12-03

## Venues not searched by the loop

Listed per record in search_log.json (`venues_not_searched_by_loop`). Totals:

- BAM / BBK / THW reports (venue has no keyless API): 36 records
- BASE (API needs IP registration): 156 records
- BDTD (venue has no keyless API): 14 records
- CNKI (venue has no keyless API): 112 records
- CORE (API needs a key): 120 records
- CQVIP (venue has no keyless API): 112 records
- Cabinet Office 内閣府防災 (venue has no keyless API): 110 records
- Cerema / BRGM reports (venue has no keyless API): 27 records
- CiNii Research (OpenSearch needs an appid): 110 records
- CyberLeninka (venue has no keyless API): 39 records
- DBpia (venue has no keyless API): 57 records
- DNB (venue has no keyless API): 36 records
- Dialnet (venue has no keyless API): 33 records
- Google Scholar with language filter (no API; terms of service): 120 records
- IRIS institutional repositories (venue has no keyless API): 18 records
- ISPRA / INGV reports (venue has no keyless API): 18 records
- KCI (API needs a key): 57 records
- La Referencia (venue has no keyless API): 33 records
- MChS МЧС documents (venue has no keyless API): 39 records
- MLIT 国土交通省 reports (venue has no keyless API): 110 records
- NARCIS (venue has no keyless API): 1 records
- Oasisbr (venue has no keyless API): 14 records
- Persée (venue has no keyless API): 27 records
- RISS (venue has no keyless API): 57 records
- Redalyc (venue has no keyless API): 33 records
- Rijkswaterstaat / Deltaprogramma documents (venue has no keyless API): 1 records
- SciELO (venue has no keyless API): 47 records
- Wanfang Data (venue has no keyless API): 112 records
- eLIBRARY.ru (venue has no keyless API): 39 records
- ministry pages (MEM 应急管理部, MWR 水利部, MOT 交通运输部) (venue has no keyless API): 112 records
- Érudit (venue has no keyless API): 27 records
