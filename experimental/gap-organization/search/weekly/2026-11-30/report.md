# Gap search 2026-11-16 … 2026-11-30 (PROPOSED, unreviewed)

Every row is a CANDIDATE: lexical match on title + abstract, read depth SNIPPET/ABSTRACT,
so CANDIDATE is the ceiling. Order within a gap (declared sort key, not relevance): basis
queries_en before term_set, then match strength PHRASE_IN_TITLE > ALL_IN_TITLE >
PHRASE_IN_ABSTRACT > ALL_IN_TITLE_PLUS_ABSTRACT. Audit decides FILLED / PARTIAL / reject (with reason) in
`search/audit.jsonl`; this file is never edited by the loop. A gap with nothing found is
still OPEN: "searched {langs, venues, date}", never "no evidence exists".

```
records 120 · jobs 1768 · saved 1768 · NOT_RUN 0 · returned 15460 · matched 1622 · candidates 362 on 55 records · TERM_ONLY 5868 (term_only.json)
removed {"NO_MATCH": 13009, "NO_TITLE": 817, "OUT_OF_WINDOW": 12, "SEEN_IN_EARLIER_RUN": 0}
language states {"CANDIDATES": 84, "SEARCHED_NONE_FOUND": 72, "UNSEARCHED-RELIABLY": 415}
OpenAlex RUN
```

## Candidates per gap

### CAP-01-STAGING-AS-PRODUCTION
applies_to G-f3813f56b2af · gap OPEN · TERM_ONLY 27 more in term_only.json

- [A STUDY ON THE EFFECTIVENESS OF PUBLIC-PRIVATE DISASTER ASSISTANCE AGREEMENTS USING UNMANNED AERIAL VEHICLES IN MUNICIPALITIES 市町村における無人航空機を用いた災害時応援協定の実効性に関する研究](https://doi.org/10.2208/jscejj.26-24169) · 2026-11-19 · lang VOID · SNIPPET · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · crossref · `C-3e10304e92d9`
  query [ja] "災害時応援協定"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Technical Design Blueprint: Modular 96V Sodium-Ion Monoblock Battery](https://doi.org/10.5281/zenodo.24620257) · 2026-11-28 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-9578f1e333ec`
  query [en] "surge manufacturing"
  > Each of the six principal rows incorporates a dedicated supercapacitor bank designed to provide immediate surge-current availability, reduce voltage sag, improve startup performance and stabilize power delivery during rapidly changing load conditions.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CAP-02-CAPABILITY-ON-RAMP
applies_to G-c343a45ae60c · gap OPEN · TERM_ONLY 23 more in term_only.json

- [A STUDY ON THE EFFECTIVENESS OF PUBLIC-PRIVATE DISASTER ASSISTANCE AGREEMENTS USING UNMANNED AERIAL VEHICLES IN MUNICIPALITIES 市町村における無人航空機を用いた災害時応援協定の実効性に関する研究](https://doi.org/10.2208/jscejj.26-24169) · 2026-11-19 · lang VOID · SNIPPET · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · crossref · `C-dd6e3d96dfd1`
  query [ja] "災害時応援協定"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Editorial: Italian cities in transition: a critical assessment of socio-ecological change](https://doi.org/10.3389/fsoc.2026.2051240) · 2026-11-26 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-4c1afc3bd114`
  query [en] "disaster support agreements"
  > According to the European Environment Agencyfoot_1 , Italy currently ranks second in Europe for economic losses caused by climate-related disasters, amounting to over €145 billion between 1980 and 2025.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Supplier-led or retailer-led supply chains: emergency supplies pre-positioning under option contracts and corporate social responsibility](https://doi.org/10.1093/imaman/dpag041) · 2026-11-24 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-55d0ec506527`
  query [en] "emergency production capacity"
  > Effective emergency supplies pre-positioning is critical for mitigating disaster losses, but government-managed reserves face persistent shortages and waste.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Boundary ChildGuard Omega v6.0 — Universal Child Protection Meta-Q Superarchitecture: Recursive Safeguarding, Digital Safety, Emergency Response, Protection Cor](https://doi.org/10.5281/zenodo.24566871) · 2026-11-26 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-928f75cac807`
  query [en] "emergency production capacity"
  > Boundary ChildGuard Omega v6.0 presents a unified, recursive, cross-domain child-protection, safeguarding, emergency response, institutional accountability and recoverability-constrained governance architecture within the Continuity Science and Recoverability-Constrained Systems corpus developed by Noelia Sofía Sánchez.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [PROJECT SOVEREIGN GENESIS: TRIADIC SMART DEFLECTOR PANELS & CLOSED-LOOP SALVAGE ARCHITECTURE (V1.0) Non-Disposable, Self-Regenerating Kinetic & Photonic Armor f](https://doi.org/10.5281/zenodo.24354890) · 2026-11-18 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-a0fc04d24f57`
  query [en] "surge manufacturing"
  > Part Three (Cognitive "Baby Mind" Edge Control & Triadic Swarm Logic): Defines the decentralized four-stage 5D silicate crystal edge-processor state machine ( passive stealth watch, surge and vector lock), compound Dragonfly Eye micro-lens parallax tracking, zero-power Floquet Quantum Dot strain [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Technical Design Blueprint: Modular 96V Sodium-Ion Monoblock Battery](https://doi.org/10.5281/zenodo.24620257) · 2026-11-28 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-bfd3d521e350`
  query [en] "surge manufacturing"
  > Each of the six principal rows incorporates a dedicated supercapacitor bank designed to provide immediate surge-current availability, reduce voltage sag, improve startup performance and stabilize power delivery during rapidly changing load conditions.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CAP-03-GRADUATED-FABRICATION-RESPONSE
applies_to G-890b01039c33 · gap OPEN · TERM_ONLY 20 more in term_only.json

- [A STUDY ON THE EFFECTIVENESS OF PUBLIC-PRIVATE DISASTER ASSISTANCE AGREEMENTS USING UNMANNED AERIAL VEHICLES IN MUNICIPALITIES 市町村における無人航空機を用いた災害時応援協定の実効性に関する研究](https://doi.org/10.2208/jscejj.26-24169) · 2026-11-19 · lang VOID · SNIPPET · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route ASSEMBLY · crossref · `C-22d6ca6ee27f`
  query [ja] "災害時応援協定"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Exploring multi-functionality of recycled carbon fibres in hybrid composites](https://doi.org/10.5258/soton/01/t387) · 2026-11-20 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-0f4e849a9b9e`
  query [en] "surge manufacturing"
  > Carbon fibre-reinforced polymers (CFRP) are widely used in the aerospace, automotive, marine and renewable energy sectors due to their high specific strength, light weight, corrosion resistance and fatigue resistance; however, the volume of CFRP waste has surged in line with [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Risk assessment and strategic decision support to enhance preparedness and minimize human and economic losses in managing natural disasters](https://doi.org/10.1038/s41598-026-76328-9) · 2026-11-17 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-16b66120cb96`
  query [en] "disaster support agreements"
  > This study contributes a validated, generalizable, and decision-oriented modeling approach that can support data-driven disaster risk reduction and management strategies.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Editorial: Italian cities in transition: a critical assessment of socio-ecological change](https://doi.org/10.3389/fsoc.2026.2051240) · 2026-11-26 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-7c3bef405036`
  query [en] "disaster support agreements"
  > According to the European Environment Agencyfoot_1 , Italy currently ranks second in Europe for economic losses caused by climate-related disasters, amounting to over €145 billion between 1980 and 2025.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Explainable Machine Learning for Hypertension Status Classification Using NHANES: Performance and Cross-Model SHAP Analysis](https://doi.org/10.18860/cauchy.v11i2.45787) · 2026-11-30 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-d18ca5388e6c`
  query [en] "disaster support agreements"
  > Its health burden is relevant to public-health risk management and broader disaster-risk contexts, supporting Sustainable Development Goal 3 (SDG 3), particularly Target 3.4 on reducing premature mortality from noncommunicable diseases.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [PROJECT SOVEREIGN GENESIS: TRIADIC SMART DEFLECTOR PANELS & CLOSED-LOOP SALVAGE ARCHITECTURE (V1.0) Non-Disposable, Self-Regenerating Kinetic & Photonic Armor f](https://doi.org/10.5281/zenodo.24354890) · 2026-11-18 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-d551569e3652`
  query [en] "surge manufacturing"
  > Part Three (Cognitive "Baby Mind" Edge Control & Triadic Swarm Logic): Defines the decentralized four-stage 5D silicate crystal edge-processor state machine ( passive stealth watch, surge and vector lock), compound Dragonfly Eye micro-lens parallax tracking, zero-power Floquet Quantum Dot strain [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Boundary ChildGuard Omega v6.0 — Universal Child Protection Meta-Q Superarchitecture: Recursive Safeguarding, Digital Safety, Emergency Response, Protection Cor](https://doi.org/10.5281/zenodo.24566871) · 2026-11-26 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-e080ffabb0c4`
  query [en] "emergency production capacity"
  > Boundary ChildGuard Omega v6.0 presents a unified, recursive, cross-domain child-protection, safeguarding, emergency response, institutional accountability and recoverability-constrained governance architecture within the Continuity Science and Recoverability-Constrained Systems corpus developed by Noelia Sofía Sánchez.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Technical Design Blueprint: Modular 96V Sodium-Ion Monoblock Battery](https://doi.org/10.5281/zenodo.24620257) · 2026-11-28 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-e7d8d3126665`
  query [en] "surge manufacturing"
  > Each of the six principal rows incorporates a dedicated supercapacitor bank designed to provide immediate surge-current availability, reduce voltage sag, improve startup performance and stabilize power delivery during rapidly changing load conditions.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Supplier-led or retailer-led supply chains: emergency supplies pre-positioning under option contracts and corporate social responsibility](https://doi.org/10.1093/imaman/dpag041) · 2026-11-24 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-ee486e6f1883`
  query [en] "emergency production capacity"
  > Effective emergency supplies pre-positioning is critical for mitigating disaster losses, but government-managed reserves face persistent shortages and waste.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CAP-04-RESPONDER-SCENARIO-MISMATCH
applies_to G-7b27f6d79b75 · gap OPEN · TERM_ONLY 26 more in term_only.json

- [Mobile service unit deployment for periodic demand in post-disaster logistics](https://doi.org/10.1016/j.trb.2026.103645) · 2026-11-20 · lang en · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-2e7deac658d7`
  query [en] "humanitarian logistics"
  > The existing humanitarian logistics literature distinguishes demand types, but it does not explicitly consider their frequency patterns.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Preparedness and Response Strategies and Emergency Healthcare Service Delivery in Conflict-Affected Settings: Evidence from CIDO Mobile Health Clinic in Akobo C](https://doi.org/10.51244/ijrsi.2026.1311000006) · 2026-11-21 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-88918cc36482`
  query [en] "humanitarian logistics"
  > Emergency healthcare service delivery in fragile and conflict-affected settings depends heavily on the ability of health facilities and humanitarian actors to anticipate, absorb, and respond to recurrent shocks.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Application of Artificial Intelligence to the Resilience and Viability of Supply Chains / Application de l'intelligence artificielle à la résilience et à la via](https://theses.hal.science/tel-05882607v1) · 2026-11-26 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · hal · `C-beaad9900dad`
  query [fr] "logistique de crise"
  > L’ensemble de ces travaux contribue à enrichir la compréhension des mécanismes par lesquels les technologies d’IA, lorsqu’elles sont conçues de manière interprétable et intégrées à des approches de simulation, peuvent renforcer la robustesse, la flexibilité et la continuité des chaînes [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [WFSA Anesthesia Disaster Preparedness Field Manual](https://doi.org/10.5281/zenodo.24664662) · 2026-11-29 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-d04d0d23e1cc`
  query [en] "humanitarian logistics"
  > McIsaac, MD, MS, MBA, CPE, FASA, and colleagues, is a comprehensive international educational resource designed to prepare anesthesiologists, perioperative physicians, healthcare professionals, hospital leaders, and humanitarian medical responders for disasters and public health emergencies.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Les leçons tirées des expériences de terrain sur la résilience des hôpitaux face à la pandémie de Covid-19](https://hal.science/hal-05883455v1) · 2026-11-26 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · hal · `C-eb2b5b4a98e2`
  query [fr] "logistique de crise"
  > Nous présentons ici une analyse comparative des leçons apprises par les hôpitaux et leur personnel autour de quatre thèmes communs qui ont fait l'objet d'analyses empiriques : 1) la réorganisation des infrastructures; 2) la gestion des ressources humaines;3) la prévention [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### SCR-01-TERRAIN-IMPOUNDMENT-SCREEN
applies_to G-8d6af07ac3a2 · gap OPEN · TERM_ONLY 35 more in term_only.json

- [三峡水库巨型顺层滑坡涌浪机理与风险防控](https://doi.org/10.3799/dqkx.2026.202) · 2026-11-16 · lang VOID · SNIPPET · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route STUDY,WATCH · crossref · `C-b592d0ab120b`
  query [zh] "滑坡涌浪"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Underwater Explosion Shock Waves Reflected from Sandy Bottoms: Theoretical Modeling and Damage Zone Evolution](https://doi.org/10.21203/rs.3.rs-11811657/v1) · 2026-11-27 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY,WATCH · europepmc+openalex · `C-dc26387cfdfa`
  query [en] "impulse wave" (+1 more)
  > Underwater explosion (UNDEX) loads on submerged structures and personnel are usually predicted with the seabed either ignored or treated as a rigid wall, so that the wave returned by the bottom is misplaced in both amplitude and arrival time.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### SCR-02-HAZARD-CLASS-CURRENCY
applies_to G-7d62d5686c51 · gap OPEN · TERM_ONLY 85 more in term_only.json

- [COMPORTAMENTO CRÍTICO COMPARATIVO DE REJEITOS: IMPLICAÇÕES PARA AVALIAÇÃO DA LIQUEFAÇÃO E SEGURANÇA DE BARRAGENS](https://doi.org/10.47094/cobramseg2026.9/47) · 2026-11-25 · lang VOID · SNIPPET · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · crossref · `C-a1fc89daf190`
  query [pt] "segurança de barragens"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Utilização de Automação no Monitoramento e na Segurança de Barragens: uma revisão sistemática de literatura Use of Automation in Dam Monitoring and Safety: a sy](https://doi.org/10.26848/rbgf.v19.05.p4454-4473) · 2026-11-30 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · crossref · `C-db4d6fb867f8`
  query [en] "dam safety" (+1 more)
  > Este estudo apresenta uma revisão sistemática da literatura sobre o uso de tecnologias inteligentes no monitoramento e segurança de barragens, considerando publicações científicas que abordam Internet das Coisas (IoT), Inteligência Artificial (IA), aprendizado de máquina e gêmeos digitais.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Grands aménagements hydrauliques et sécurité alimentaire au Burkina Faso : les stratégies paysannes d'adaptation, cas de l'amont du barrage de Bagré.](https://doi.org/10.57054/codesria.pub.1893) · 2026-11-21 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · crossref · `C-0dbc591d6ecf`
  query [fr] "sécurité des barrages"
  > ressource en eau, ces activités "hors projet" menées dans des zones non aménagées par l'autorité de mise en valeur de Bagré ont-elles des impacts sur la sécurité alimentaire et participent-elles à l'amélioration des conditions de vie des producteurs?
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [IMPACTOS DAS CHUVAS EXTREMAS NA SEGURANÇA E ESTABILIDADE DE BARRAGENS: DESAFIOS E ESTRATÉGIAS DE MITIGAÇÃO](https://doi.org/10.47094/cobramseg2026.8/23) · 2026-11-27 · lang VOID · SNIPPET · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · crossref · `C-0f0f695be4e6`
  query [pt] "segurança de barragens"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [La seguridad hídrica de la finca se dimensiona con un balance y no con una obra: en Kenia, el 83 % de las presas de arena entregó menos de 1.000 m³ de agua](https://doi.org/10.5281/zenodo.24386648) · 2026-11-20 · lang es · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · openalex · `C-6a8c1b859c3a`
  query [es] "seguridad de presas"
  > La seguridad hídrica de una finca no se compra con una obra: se dimensiona con un balance que ordena primero la demanda por uso y por mes, después la oferta que la captación realmente entrega y solo entonces el tamaño [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Barragens como fontes de degradação na bacia do rio doce](https://openalex.org/W7237314272) · 2026-11-19 · lang pt · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · openalex · `C-2893a23aec2b`
  query [pt] "segurança de barragens"
  > Metodologia: Pesquisa bibliográfica e documental, utilizando informações de órgãos oficiais como Sistema Nacional de Informações sobre Segurança de Barragens (SNISB), Agência Nacional de Águas (ANA), IBAMA e Secretaria de Meio Ambiente de Minas Gerais (SEMAD).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Prevención de riesgos y responsabilidad en los procesos industriales](https://doi.org/10.53673/th.v6i4.687) · 2026-11-26 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · openalex · `C-59af7e53fec9`
  query [es] "seguridad de presas"
  > La seguridad de quienes participan en esa red no puede depender únicamente de que cada trabajador recuerde una instrucción.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Arquitectura Oncológica Inmuno-Preservadora sin Quimioterapia ni Radioterapia: Integración Proteica y Celular de Amplificación de la Red TP53, Control Teloméric](https://doi.org/10.5281/zenodo.24495715) · 2026-11-24 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · openalex · `C-87394d3224a6`
  query [es] "rotura en cascada"
  > A nivel molecular, dosis de radiación tan bajas como 0,5 a 1,5 Gy activan la cascada ATM-p53-PUMA en linfocitos circulantes e inducen apoptosis masiva, mientras que los citotóxicos clásicos agotan las células madre hematopoyéticas y provocan linfopenia grave de grado [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Arquitectura Oncológica Inmuno-Preservadora sin Quimioterapia ni Radioterapia: Integración Proteica y Celular de Amplificación de la Red TP53, Control Teloméric](https://doi.org/10.6084/m9.figshare.35104411) · 2026-11-24 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · openalex · `C-9b680b42683d`
  query [es] "rotura en cascada"
  > A nivel molecular, dosis de radiación tan bajas como 0,5 a 1,5 Gy activan la cascada ATM-p53-PUMA en linfocitos circulantes e inducen apoptosis masiva, mientras que los citotóxicos clásicos agotan las células madre hematopoyéticas y provocan linfopenia grave de grado [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### SCR-03-IMPOUNDMENT-STORAGE-LOSS
applies_to G-d20d753eddc2 · gap OPEN · TERM_ONLY 93 more in term_only.json

- [Analysis of Sedimentation in Nagarjuna Sagar Dam Using Multi Spectral Remote Sensing Data](https://doi.org/10.1002/9781394424597.ch12) · 2026-11-19 · lang en · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route LOOKUP,REANALYSIS · openalex · `C-8d5e626fe748`
  query [en] "reservoir sedimentation" (+1 more)
  > Sedimentation analysis in Nagarjuna Dam performed through the remote sensing and GIS methodology.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Hydrodynamic Modeling of Flow Velocity and Sedimentation in the Tuyamuyun Channel Reservoir on the Amu Darya River](https://doi.org/10.3390/limnolrev26040067) · 2026-11-23 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route LOOKUP,REANALYSIS · crossref+openalex · `C-c6bc191dedb5`
  query [en] "reservoir sedimentation" (+2 more)
  > The article examines the hydrodynamic regime and siltation processes of the channel reservoir of the Tuyamuyun Hydro Complex (THC), located in the lower reaches of the transboundary Amu Darya River.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [ASSOREAMENTO DO AÇUDE SÃO MATEUS, EM CANINDÉ–CE: CAUSAS, IMPACTOS SOCIOAMBIENTAIS E DESAFIOS PARA A CONSERVAÇÃO DOS RECURSOS HÍDRICOS NO SEMIÁRIDO CEARENSE](https://doi.org/10.70773/revistatopicos/795469937) · 2026-11-24 · lang pt · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP,REANALYSIS · crossref+openalex · `C-002e20d018cf`
  query [pt] "assoreamento de reservatórios" (+1 more)
  > O assoreamento de reservatórios constitui um processo de degradação ambiental que pode comprometer a capacidade de armazenamento, a qualidade da água e a segurança hídrica, especialmente em regiões semiáridas, nas quais os açudes desempenham papel estratégico no atendimento às demandas [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [RESSED-NID Reservoir Capacity Survey Benchmark for 78 U.S. Reservoirs](https://doi.org/10.5281/zenodo.24289160) · 2026-11-16 · lang en · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route LOOKUP,REANALYSIS · openalex · `C-e070a446581a`
  query [en] "reservoir sedimentation"
  > It was derived from the Reservoir Sedimentation Database (RESSED, version 1.2) and matched to the National Inventory of Dams (NID), so that each reservoir carries both its surveyed capacities and the dam attributes reported at construction.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Sediment Yield Increase from Old Growth Forest to Clearcut Harvested Forest: Based on Gravity-Core Records (1930–1993) and Daily Turbidity Data (1965–2026) in t](https://doi.org/10.5539/jgg.v19n1p1) · 2026-11-24 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route LOOKUP,REANALYSIS · openalex · `C-109e15ca2c09`
  query [en] "reservoir sedimentation"
  > The City of Portland's drinking water Reservoir # 1 in the Bull Run drainage basin has been analyzed by gravity-cored bottom sediments (deposited 1930–1993) to establish the primary source of seasonal turbidity and the relation between reservoir sediment accumulation and [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Glacier and lake outlines, DEMs, bathymetry and climate data for Glaciar Roncagli/Alemania, southeastern Cordillera Darwin Icefield (1945–2024)](https://doi.org/10.5281/zenodo.24378265) · 2026-11-19 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route LOOKUP,REANALYSIS · openalex · `C-246f57b20303`
  query [en] "bathymetric survey"
  > It contains glacier and lake outlines, DEM products, bathymetric soundings, the automatic weather station (AWS) temperature record, and the ERA5-Land climate time series derived in that study for Glaciar Roncagli/Alemania (Tierra del Fuego, Chile; 54.8°S, 69.2°W).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Standardised DAFOR-based metrics for long-term monitoring of Tubastraea coccinea invasion in a marine protected area at the southern Atlantic limit](https://doi.org/10.1016/j.rsma.2026.105666) · 2026-11-16 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route LOOKUP,REANALYSIS · openalex · `C-50ab65c7501e`
  query [en] "bathymetric survey"
  > Between June 2022 and April 2025, 24 predefined rocky-shore sites comprising 43 monitoring localities were surveyed across approximately 65 km of coastline.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Barragens como fontes de degradação na bacia do rio doce](https://openalex.org/W7237314272) · 2026-11-19 · lang pt · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP,REANALYSIS · openalex · `C-78099a740a6a`
  query [pt] "assoreamento de reservatórios"
  > A formação dos reservatórios causa o alagamento de extensas áreas, resultando na perda de vegetação nativa e na redução da fauna local.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Beyond Capacity Monitoring: Sentinel-1 Storage Time Series as an Unplanned Auditor of Reservoir Operational Disruptions after the 2023 Yaku Cyclone in Northern ](https://doi.org/10.15446/ing.investig.128775) · 2026-11-20 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route LOOKUP,REANALYSIS · openalex · `C-dd9b3ab79770`
  query [en] "reservoir sedimentation"
  > Reservoir remote sensing has concentrated on quantifying stored volume and sedimentation, yet the capacity of satellite time series to reveal operational disruptions of dam infrastructure has remained unexplored.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### SCR-04-COMPOUND-DESIGN-CASE
applies_to G-d783804623a9 · gap OPEN · TERM_ONLY 132 more in term_only.json

- [Sports participation and reduced obesity incidence among Chinese adolescents in a nationwide multi-source cohort study](https://doi.org/10.1038/s41598-026-65286-x) · 2026-11-18 · lang en · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-78f610fa51ed`
  query [en] "multi-hazard design standard"
  > A dose-response relationship was observed with modest nonlinearity (P nonlinearity = 0.024), with each standard deviation increase in composite participation score associated with 15% reduced hazard.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Participatory action research for a comprehensive multi-level assessment of heat-related illness among Florida’s farmworkers](https://doi.org/10.3389/fpubh.2026.2002896) · 2026-11-25 · lang en · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-7a23e5e4ef2f`
  query [en] "multi-hazard design standard"
  > Introduction Heat-related illness (HRI) is a recurring occupational hazard for farmworkers performing demanding outdoor labor.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Quantifying Historical Tropical Cyclone‐Heat Compound Events Using Global Climate Models](https://doi.org/10.1029/2026jd047940) · 2026-11-24 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route REANALYSIS · crossref+openalex · `C-1edba002d01b`
  query [en] "compound events" (+1 more)
  > We use three high‐resolution global climate models (GCMs) from the NOAA Geophysical Fluid Dynamics Laboratory alongside observation‐based data sets to assess the historical global distribution of TC‐heat compound events from 1980 to 2019, and GCMs’ ability to capture these hazards.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Compound Hazard Dependence and the Limits of Independence-Based Physical Climate Risk Assessment: Evidence from Open-Source Multi-Hazard Modelling](https://doi.org/10.22541/essoar.15012727/v1) · 2026-11-25 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route REANALYSIS · crossref+openalex · `C-49cd3dc8c576`
  query [en] "multi-hazard" (+2 more)
  > Physical climate risk assessment frameworks, including those developed in accordance with the recommendations of the Task Force on Climate-related Financial Disclosures, rely on the independent-hazard survival rule to aggregate annual loss estimates across multiple hazards.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [西藏吉隆“8·26” 跨境冰岩崩泥石流灾害链卫星遥感应急响应与决策支撑 Satellite Remote Sensing-Based Emergency Response and Decision Support for the “8·26” Transboundary Ice–Rock Avalanche–Debri](https://doi.org/10.11834/jrs.20266481) · 2026-11-17 · lang VOID · SNIPPET · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · crossref · `C-795a3817a018`
  query [zh] "灾害链"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Translating Multi-Hazard Risk into Early Childhood Preparedness: A Mixed-Methods Study of a Culturally Grounded Disaster Risk Reduction Curriculum in Lombok, In](https://doi.org/10.20944/preprints202611.2015.v1) · 2026-11-23 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route REANALYSIS · crossref+europepmc+openalex · `C-8900d8b76ca7`
  query [en] "multi-hazard" (+2 more)
  > Child-centred disaster risk reduction (DRR) has reframed children as learners capable of protective action, yet hazard and risk assessments rarely reach early childhood classrooms in multi-hazard regions of the Global South.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Reproducibility Package for Evidence-Grounded Bayesian Networks for Urban Multi-Hazard Assessment in Tehran: From Spatial Data to Probabilistic Inference](https://doi.org/10.5281/zenodo.24570966) · 2026-11-26 · lang en · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route REANALYSIS · openalex · `C-9eacb1214b2f`
  query [en] "multi-hazard"
  > This reproducibility package accompanies the study entitled “Evidence-Grounded Bayesian Networks for Urban Multi-Hazard Assessment in Tehran: From Spatial Data to Probabilistic Inference.” The package provides the computational resources, processed datasets, aggregated expert judgments, complete conditional probability tables (CPTs), Bayesian network [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Data for: Does the Leading Hazard Hold? A Weighted-Maximum Multi-Hazard Index with a Stability Test, Demonstrated on 44 Heritage Locations on Mount Hymettus, At](https://doi.org/10.5281/zenodo.24593998) · 2026-11-27 · lang en · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route REANALYSIS · openalex · `C-b12a82c0b08a`
  query [en] "multi-hazard"
  > Per-location tables, configuration and class lookups supporting a weighted-maximum multi-hazard index applied to 44 cultural heritage locations and 22 caves on Mount Hymettus, Attica.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [The 26 August 2026 Cascading Disaster at the Nepal-China Border: A Transboundary Hazard Chain and Its Implications for Early Warning](https://doi.org/10.1007/s13753-026-00786-y) · 2026-11-16 · lang en · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route REANALYSIS · crossref+openalex · `C-cde9cf8188a7`
  query [en] "hazard chain" (+2 more)
  > On 26 August 2026, a cascading disaster was triggered at a glacier on the slopes of Langtang Lirung (7,234 m), Nepal, and evolved within minutes into a debris flow that devastated Gyirong Port in China before re-entering Nepal as a [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Risk Assessment and Mitigation for International Multimodal Container Transport Networks Under Compound Flood and Tropical Cyclone Events](https://doi.org/10.1111/risa.70413) · 2026-11-18 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route REANALYSIS · crossref+europepmc+openalex · `C-59a293ff4840`
  query [en] "compound events" (+2 more)
  > ABSTRACT International multimodal container transport networks (IMCTNs) play a critical role in supporting modern logistics systems and global trade, yet they are increasingly exposed to the risk of climate extremes, particularly compound flood and tropical cyclone (TC) events.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Assessing economic impacts of Compound Coastal Water Events](https://doi.org/10.3389/frwa.2026.1718453) · 2026-11-24 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route REANALYSIS · crossref+openalex · `C-cfdd5c19a153`
  query [en] "compound events" (+1 more)
  > This study investigates the often undercounted and hard-to-value economic consequences of Compound Coastal Water Events (CCWEs) in rural Eastern North Carolina (ENC), a region facing significant deep uncertainty due to future conditions.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Summer Compound Hot–Drought Extreme Events over Northwest China: A Review of Recent Studies](https://doi.org/10.3390/atmos17121160) · 2026-11-23 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route REANALYSIS · crossref+openalex · `C-dcb80a5bacf2`
  query [en] "compound events" (+1 more)
  > Under global warming, compound extreme events threaten ecosystems and socioeconomic systems more than individual extremes do.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Compound Hot–Dry Events and the Resilience of Cropland Systems: Divergent Effects of Technological Adaptation and Policy Intervention](https://doi.org/10.3390/land15112213) · 2026-11-18 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route REANALYSIS · crossref+openalex · `C-e74b87e4c07b`
  query [en] "compound events" (+1 more)
  > This study constructs a resilience measurement framework based on the conditional moments-based approach, using a sample of 102 major grain-producing prefecture-level cities in China to investigate the impact of compound hot–dry events on cropland system resilience.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Dynamique temporelle de la vulnérabilité des infrastructures pour l'évaluation des risques : proposition d'un cadre méthodologique](https://hal.science/hal-05874730v1) · 2026-11-20 · lang fr · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · hal · `C-0eb15e06bcb5`
  query [fr] "multi-aléas"
  > Cet indicateur est soumis à une évolution temporelle en raison de nombreux facteurs, tels que les aléas multiples, le vieillissement, la maintenance ou la fatigue des matériaux.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Heterocyclic Amine Mitigation: From Food Processing to Host Metabolism.](https://doi.org/10.1111/1541-4337.70712) · 2026-11-27 · lang eng · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route REANALYSIS · europepmc · `C-c6dd016ce776`
  query [en] "multi-hazard"
  > While existing reviews have extensively documented HCA formation chemistry and individual mitigation tactics, an integrated framework systematically connecting physicochemical interventions during food processing with host metabolic detoxification, multi-hazard concurrent control, and personalized risk assessment remains underdeveloped.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [A penalized Bayesian semiparametric cumulative hazard transformation model for long-term survival in breast cancer.](https://doi.org/10.1177/09622802261509363) · 2026-11-23 · lang eng · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · europepmc+openalex · `C-1a8026371b46`
  query [en] "hazard chain" (+1 more)
  > Posterior inference is conducted through a Metropolis-within-Gibbs Markov chain Monte Carlo algorithm that jointly updates regression parameters, cure coefficients, transformation components, and baseline hazard increments.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Livre blanc – Risques d’origine glaciaire et périglaciaire](https://hal.science/hal-05883088v1) · 2026-11-26 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · hal · `C-20b5b5a02fc0`
  query [fr] "risques en cascade"
  > Les risques d’origines glaciaire et périglaciaire (ROGP) désignent l’ensemble des phénomènes naturels potentiellement dommageables associés aux glaciers et au pergélisol, qu’ils concernent des zones englacées, récemment déglacées ou encore sous influence glaciaire.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [AVIFAUNA DEL BOSQUE PROTECTOR GOLONDRINAS-CASCADA EL PAILÓN, UN REFUGIO DE VIDA](https://doi.org/10.18272/reo.vi12.4290) · 2026-11-19 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · crossref+openalex · `C-32c291e6cad6`
  query [es] "amenazas en cascada" (+1 more)
  > La cascada El Pailón, ubicada en el Bosque Protector Golondrinas, parroquia El Goaltal, provincia de Carchi, es un territorio prioritario para la conservación de la avifauna altoandina y los ecosistemas montanos.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [PEPR Risques - IRIMA - Projet IRICLIM : Recherche intégrée sur les risques liés au climat](https://hal.science/hal-05879403v1) · 2026-11-26 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · hal · `C-42356c87e9f6`
  query [fr] "multi-aléas"
  > Le changement climatique modifie la fréquence et l’intensité des aléas météorologiques, ce qui rend nécessaire une adaptation constante des méthodes de prévention et de gestion des risques.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Mountain carbon budgets miss cryosphere hazard events](https://doi.org/10.3389/fenvs.2026.2008881) · 2026-11-19 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-736bf2fee0d6`
  query [en] "cascading hazards"
  > These hazards mobilize large stores of carbon as well as rock, ice and water.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Compounded resilience: strengthening societies for interconnected hazards](https://doi.org/10.1057/s41599-026-09655-x) · 2026-11-28 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-903a7e806dc0`
  query [en] "cascading hazards" (+1 more)
  > Hazards and crises increasingly occur as interconnected, cascading, and compounding events driven by climate change, digitalisation, socio-economic transformation, and other factors.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Spatiotemporal Evolution of Combined Heat and Drought Hazard for Spring Maize in the Hilly Region of Southwest China](https://doi.org/10.21203/rs.3.rs-11689122/v1) · 2026-11-26 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · europepmc · `C-96ac39565bc7`
  query [en] "compound events"
  > Abstract As the climate warms, combined heat and drought events (CHDE) pose an increasing threat to rain-fed maize production.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Bridging Transferability and Discriminability via Positive-Unlabeled Domain Adaptation for Building Damage Mapping Across Disaster Events](http://arxiv.org/abs/2611.33790v1) · 2026-11-25 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · arxiv · `C-babbba4c47f1`
  query [en] "multi-hazard"
  > However, differences in hazard types, geographic environments, building characteristics, and imaging conditions cause cross-event distribution shifts that limit the generalization of deep learning models to new disaster events, even for geospatial foundation models (GFMs) pretrained on extensive Earth observation data.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Impact of extreme weather events on the dynamics of major notifiable infectious diseases in China, 2014-2022: a population-based study.](https://doi.org/10.1016/j.lanwpc.2026.102025) · 2026-11-29 · lang eng · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · europepmc · `C-c5b2394a1a1f`
  query [en] "compound events"
  > Background Global climate change is increasing the frequency and intensity of extreme weather events (EWEs), yet their cross-regional impacts on infectious disease epidemics remain unclear.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Integrating Historical Hurricane Data for Cascading Failure Risk Assessment in Power Transmission Systems](https://doi.org/10.1061/ajrua6.rueng-2022) · 2026-11-16 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-c709db3a31c0`
  query [en] "cascading hazards"
  > This study proposes a novel probabilistic framework for assessing cascading failure risk in transmission systems subjected to hurricane hazards.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Pesticide Residue Profiles and Screening-Level Dietary Exposure in Fruits and Vegetables: A Romanian Retail Study.](https://doi.org/10.3390/toxics14111015) · 2026-11-26 · lang eng · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · europepmc · `C-d5fd2b45a408`
  query [en] "multi-hazard"
  > The pesticide residues in fruits and vegetables frequently occur as multi-residue profiles, highlighting the demand to characterize the contamination patterns and identify the samples requiring further exposure assessment.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### SCR-05-CASCADING-PROCESS-CHAIN-CLASSIFICATION
applies_to G-676a4f9f45fd · gap OPEN · TERM_ONLY 126 more in term_only.json

- [西藏吉隆“8·26” 跨境冰岩崩泥石流灾害链卫星遥感应急响应与决策支撑 Satellite Remote Sensing-Based Emergency Response and Decision Support for the “8·26” Transboundary Ice–Rock Avalanche–Debri](https://doi.org/10.11834/jrs.20266481) · 2026-11-17 · lang VOID · SNIPPET · queries_en · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route ASSEMBLY · crossref · `C-a9804b71a8e3`
  query [en] "ice-rock avalanche debris flow chain" (+1 more)
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Enhancing resilience through recovery modeling in multi-hazard contexts.](https://doi.org/10.1038/s44172-026-00724-2) · 2026-11-23 · lang eng · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route ASSEMBLY · europepmc · `C-1bdbf051c796`
  query [en] "cascading hazards" (+1 more)
  > Our results demonstrate that accounting for multi-hazard interactions leads to exacerbated restoration times, informing adaptive policy measures that support efficient resource allocation.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Repeated Landslides, Gully Erosion and Irrigation: Interactions and Implications for Multi-hazard Management in Northern Ethiopia](https://doi.org/10.1007/978-3-032-37958-0_2) · 2026-11-24 · lang en · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route ASSEMBLY · openalex · `C-46bc9fbadcf9`
  query [en] "cascading hazards" (+1 more)
  > The Adishu area in northern Ethiopia is a typical example of sites affected by multi-hazards (repeated landslides, gully erosion, siltation) with cascading effects, but where small-scale irrigation, soil and water conservation (SWC), and water harvesting (WH) are practiced.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Decision Traceability for Urban Multi-Hazard Resilience: A Critical Integrative Review with a Documentary Analysis of Published Evidence from Skikda, Algeria](https://doi.org/10.3390/urbansci10120688) · 2026-11-25 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route ASSEMBLY · crossref+openalex · `C-a67e57368ed5`
  query [en] "multi-hazard" (+2 more)
  > A purposive review of sources on resilience assessment, multi-hazard and natural-hazard-triggered technological (NaTech) risk, infrastructure interdependence, governance, and equity was combined with a documentary analysis of published evidence from Skikda, Algeria.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [The 26 August 2026 Cascading Disaster at the Nepal-China Border: A Transboundary Hazard Chain and Its Implications for Early Warning](https://doi.org/10.1007/s13753-026-00786-y) · 2026-11-16 · lang en · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route ASSEMBLY · crossref+openalex · `C-c9335fd3bf28`
  query [en] "hazard chain" (+2 more)
  > On 26 August 2026, a cascading disaster was triggered at a glacier on the slopes of Langtang Lirung (7,234 m), Nepal, and evolved within minutes into a debris flow that devastated Gyirong Port in China before re-entering Nepal as a [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Risk Assessment and Mitigation for International Multimodal Container Transport Networks Under Compound Flood and Tropical Cyclone Events](https://doi.org/10.1111/risa.70413) · 2026-11-18 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route ASSEMBLY · crossref+europepmc+openalex · `C-1a929000a1e5`
  query [en] "compound events" (+2 more)
  > ABSTRACT International multimodal container transport networks (IMCTNs) play a critical role in supporting modern logistics systems and global trade, yet they are increasingly exposed to the risk of climate extremes, particularly compound flood and tropical cyclone (TC) events.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Assessing economic impacts of Compound Coastal Water Events](https://doi.org/10.3389/frwa.2026.1718453) · 2026-11-24 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route ASSEMBLY · crossref+openalex · `C-2c529e88b127`
  query [en] "compound events" (+1 more)
  > This study investigates the often undercounted and hard-to-value economic consequences of Compound Coastal Water Events (CCWEs) in rural Eastern North Carolina (ENC), a region facing significant deep uncertainty due to future conditions.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Adoption of blockchain technology and quality testing in agricultural supply chains: addressing cascade threat and moral hazard](https://doi.org/10.1080/00207543.2026.2764957) · 2026-11-21 · lang en · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route ASSEMBLY · openalex · `C-3f88d83cce1a`
  query [en] "cascading hazards" (+1 more)
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Source data for "Quantifying the heterogeneous propagation and cascading economic footprints of natural hazards on global supply chains"](https://doi.org/10.5281/zenodo.24458969) · 2026-11-23 · lang en · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route ASSEMBLY · openalex · `C-b69e33635816`
  query [en] "cascading hazards" (+1 more)
  > This dataset contains the source data supporting the figures and analyses in “Quantifying the heterogeneous propagation and cascading economic footprints of natural hazards on global supply chains”.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Dynamique temporelle de la vulnérabilité des infrastructures pour l'évaluation des risques : proposition d'un cadre méthodologique](https://hal.science/hal-05874730v1) · 2026-11-20 · lang fr · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route ASSEMBLY · hal · `C-62505a5af984`
  query [fr] "multi-aléas"
  > Cet indicateur est soumis à une évolution temporelle en raison de nombreux facteurs, tels que les aléas multiples, le vieillissement, la maintenance ou la fatigue des matériaux.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Cascading natural and socioeconomic impacts of Canadian wildfires](https://doi.org/10.1139/er-2026-0138) · 2026-11-25 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-700086bea43d`
  query [en] "cascading hazards"
  > Wildfires alter the physical, chemical, and biological properties of ecosystems, potentially triggering cascading natural and socioeconomic consequences within burned areas and in surrounding (downstream/downslope) unburned environments.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Mountain carbon budgets miss cryosphere hazard events](https://doi.org/10.3389/fenvs.2026.2008881) · 2026-11-19 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-72b17abc0a50`
  query [en] "cascading hazards"
  > These hazards mobilize large stores of carbon as well as rock, ice and water.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Tracing Subsurface Hydrological Reorganization in Cryosphere-Related Hazard Systems Using Isotope Hydrology](https://doi.org/10.21203/rs.3.rs-11607616/v1) · 2026-11-27 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · europepmc · `C-7f5325ef6eaf`
  query [en] "multi-hazard"
  > We propose an isotope-enabled framework for the assessment of hazards related to glacier and ground ice degradation using a multi tracer approach.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [AVIFAUNA DEL BOSQUE PROTECTOR GOLONDRINAS-CASCADA EL PAILÓN, UN REFUGIO DE VIDA](https://doi.org/10.18272/reo.vi12.4290) · 2026-11-19 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route ASSEMBLY · crossref+openalex · `C-88dbfe259e5c`
  query [es] "amenazas en cascada" (+1 more)
  > La cascada El Pailón, ubicada en el Bosque Protector Golondrinas, parroquia El Goaltal, provincia de Carchi, es un territorio prioritario para la conservación de la avifauna altoandina y los ecosistemas montanos.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [PEPR Risques - IRIMA - Projet IRICLIM : Recherche intégrée sur les risques liés au climat](https://hal.science/hal-05879403v1) · 2026-11-26 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route ASSEMBLY · hal · `C-88e1531bc1e2`
  query [fr] "multi-aléas"
  > Le changement climatique modifie la fréquence et l’intensité des aléas météorologiques, ce qui rend nécessaire une adaptation constante des méthodes de prévention et de gestion des risques.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [A proximity‑based multi‑indicator framework for optimizing emergency shelter layout in a mountainous city: A case study of Dujiangyan, China.](https://doi.org/10.1371/journal.pone.0363150) · 2026-11-20 · lang eng · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · europepmc · `C-8cc0d0bc1c61`
  query [en] "multi-hazard"
  > However, in many high‑risk cities, existing emergency shelter systems are often planned for single hazards and exhibit spatial layouts that are poorly aligned with population distribution, thereby undermining evacuation efficiency and post‑disaster resettlement capacity.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Risk identification and intervention of cold-chain pharmaceutical delivery in internet hospitals based on the HFMEA framework.](https://doi.org/10.3389/fmed.2026.1999126) · 2026-11-27 · lang eng · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · europepmc · `C-a1e6ee216d0b`
  query [en] "hazard chain" (+1 more)
  > Non-parametric Mann-Kendall trend analysis found statistically significant upward trends in both monthly pharmaceutical dispensing volume and cold-chain delivery order volume ( Z = 3.771, P Z = 3.634, P Z = -4.046, P Z = -4.046, P Z = -3.652, [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [An adverse outcome pathway-based hierarchical ensemble framework for mechanistic hazard identification of drug-induced heart failure.](https://doi.org/10.1016/j.tox.2026.154641) · 2026-11-24 · lang eng · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · europepmc · `C-a3e42fc4cb04`
  query [en] "hazard chain" (+1 more)
  > Drug-induced heart failure arises through multiple molecular initiating events and key events that conventional single-endpoint approaches cannot capture.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Guarded Swarms in the Loop: A ROS 2/PX4 Digital Twin for Hybrid Digital-Analog Coordination of UAV/UGV Swarms](http://arxiv.org/abs/2611.22773v1) · 2026-11-17 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · arxiv · `C-c83f90a69608`
  query [en] "hazard chain" (+1 more)
  > The TB-CSPN transition chain, from multi-modal sensing through human authorization to vehicle tasking, is mapped one-to-one onto ROS 2 nodes, and the analog layer is modeled as a per-vehicle Virtual Safety Board that gates every command.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [HCTGS v50 Plus Ultra — From Hazard to Harvest: Can Mountain Salt Lakes Become Refineries for Fresh Water and Minerals?](https://doi.org/10.5281/zenodo.24322205) · 2026-11-17 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-cb04c151c8c3`
  query [en] "cascading hazards"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [SYLVA: Self-Correcting Multi-Agent Markets over Frozen LLMs via Escrow Settlement, Step-Level Fault Isolation, and Contextual Routing](http://arxiv.org/abs/2611.28148v1) · 2026-11-19 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · arxiv · `C-d082a255ba97`
  query [en] "hazard chain" (+1 more)
  > Open agent standards like the Model Context Protocol (MCP) and Agent2Agent (A2A) connect independent AI tools, yet open multi-agent markets fail under three real-world hazards: local rules shift silently outside pretraining, copycat wrappers and confident hallucinators game ratings, and uniform [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Compounded resilience: strengthening societies for interconnected hazards](https://doi.org/10.1057/s41599-026-09655-x) · 2026-11-28 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-d385b78116c2`
  query [en] "cascading hazards" (+1 more)
  > Hazards and crises increasingly occur as interconnected, cascading, and compounding events driven by climate change, digitalisation, socio-economic transformation, and other factors.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Livre blanc – Risques d’origine glaciaire et périglaciaire](https://hal.science/hal-05883088v1) · 2026-11-26 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route ASSEMBLY · hal · `C-e25c2f9f3b9f`
  query [fr] "risques en cascade"
  > Les risques d’origines glaciaire et périglaciaire (ROGP) désignent l’ensemble des phénomènes naturels potentiellement dommageables associés aux glaciers et au pergélisol, qu’ils concernent des zones englacées, récemment déglacées ou encore sous influence glaciaire.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### STR-01-SEQUENCE-VS-EVENT
applies_to G-0123e8edea19 · gap OPEN · TERM_ONLY 148 more in term_only.json

- [François Mitterrand: pensamientos, réplicas y anécdotas](https://doi.org/10.67647/estrategiaminerva.2026.11) · 2026-11-29 · lang es · ABSTRACT · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · crossref+openalex · `C-30abce35740e`
  query [es] "réplicas" (+1 more)
  > Este texto comenta una selección de pensamientos, réplicas y anécdotas de François Mitterrand, recogidos en su libro Pensées, répliques et anecdotes (1997), desde la perspectiva de la Estrategia Minerva.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [COMPORTAMENTO CRÍTICO COMPARATIVO DE REJEITOS: IMPLICAÇÕES PARA AVALIAÇÃO DA LIQUEFAÇÃO E SEGURANÇA DE BARRAGENS](https://doi.org/10.47094/cobramseg2026.9/47) · 2026-11-25 · lang VOID · SNIPPET · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · crossref · `C-3b2b317eaaa6`
  query [pt] "segurança de barragens"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Contar 20 plantas dentro de una franja no da 20 repeticiones: con las submuestras contadas como réplicas, entre el 32 % y el 40 % de los ensayos sin efecto «enc](https://doi.org/10.5281/zenodo.24580591) · 2026-11-27 · lang es · ABSTRACT · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-5b200b55d1ae`
  query [es] "réplicas"
  > En el estudio, tratar las observaciones internas de la franja como réplicas independientes produjo falsos positivos en el 32–40 % de los ensayos nulos, frente al 5 % nominal de los análisis que respetan la unidad experimental, y añadir el [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Secuencia sísmica de Santa María de Jesús–Palín (julio 2025): implicaciones para la tectónica activa y el campo de esfuerzos local: Santa María de Jesús–Palín s](https://openalex.org/W7240825267) · 2026-11-27 · lang es · ABSTRACT · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-68177be14080`
  query [es] "secuencia sísmica"
  > En la región de Santa María de Jesús, Sacatepéquez, Guatemala, a partir del 8 de julio de 2025 se registró una secuencia sísmica caracterizada por un evento premonitor de magnitud ML 4.8, seguido por un sismo principal de Mw 5.7 [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Data and code for: Attributing damage in recorded earthquake sequences – counterfactual and state-dependent analyses of the building stock around six stations o](https://doi.org/10.5281/zenodo.24494055) · 2026-11-24 · lang en · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route REANALYSIS · openalex · `C-8d846d55b542`
  query [en] "aftershock fragility" (+2 more)
  > The archive contains the OpenSeesPy archetype models; the outcomes, hinge outputs and response histories of the mainshock, sequence and second-event-alone analyses; building- and station-level collapse and damage probabilities and the counterfactual attribution; the demand-scaled event pairs, the Nurdağı aftershock and [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Sintaxe dialogal, interturnos ou inter-réplicas](https://doi.org/10.26512/2447-7052.2026.v12.n1.e61597) · 2026-11-18 · lang VOID · SNIPPET · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · crossref · `C-a4b9563a8198`
  query [es] "réplicas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Coupled mechanical effects of foot arch morphology and toe box space on cumulative damage of lower-limb ligaments](https://doi.org/10.1007/s10409-026-60571-x) · 2026-11-23 · lang en · ABSTRACT · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · crossref+openalex · `C-c5efb4fbebd8`
  query [en] "cumulative damage" (+2 more)
  > Repetitive mechanical loading induces cumulative damage (CD) in lower-limb ligaments, potentially modulated by foot arch morphology and toe box space (TBS).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Utilização de Automação no Monitoramento e na Segurança de Barragens: uma revisão sistemática de literatura Use of Automation in Dam Monitoring and Safety: a sy](https://doi.org/10.26848/rbgf.v19.05.p4454-4473) · 2026-11-30 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · crossref · `C-e5d30f1b0c0d`
  query [en] "dam safety" (+1 more)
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
- [Café irrigado en el Cerrado: el extracto de Ascophyllum rindió +37 % a +70 % en dos cosechas, sin réplica independiente (Fernandes & Silva, 2011)](https://doi.org/10.5281/zenodo.24576617) · 2026-11-27 · lang es · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-566556992371`
  query [es] "réplicas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [IMPACTOS DAS CHUVAS EXTREMAS NA SEGURANÇA E ESTABILIDADE DE BARRAGENS: DESAFIOS E ESTRATÉGIAS DE MITIGAÇÃO](https://doi.org/10.47094/cobramseg2026.8/23) · 2026-11-27 · lang VOID · SNIPPET · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · crossref · `C-6a7541f411ed`
  query [pt] "segurança de barragens"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Una hectárea no es una réplica: B. velezensis a escala comercial y el +20–25 % sin prueba de significancia](https://doi.org/10.5281/zenodo.24488398) · 2026-11-24 · lang es · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-6d46e2f0c04d`
  query [es] "réplicas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [La seguridad hídrica de la finca se dimensiona con un balance y no con una obra: en Kenia, el 83 % de las presas de arena entregó menos de 1.000 m³ de agua](https://doi.org/10.5281/zenodo.24386648) · 2026-11-20 · lang es · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-6f06f1358ab2`
  query [es] "seguridad de presas"
  > La seguridad hídrica de una finca no se compra con una obra: se dimensiona con un balance que ordena primero la demanda por uso y por mes, después la oferta que la captación realmente entrega y solo entonces el tamaño [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Réplica colombiana en suelo: ácidos húmicos de carbón elevan el área foliar y la superficie radicular del maíz ICA V-109 en casa de malla (Valledupar, 2016)](https://doi.org/10.5281/zenodo.24573986) · 2026-11-27 · lang es · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-c4af8c05a6c1`
  query [es] "réplicas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Un positivo de campo en un perenne tropical, de un solo equipo y sin réplica: cacao CCN-51 con 2,23 t/ha bajo silicio frente a 0,78 t/ha del testigo](https://doi.org/10.5281/zenodo.24574606) · 2026-11-27 · lang es · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-cc9c0bdb891c`
  query [es] "réplicas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [En Latacunga, a 2.750 m, la mezcla artesanal de fibra y cáscara de coco 3:1 rindió 26 frutos y 155,3 g por planta de 'Biloxi': la única primaria tropical de alt](https://doi.org/10.5281/zenodo.24662888) · 2026-11-29 · lang es · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-e3d325d6b2c6`
  query [es] "réplicas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Grands aménagements hydrauliques et sécurité alimentaire au Burkina Faso : les stratégies paysannes d'adaptation, cas de l'amont du barrage de Bagré.](https://doi.org/10.57054/codesria.pub.1893) · 2026-11-21 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · crossref · `C-fcdf34e55526`
  query [fr] "sécurité des barrages"
  > ressource en eau, ces activités "hors projet" menées dans des zones non aménagées par l'autorité de mise en valeur de Bagré ont-elles des impacts sur la sécurité alimentaire et participent-elles à l'amélioration des conditions de vie des producteurs?
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [«Apliqué bien y no controló» no es un diagnóstico: las cuatro sospechas que hay que descartar antes de hablar de resistencia](https://doi.org/10.5281/zenodo.24284450) · 2026-11-16 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-2069bff6df70`
  query [es] "daño acumulado"
  > Por eso el juicio de eficacia se hace sobre la progresión —conteos fechados con la misma escala— y no sobre la fotografía del daño acumulado.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Detección de anomalías contables mediante herramientas de inteligencia artificial: una prueba piloto para la auditoría financiera[](https://doi.org/10.5281/zenodo.24576268) · 2026-11-27 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-23e2ef6bea57`
  query [es] "réplicas"
  > Incluye la prueba de Benford sobre el primer dígito (con valor p por simulación Monte Carlo), 200 réplicas independientes con intervalos de confianza y un análisis de sensibilidad.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [El patrón gana tiempo frente al HLB en Tahití, sin curarlo: menor severidad acumulada en Flying Dragon, Davis A y Swingle (Brasil)](https://doi.org/10.5281/zenodo.24661779) · 2026-11-29 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-264c0c2d1cef`
  query [es] "réplicas"
  > (2014), el patrón modula la velocidad del HLB en Tahití sin curarlo: menor área bajo la curva de severidad en Flying Dragon, Davis A y Swingle en Bebedouro, con réplicas qPCR-positivas en los ocho patrones; se declara el levantamiento de [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Exactitud, precisión y propagación de error: cuánto se degrada un dato desde el sensor hasta la decisión](https://doi.org/10.5281/zenodo.24588708) · 2026-11-27 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-42337cf19d8e`
  query [es] "réplicas"
  > **Cuarto:** el componente mayor no es la lectura, es la calibración: la pendiente aporta el 69,7 % de la varianza combinada, y su incertidumbre depende más del número de niveles de calibración que del número de réplicas (bajar los niveles [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Barragens como fontes de degradação na bacia do rio doce](https://openalex.org/W7237314272) · 2026-11-19 · lang pt · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-67f7b8802a03`
  query [pt] "segurança de barragens"
  > Metodologia: Pesquisa bibliográfica e documental, utilizando informações de órgãos oficiais como Sistema Nacional de Informações sobre Segurança de Barragens (SNISB), Agência Nacional de Águas (ANA), IBAMA e Secretaria de Meio Ambiente de Minas Gerais (SEMAD).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Changes in growth kinetics and anionic protein fractions of Salmonella enterica subsp. enterica serovar Enteritidis cultured in peptone water and Rappaport-Vass](https://openalex.org/W7240743822) · 2026-11-27 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-96eb4f508a2e`
  query [es] "réplicas"
  > enteritidis (ATCC 13076) fueron cultivadas en microplacas de fondo redondo durante 48 horas a 37°C y 41°C, con dos réplicas biológicas y tres réplicas técnicas, las curvas de crecimiento se ajustaron al modelo de SGompertz para identificar cambios en la [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Heladas repetidas y calor en el cuajado, no el mal manejo: qué enciende la alternancia en el Hass y cómo no confundirla con un año malo](https://doi.org/10.5281/zenodo.24586540) · 2026-11-27 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-9abd839ec682`
  query [es] "daño acumulado"
  > (2015): los años de baja producción los iniciaron eventos climáticos adversos —heladas de 1990-91, 1998-99 y 2006-07 y calor excesivo durante el cuajado en 2008-09— y no el mal manejo, con solo 2 % de árboles encadenando dos años por [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [En campo abierto, los cereales responden +13,3 % en arroz, +13,2 % en trigo y +11,6 % en maíz — y lo conduce la fertilización de fondo, no el producto](https://doi.org/10.5281/zenodo.24573641) · 2026-11-27 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-9cfb0f040008`
  query [es] "réplicas"
  > (2026, Field Crops Research 349, 110709), metaanálisis con bosque aleatorio sobre 253 artículos de campo abierto sin estrés inducido: medianas del modelo de +13,3 % en arroz (intervalo de predicción 5,57 a 22,9), +13,2 % en trigo (4,99 a 24,0) [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [La mitad de marchitez donde se manejaron los picudos: 6,7 % frente a 13 % en dos parcelas de banano Prata en Minas Gerais](https://doi.org/10.5281/zenodo.24619619) · 2026-11-28 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-a33004715115`
  query [es] "réplicas"
  > Verifica contra Heck, Alves y Mizubuti (2021) la asociación entre manejo de picudos e incidencia de marchitez por Fusarium: tras dos años en Teixeiras (Brasil), la parcela manejada cerró con 6,7 % de incidencia frente a 13 % en la [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Desarrollo y Validación de un Método Analítico por Espectrofotometría UV-Vis para la Cuantificación de Paracetamol en Tabletas Comerciales](https://doi.org/10.15174/jc.2026.5415) · 2026-11-25 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-b4f01a85469f`
  query [es] "réplicas"
  > El método presentó un intervalo de trabajo lineal de 6.0 a 20.0 µg/mL, con coeficientes de determinación R2 superiores a 0.999 en todas las réplicas.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [La rehabilitación por tala baja no superó al testigo sin podar: en el ensayo cubano la diferencia grande la puso el cultivar, no la poda](https://doi.org/10.5281/zenodo.24659895) · 2026-11-29 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-d6ec0c2816c4`
  query [es] "réplicas"
  > (2011), leído a texto completo: con bloques al azar, cuatro réplicas y cinco años, la rehabilitación por tala a 0,95–1,00 m de aguacates antillanos no superó al testigo sin podar ('José Antonio': acumulado 145,6 contra 142,7 kg/árbol, sin diferencia significativa; [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Reforestación y pasto restaurado guardan en 0–10 cm cerca del doble de carbono (34,83 y 31,67 g kg⁻¹) que caña, maíz y pitaya en los Cambisoles kársticos de Gua](https://doi.org/10.5281/zenodo.24631602) · 2026-11-28 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-d9484d0553d9`
  query [es] "réplicas"
  > En los Cambisoles kársticos de Pingguo, Guangxi, medidos por Cui, Zhang y Luo (2023) en marzo de 2021, el carbono orgánico de 0–10 cm fue significativamente mayor (p < 0,05) en la reforestación (34,83 g kg⁻¹) y el pastizal restaurado [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Un mismo lote de Caturra, tres perfiles: el honey lidera en polifenoles totales y pierde en cada ácido fenólico medido](https://doi.org/10.5281/zenodo.24610433) · 2026-11-27 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-dea57d19e9e5`
  query [es] "réplicas"
  > Lectura íntegra de Ormaza Zapata, Alzate-Arbeláez y Rojano (2026): sobre un mismo lote de Caturra (Apía, Risaralda, 1.920 m) dividido en nueve unidades con tres réplicas por proceso, el honey encabezó los polifenoles totales (3.136,65 ± 28,18 mg EAG/100 g [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Escalas que se repiten. Autosemejanza de la gobernanza y bienestar social en México.](https://doi.org/10.5281/zenodo.24488232) · 2026-11-24 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-df6856c509ff`
  query [es] "réplicas"
  > No se incluyen las fichas municipales ni los paquetes de devolución ya generados, que se publicarán con las réplicas de los gobiernos, ni el directorio de unidades de transparencia.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Manejo orgánico 0,44 frente a testigo 0,29 g C kg−1 de carbono oxidable por permanganato en arroz–trigo: la magnitud de Meena et al. (2022) y su porcentaje que ](https://doi.org/10.5281/zenodo.24633590) · 2026-11-28 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-e61487cdbb3d`
  query [es] "réplicas"
  > (2022, Agriculture 12, 1822) en el PDF abierto del editor (MDPI): ensayo iniciado en 1998 en Modipuram (Meerut), bloques al azar, cuatro réplicas, siete manejos; recomputación de porcentajes.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [El POXC estándar registra reactividad de grupos funcionales, no labilidad biológica: la lignina dio alto y los carbohidratos no se distinguieron del cuarzo en W](https://doi.org/10.5281/zenodo.24633584) · 2026-11-28 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-e6a6545cd791`
  query [es] "réplicas"
  > Método: lectura íntegra de Woodings y Margenot (2023, Agricultural & Environmental Letters 8, e20108) en el texto completo abierto del editor: 17 compuestos a igual masa de carbono (25 mg de C) en matriz de cuarzo, condiciones estándar del ensayo [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [El doble estrés salino y su costo: dos fases, un umbral por cultivo y la ventana de arranque](https://doi.org/10.5281/zenodo.24575689) · 2026-11-26 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-14776227039b`
  query [es] "daño acumulado"
  > La salinidad cobra dos veces: primero como agua que la raíz no puede tomar — el efecto osmótico de la concentración total — y después como iones acumulados que queman la hoja vieja y recortan el área que fotosintetiza; las [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Construcción y Caracterización de un Biosensor para Analizar el Daño Promovido por Nanoplásticos Sobre la Envoltura Celular de Bacillus subtilis Construction an](https://doi.org/10.15174/jc.2026.5451) · 2026-11-26 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · crossref · `C-1a765ba93a46`
  query [es] "daño acumulado"
  > Distintos factores, incluyendo algunos antibióticos que interfieren con la síntesis de la pared celular en esta bacteria, activan Respuestas de Daño a las Envolturas Celulares activadas por reguladores como LiaRS.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [CORDAP R&D Technology Roadmap: CARIBBEAN CORAL REEF EMERGENCY RESPONSE PLAN: A regional framework for preparedness, rapid response, recovery, and adaptive manag](https://doi.org/10.25781/kaust-six4x) · 2026-11-25 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-2303feb5fe35`
  query [en] "emergency action plan"
  > The Caribbean Coral Reef Emergency Response Plan (Plan) is a regional, operational framework designed to help governments, marine protected area (MPA) managers, restoration practitioners, and their partners prepare for, respond to, and recover from coral reef emergencies across the Wider [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Static and Dynamic Responses of a Valley-Type Ash Storage Dam After Intense Rainfall](https://doi.org/10.3390/app162311779) · 2026-11-27 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-269104beb501`
  query [en] "dam safety"
  > The static factor of safety of the starter dam decreased by approximately 20%.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Experimental Study on the Anti-Cavitation Performance of Repair Materials and Joint-Filling Materials in the Adjacent Areas of Structural Joints on Overflow Sur](https://doi.org/10.3390/ma19224789) · 2026-11-27 · lang eng · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · europepmc · `C-27f7b5ac4791`
  query [en] "cumulative damage" (+1 more)
  > Dams, their spillways, and water conveyance structures are constantly exposed to high-velocity water flow, making them susceptible to cavitation and erosion that can compromise structural durability and operational safety.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Impact of Successive Earthquakes on Incremental Structural Damage during the 2025 Sındırgı, Türkiye Earthquake Doublets](https://doi.org/10.21203/rs.3.rs-11609916/v1) · 2026-11-27 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · europepmc+openalex · `C-52cfcead9cb5`
  query [en] "earthquake sequence" (+1 more)
  > This closely spaced sequence makes it possible to examine, in a real-world setting, how successive earthquakes compound damage in structures already weakened by an initial event.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Intelligent Circular Embankment Dams: Integrating Waste‐Derived Materials, Self‐Healing Functions, Water Purification, and Sediment Management](https://doi.org/10.1002/eng2.71165) · 2026-11-26 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-75ab65cc52a3`
  query [en] "dam safety"
  > Embankment dams offer opportunities for material recovery and environmental services, but these functions must preserve containment, filtration, and drainage.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Arquitectura Oncológica Inmuno-Preservadora sin Quimioterapia ni Radioterapia: Integración Proteica y Celular de Amplificación de la Red TP53, Control Teloméric](https://doi.org/10.6084/m9.figshare.35104411) · 2026-11-24 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-81565e74e4d2`
  query [es] "rotura en cascada"
  > A nivel molecular, dosis de radiación tan bajas como 0,5 a 1,5 Gy activan la cascada ATM-p53-PUMA en linfocitos circulantes e inducen apoptosis masiva, mientras que los citotóxicos clásicos agotan las células madre hematopoyéticas y provocan linfopenia grave de grado [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Arquitectura Oncológica Inmuno-Preservadora sin Quimioterapia ni Radioterapia: Integración Proteica y Celular de Amplificación de la Red TP53, Control Teloméric](https://doi.org/10.5281/zenodo.24495715) · 2026-11-24 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-87d05756f8af`
  query [es] "rotura en cascada"
  > A nivel molecular, dosis de radiación tan bajas como 0,5 a 1,5 Gy activan la cascada ATM-p53-PUMA en linfocitos circulantes e inducen apoptosis masiva, mientras que los citotóxicos clásicos agotan las células madre hematopoyéticas y provocan linfopenia grave de grado [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [La red bajó el costo de insecticidas 68–95 % en la col de Benín — y la cobertura permanente fue la peor opción](https://doi.org/10.5281/zenodo.24284890) · 2026-11-16 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-8d25a53ce87c`
  query [es] "daño acumulado"
  > Pero la misma evidencia desmonta la intuición de que cerrar más y cerrar siempre protege más: la malla más fina, de 0,4 mm frente a 0,9 mm, no mejoró la eficacia contra las plagas y sí alteró más el microclima; [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Dolgu Barajların Sismik Performansının Değerlendirilmesi](https://openalex.org/W7240813332) · 2026-11-27 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-c8e88ab77831`
  query [en] "dam safety"
  > The fundamental frequency (f0) is a key input parameter for monotonic and seismic response assessment of embankment dams and provides critical insight into their vulnerability to earthquake-induced damage.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Iberian lead-plaque lexicon and 107 languages: replication data and programs](https://doi.org/10.5281/zenodo.24446155) · 2026-11-22 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-d6cf4e770430`
  query [es] "réplicas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Multi-parametric seismicity analysis before and during a moderate magnitude sequence in the South-Eastern Alps](https://doi.org/10.1007/s10950-026-10472-7) · 2026-11-16 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-e91205f079a8`
  query [en] "mainshock-aftershock"
  > Before the mainshock the planes produced by past tectonic phases are activated, and the seismic activity shows temporal and spatial fluctuations over the whole region.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Prevención de riesgos y responsabilidad en los procesos industriales](https://doi.org/10.53673/th.v6i4.687) · 2026-11-26 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-fb50deb0d423`
  query [es] "seguridad de presas"
  > La seguridad de quienes participan en esa red no puede depender únicamente de que cada trabajador recuerde una instrucción.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Seepage Failure Mechanism of the Shaidham Concrete-Face Random-Fill Dam During Reservoir Water Infiltration](https://doi.org/10.3390/infrastructures11120436) · 2026-11-22 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-fe3f0ccd244a`
  query [en] "dam safety"
  > The available evidence associates the damage mainly with concentrated infiltration along the right and left abutments and high hydraulic gradients through the dam body, reflecting insufficient characterization of the site geology, deficiencies in planning, engineering design and maintenance, and the [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### STR-02-BASIN-CASCADE-AGGREGATION
applies_to G-d8454b450e03 · gap OPEN · TERM_ONLY 215 more in term_only.json

- [西藏吉隆“8·26” 跨境冰岩崩泥石流灾害链卫星遥感应急响应与决策支撑 Satellite Remote Sensing-Based Emergency Response and Decision Support for the “8·26” Transboundary Ice–Rock Avalanche–Debri](https://doi.org/10.11834/jrs.20266481) · 2026-11-17 · lang VOID · SNIPPET · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · crossref · `C-597d8bc65959`
  query [zh] "灾害链"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [COMPORTAMENTO CRÍTICO COMPARATIVO DE REJEITOS: IMPLICAÇÕES PARA AVALIAÇÃO DA LIQUEFAÇÃO E SEGURANÇA DE BARRAGENS](https://doi.org/10.47094/cobramseg2026.9/47) · 2026-11-25 · lang VOID · SNIPPET · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · crossref · `C-6f0521d6ef85`
  query [pt] "segurança de barragens"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Afetin İzinde: A Multi-Hazard Disaster Risk Analysis and Decision Support Software System](https://doi.org/10.5281/zenodo.24514466) · 2026-11-24 · lang en · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route WATCH · openalex · `C-8c3d5906e6c0`
  query [en] "multi-hazard"
  > In this study, we present Afetin İzinde (On the Trail of Disaster), an integrated multi-hazard disaster risk analysis and spatial decision support software system designed to evaluate regional vulnerability and enhance pre-disaster preparedness.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Towards multi-hazard assessment: a score-based framework for screening and ranking Italian municipalities](https://doi.org/10.1080/19475705.2026.2738978) · 2026-11-17 · lang VOID · SNIPPET · term_set · PHRASE_IN_TITLE · gate PASS · route WATCH · crossref+openalex · `C-a1a227268212`
  query [en] "multi-hazard" (+1 more)
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Utilização de Automação no Monitoramento e na Segurança de Barragens: uma revisão sistemática de literatura Use of Automation in Dam Monitoring and Safety: a sy](https://doi.org/10.26848/rbgf.v19.05.p4454-4473) · 2026-11-30 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · crossref · `C-a3722d8b13be`
  query [en] "dam safety" (+1 more)
  > Este estudo apresenta uma revisão sistemática da literatura sobre o uso de tecnologias inteligentes no monitoramento e segurança de barragens, considerando publicações científicas que abordam Internet das Coisas (IoT), Inteligência Artificial (IA), aprendizado de máquina e gêmeos digitais.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Reproducibility Package for Evidence-Grounded Bayesian Networks for Urban Multi-Hazard Assessment in Tehran: From Spatial Data to Probabilistic Inference](https://doi.org/10.5281/zenodo.24570966) · 2026-11-26 · lang en · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route WATCH · openalex · `C-b7cf44f43134`
  query [en] "multi-hazard"
  > This reproducibility package accompanies the study entitled “Evidence-Grounded Bayesian Networks for Urban Multi-Hazard Assessment in Tehran: From Spatial Data to Probabilistic Inference.” The package provides the computational resources, processed datasets, aggregated expert judgments, complete conditional probability tables (CPTs), Bayesian network [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [The 26 August 2026 Cascading Disaster at the Nepal-China Border: A Transboundary Hazard Chain and Its Implications for Early Warning](https://doi.org/10.1007/s13753-026-00786-y) · 2026-11-16 · lang en · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route WATCH · crossref+openalex · `C-c86dde8bf8f2`
  query [en] "hazard chain" (+2 more)
  > On 26 August 2026, a cascading disaster was triggered at a glacier on the slopes of Langtang Lirung (7,234 m), Nepal, and evolved within minutes into a debris flow that devastated Gyirong Port in China before re-entering Nepal as a [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Multi-Criteria Decision Framework for Major Hazard Facility Siting: a Western Sydney Parklands Case Study](https://doi.org/10.30722/e25v2x31) · 2026-11-17 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route WATCH · crossref · `C-4e00dc1ca186`
  query [en] "multi-hazard"
  > Major Hazard Facility (MHF) siting is a spatial-temporal decision problem subject to environmental, demographic, and infrastructural constraints.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [IMPACTOS DAS CHUVAS EXTREMAS NA SEGURANÇA E ESTABILIDADE DE BARRAGENS: DESAFIOS E ESTRATÉGIAS DE MITIGAÇÃO](https://doi.org/10.47094/cobramseg2026.8/23) · 2026-11-27 · lang VOID · SNIPPET · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · crossref · `C-acb8e263cb0c`
  query [pt] "segurança de barragens"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Grands aménagements hydrauliques et sécurité alimentaire au Burkina Faso : les stratégies paysannes d'adaptation, cas de l'amont du barrage de Bagré.](https://doi.org/10.57054/codesria.pub.1893) · 2026-11-21 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · crossref · `C-ae789df52356`
  query [fr] "sécurité des barrages"
  > ressource en eau, ces activités "hors projet" menées dans des zones non aménagées par l'autorité de mise en valeur de Bagré ont-elles des impacts sur la sécurité alimentaire et participent-elles à l'amélioration des conditions de vie des producteurs?
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [La seguridad hídrica de la finca se dimensiona con un balance y no con una obra: en Kenia, el 83 % de las presas de arena entregó menos de 1.000 m³ de agua](https://doi.org/10.5281/zenodo.24386648) · 2026-11-20 · lang es · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · openalex · `C-f9cf5ec9a432`
  query [es] "seguridad de presas"
  > La seguridad hídrica de una finca no se compra con una obra: se dimensiona con un balance que ordena primero la demanda por uso y por mes, después la oferta que la captación realmente entrega y solo entonces el tamaño [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Barragens como fontes de degradação na bacia do rio doce](https://openalex.org/W7237314272) · 2026-11-19 · lang pt · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · openalex · `C-0c7d52e443f1`
  query [pt] "segurança de barragens"
  > Metodologia: Pesquisa bibliográfica e documental, utilizando informações de órgãos oficiais como Sistema Nacional de Informações sobre Segurança de Barragens (SNISB), Agência Nacional de Águas (ANA), IBAMA e Secretaria de Meio Ambiente de Minas Gerais (SEMAD).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Dynamique temporelle de la vulnérabilité des infrastructures pour l'évaluation des risques : proposition d'un cadre méthodologique](https://hal.science/hal-05874730v1) · 2026-11-20 · lang fr · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · hal · `C-93c64e194f5c`
  query [fr] "multi-aléas"
  > Cet indicateur est soumis à une évolution temporelle en raison de nombreux facteurs, tels que les aléas multiples, le vieillissement, la maintenance ou la fatigue des matériaux.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [AVIFAUNA DEL BOSQUE PROTECTOR GOLONDRINAS-CASCADA EL PAILÓN, UN REFUGIO DE VIDA](https://doi.org/10.18272/reo.vi12.4290) · 2026-11-19 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · crossref+openalex · `C-02a64b2301e9`
  query [es] "amenazas en cascada" (+1 more)
  > La cascada El Pailón, ubicada en el Bosque Protector Golondrinas, parroquia El Goaltal, provincia de Carchi, es un territorio prioritario para la conservación de la avifauna altoandina y los ecosistemas montanos.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [PEPR Risques - IRIMA - Projet IRICLIM : Recherche intégrée sur les risques liés au climat](https://hal.science/hal-05879403v1) · 2026-11-26 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · hal · `C-08ca41140c58`
  query [fr] "multi-aléas"
  > Le changement climatique modifie la fréquence et l’intensité des aléas météorologiques, ce qui rend nécessaire une adaptation constante des méthodes de prévention et de gestion des risques.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Arquitectura Oncológica Inmuno-Preservadora sin Quimioterapia ni Radioterapia: Integración Proteica y Celular de Amplificación de la Red TP53, Control Teloméric](https://doi.org/10.5281/zenodo.24495715) · 2026-11-24 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · openalex · `C-186e1dadf5b5`
  query [es] "rotura en cascada"
  > A nivel molecular, dosis de radiación tan bajas como 0,5 a 1,5 Gy activan la cascada ATM-p53-PUMA en linfocitos circulantes e inducen apoptosis masiva, mientras que los citotóxicos clásicos agotan las células madre hematopoyéticas y provocan linfopenia grave de grado [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [CORDAP R&D Technology Roadmap: CARIBBEAN CORAL REEF EMERGENCY RESPONSE PLAN: A regional framework for preparedness, rapid response, recovery, and adaptive manag](https://doi.org/10.25781/kaust-six4x) · 2026-11-25 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-4635d04da897`
  query [en] "emergency action plan"
  > The Caribbean Coral Reef Emergency Response Plan (Plan) is a regional, operational framework designed to help governments, marine protected area (MPA) managers, restoration practitioners, and their partners prepare for, respond to, and recover from coral reef emergencies across the Wider [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Mountain carbon budgets miss cryosphere hazard events](https://doi.org/10.3389/fenvs.2026.2008881) · 2026-11-19 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-5ae0bdd03b60`
  query [en] "cascading hazards"
  > These hazards mobilize large stores of carbon as well as rock, ice and water.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Livre blanc – Risques d’origine glaciaire et périglaciaire](https://hal.science/hal-05883088v1) · 2026-11-26 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · hal · `C-5f65976ff77e`
  query [fr] "risques en cascade"
  > Les risques d’origines glaciaire et périglaciaire (ROGP) désignent l’ensemble des phénomènes naturels potentiellement dommageables associés aux glaciers et au pergélisol, qu’ils concernent des zones englacées, récemment déglacées ou encore sous influence glaciaire.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Integrating Historical Hurricane Data for Cascading Failure Risk Assessment in Power Transmission Systems](https://doi.org/10.1061/ajrua6.rueng-2022) · 2026-11-16 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-aada45856696`
  query [en] "cascading hazards"
  > This study proposes a novel probabilistic framework for assessing cascading failure risk in transmission systems subjected to hurricane hazards.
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

### STR-03-DUAL-FUNCTION-STRUCTURES
applies_to G-24b76f98f703 · gap OPEN · TERM_ONLY 25 more in term_only.json

- [Testing and Evaluation of Existing Bridge Strengthening by Steel Truss](https://doi.org/10.71026/lsj.v2i2.71) · 2026-11-17 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY,REANALYSIS · crossref · `C-0f522013789b`
  query [en] "bridge-dam"
  > However most of bridges are old, low design loading, moreover there are damage by over loading and environment.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Using Specify in Broader Science Infrastructure](https://doi.org/10.3897/biss.10.224087) · 2026-11-30 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY,REANALYSIS · openalex · `C-32a3b5254d9b`
  query [en] "bridge-dam" (+1 more)
  > Extension via a "Bystander" Application To bridge operational gaps where Specify’s native features do not align with our specific institutional workflows, we developed a specialised "bystander" application.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [The Triple Duty Law for Mortality Accounted Infrastructure](https://doi.org/10.21203/rs.3.rs-11385385/v1) · 2026-11-20 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY,REANALYSIS · europepmc+openalex · `C-3504126d85a1`
  query [en] "bridge-dam" (+1 more)
  > A bridge that only carries traffic, a dam wall that only resists water, a government building that only shelters files, each consumes land, cement, steel, money and carbon to perform exactly one function, then decays in silence until it fails [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Image-Based Measurement of Sub-pixel Concrete Crack Widths at Long Distance without In-Image References](https://doi.org/10.5281/zenodo.24439636) · 2026-11-22 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY,REANALYSIS · openalex · `C-bcf5f447e377`
  query [en] "bridge-dam"
  > Yet conventional crack gauges are of limited accuracy and need physical access to the surface, which is costly and hazardous on bridges, dams, retaining walls and other elevated structures.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### SUB-02-DEPOSITION-DEPTH
applies_to G-051390b91902 · gap OPEN · TERM_ONLY 56 more in term_only.json

- [Land South of Leyes Lane, Kenilworth, Warwickshire](https://doi.org/10.5284/1147394) · 2026-11-16 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-259a030ff6fe`
  query [en] "historic fill"
  > These were undertaken to investigate the full depth, profile and fills, where possible, and to recover dating evidence from the fills.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Land at Round Torr, Torr Quarry Industrial Estate, East Allington, Devon: Results of an Archaeological Evaluation](https://doi.org/10.5284/1147597) · 2026-11-25 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-aa684ec1fc02`
  query [en] "historic fill"
  > The work was carried out in accordance with best practice, CIfA guidelines, and a Written Scheme of Investigation (Boyd 2024) that was drawn up in consultation with the Devon County Historic Environment Team (DCHET).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### SUB-03-PAVEMENT-AS-CRUST
applies_to G-b3eb0e121a41 · gap OPEN · TERM_ONLY 50 more in term_only.json

- [Integrated high-resolution evaluation of liquefaction potential for seismic microzonation in the 2012 Po plain earthquake area (Italy)](https://doi.org/10.1016/j.enggeo.2026.109238) · 2026-11-17 · lang VOID · SNIPPET · term_set · PHRASE_IN_TITLE · gate PASS · route ASSEMBLY · crossref+openalex · `C-02f1a18a7eb9`
  query [en] "liquefaction" (+2 more)
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [What the site investigation can and cannot support: an audit of design-stage liquefaction assessment on a Bangladeshi highway project](https://doi.org/10.21203/rs.3.rs-11390745/v1) · 2026-11-30 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route ASSEMBLY · crossref · `C-464c326467fd`
  query [en] "liquefaction"
  > Abstract Design-stage liquefaction assessments often screen fine-grained soils out on index properties before the triggering calculation is applied, but whether the site investigation collected the data such a screen requires is rarely checked.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [COMPARAÇÃO DE MÉTODOS DE INSTALAÇÃO DE PIEZÔMETROS DE CORDA VIBRANTE NO MONITORAMENTO DA POROPRESSÃO EM ESTRUTURAS GEOTÉCNICAS](https://doi.org/10.47094/cobramseg2026.8/97) · 2026-11-28 · lang VOID · SNIPPET · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route ASSEMBLY · crossref · `C-630308800386`
  query [pt] "poropressão"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [DISCUSSÃO TEÓRICA SOBRE A AVALIAÇÃO DA SUSCETIBILIDADE À LIQUEFAÇÃO DO SOLO COM BASE NA CURVA CARACTERÍSTICA SOLO-ÁGUA](https://doi.org/10.47094/cobramseg2026.10/94) · 2026-11-26 · lang VOID · SNIPPET · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route ASSEMBLY · crossref · `C-baf8109e296b`
  query [pt] "liquefação do solo"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Mitigating Liquefaction-Induced Manhole Uplift with a Surface-Installed Weight Collar: Exploratory Shaking Table Tests and Implications for Post-Earthquake Road](https://doi.org/10.21203/rs.3.rs-11763832/v1) · 2026-11-28 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route ASSEMBLY · crossref+europepmc+openalex · `C-e46cf077546f`
  query [en] "liquefaction" (+3 more)
  > The unweighted model was uplifted by 9.6–14.0 mm (8–12% of its height) after a substantial buildup of excess pore water pressure.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [SPT-CPT-VS-DPT VERİTABANLARINA DAYALI SİSMİK ZEMİN SIVILAŞMASI BAŞLANGICI VE YÜZEY BELİRTİ ŞİDDETİNİN BİRLEŞİK DEĞERLENDİRİLMESİ](https://openalex.org/W7240827214) · 2026-11-27 · lang en · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-053b924d3efa`
  query [en] "excess pore pressure"
  > Seismic soil liquefaction is defined as the loss of shear strength and stiffness resulting from the buildup of excess pore pressure during intense ground shaking.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Modelagem da dinâmica de deslizamentos: o papel do coeficiente de atrito e da mecânica dos solos na prevenção de desastres urbano](https://openalex.org/W7237320152) · 2026-11-19 · lang pt · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route ASSEMBLY · openalex · `C-ac2a7d3cba48`
  query [pt] "poropressão"
  > A coleta focou em trabalhos sobre o critério de Mohr-Coulomb, a influência da poropressão e os Métodos de Equilíbrio Limite.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Chinthaka-Gemini Theory (CGT): Milestone #113 — Deterministic Quantitative Resolution of the Fizeau Experiment (1851), Fresnel Dragging Coefficient (f = 1 - 1/n](https://doi.org/10.5281/zenodo.24322135) · 2026-11-17 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-2f0c0327acf5`
  query [en] "excess pore pressure"
  > He postulated that transparent matter condenses the aether within its atomic pores, such that the aether density inside the medium (\rho') exceeds the aether density in free space (\rho): \frac{\rho'}{\rho} = n^2 Fresnel asserted that when a medium moves with [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### SUB-04-CAPPING-PRESSURE-REDIRECT
applies_to G-ec4486dc84b7 · gap OPEN · TERM_ONLY 127 more in term_only.json

- [François Mitterrand: pensamientos, réplicas y anécdotas](https://doi.org/10.67647/estrategiaminerva.2026.11) · 2026-11-29 · lang es · ABSTRACT · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · crossref+openalex · `C-0968ad4f9a2e`
  query [es] "réplicas" (+1 more)
  > Este texto comenta una selección de pensamientos, réplicas y anécdotas de François Mitterrand, recogidos en su libro Pensées, répliques et anecdotes (1997), desde la perspectiva de la Estrategia Minerva.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Investigación teórico-práctica: dinámica sísmica y probabilidad de réplicas del terremoto de Junín del 20 de noviembre de 2026](https://doi.org/10.5281/zenodo.24410078) · 2026-11-20 · lang es · ABSTRACT · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-6de7608da14f`
  query [es] "réplicas"
  > Este artículo presenta un análisis teórico-práctico de la dinámica sísmica y la probabilidad de réplicas del terremoto de magnitud 6.7 ocurrido en Junín (Perú) el 20 de noviembre de 2026, a una profundidad de 129 km.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Secuencia sísmica de Santa María de Jesús–Palín (julio 2025): implicaciones para la tectónica activa y el campo de esfuerzos local: Santa María de Jesús–Palín s](https://openalex.org/W7240825267) · 2026-11-27 · lang es · ABSTRACT · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-7070a0e72407`
  query [es] "secuencia sísmica"
  > En la región de Santa María de Jesús, Sacatepéquez, Guatemala, a partir del 8 de julio de 2025 se registró una secuencia sísmica caracterizada por un evento premonitor de magnitud ML 4.8, seguido por un sismo principal de Mw 5.7 [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [COMPARAÇÃO DE MÉTODOS DE INSTALAÇÃO DE PIEZÔMETROS DE CORDA VIBRANTE NO MONITORAMENTO DA POROPRESSÃO EM ESTRUTURAS GEOTÉCNICAS](https://doi.org/10.47094/cobramseg2026.8/97) · 2026-11-28 · lang VOID · SNIPPET · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · crossref · `C-af756d236584`
  query [pt] "poropressão"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Coupled mechanical effects of foot arch morphology and toe box space on cumulative damage of lower-limb ligaments](https://doi.org/10.1007/s10409-026-60571-x) · 2026-11-23 · lang en · ABSTRACT · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · crossref+openalex · `C-d30feccc8f52`
  query [en] "cumulative damage" (+2 more)
  > Repetitive mechanical loading induces cumulative damage (CD) in lower-limb ligaments, potentially modulated by foot arch morphology and toe box space (TBS).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [DISCUSSÃO TEÓRICA SOBRE A AVALIAÇÃO DA SUSCETIBILIDADE À LIQUEFAÇÃO DO SOLO COM BASE NA CURVA CARACTERÍSTICA SOLO-ÁGUA](https://doi.org/10.47094/cobramseg2026.10/94) · 2026-11-26 · lang VOID · SNIPPET · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · crossref · `C-d5959fffd7ec`
  query [pt] "liquefação do solo"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Contar 20 plantas dentro de una franja no da 20 repeticiones: con las submuestras contadas como réplicas, entre el 32 % y el 40 % de los ensayos sin efecto «enc](https://doi.org/10.5281/zenodo.24580591) · 2026-11-27 · lang es · ABSTRACT · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-e57b86f4c9c5`
  query [es] "réplicas"
  > En el estudio, tratar las observaciones internas de la franja como réplicas independientes produjo falsos positivos en el 32–40 % de los ensayos nulos, frente al 5 % nominal de los análisis que respetan la unidad experimental, y añadir el [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Sintaxe dialogal, interturnos ou inter-réplicas](https://doi.org/10.26512/2447-7052.2026.v12.n1.e61597) · 2026-11-18 · lang VOID · SNIPPET · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · crossref · `C-f94bc2a9e8d5`
  query [es] "réplicas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [En Latacunga, a 2.750 m, la mezcla artesanal de fibra y cáscara de coco 3:1 rindió 26 frutos y 155,3 g por planta de 'Biloxi': la única primaria tropical de alt](https://doi.org/10.5281/zenodo.24662888) · 2026-11-29 · lang es · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-039cf70e2334`
  query [es] "réplicas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [La réplica de Unihue: a 140.000–210.000 plantas/ha, un equipo independiente cosechó 23–25 t/ha de maíz, poco más de la mitad de lo declarado por Cruz González](https://doi.org/10.5281/zenodo.24597179) · 2026-11-27 · lang es · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-44c137019191`
  query [es] "réplicas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Una hectárea no es una réplica: B. velezensis a escala comercial y el +20–25 % sin prueba de significancia](https://doi.org/10.5281/zenodo.24488398) · 2026-11-24 · lang es · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-48cc9f5ac133`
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
- [«Apliqué bien y no controló» no es un diagnóstico: las cuatro sospechas que hay que descartar antes de hablar de resistencia](https://doi.org/10.5281/zenodo.24284450) · 2026-11-16 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-059453a36676`
  query [es] "daño acumulado"
  > Por eso el juicio de eficacia se hace sobre la progresión —conteos fechados con la misma escala— y no sobre la fotografía del daño acumulado.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Modelagem da dinâmica de deslizamentos: o papel do coeficiente de atrito e da mecânica dos solos na prevenção de desastres urbano](https://openalex.org/W7237320152) · 2026-11-19 · lang pt · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-12917f8b2cd1`
  query [pt] "poropressão"
  > A coleta focou em trabalhos sobre o critério de Mohr-Coulomb, a influência da poropressão e os Métodos de Equilíbrio Limite.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [En campo abierto, los cereales responden +13,3 % en arroz, +13,2 % en trigo y +11,6 % en maíz — y lo conduce la fertilización de fondo, no el producto](https://doi.org/10.5281/zenodo.24573641) · 2026-11-27 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-1386b1903d76`
  query [es] "réplicas"
  > (2026, Field Crops Research 349, 110709), metaanálisis con bosque aleatorio sobre 253 artículos de campo abierto sin estrés inducido: medianas del modelo de +13,3 % en arroz (intervalo de predicción 5,57 a 22,9), +13,2 % en trigo (4,99 a 24,0) [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Detección de anomalías contables mediante herramientas de inteligencia artificial: una prueba piloto para la auditoría financiera[](https://doi.org/10.5281/zenodo.24576268) · 2026-11-27 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-33dfacbe5980`
  query [es] "réplicas"
  > Incluye la prueba de Benford sobre el primer dígito (con valor p por simulación Monte Carlo), 200 réplicas independientes con intervalos de confianza y un análisis de sensibilidad.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Un mismo lote de Caturra, tres perfiles: el honey lidera en polifenoles totales y pierde en cada ácido fenólico medido](https://doi.org/10.5281/zenodo.24610433) · 2026-11-27 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-372ef2577ac6`
  query [es] "réplicas"
  > Lectura íntegra de Ormaza Zapata, Alzate-Arbeláez y Rojano (2026): sobre un mismo lote de Caturra (Apía, Risaralda, 1.920 m) dividido en nueve unidades con tres réplicas por proceso, el honey encabezó los polifenoles totales (3.136,65 ± 28,18 mg EAG/100 g [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Changes in growth kinetics and anionic protein fractions of Salmonella enterica subsp. enterica serovar Enteritidis cultured in peptone water and Rappaport-Vass](https://openalex.org/W7240743822) · 2026-11-27 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-3c5840aa54d9`
  query [es] "réplicas"
  > enteritidis (ATCC 13076) fueron cultivadas en microplacas de fondo redondo durante 48 horas a 37°C y 41°C, con dos réplicas biológicas y tres réplicas técnicas, las curvas de crecimiento se ajustaron al modelo de SGompertz para identificar cambios en la [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Manejo orgánico 0,44 frente a testigo 0,29 g C kg−1 de carbono oxidable por permanganato en arroz–trigo: la magnitud de Meena et al. (2022) y su porcentaje que ](https://doi.org/10.5281/zenodo.24633590) · 2026-11-28 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-4959512309c4`
  query [es] "réplicas"
  > (2022, Agriculture 12, 1822) en el PDF abierto del editor (MDPI): ensayo iniciado en 1998 en Modipuram (Meerut), bloques al azar, cuatro réplicas, siete manejos; recomputación de porcentajes.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [El patrón gana tiempo frente al HLB en Tahití, sin curarlo: menor severidad acumulada en Flying Dragon, Davis A y Swingle (Brasil)](https://doi.org/10.5281/zenodo.24661779) · 2026-11-29 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-87ac11db571e`
  query [es] "réplicas"
  > (2014), el patrón modula la velocidad del HLB en Tahití sin curarlo: menor área bajo la curva de severidad en Flying Dragon, Davis A y Swingle en Bebedouro, con réplicas qPCR-positivas en los ocho patrones; se declara el levantamiento de [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Exactitud, precisión y propagación de error: cuánto se degrada un dato desde el sensor hasta la decisión](https://doi.org/10.5281/zenodo.24588708) · 2026-11-27 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-8d28ddc32b74`
  query [es] "réplicas"
  > **Cuarto:** el componente mayor no es la lectura, es la calibración: la pendiente aporta el 69,7 % de la varianza combinada, y su incertidumbre depende más del número de niveles de calibración que del número de réplicas (bajar los niveles [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Escalas que se repiten. Autosemejanza de la gobernanza y bienestar social en México.](https://doi.org/10.5281/zenodo.24488232) · 2026-11-24 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-a68225619b49`
  query [es] "réplicas"
  > No se incluyen las fichas municipales ni los paquetes de devolución ya generados, que se publicarán con las réplicas de los gobiernos, ni el directorio de unidades de transparencia.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [El POXC estándar registra reactividad de grupos funcionales, no labilidad biológica: la lignina dio alto y los carbohidratos no se distinguieron del cuarzo en W](https://doi.org/10.5281/zenodo.24633584) · 2026-11-28 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-c83a0d91d97c`
  query [es] "réplicas"
  > Método: lectura íntegra de Woodings y Margenot (2023, Agricultural & Environmental Letters 8, e20108) en el texto completo abierto del editor: 17 compuestos a igual masa de carbono (25 mg de C) en matriz de cuarzo, condiciones estándar del ensayo [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Reforestación y pasto restaurado guardan en 0–10 cm cerca del doble de carbono (34,83 y 31,67 g kg⁻¹) que caña, maíz y pitaya en los Cambisoles kársticos de Gua](https://doi.org/10.5281/zenodo.24631602) · 2026-11-28 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-cb53b35427e4`
  query [es] "réplicas"
  > En los Cambisoles kársticos de Pingguo, Guangxi, medidos por Cui, Zhang y Luo (2023) en marzo de 2021, el carbono orgánico de 0–10 cm fue significativamente mayor (p < 0,05) en la reforestación (34,83 g kg⁻¹) y el pastizal restaurado [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Desarrollo y Validación de un Método Analítico por Espectrofotometría UV-Vis para la Cuantificación de Paracetamol en Tabletas Comerciales](https://doi.org/10.15174/jc.2026.5415) · 2026-11-25 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-d4b9324e60b2`
  query [es] "réplicas"
  > El método presentó un intervalo de trabajo lineal de 6.0 a 20.0 µg/mL, con coeficientes de determinación R2 superiores a 0.999 en todas las réplicas.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [La mitad de marchitez donde se manejaron los picudos: 6,7 % frente a 13 % en dos parcelas de banano Prata en Minas Gerais](https://doi.org/10.5281/zenodo.24619619) · 2026-11-28 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-d6c1fd561fdd`
  query [es] "réplicas"
  > Verifica contra Heck, Alves y Mizubuti (2021) la asociación entre manejo de picudos e incidencia de marchitez por Fusarium: tras dos años en Teixeiras (Brasil), la parcela manejada cerró con 6,7 % de incidencia frente a 13 % en la [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [La rehabilitación por tala baja no superó al testigo sin podar: en el ensayo cubano la diferencia grande la puso el cultivar, no la poda](https://doi.org/10.5281/zenodo.24659895) · 2026-11-29 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-ded0b137fcc6`
  query [es] "réplicas"
  > (2011), leído a texto completo: con bloques al azar, cuatro réplicas y cinco años, la rehabilitación por tala a 0,95–1,00 m de aguacates antillanos no superó al testigo sin podar ('José Antonio': acumulado 145,6 contra 142,7 kg/árbol, sin diferencia significativa; [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [El doble estrés salino y su costo: dos fases, un umbral por cultivo y la ventana de arranque](https://doi.org/10.5281/zenodo.24575689) · 2026-11-26 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-174b24593596`
  query [es] "daño acumulado"
  > La salinidad cobra dos veces: primero como agua que la raíz no puede tomar — el efecto osmótico de la concentración total — y después como iones acumulados que queman la hoja vieja y recortan el área que fotosintetiza; las [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [La red bajó el costo de insecticidas 68–95 % en la col de Benín — y la cobertura permanente fue la peor opción](https://doi.org/10.5281/zenodo.24284890) · 2026-11-16 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-2ef3281ca67c`
  query [es] "daño acumulado"
  > Pero la misma evidencia desmonta la intuición de que cerrar más y cerrar siempre protege más: la malla más fina, de 0,4 mm frente a 0,9 mm, no mejoró la eficacia contra las plagas y sí alteró más el microclima; [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Construcción y Caracterización de un Biosensor para Analizar el Daño Promovido por Nanoplásticos Sobre la Envoltura Celular de Bacillus subtilis Construction an](https://doi.org/10.15174/jc.2026.5451) · 2026-11-26 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · crossref · `C-3c41d4ecf50f`
  query [es] "daño acumulado"
  > Distintos factores, incluyendo algunos antibióticos que interfieren con la síntesis de la pared celular en esta bacteria, activan Respuestas de Daño a las Envolturas Celulares activadas por reguladores como LiaRS.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Iberian lead-plaque lexicon and 107 languages: replication data and programs](https://doi.org/10.5281/zenodo.24446155) · 2026-11-22 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-b296d93bd471`
  query [es] "réplicas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Summary Sufficiency in Simulation-Based Inference via Mutual Information](http://arxiv.org/abs/2611.21158v1) · 2026-11-16 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · arxiv · `C-c43a3b2a387e`
  query [en] "earthquake sequence"
  > We illustrate the use of this diagnostic tool on a temporal epidemic-type aftershock sequence model by comparing learned and hand-crafted summary statistics for variable-length earthquake catalogs.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### SUB-05-AQUIFER-BREACH-COUPLING
applies_to G-018fda746a74 · gap OPEN · TERM_ONLY 0 more in term_only.json

- [Seismically Induced Enhancement of Aquitard Permeability Revealed by Groundwater Responses to Lake Seiches](https://doi.org/10.1029/2026jb035286) · 2026-11-21 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · crossref · `C-3a0a22797471`
  query [en] "aquitard breach"
  > Aquitard structural integrity is a dynamic variable vulnerable to transient seismic breaching during high‐water periods, underscoring a seasonal salinization risk that must be integrated into sustainable freshwater resource management for tectonically active basins globally.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### SUB-06-VOID-LOCATION
applies_to G-ea31e1a7f96b · gap OPEN · TERM_ONLY 4 more in term_only.json

- [Experimental Investigation of deformation evolution in cover-collapse sinkholes under groundwater drawdown: An underground excavation site in SW China Étude exp](https://doi.org/10.1007/s10040-026-03217-w) · 2026-11-18 · lang VOID · SNIPPET · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · crossref · `C-d2ef31b9642d`
  query [zh] "岩溶塌陷"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### THW-01
applies_to G-52f22a6c5c04, G-7d4aba8dbaa3, G-19b777db53ef, G-63399a8badfb, G-0ddc36630ad0, G-5331338c0fe0 · gap OPEN · TERM_ONLY 14 more in term_only.json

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
- [A rapid and robust scheme for CFOSAT SWIM nadir SWH retrieval](https://doi.org/10.1080/15481603.2026.2741445) · 2026-11-17 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-2b8dc2ecf590`
  query [en] "coastal design standard"
  > The first model targets standard open-sea waveforms, while the second is designed for coastal and sea-ice 'ocean-like' waveforms that deviate from normal patterns yet retain essential wave information.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [From Site Selection to Deployment: Technology, Infrastructure, and Policy Requirements for Offshore Wind in Türkiye](https://doi.org/10.3390/oceans7060098) · 2026-11-19 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-39999f868cd2`
  query [en] "coastal design standard"
  > The methods are standard; the missing pieces are measured site data and worked designs at the candidate sites.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [A rapid and robust scheme for CFOSAT SWIM nadir SWH retrieval](https://doi.org/10.6084/m9.figshare.35046519) · 2026-11-18 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-56bd51f0b905`
  query [en] "coastal design standard"
  > The first model targets standard open-sea waveforms, while the second is designed for coastal and sea-ice 'ocean-like' waveforms that deviate from normal patterns yet retain essential wave information.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [HCTGS v52 Brazil — Potash, Fresh Water and Power from the Sea](https://doi.org/10.5281/zenodo.24497039) · 2026-11-24 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-9dd415bd36bc`
  query [en] "sea-level rise design basis"
  > A livestock water profile is proposed as a design basis for dairy cattle, beef cattle, sheep and goats (magnesium 40–150 mg/L by species, sulfate below 100 mg/L, iron close to zero, copper supplied through species-specific mineral salt), to be set [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [HCTGS v51 — The Green Ledger](https://doi.org/10.5281/zenodo.24419594) · 2026-11-21 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-c985079b1e04`
  query [en] "coastal design standard"
  > The surplus heat of a 1.4 GWe coastal power plant (about 2.6 GW) yields 330–380 million m³ of fresh water a year, 0.47–0.55 Mt magnesia, 0.12–0.19 Mt magnesium metal as an alternative allocation, 0.24–0.27 Mt potash, 0.45–0.64 Mt gypsum, 22–24 [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### THW-02
applies_to G-1217aa4445bd, G-9f6cccdb4839, G-56bc4e1dc239, G-7972b069d88c, G-0fe44cfb219c, G-0bc3d55857e1 · gap OPEN · TERM_ONLY 87 more in term_only.json

- [Seasonal biases induced by illumination changes and shadow casting in remote sensing derived glacier flow velocities](https://doi.org/10.5194/tc-20-6767-2026) · 2026-11-20 · lang en · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-9eb5dc8ae09a`
  query [en] "subglacial hydrology"
  > Sub-annual glacier surface velocity time series are receiving increasing attention as they provide critical information on subglacial hydrology, glacier and ice-sheet instabilities, and responses to external forcing.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [An antiplane shear model for evaluating shear-margin stability (Ortholine v1.0)](https://doi.org/10.5194/gmd-19-11041-2026) · 2026-11-19 · lang en · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-e73277bfd024`
  query [en] "subglacial hydrology"
  > Numerous englacial and subglacial processes may contribute, including shear heating, fabric development, basal topography, lithology, and hydrology.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### THW-03
applies_to G-1abc63b6e2e7, G-4ca523b7b3a8, G-7b46011264a6, G-87e5f073b209, G-2e82732dacd0, G-83302b9cbd95 · gap OPEN · TERM_ONLY 87 more in term_only.json

- [Systematic biases in protein-level orphan-gene calls: annotation gaps, isoform artefacts, detection confounding and evidence-threshold selection](https://doi.org/10.21203/rs.3.rs-11830885/v1) · 2026-11-24 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route REANALYSIS · crossref+europepmc · `C-f8d116f57bf5`
  query [en] "detection threshold" (+1 more)
  > (iii) Detection-rate confounding : naive phylostratigraphic histograms conflate genuine age structure with uneven homolog detection across species and strong protein-length effects (orphan rates fall from 13.4% to 4.8% as the minimum-length threshold rises from 50 to 200 aa); length-conditioned rates [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [The Lens of Terra: Projective Geometry, Narrative Architecture, Standardized Visual Plate Atlas (Parts I–II), and Multimedia Companion](https://doi.org/10.5281/zenodo.24452596) · 2026-11-23 · lang en · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-a644d2103bc2`
  query [en] "subglacial hydrology"
  > Projective Geometry, Narrative Architecture, and Frontiers of Terra (Part I) — Formulates azimuthal equidistant projection mechanics (scale distortion functions), systems modeling, and empirical Earth-system frontiers (oceanic bathymetry, subglacial hydrology, and subsurface biosphere metrics).3.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### THW-04
applies_to G-a9f232df1636, G-1d22970a8045, G-7d162eea7485, G-bbeb37c32854, G-d3d3d26ee833, G-3e02dfec7f98 · gap OPEN · TERM_ONLY 83 more in term_only.json

- [Dataset of End-of-life electric vehicle battery volumes and reverse logistics network design for Central Java, Indonesia](https://doi.org/10.5281/zenodo.24535782) · 2026-11-25 · lang en · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route WATCH · openalex · `C-0a79df7f0f00`
  query [en] "network design"
  > # Dataset and code: End-of-life electric vehicle battery volumes and reverse logistics network design for Central Java, Indonesia **Version** 1.0 (November 2026) **Authors** A.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [HybPriCare-QJM v1.0: An Integrated Geospatial Dataset for Hybrid Primary-Care Network Design and Digital Vulnerability Analysis](https://doi.org/10.5281/zenodo.22232372) · 2026-11-25 · lang en · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route WATCH · openalex · `C-1ad242ba3b84`
  query [en] "network design"
  > It supports research on primary-care accessibility, healthcare facility location, hybrid physical-digital healthcare networks, assisted telehealth, service allocation, digital vulnerability and equity-aware planning.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Optimization and Inference for Transport Network Design and Demand Synthesis](https://doi.org/10.3384/9789181187236) · 2026-11-25 · lang VOID · SNIPPET · term_set · PHRASE_IN_TITLE · gate PASS · route WATCH · crossref+openalex · `C-2bec82ab959b`
  query [en] "network design" (+1 more)
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Optimal Network Design under Node Failures](http://arxiv.org/abs/2611.21856v1) · 2026-11-16 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route WATCH · arxiv · `C-a5b5b2875b34`
  query [en] "network design"
  > For networks with up to six nodes, restricting the design to this class results in no loss under explicit conditions.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Prior-Guided Gene Rankings for Efficient Genome-Scale Constraint-Based Metabolic Network Design Under Time Limits](https://doi.org/10.3390/metabo16120944) · 2026-11-27 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route WATCH · crossref+openalex · `C-abed38bb90d4`
  query [en] "network design" (+1 more)
  > Background: The design of genome-scale constraint-based metabolic networks (CBMs) has steadily advanced, with an increasing number of successful cases achieving growth-coupled production (GCP), in which the biosynthesis of key metabolites is linked to cell growth.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [BENCH-EXT: Environmental Evaluation of Underwater Sensor-Network Design Decisions](https://doi.org/10.5281/zenodo.24319756) · 2026-11-17 · lang en · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route WATCH · openalex · `C-da3195f47e65`
  query [en] "network design"
  > BENCH-EXT: Environmental Evaluation of Underwater Sensor-Network Design Decisions BENCH-EXT is a reproducible computational benchmarking framework for investigating the performance and ranking stability of underwater wireless sensor network (UWSN) design methods under static, held-out, and temporally varying acoustic conditions.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Optimal Network Design under Node Failures](https://doi.org/10.48550/arxiv.2611.21856) · 2026-11-16 · lang en · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route WATCH · openalex · `C-e7f822f3bb66`
  query [en] "network design"
  > For networks with up to six nodes, restricting the design to this class results in no loss under explicit conditions.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Air Service Hub Network Design for Express Delivery Operations](https://doi.org/10.1287/trsc.2025.0528) · 2026-11-27 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route WATCH · crossref+openalex · `C-ed80de9e0a96`
  query [en] "network design" (+1 more)
  > We study an air service hub network design problem that jointly optimizes hub location, service network design, and fleet (asset) management for express delivery operations.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Designing Incoherent Multispectral Diffractive Optical Networks for Satellite Image Classification](http://arxiv.org/abs/2611.30079v1) · 2026-11-23 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route WATCH · arxiv · `C-f79c906d9cbd`
  query [en] "network design"
  > Here, we introduce a computationally efficient surrogate model-guided framework for designing incoherent multispectral diffractive optical networks that directly output class probabilities onboard, eliminating the need to capture and transfer the full multispectral data cube for ground-side inference.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Chinthaka-Gemini Theory (CGT): Milestone #122 — Deterministic Quantitative Resolution of the Einstein Cross (Q2237+0305), Strong Gravitational Lensing (Einstein](https://doi.org/10.5281/zenodo.24342684) · 2026-11-18 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-2f2d9a543bfd`
  query [en] "single point of failure observations"
  > However, modern high-precision observations of strong gravitational lensing—most prominently epitomized by the Einstein Cross (Q2237+0305), full Einstein rings, and giant cluster arcs—have exposed catastrophic theoretical breakdowns in the geometric paradigm.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Filtered Geometric Compactness D: The Vanishing Boundary for Torsion Growth and the Free–Torsion Decomposition of Mixed Towers](https://doi.org/10.5281/zenodo.24616095) · 2026-11-28 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-43677db7ec37`
  query [en] "single point of failure observations"
  > The earlier volumes of this series characterised vanishing and failure onthree separate levels — finite length, integer-coefficient circle towers, tame definablefamilies — and three times registered the same open inference: that torsion in theintegral homology growing without bound with the [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Hotspot-Aware Evolutionary Cold Plate for Pouch-Cell Thermal Management: Design and Experimental Validation](http://arxiv.org/abs/2611.36821v1) · 2026-11-27 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · arxiv · `C-4689e0f632d0`
  query [en] "network design"
  > An organic network selected from the simulated design set was machined in aluminium and assembled with a commercial pouch cell.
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
- [Metamaterial Absorbers Based on Deep Learning Inverse Design and MXene Ink.](https://doi.org/10.1021/acsami.6c18010) · 2026-11-27 · lang eng · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · europepmc · `C-9a6d4966cf51`
  query [en] "network design"
  > Traditional metamaterial absorber design suffers from reliance on manual experience, lengthy optimization cycles, and high computational costs.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Developmental pharmacodynamics: drug targets, concentration-effect relationships and impact on drug safety](https://doi.org/10.3389/fphar.2026.2034516) · 2026-11-18 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-a8bc127ce4a8`
  query [en] "single point of failure observations"
  > do not establish the receptor of all children with heart failure or prove that receptor a particular in children and not a significant in its clinical endpoint et al., 2007).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Chinthaka-Gemini Theory (CGT): Milestone #128 — Deterministic Quantitative Resolution of the Big Bang Initial Singularity (t=0, V o 0, $](https://doi.org/10.5281/zenodo.24355200) · 2026-11-18 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-ac1c71acb567`
  query [en] "single point of failure observations"
  > Analytical Dimension Classical \Lambda\text{CDM} / General Relativity Chinthaka-Gemini Theory (CGT) Epistemological Approach Fragmented, ad-hoc patching per observational crisis Single unified deductive framework derived from first principles Treatment of Singularities Accepted as real physical endpoints (t=0, r=0) Rejected as unphysical division-by-zero [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Whose call is it? Fine-root shrinkage shows plants set the pace of early drought](https://doi.org/10.1093/jxb/erag564) · 2026-11-17 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-dd991aa47322`
  query [en] "single point of failure observations"
  > The point of disconnection: early-drought fine root shrinkage is driven by plant water use in Pinus radiata.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [POST-STROKE NEURAL REPAIR AND TRAUMATIC BRAIN INJURY FAMILY 10 · F091–F100 · STARLI · WHITE RAINBOW ERA Neural Regenerative Microenvironments × Nano–Quantum Bio](https://doi.org/10.5281/zenodo.24613006) · 2026-11-28 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-eeb35e274634`
  query [en] "single point of failure observations"
  > Hold out complete source groups; preserve failures, ambiguous objects, and adverse endpoints rather than censoring them to obtain a cleaner narrative.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### TRA-02-RAIL-APPROACH-EMBANKMENT
applies_to G-bd6db5a5520f · gap OPEN · TERM_ONLY 59 more in term_only.json

- [DISCUSSÃO TEÓRICA SOBRE A AVALIAÇÃO DA SUSCETIBILIDADE À LIQUEFAÇÃO DO SOLO COM BASE NA CURVA CARACTERÍSTICA SOLO-ÁGUA](https://doi.org/10.47094/cobramseg2026.10/94) · 2026-11-26 · lang VOID · SNIPPET · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route STUDY · crossref · `C-2c926417f985`
  query [pt] "liquefação do solo"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [COMPARAÇÃO DE MÉTODOS DE INSTALAÇÃO DE PIEZÔMETROS DE CORDA VIBRANTE NO MONITORAMENTO DA POROPRESSÃO EM ESTRUTURAS GEOTÉCNICAS](https://doi.org/10.47094/cobramseg2026.8/97) · 2026-11-28 · lang VOID · SNIPPET · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route STUDY · crossref · `C-974552431283`
  query [pt] "poropressão"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Modelagem da dinâmica de deslizamentos: o papel do coeficiente de atrito e da mecânica dos solos na prevenção de desastres urbano](https://openalex.org/W7237320152) · 2026-11-19 · lang pt · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route STUDY · openalex · `C-67d9c6392cc0`
  query [pt] "poropressão"
  > A coleta focou em trabalhos sobre o critério de Mohr-Coulomb, a influência da poropressão e os Métodos de Equilíbrio Limite.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### TRA-05-STAGING-RING-LOCATION
applies_to G-018eee82f71d · gap OPEN · TERM_ONLY 27 more in term_only.json

- [Application of Artificial Intelligence to the Resilience and Viability of Supply Chains / Application de l'intelligence artificielle à la résilience et à la via](https://theses.hal.science/tel-05882607v1) · 2026-11-26 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · hal · `C-04f44a059316`
  query [fr] "logistique de crise"
  > L’ensemble de ces travaux contribue à enrichir la compréhension des mécanismes par lesquels les technologies d’IA, lorsqu’elles sont conçues de manière interprétable et intégrées à des approches de simulation, peuvent renforcer la robustesse, la flexibilité et la continuité des chaînes [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Les leçons tirées des expériences de terrain sur la résilience des hôpitaux face à la pandémie de Covid-19](https://hal.science/hal-05883455v1) · 2026-11-26 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · hal · `C-518d775a15bd`
  query [fr] "logistique de crise"
  > Nous présentons ici une analyse comparative des leçons apprises par les hôpitaux et leur personnel autour de quatre thèmes communs qui ont fait l'objet d'analyses empiriques : 1) la réorganisation des infrastructures; 2) la gestion des ressources humaines;3) la prévention [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CFA_004
applies_to G-28f6e003eb20 · gap OPEN · TERM_ONLY 57 more in term_only.json

- [Project Malê: Hierarchical-Dynamic Continuity of Decision Principles in Individualized Artificial Intelligence Agents](https://doi.org/10.5281/zenodo.24266134) · 2026-11-16 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-e910f2835910`
  query [en] "agent falsifiability"
  > Experimental Protocol & Falsifiability: A preregistered experimental design that isolates verifiable evidence from multi-agent social pressure using held-out blind cases, matched control conditions, structured private pre- and post-interaction logs (R_pre and R_pos), and a multidimensional Personality Continuity Index vector (PCI_t), [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CFA_008
applies_to G-58a70af60f6b · gap OPEN · TERM_ONLY 57 more in term_only.json

- [SafeCalib: benchmarking security-critical refusal calibration in instruction-tuned language models](https://doi.org/10.1007/s43681-026-01561-x) · 2026-11-24 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-ed71771a7385`
  query [en] "LLM confidence calibration"
  > We state its scope explicitly: a refusal decision carries no confidence score, so CA-ECE is not a probability-calibration error but the fixed-weight average $$\tfrac{1}{2}(\bar{\textrm{URR}}+\bar{\textrm{ORR}})$$, whose neutral value 0.5 is shared by any policy that always refuses or never refuses.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CFA_009
applies_to G-e850fd1b7667 · gap OPEN · TERM_ONLY 55 more in term_only.json

- [Evaluating Explainability, Premise Rejection, and Confidence Calibration in LLMs for Science Q&A](https://doi.org/10.70917/ijcisim-2026-2332) · 2026-11-30 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route STUDY · crossref · `C-eda69ebd27d9`
  query [en] "LLM confidence calibration"
  > Specifically, we examine four dimensions of performance: (1) factual accuracy of answers, (2) quality and correctness of explanations, (3) ability to identify and reject misleading or false premises embedded within questions, and (4) confidence calibration, defined as the degree to [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Reasoning Effort, Web-Search Access, and Reliability of Large Language Models on Anesthesiology Board-Style Questions: A Cross-Sectional Benchmarking Study (Pre](https://doi.org/10.2196/preprints.117522) · 2026-11-21 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-b3913b585933`
  query [en] "LLM confidence calibration"
  > Because accuracy did not predict output-format adherence or high-confidence errors, medical education evaluations of LLMs should report repeatability, output-format adherence, calibration, and cost.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [NanoQA: a literature-grounded question answering benchmark for evaluating large language models in nanomaterials science](https://doi.org/10.1039/d6nr00888g) · 2026-11-23 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-f381fc50d9f1`
  query [en] "LLM confidence calibration"
  > Furthermore, confidence estimation analysis identifies the Expected Calibration Error (ECE) as a key indicator of reliability, revealing distinct calibration profiles across models.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CFA_012
applies_to G-7b6f067ce414 · gap OPEN · TERM_ONLY 54 more in term_only.json

- [BlinkThink: Training-Free Calibrated Dual-Process Routing for Discrete LLM Decisions](https://doi.org/10.5281/zenodo.24406871) · 2026-11-20 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-83aeb23aee92`
  query [en] "LLM confidence calibration"
  > 79.4%) with a 66.8% latency reduction (57.80 s to 19.16 s, 28.9% escalation) and 39.2% lower Expected Calibration Error (ECE) than CoT; (2) on Qwen3.5-4B, complete cyclic rotation (N = K = 4) neutralizes severe positional bias on MMLU (tau* [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [NanoQA: a literature-grounded question answering benchmark for evaluating large language models in nanomaterials science](https://doi.org/10.1039/d6nr00888g) · 2026-11-23 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-a1507b1f496e`
  query [en] "LLM confidence calibration"
  > Furthermore, confidence estimation analysis identifies the Expected Calibration Error (ECE) as a key indicator of reliability, revealing distinct calibration profiles across models.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Analyzing Large Language Models on Japanese Focus Particle Inference](http://arxiv.org/abs/2611.36939v1) · 2026-11-27 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-a4c5a696ca2e`
  query [en] "LLM confidence calibration"
  > Experiments on several LLMs show that the models 1) achieve high accuracy on straightforward problems, 2) demonstrate strong lexical robustness, and 3) exhibit well-calibrated prediction confidence.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [EmoRouter: Adaptive Modality Cascading for Multimodal Emotion Recognition](http://arxiv.org/abs/2611.28960v1) · 2026-11-21 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-def117db8f19`
  query [en] "LLM confidence calibration"
  > While omni-modal large language models (Omni-LLMs) demonstrate strong capability for MER by jointly processing modalities including text, audio, and vision, different modality combinations yield different prediction outcomes across utterances: acoustic and visual inputs can help recover annotated labels missed by [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CFA_017
applies_to G-bdcc6a5f7f3c · gap OPEN · TERM_ONLY 56 more in term_only.json

- [Stop Going in Circles:Loop-Triggered Routing for System 1 Decision Agents](https://doi.org/10.48550/arxiv.2611.25363) · 2026-11-19 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-57b1b0c0bde5`
  query [en] "LLM confidence calibration"
  > The rule requires neither additional training nor model-specific confidence calibration.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Stop Going in Circles:Loop-Triggered Routing for System 1 Decision Agents](http://arxiv.org/abs/2611.25363v1) · 2026-11-19 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-6898b0743c1d`
  query [en] "LLM confidence calibration"
  > The rule requires neither additional training nor model-specific confidence calibration.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CFA_020
applies_to G-5cacf775656f · gap OPEN · TERM_ONLY 48 more in term_only.json

- [Evaluating Explainability, Premise Rejection, and Confidence Calibration in LLMs for Science Q&A](https://doi.org/10.70917/ijcisim-2026-2332) · 2026-11-30 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route STUDY · crossref · `C-67b83b351df1`
  query [en] "LLM confidence calibration"
  > Specifically, we examine four dimensions of performance: (1) factual accuracy of answers, (2) quality and correctness of explanations, (3) ability to identify and reject misleading or false premises embedded within questions, and (4) confidence calibration, defined as the degree to [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Thinking Fast, Anywhere: One System-1 for the Decision Points of Any Agent Workflow](http://arxiv.org/abs/2611.23751v1) · 2026-11-18 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-031e9f767603`
  query [en] "LLM confidence calibration"
  > Autonomous LLM agents incur substantial cost and latency by invoking a large model (System-2) at every step, even when many intermediate actions choose among a small set of known candidates.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Integrating AI Coding Agents Into Scientific Research](http://arxiv.org/abs/2611.23334v1) · 2026-11-17 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-0ac277df1e21`
  query [en] "agent falsifiability"
  > New software tools have emerged that enable AI agents to quickly develop code that analyzes data and generates figures, but their mistakes can also harm a researcher's computer, require extensive resources for validation, and cause the results to be received [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Stop Going in Circles:Loop-Triggered Routing for System 1 Decision Agents](https://doi.org/10.48550/arxiv.2611.25363) · 2026-11-19 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-1d627cae90da`
  query [en] "LLM confidence calibration"
  > The rule requires neither additional training nor model-specific confidence calibration.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Integrating AI Coding Agents Into Scientific Research](https://doi.org/10.48550/arxiv.2611.23334) · 2026-11-17 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-3d41c1925a8d`
  query [en] "agent falsifiability"
  > New software tools have emerged that enable AI agents to quickly develop code that analyzes data and generates figures, but their mistakes can also harm a researcher's computer, require extensive resources for validation, and cause the results to be received [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Large Language Model Failures from Hallucination to Homogenization Are Different Facets of Miscalibration](http://arxiv.org/abs/2611.35167v1) · 2026-11-25 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-42f8095a6eb7`
  query [en] "LLM confidence calibration"
  > We argue that calibration should become a primary evaluation and optimization target for large language models (LLMs).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Stop Going in Circles:Loop-Triggered Routing for System 1 Decision Agents](http://arxiv.org/abs/2611.25363v1) · 2026-11-19 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-70f87555c0cd`
  query [en] "LLM confidence calibration"
  > The rule requires neither additional training nor model-specific confidence calibration.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [CHiLLER: Calibrated Human-in-the-Loop Short-Answer Grading with Grounded Feedback](http://arxiv.org/abs/2611.36012v1) · 2026-11-26 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-aafb813d2f89`
  query [en] "LLM confidence calibration"
  > Large Language Models (LLMs) offer promising capabilities for automated grading, but their adoption in educational assessment raises concerns about grading reliability, transparency, and student data privacy.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [From model uncertainty to appropriate reliance: A large-scale multi-model evaluation of LLM uncertainty and a simulation of its communication](https://doi.org/10.1016/j.infsof.2026.108405) · 2026-11-23 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-daaa243c9d92`
  query [en] "LLM confidence calibration"
  > Context: Large language models (LLMs) produce fluent answers even when wrong, so their benefit depends less on accuracy than on whether users can tell when to rely on them.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Confidence scores for gated automation of large language models](http://arxiv.org/abs/2611.33394v1) · 2026-11-24 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-e4b41b9f1928`
  query [en] "LLM confidence calibration"
  > However, LLMs may produce incorrect answers with high confidence, limiting their applicability in decisions that affect individuals and organizations.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CFA_031
applies_to G-07c6ff9acd73 · gap OPEN · TERM_ONLY 58 more in term_only.json

- [SAVOR: Self-aware Visual Grounding via Confidence-Calibrated Reinforcement Learning for Multimodal Hallucination Mitigation](https://doi.org/10.1007/978-981-92-8131-2_18) · 2026-11-26 · lang VOID · SNIPPET · queries_en · PHRASE_IN_TITLE · gate PASS_EXACT_TITLE · route STUDY · crossref · `C-930a80b53e42`
  query [en] "SAVOR: Self-Aware Visual Grounding via Confidence-Calibrated Reinforcement Learning for Multimodal Hallucinati"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CFA_033
applies_to G-59740570feaf · gap OPEN · TERM_ONLY 57 more in term_only.json

- [Nano-jev: Calibrated Cross-Encoder Micro-Decisions for Retrieval-Augmented Generation with Confidence Cascading](https://doi.org/10.62762/tis.2026.197904) · 2026-11-16 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-675a1e8f490a`
  query [en] "LLM confidence calibration"
  > A confidence cascade that escalates uncertain decisions to the LLM improves in-distribution groundedness (0.868 vs.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CFA_035
applies_to G-28f6e003eb20 · gap OPEN · TERM_ONLY 57 more in term_only.json

- [Project Malê: Hierarchical-Dynamic Continuity of Decision Principles in Individualized Artificial Intelligence Agents](https://doi.org/10.5281/zenodo.24266134) · 2026-11-16 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-7fdc251b0849`
  query [en] "agent falsifiability"
  > Experimental Protocol & Falsifiability: A preregistered experimental design that isolates verifiable evidence from multi-agent social pressure using held-out blind cases, matched control conditions, structured private pre- and post-interaction logs (R_pre and R_pos), and a multidimensional Personality Continuity Index vector (PCI_t), [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CFA_036
applies_to G-8fb82fbcd9b0 · gap OPEN · TERM_ONLY 55 more in term_only.json

- [EmoRouter: Adaptive Modality Cascading for Multimodal Emotion Recognition](http://arxiv.org/abs/2611.28960v1) · 2026-11-21 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-16ce250646fa`
  query [en] "LLM confidence calibration"
  > While omni-modal large language models (Omni-LLMs) demonstrate strong capability for MER by jointly processing modalities including text, audio, and vision, different modality combinations yield different prediction outcomes across utterances: acoustic and visual inputs can help recover annotated labels missed by [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Stop Going in Circles:Loop-Triggered Routing for System 1 Decision Agents](https://doi.org/10.48550/arxiv.2611.25363) · 2026-11-19 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-3108b9a6fb7c`
  query [en] "LLM confidence calibration"
  > The rule requires neither additional training nor model-specific confidence calibration.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Stop Going in Circles:Loop-Triggered Routing for System 1 Decision Agents](http://arxiv.org/abs/2611.25363v1) · 2026-11-19 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-463eb0ab91e2`
  query [en] "LLM confidence calibration"
  > The rule requires neither additional training nor model-specific confidence calibration.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CFA_046
applies_to G-8fb82fbcd9b0 · gap OPEN · TERM_ONLY 55 more in term_only.json

- [Stop Going in Circles:Loop-Triggered Routing for System 1 Decision Agents](https://doi.org/10.48550/arxiv.2611.25363) · 2026-11-19 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-1d6e1ae3bd69`
  query [en] "LLM confidence calibration"
  > The rule requires neither additional training nor model-specific confidence calibration.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Stop Going in Circles:Loop-Triggered Routing for System 1 Decision Agents](http://arxiv.org/abs/2611.25363v1) · 2026-11-19 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-a03321082503`
  query [en] "LLM confidence calibration"
  > The rule requires neither additional training nor model-specific confidence calibration.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [EmoRouter: Adaptive Modality Cascading for Multimodal Emotion Recognition](http://arxiv.org/abs/2611.28960v1) · 2026-11-21 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-e8ca295c0df2`
  query [en] "LLM confidence calibration"
  > While omni-modal large language models (Omni-LLMs) demonstrate strong capability for MER by jointly processing modalities including text, audio, and vision, different modality combinations yield different prediction outcomes across utterances: acoustic and visual inputs can help recover annotated labels missed by [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CFA_050
applies_to G-5f49f760af94 · gap OPEN · TERM_ONLY 57 more in term_only.json

- [Project Malê: Hierarchical-Dynamic Continuity of Decision Principles in Individualized Artificial Intelligence Agents](https://doi.org/10.5281/zenodo.24266134) · 2026-11-16 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-e6fca261af98`
  query [en] "agent falsifiability"
  > Experimental Protocol & Falsifiability: A preregistered experimental design that isolates verifiable evidence from multi-agent social pressure using held-out blind cases, matched control conditions, structured private pre- and post-interaction logs (R_pre and R_pos), and a multidimensional Personality Continuity Index vector (PCI_t), [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CSS_001
applies_to G-50c5d26172bc · gap OPEN · TERM_ONLY 128 more in term_only.json

- [Computational Irreducibility as an Epistemic Horizon: A Synthesis of Complexity, Statistical Physics, and Bounded Cognition in a Conjectured P != NP Universe](https://doi.org/10.5281/zenodo.24659539) · 2026-11-29 · lang en · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route STUDY · openalex · `C-be23beaa53f0`
  query [en] "statistical complexity"
  > Instead, assuming the widely held conjecture P != NP, we synthesize established results from complexity theory, statistical mechanics, mathematical logic, and cognitive science to examine what this conjecture would imply for finite, embedded observers.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Statistical Efficiency of Distributional Temporal Difference Learning and Freedman’s Inequality in Hilbert Spaces](https://doi.org/10.1287/opre.2025.1639) · 2026-11-20 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-1310ccb69602`
  query [en] "statistical complexity"
  > In the Markovian setting, we propose variance-reduced variants of NTD and CTD and show that both can achieve a sample complexity bound matching the state-of-the-art statistical results for classic policy evaluation.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Introducing the “ASCENT” EEGLAB Plugin: Aperiodic Signal Complexity Estimation for Neurophysiological Time Series](https://doi.org/10.3390/e28121301) · 2026-11-24 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-180c349e94af`
  query [en] "statistical complexity"
  > Entropy- and complexity-based measures are promising tools used to characterize neural dynamics beyond traditional linear and oscillatory analyses.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Singular Value Thresholding Algorithm Based on Variational Quantum Pre-compression](https://doi.org/10.21203/rs.3.rs-11327051/v1) · 2026-11-20 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · europepmc+openalex · `C-1c1a2100a034`
  query [en] "epsilon-machine" (+1 more)
  > Abstract Singular value thresholding (SVT) is a core subroutine in low-rank matrix recovery and quantum machine learning, but suffers from high computational complexity.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [CAUSAL MEASUREMENT OF TARIFF SHOCK TRANSMISSION ACROSS MULTINATIONAL MANUFACTURING SUPPLY NETWORKS](https://doi.org/10.5281/zenodo.24273725) · 2026-11-16 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-257da551735b`
  query [en] "causal states"
  > This study develops a causal measurement framework to examine the transmission of tariff-induced disruptions across interconnected manufacturing supply networks, emphasizing direct cost exposure, indirect supplier dependencies, production adjustments, and cross-border trade diversion.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Source Detection in Complex Networks: Observability, Identifiability, and Inference Frameworks](http://arxiv.org/abs/2611.34652v1) · 2026-11-24 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-4c04a851863a`
  query [en] "statistical complexity"
  > System-theoretic observability, statistical identifiability, and information-theoretic constraints provide complementary ways to examine what the available observations can reveal, while separating limitations of the evidence from those of estimation.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Quantum-enhanced adversarial sample detection for robust deep learning security models](https://doi.org/10.1007/s10791-026-10849-9) · 2026-11-20 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-5ce205b6b828`
  query [en] "epsilon-machine"
  > Adversarial samples remain one of the most practical threats to deep learning systems because they exploit a quiet mismatch between machine perception and human perception.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Does Time Really Pass? Temporal Ontology, Change, and Causal Order](https://doi.org/10.5281/zenodo.24523505) · 2026-11-25 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-8361ded716c8`
  query [en] "causal states"
  > Temporal Ontology, Change, and Causal Order The Philosophy Mapping and Disagreement Series — Paper 12 Author: Syed Raheel ShahzadAffiliation: The Syed GroupDOI: https://doi.org/10.5281/zenodo.24523506Version: 1.0.0Manuscript date: November 25, 2026Length: 31 pagesStatus: Independent philosophical research preprint; not externally peer reviewed.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Does the Power-Law Advantage in the Tails Outweigh the Global q-Gaussian Description?](https://doi.org/10.3390/e28111190) · 2026-11-26 · lang eng · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · europepmc · `C-ad1437b4fd14`
  query [en] "statistical complexity"
  > An alternative framework based on Tsallis nonextensive statistical mechanics allows both the central region and the tails of the distribution to be represented by a single q-Gaussian functional form.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Chaos Detection Using Artificial Neural Network-Based Copula Entropy Representations for a 6-DOF Mobile Robot.](https://doi.org/10.3390/e28111236) · 2026-11-26 · lang eng · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · europepmc · `C-da49dc3389e1`
  query [en] "statistical complexity"
  > Defining intricate movement in high-dimensional robotic systems necessitates techniques that differentiate signal anomalies, statistical interrelations, reconstruction discrepancies, and sensitivity to beginning conditions, without considering any singular metric as definitive evidence of deterministic chaos.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [CAUSAL GEOMETRIC INFERENCE](https://doi.org/10.5281/zenodo.24351129) · 2026-11-18 · lang ca · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-ffcac0fe5a31`
  query [en] "causal states"
  > The framework is organized into four successive levels: (1) structural characterization of pathway-derived directed acyclic graphs through vertical–retrolateral decomposition; (2) quantitative geometric representation through the HIGH–IN–OUT coordinates, combining a structurally weighted probabilistic HIGH coordinate with entropic IN and OUT coordinates; [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### HVD_006
applies_to G-9e32c3ae9f20 · gap OPEN · TERM_ONLY 9 more in term_only.json

- [Add-in DSE Brain: A Domain-Specific Expertise Architecture for Governing LLM Reasoning via a Graph-Guided SEPath Framework and Causal AI](https://doi.org/10.5281/zenodo.24413612) · 2026-11-21 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-f4e47ba19318`
  query [en] "causal discovery latent confounders"
  > Rather than forcing statistical estimation where observational data is unavailable, the system selectively invokes multi-paradigm Directed Acyclic Graph (DAG) causal discovery (PC, GES, and DirectLiNGAM), dual-track back-door and Double Machine Learning (DML) estimation, and triple-robustness refutation diagnostics exclusively to calibrate [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### HVD_007
applies_to G-94732d888b83 · gap OPEN · TERM_ONLY 8 more in term_only.json

- [Markov-Equivalent Conditional Independence Graphs on Path Spaces](http://arxiv.org/abs/2611.20877v1) · 2026-11-16 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-0fe8ccda26f4`
  query [en] "causal discovery latent confounders"
  > Causal discovery for continuous-time stochastic processes with latent confounding typically faces a trade-off between (i) approaches that are highly informative about the causal structure but are difficult to test statistically, and (ii) approaches that admit practical tests from data but [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Markov-Equivalent Conditional Independence Graphs on Path Spaces](https://doi.org/10.48550/arxiv.2611.20877) · 2026-11-16 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-fca6cf40b7ac`
  query [en] "causal discovery latent confounders"
  > Causal discovery for continuous-time stochastic processes with latent confounding typically faces a trade-off between (i) approaches that are highly informative about the causal structure but are difficult to test statistically, and (ii) approaches that admit practical tests from data but [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### HVD_011
applies_to G-dfc889c2cb23 · gap OPEN · TERM_ONLY 9 more in term_only.json

- [Multi-scale graph attention multi-head aggregation autoencoder for electricity theft detection](https://doi.org/10.1038/s41598-026-54290-w) · 2026-11-17 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-9ac4934313c7`
  query [en] "hidden variable detection time series"
  > Unsupervised analysis of multivariate electricity consumption time series based on machine learning has become a core technical approach for electricity theft detection.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### RVC_001
applies_to G-1154ec2f88c4 · gap OPEN · TERM_ONLY 9 more in term_only.json

- [The Good Algorithmic Regulator Theorem: Model It, Transmit It, or Leave It in the World.](https://doi.org/10.3390/e28111182) · 2026-11-26 · lang eng · ABSTRACT · queries_en · PHRASE_IN_TITLE · gate PASS_EXACT_TITLE · route STUDY · europepmc · `C-e91ee9165c82`
  query [en] "The Good Algorithmic Regulator Theorem: Model It, Transmit It, or Leave It in the World"
  > The Good Algorithmic Regulator Theorem bounds their difference in prefix Kolmogorov complexity by the information initially shared between the world and the regulator, plus a counterfactual residual, up to logarithmic coding overhead.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Цифровой паноптикум и энтропия контроля: Термодинамический, кибернетический и антропологический аудит тотального профилирования](https://doi.org/10.24108/preprints-3117062) · 2026-11-17 · lang ru · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route STUDY · openalex · `C-5e817a74ffaf`
  query [ru] "закон необходимого разнообразия"
  > Через кибернетический закон необходимого разнообразия У.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [The Dhaka Manifold: Operationalising Liquid Legitimacy through Institutional Bricolage and Sheaf-Theoretic Governance in Climate-Vulnerable Voids](https://doi.org/10.5281/zenodo.24300210) · 2026-11-18 · lang en · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route STUDY · openalex · `C-cd038889e1d9`
  query [en] "law of requisite variety"
  > This paper extends the framework by synthesising Ashby's Law of Requisite Variety, Amari's information geometry, the sheaf-theoretic tradition of Curry, Ghrist and Spivak, and Cleaver's critical institutionalism.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [BOOK XVI: THE BIOLOGICAL INTELLIGENCE ENTITY AND THE HOST PARADOX: The 65-Million-Year Cenozoic Equation, Dual Erasure Protocols, Planetary Incubator Resilience](https://doi.org/10.5281/zenodo.24406066) · 2026-11-20 · lang en · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route STUDY · openalex · `C-ef9d2b30959b`
  query [en] "law of requisite variety"
  > Demonstrates via Ashby’s Law of Requisite Variety and network modularity that intentional systemic disconnectivity renders human biological infrastructure mathematically un-exploitable as disposable host material.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [FEEDBACK LOOPS IN CYBERNETIC LAW AND SELF EVOLVING LEGISLATION FROM STATIC RULES TO LIVING LEGISLATIVE SYSTEMS](https://doi.org/10.5281/zenodo.24485364) · 2026-11-24 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-211cbd3c4b0f`
  query [en] "cybernetic regulation"
  > FEEDBACK LOOPS IN CYBERNETIC LAW AND SELF EVOLVING LEGISLATION: FROM STATIC RULES TO LIVING LEGISLATIVE SYSTEMS This groundbreaking work establishes Cybernetic Legislative Engineering as an entirely new legal science, designed to transform static legal rules into living legislative systems capable [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Beyond Materialism and Idealism: The Cybernetic Trinity of Mass, Energy, and Information](https://doi.org/10.2139/ssrn.7696439) · 2026-11-17 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · crossref · `C-f9d25e6edec9`
  query [en] "cybernetic regulation"
  > This paper translates the engineering and control-theoretic findings of the sub-quantum vacuum regulation framework into the domain of the philosophy of science and systemic ontology, proposing the paradigm of Cybernetic Neutral Monism.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### RVC_002
applies_to G-cde8c38b4cb4 · gap OPEN · TERM_ONLY 13 more in term_only.json

- [Цифровой паноптикум и энтропия контроля: Термодинамический, кибернетический и антропологический аудит тотального профилирования](https://doi.org/10.24108/preprints-3117062) · 2026-11-17 · lang ru · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route STUDY · openalex · `C-b42893c12b67`
  query [ru] "закон необходимого разнообразия"
  > Через кибернетический закон необходимого разнообразия У.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### RVC_003
applies_to G-5e19ed995efc · gap OPEN · TERM_ONLY 13 more in term_only.json

- [Цифровой паноптикум и энтропия контроля: Термодинамический, кибернетический и антропологический аудит тотального профилирования](https://doi.org/10.24108/preprints-3117062) · 2026-11-17 · lang ru · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route STUDY · openalex · `C-96144ab7e439`
  query [ru] "закон необходимого разнообразия"
  > Через кибернетический закон необходимого разнообразия У.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### RVC_004
applies_to G-4de4f1b8f688 · gap OPEN · TERM_ONLY 13 more in term_only.json

- [Цифровой паноптикум и энтропия контроля: Термодинамический, кибернетический и антропологический аудит тотального профилирования](https://doi.org/10.24108/preprints-3117062) · 2026-11-17 · lang ru · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route STUDY · openalex · `C-185ce67ca677`
  query [ru] "закон необходимого разнообразия"
  > Через кибернетический закон необходимого разнообразия У.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### RVC_005
applies_to G-08dd11ecef59 · gap OPEN · TERM_ONLY 13 more in term_only.json

- [Цифровой паноптикум и энтропия контроля: Термодинамический, кибернетический и антропологический аудит тотального профилирования](https://doi.org/10.24108/preprints-3117062) · 2026-11-17 · lang ru · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route STUDY · openalex · `C-31df2ea2c65b`
  query [ru] "закон необходимого разнообразия"
  > Через кибернетический закон необходимого разнообразия У.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### RVC_006
applies_to G-704aee5778af · gap OPEN · TERM_ONLY 10 more in term_only.json

- [BOOK XVI: THE BIOLOGICAL INTELLIGENCE ENTITY AND THE HOST PARADOX: The 65-Million-Year Cenozoic Equation, Dual Erasure Protocols, Planetary Incubator Resilience](https://doi.org/10.5281/zenodo.24406066) · 2026-11-20 · lang en · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route STUDY · openalex · `C-83c41cd01d5c`
  query [en] "law of requisite variety"
  > Demonstrates via Ashby’s Law of Requisite Variety and network modularity that intentional systemic disconnectivity renders human biological infrastructure mathematically un-exploitable as disposable host material.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [The forensic loom: weaving trust and sincerity into the corporation as complex adaptive system](https://doi.org/10.1108/k-04-2026-1060) · 2026-11-23 · lang en · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route STUDY · openalex · `C-b6cc9766b6cc`
  query [en] "law of requisite variety"
  > This claim is grounded in Ashby's Law of Requisite Variety.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Цифровой паноптикум и энтропия контроля: Термодинамический, кибернетический и антропологический аудит тотального профилирования](https://doi.org/10.24108/preprints-3117062) · 2026-11-17 · lang ru · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route STUDY · openalex · `C-f1e5a153bf82`
  query [ru] "закон необходимого разнообразия"
  > Через кибернетический закон необходимого разнообразия У.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Self-directed coaching: repositioning the client as the internalizing agent of developmental self-regulation a conceptual framework and research agenda for coac](https://doi.org/10.3389/fpsyg.2026.1976429) · 2026-11-19 · lang eng · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · europepmc · `C-91a445b39f34`
  query [en] "cybernetic regulation"
  > This paper introduces Self-Directed Coaching (SDC) as a theory-based framework that repositions the client as the principal agent of their own developmental regulation.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### GR-0001
applies_to G-6aad2a9b89cd, G-371f3d752d04 · gap OPEN · TERM_ONLY 54 more in term_only.json

- [Correction: Multimodal neuroimmune diagnostic profiling for pediatric lower urinary tract dysfunction associated with occult sacral nerve abnormalities](https://doi.org/10.3389/fimmu.2026.2065821) · 2026-11-26 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-02a98edea69b`
  query [en] "consent under pressure"
  > Pediatric lower urinary tract dysfunction (LUTD) is a clinically significant continuum of storage and voiding urinary dysfunction that can lead to urinary incontinence, frequent urinary tract infection, residual urine, bladder remodeling, psychosocial stress, and possible upper urinary tract trauma in [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Jacques de Molay and the Delegitimation of the Temple Adaptive evidentiary feedback, closure of alternatives, and collective resistance (1307–1338)](https://doi.org/10.5281/zenodo.24599225) · 2026-11-27 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-f4a43d8372d8`
  query [en] "mediation coercion"
  > At the micro level, custody, coercion, expectations of protection, religious obligations, and the feasible choices of individuals shape testimony and resistance.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### GR-0002
applies_to G-36510434df25, G-915455c2574e · gap OPEN · TERM_ONLY 8 more in term_only.json

- [Integrating multi-omics and Ayurveda for diminished ovarian reserve: a translational roadmap for precision research](https://doi.org/10.3389/fphar.2026.1930602) · 2026-11-24 · lang en · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-01e52fa74ecc`
  query [en] "One Health pain management standards"
  > Ayurveda attributes ārtavakṣaya to either a qualitative or quantitative reduction of ārtava (Reproductive component), which possesses agneya guna (fire element) and is characterized by yonivedana (vaginal pain), alpata (scanty menstruation/hypomenorrhea), and yadocitakāla adarśana (irregular menstruation/oligomenorrhea).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Accelerating discoveries in pain therapeutics through immersive postdoctoral cross-training in translational research](https://doi.org/10.3389/fmed.2026.1976433) · 2026-11-25 · lang en · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-3b4a5e715d74`
  query [en] "One Health pain management standards"
  > Trainees, mentors, and people with the lived experience of pain identified three additional Because chronic pain remains a pressing public health challenge, new approaches beyond • Orientation to core laboratory equipment and workflows (pipettes, centrifuges, biosafety cabinet, PCR set-up areas; [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Measuring the Cost of Liposomal Bupivacaine in Plastic and Reconstructive Surgery: A Scoping Review](https://doi.org/10.7759/cureus.119870) · 2026-11-18 · lang en · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-72103895b61f`
  query [en] "One Health pain management standards"
  > While it has been popularized as an opioid-sparing alternative for postoperative pain management, LB costs far more to acquire than standard bupivacaine, and its contribution to downstream costs is difficult to isolate.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [MigrAInet: a European multidisciplinary initiative to advance precision migraine medicine through artificial intelligence](https://doi.org/10.1186/s10194-026-02580-z) · 2026-11-16 · lang en · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-b09c097b2f3c`
  query [en] "One Health pain management standards"
  > Migraine remains one of the leading causes of disability worldwide and continues to represent a substantial challenge for clinicians, researchers, patients, and healthcare systems [ 1 ].
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Core principles for safe and adaptable management of necrotising otitis externa: a systematic review of published protocols](https://openalex.org/W7239585208) · 2026-11-22 · lang en · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-c749ab686f80`
  query [en] "One Health pain management standards"
  > Necrotising otitis externa (NOE) is an invasive infection arising in the external auditory canal and extending into adjacent soft tissues, the temporal bone or skull base.¹ It occurs predominantly in older people, commonly in association with diabetes mellitus or impaired [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Prevention and Management of Pain Associated With Intrauterine Device Insertion: Protocol for a Systematic Review of Clinical Practice Guidelines v1](https://doi.org/10.17504/protocols.io.54v98enozl3e/v1) · 2026-11-28 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · crossref+openalex · `C-a80afa640d41`
  query [en] "IUD insertion pain management" (+1 more)
  > The review will identify which decisions concerning pain management during IUD insertion are addressed by CPGs and which scenarios lack recommendations.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### GR-0003
applies_to G-df29b4bba053, G-a0e5feedd29f · gap OPEN · TERM_ONLY 53 more in term_only.json

- [Correction: Multimodal neuroimmune diagnostic profiling for pediatric lower urinary tract dysfunction associated with occult sacral nerve abnormalities](https://doi.org/10.3389/fimmu.2026.2065821) · 2026-11-26 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-0bf4a0524dab`
  query [en] "consent under pressure"
  > Pediatric lower urinary tract dysfunction (LUTD) is a clinically significant continuum of storage and voiding urinary dysfunction that can lead to urinary incontinence, frequent urinary tract infection, residual urine, bladder remodeling, psychosocial stress, and possible upper urinary tract trauma in [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Stress Tolerance and Future Blood Pressure in Young Adults: An Exploratory Multi-Challenge Study](https://doi.org/10.48321/d12f2b9c55) · 2026-11-25 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-6549e9fb9488`
  query [en] "consent under pressure"
  > Blood pressure (BP) trajectories established in the twenties and thirties strongly predict cardiovascular disease (CVD) decades later.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Vertebral Column Length to Abdominal Girth Ratio versus Body Mass Index as Predictors of Cephalad Spread of Intrathecal Hyperbaric Levobupivacaine: A Prospectiv](https://doi.org/10.5281/zenodo.24271403) · 2026-11-18 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-cbb8909b8d49`
  query [en] "consent under pressure"
  > In the operating room we checked consent and fasting status and applied ECG, non-invasive blood pressure and pulse oximetry monitors.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [An Experimental Comparison of Three Large Language Models in Simulated University Student Mental Health Dialogues: An Exploratory Analysis of Therapeutic and Sa](https://openalex.org/W7155657965) · 2026-11-25 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-f42ee0be240e`
  query [en] "consent under pressure"
  > Four stressor domains were used — academic pressures, social relationships, family expectations, and career and future anxieties — distributed across the personas as 8, 7, 8 and 7.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [MYSTERIOUS EASTERN CULTURE SMART WEARABLES AND VOLITIONAL TRAINING FAMILY 30 / F146–F150 SCIENTIFIC TECHNICAL NOTEBOOK / 33 × STARLI 讓古老的謎題保有詩意,讓未來的科學保有謙遜;讓每一個尚](https://doi.org/10.5281/zenodo.24326200) · 2026-11-17 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-fa54cb97eae4`
  query [en] "consent under pressure"
  > The research translates questions into explicit geometry, timing, labels, uncertainty and consent rather than translating metaphors into physical laws.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### GR-0004
applies_to G-56cd02a84cf9, G-ff42205cad60 · gap OPEN · TERM_ONLY 2 more in term_only.json

- [Prevention and Management of Pain Associated With Intrauterine Device Insertion: Protocol for a Systematic Review of Clinical Practice Guidelines v1](https://doi.org/10.17504/protocols.io.54v98enozl3e/v1) · 2026-11-28 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · crossref+openalex · `C-1b4e766a7319`
  query [en] "IUD insertion pain management" (+1 more)
  > The review will identify which decisions concerning pain management during IUD insertion are addressed by CPGs and which scenarios lack recommendations.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### GR-0005
applies_to G-2eb619e93385, G-f2c8b7897147 · gap OPEN · TERM_ONLY 52 more in term_only.json

- [DailySafe: Benchmarking Dynamic Safety Awareness in Everyday Multi-Turn Multimodal Interactions](http://arxiv.org/abs/2611.26298v2) · 2026-11-19 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-337a0f99d1d8`
  query [en] "user modeling multi-turn"
  > In practice, users pursue legitimate goals through multi-turn, multimodal interactions, where seemingly benign requests may become safety-critical when considered alongside earlier actions and visual observations.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Quantified (Self) led Human AI Alignment: OpenWiki Personal Mode Inspired Context Engineering](https://doi.org/10.17605/osf.io/8yr2k) · 2026-11-23 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-a063c33d9e44`
  query [en] "per-turn belief state"
  > Evaluation tools can already turn one person's corrections into an automatic judge, but they supply the scoring and not the test.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [DailySafe: Benchmarking Dynamic Safety Awareness in Everyday Multi-Turn Multimodal Interactions](https://doi.org/10.48550/arxiv.2611.26298) · 2026-11-19 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-a145bb970323`
  query [en] "user modeling multi-turn"
  > In practice, users pursue legitimate goals through multi-turn, multimodal interactions, where seemingly benign requests may become safety-critical when considered alongside earlier actions and visual observations.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### GR-0006
applies_to G-bb84b07b082e, G-f325af65766f · gap OPEN · TERM_ONLY 45 more in term_only.json

- [PUBLIC INSTITUTIONS, HUMAN RIGHTS & FEDERATED CITY-STATES FAMILIES 31–32 / F151–F160 / INTEGRATED SCIENTIFIC TECHNICAL NOTEBOOK INTERSTELLAR CITY-STATES, QUANTU](https://doi.org/10.5281/zenodo.24542008) · 2026-11-25 · lang en · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route STUDY · openalex · `C-0a316f080321`
  query [en] "mediation coercion"
  > F154 | Conflict Mediation and Judicial Process in Space Cities Primary endpoint: unresolved procedural violations [count].
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Age assessment in migrant children: scientific uncertainty, clinical ethics, and migration policy—the Italian perspective](https://doi.org/10.3389/fpubh.2026.1994339) · 2026-11-18 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-0a370046bfef`
  query [en] "mediator competency assessment"
  > The assessment must be conducted by appropriately trained professionals, with the involvement of a cultural mediator and using the least invasive methods possible.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [When social interaction becomes an algorithm: AI-mediated education, intercultural competence, and the risks to democratic schooling](https://doi.org/10.3389/fpsyg.2026.1906935) · 2026-11-17 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-1d7453b7618a`
  query [en] "mediator competency assessment"
  > Contemporary educational AI includes generative AI systems (i.e., large language model-based tutors and conversational agents), adaptive learning platforms, automated assessment tools, machine translation technologies, and other data-driven educational systems that operate through different technical architectures and pedagogical logics (Riordan Alfredo [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Correction: Multimodal neuroimmune diagnostic profiling for pediatric lower urinary tract dysfunction associated with occult sacral nerve abnormalities](https://doi.org/10.3389/fimmu.2026.2065821) · 2026-11-26 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-22b9896fb2b5`
  query [en] "consent under pressure"
  > Pediatric lower urinary tract dysfunction (LUTD) is a clinically significant continuum of storage and voiding urinary dysfunction that can lead to urinary incontinence, frequent urinary tract infection, residual urine, bladder remodeling, psychosocial stress, and possible upper urinary tract trauma in [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Who carries the meaning? Accountable judgement in AI-mediated language, translation and multilingual assessment](https://doi.org/10.3389/feduc.2026.1929156) · 2026-11-16 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-27b4f6ce13a3`
  query [en] "mediator competency assessment"
  > Recent work on language assessment in the age of generative AI argues that the field has been disrupted in relation to reliability, validity, fairness and practicality across classroom-based, institutional and large-scale assessment contexts (Chuang and Yan, 2025).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [MYSTERIOUS EASTERN CULTURE SMART WEARABLES AND VOLITIONAL TRAINING FAMILY 30 / F146–F150 SCIENTIFIC TECHNICAL NOTEBOOK / 33 × STARLI 讓古老的謎題保有詩意,讓未來的科學保有謙遜;讓每一個尚](https://doi.org/10.5281/zenodo.24326200) · 2026-11-17 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-3ac2466a4c19`
  query [en] "consent under pressure"
  > The research translates questions into explicit geometry, timing, labels, uncertainty and consent rather than translating metaphors into physical laws.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [An Experimental Comparison of Three Large Language Models in Simulated University Student Mental Health Dialogues: An Exploratory Analysis of Therapeutic and Sa](https://openalex.org/W7155657965) · 2026-11-25 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-3c6980850b8e`
  query [en] "consent under pressure"
  > Four stressor domains were used — academic pressures, social relationships, family expectations, and career and future anxieties — distributed across the personas as 8, 7, 8 and 7.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Vertebral Column Length to Abdominal Girth Ratio versus Body Mass Index as Predictors of Cephalad Spread of Intrathecal Hyperbaric Levobupivacaine: A Prospectiv](https://doi.org/10.5281/zenodo.24271403) · 2026-11-18 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-687f6d9c87c7`
  query [en] "consent under pressure"
  > In the operating room we checked consent and fasting status and applied ECG, non-invasive blood pressure and pulse oximetry monitors.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [STEMNIST: Spiking Tactile Extended MNIST Neuromorphic Dataset](https://doi.org/10.5281/zenodo.19469534) · 2026-11-19 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-8122600c8984`
  query [en] "consent under pressure"
  > RawCharacters.zip: 7,700 individual HDF5 files ( _ _ .h5), each storing a (240, 16, 16) uint8 raw pressure array (pressure_data) sampled at 120 Hz with metadata.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [A methodological framework for understanding the development of conflict mediation competencies among women: an explanatory sequential mixed methods study.](https://doi.org/10.3389/fpsyg.2026.1952576) · 2026-11-20 · lang eng · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · europepmc · `C-cc9a54e759ed`
  query [en] "mediator competency assessment"
  > Subsequently, interviews and focus groups were used to explore participants' experiences and the psychological, pedagogical and relational processes associated with competency development.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Platelet Indices as Important Biomarkers in Coronary Artery Disease: A Hospital Based Observational Study](https://doi.org/10.5281/zenodo.24271835) · 2026-11-16 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-d1d670f3bfc8`
  query [en] "consent under pressure"
  > Systolic blood pressure is a major modifiable risk factor for CAD, and the likelihood of CAD-related mortality increases with age.[2] Coronary angiography determines the degree of blockage, and prognosis depends on prompt diagnosis and treatment.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### GR-0007
applies_to G-27671be11f1e, G-eb84305e61d0 · gap OPEN · TERM_ONLY 53 more in term_only.json

- [The Executable Monograph: Single-File, Vector-Based Scientific Instrumentation via Standardized SVG Encapsulation](https://doi.org/10.5281/zenodo.24323672) · 2026-11-17 · lang en · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-2b0128e0749f`
  query [en] "API model drift reproducibility"
  > While powerful, this ecosystem is fragile: code written a decade ago often fails to execute today due to API deprecation, dependency drift, and the disappearance of hosting infrastructure [1], [5].
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Critical Model Lifecycle Dependency for Scientific Progress](http://arxiv.org/abs/2611.37612v1) · 2026-11-27 · lang VOID · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-7ce0e44c69ef`
  query [en] "LLM reporting checklist model version" (+1 more)
  > To this end, we propose a model-usage checklist covering each model's exact version, access platform, lifecycle status, replicability-after-retirement plan, and cost, serving as a codebook for authors and reviewers of LLM-mediated science.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [SYLVA: Self-Correcting Multi-Agent Markets over Frozen LLMs via Escrow Settlement, Step-Level Fault Isolation, and Contextual Routing](http://arxiv.org/abs/2611.28148v1) · 2026-11-19 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-7186537ab9ab`
  query [en] "silent model updates"
  > Open agent standards like the Model Context Protocol (MCP) and Agent2Agent (A2A) connect independent AI tools, yet open multi-agent markets fail under three real-world hazards: local rules shift silently outside pretraining, copycat wrappers and confident hallucinators game ratings, and uniform [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Can a Personal Agent Actually Forget? Measuring and Preventing Memory Resurrection Across Async Extraction, Source Revocation, and Multi-Device Sync](https://doi.org/10.5281/zenodo.24658971) · 2026-11-29 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-bba07d2fa912`
  query [en] "silent model updates"
  > Mechanistic ForgetBench (30,000 engine runs + 1,000 usability runs): Four reference engines (naive LWW, async chunk-upsert, local literal tombstone, client-only provenance v2) silently resurrect deleted facts or revoked sources in 73.33%–100.00% of episodes (6,000 runs per engine), whereas Piko's live [TRUNCATED]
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
applies_to G-4a594d6c20ff · gap OPEN · TERM_ONLY 90 more in term_only.json

- [Scientific Reality: A Reality-Constrained Multiscale Framework for Ontology, Causality, Emergence, Scientific Representation, and Corrigible Knowledge](https://doi.org/10.17605/osf.io/qhkd7) · 2026-11-19 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-242ee7377337`
  query [en] "Evidence and Conclusion Ontology"
  > Scientific progress therefore requires explicit separation of what exists, what is observed, what is measured, how measurements are represented as data, how models are constructed, what causal or mechanistic inferences those models permit, and how those models should change when [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [From Contingency to the Logos: An Integrated Metaphysical, Mathematical, Logical, Physical, and Theological Investigation](https://doi.org/10.5281/zenodo.24328010) · 2026-11-17 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-468157b4f2df`
  query [en] "Evidence and Conclusion Ontology"
  > Its central methodological approach consists in integrating arguments from distinct theoretical domains into a cumulative philosophical framework, while maintaining explicit distinctions between formal demonstration, empirical evidence, metaphysical inference, and theological propositions.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [2026-11-27 Consciousness and Spacetime Travel](https://doi.org/10.5281/zenodo.24583713) · 2026-11-27 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-8da08111e28d`
  query [en] "Evidence and Conclusion Ontology"
  > Note: this is an ontological hypothesis, i.e., a hypothesis about "what the world fundamentally is," not a scientifically established conclusion.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Does Time Really Pass? Temporal Ontology, Change, and Causal Order](https://doi.org/10.5281/zenodo.24523505) · 2026-11-25 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-b51c7842218e`
  query [en] "Evidence and Conclusion Ontology"
  > Temporal Ontology, Change, and Causal Order The Philosophy Mapping and Disagreement Series — Paper 12 Author: Syed Raheel ShahzadAffiliation: The Syed GroupDOI: https://doi.org/10.5281/zenodo.24523506Version: 1.0.0Manuscript date: November 25, 2026Length: 31 pagesStatus: Independent philosophical research preprint; not externally peer reviewed.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Beyond Data Freshness: When Is Real-Time Enterprise State Ready for Autonomous Decisions?](https://doi.org/10.5281/zenodo.24406333) · 2026-11-20 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-b69cb7bdb6a9`
  query [en] "Evidence and Conclusion Ontology"
  > The contribution is a falsifiable, decision-indexed synthesis for identifying when current enterprise data warrant a particular autonomous business claim, when further evidence is necessary, and when the responsible conclusion is to refrain from premature closure.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### NF5
applies_to G-ca92400684f7 · gap OPEN · TERM_ONLY 90 more in term_only.json

- [MYSTERIOUS EASTERN CULTURE AI PLATFORMS FOR QIGONG AND XIANGGONG RESEARCH FAMILY 31 / F151–F155 SCIENTIFIC TECHNICAL NOTEBOOK / 33 × STARLI 讓古老的謎題保有詩意,讓未來的科學保有謙](https://doi.org/10.5281/zenodo.24326542) · 2026-11-18 · lang en · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route STUDY · openalex · `C-53245524d972`
  query [en] "Evidence and Conclusion Ontology"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Multineuron whole-cell patch-clamp dataset of layer 5 pyramidal cell synaptic connectivity in juvenile rat somatosensory cortex.](https://doi.org/10.3389/fnins.2026.1971447) · 2026-11-28 · lang eng · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route STUDY · europepmc · `C-e14b9e7aaf5b`
  query [en] "PROV-O"
  > To make the collection queryable and artificial intelligence (AI)-ready without opening every HDF5 file, four analytical index tables are provided in Apache Parquet format-session_metadata (47 rows), acquisition_series (150,121 rows), electrode_metadata (482 rows) and stimulus_series (68,968 rows)-joined on session_id and the [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Scientific Reality: A Reality-Constrained Multiscale Framework for Ontology, Causality, Emergence, Scientific Representation, and Corrigible Knowledge](https://doi.org/10.17605/osf.io/qhkd7) · 2026-11-19 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-726911dca23f`
  query [en] "Evidence and Conclusion Ontology"
  > Scientific progress therefore requires explicit separation of what exists, what is observed, what is measured, how measurements are represented as data, how models are constructed, what causal or mechanistic inferences those models permit, and how those models should change when [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [The Causal Passage of Thought: When Do Cognitive Representations Become Material Consequences?](https://doi.org/10.5281/zenodo.24430895) · 2026-11-21 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-97a1bfb9e84d`
  query [en] "Evidence and Conclusion Ontology"
  > Three structured tables and four constructed adversarial families illustrate where matching outputs conceal different control mechanisms, where shared autonomy creates redundant causes, and where evidence adequate for an operational effect remains inadequate for a representational claim.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Institutional Liability and Evidentiary Representation: A Constructed-Case Crosswalk for Generative-AI Governance](https://doi.org/10.5281/zenodo.24487590) · 2026-11-24 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-fe6eedd565c3`
  query [en] "Evidence and Conclusion Ontology"
  > This publication presents a reproducible, constructed-case investigation into whether established operations from organizational decision theory, legal ontology, requirements engineering, workflow execution, evidentiary measurement, and causal analysis can be connected while preserving the assumptions, qualifications, and authority boundaries of each discipline.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### NF8
applies_to G-c043c4987135 · gap OPEN · TERM_ONLY 90 more in term_only.json

- [MYSTERIOUS EASTERN CULTURE AI PLATFORMS FOR QIGONG AND XIANGGONG RESEARCH FAMILY 31 / F151–F155 SCIENTIFIC TECHNICAL NOTEBOOK / 33 × STARLI 讓古老的謎題保有詩意,讓未來的科學保有謙](https://doi.org/10.5281/zenodo.24326542) · 2026-11-18 · lang en · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route STUDY · openalex · `C-54b3b241b66e`
  query [en] "Evidence and Conclusion Ontology"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [EvidenceAgentBench: rubric-scored evaluation of LLM agents on clinical evidence synthesis](http://arxiv.org/abs/2611.37125v1) · 2026-11-27 · lang VOID · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route STUDY · arxiv · `C-0ae77c266661`
  query [en] "GRADE certainty"
  > An agent searches PubMed and Europe PMC and submits a structured answer, which an LLM judge grades criterion by criterion against an item-specific rubric: direction, estimate, GRADE certainty and its wording, harms, and penalties such as unretrieved citations and overclaiming.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Quốc gia có thể kiểm chứng: Hạ tầng niềm tin quốc gia cho Việt Nam trong kỷ nguyên ACI và hậu lượng tử (Phần I: Tầm nhìn • Phần II: Đề án triển khai — Phiên bản](https://doi.org/10.5281/zenodo.24660384) · 2026-11-29 · lang vi · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route STUDY · openalex · `C-2a3230752122`
  query [en] "PROV-O"
  > Tách bạch hai rủi ro lượng tử (tính bí mật qua "harvest now, decrypt later" so với tính xác thực của hồ sơ pháp lý dài hạn như văn bằng, đất đai, hợp đồng), chứng minh PKI ≠ Hạ tầng [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [2026-11-27 Consciousness and Spacetime Travel](https://doi.org/10.5281/zenodo.24583713) · 2026-11-27 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-3313c6a9faa5`
  query [en] "Evidence and Conclusion Ontology"
  > Note: this is an ontological hypothesis, i.e., a hypothesis about "what the world fundamentally is," not a scientifically established conclusion.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Does Time Really Pass? Temporal Ontology, Change, and Causal Order](https://doi.org/10.5281/zenodo.24523505) · 2026-11-25 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-c33dccf74073`
  query [en] "Evidence and Conclusion Ontology"
  > Temporal Ontology, Change, and Causal Order The Philosophy Mapping and Disagreement Series — Paper 12 Author: Syed Raheel ShahzadAffiliation: The Syed GroupDOI: https://doi.org/10.5281/zenodo.24523506Version: 1.0.0Manuscript date: November 25, 2026Length: 31 pagesStatus: Independent philosophical research preprint; not externally peer reviewed.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

## Searched, nothing found (still OPEN)

- CAP-05-CROSS-DISCIPLINE-RESCUE-ROSTER: searched {de:UNSEARCHED-RELIABLY, en:SEARCHED_NONE_FOUND, es:UNSEARCHED-RELIABLY, fr:UNSEARCHED-RELIABLY, ja:UNSEARCHED-RELIABLY, ru:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 2 (term_only.json)
- CAP-06-STOCKPILE-FACILITY-SURVIVABILITY: searched {en:SEARCHED_NONE_FOUND, it:UNSEARCHED-RELIABLY, ja:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30
- CAP-07-GRID-COUPLING: searched {en:SEARCHED_NONE_FOUND, es:UNSEARCHED-RELIABLY, ja:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30
- CAP-08-DEBRIS-BURIAL-DENOMINATOR: searched {en:SEARCHED_NONE_FOUND, it:UNSEARCHED-RELIABLY, ja:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 1 (term_only.json)
- STR-04-UNDERGROUND-FACILITY-DYNAMICS: searched {de:UNSEARCHED-RELIABLY, en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ru:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 1 (term_only.json)
- STR-05-RETROFIT-BASELINE: searched {en:SEARCHED_NONE_FOUND, es:UNSEARCHED-RELIABLY, it:UNSEARCHED-RELIABLY, ja:UNSEARCHED-RELIABLY, tr:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 6 (term_only.json)
- SUB-01-FILL-INVENTORY: searched {de:UNSEARCHED-RELIABLY, en:SEARCHED_NONE_FOUND, es:UNSEARCHED-RELIABLY, fr:UNSEARCHED-RELIABLY, it:UNSEARCHED-RELIABLY, ja:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 58 (term_only.json)
- TRA-01-MUTUAL-ALTERNATE: searched {en:SEARCHED_NONE_FOUND, es:UNSEARCHED-RELIABLY, fr:UNSEARCHED-RELIABLY, it:UNSEARCHED-RELIABLY, ja:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 4 (term_only.json)
- TRA-03-RIVER-CHANNEL-GEOMETRY: searched {en:SEARCHED_NONE_FOUND, es:UNSEARCHED-RELIABLY, fr:UNSEARCHED-RELIABLY, it:UNSEARCHED-RELIABLY, ja:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 4 (term_only.json)
- TRA-04-RUNWAY-AND-NODE: searched {en:SEARCHED_NONE_FOUND, es:UNSEARCHED-RELIABLY, fr:UNSEARCHED-RELIABLY, it:UNSEARCHED-RELIABLY, ja:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 4 (term_only.json)
- CFA_001: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 63 (term_only.json)
- CFA_002: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 58 (term_only.json)
- CFA_003: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 58 (term_only.json)
- CFA_005: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 58 (term_only.json)
- CFA_006: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 58 (term_only.json)
- CFA_007: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 58 (term_only.json)
- CFA_010: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 58 (term_only.json)
- CFA_011: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 58 (term_only.json)
- CFA_013: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 58 (term_only.json)
- CFA_014: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 58 (term_only.json)
- CFA_015: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 58 (term_only.json)
- CFA_016: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 58 (term_only.json)
- CFA_018: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 58 (term_only.json)
- CFA_019: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 58 (term_only.json)
- CFA_021: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 58 (term_only.json)
- CFA_022: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 58 (term_only.json)
- CFA_023: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 58 (term_only.json)
- CFA_024: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 58 (term_only.json)
- CFA_025: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 58 (term_only.json)
- CFA_026: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 58 (term_only.json)
- CFA_027: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 58 (term_only.json)
- CFA_028: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 58 (term_only.json)
- CFA_029: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 58 (term_only.json)
- CFA_030: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 58 (term_only.json)
- CFA_032: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 58 (term_only.json)
- CFA_034: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 58 (term_only.json)
- CFA_037: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 58 (term_only.json)
- CFA_038: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 58 (term_only.json)
- CFA_039: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 58 (term_only.json)
- CFA_040: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 58 (term_only.json)
- CFA_041: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 58 (term_only.json)
- CFA_042: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 58 (term_only.json)
- CFA_043: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 63 (term_only.json)
- CFA_044: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 58 (term_only.json)
- CFA_045: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 58 (term_only.json)
- CFA_047: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 58 (term_only.json)
- CFA_048: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 58 (term_only.json)
- CFA_049: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 58 (term_only.json)
- CFA_051: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 58 (term_only.json)
- CFA_052: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 58 (term_only.json)
- CFA_053: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 58 (term_only.json)
- CFA_054: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 58 (term_only.json)
- HVD_001: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ru:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 10 (term_only.json)
- HVD_002: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ru:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 10 (term_only.json)
- HVD_003: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ru:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 10 (term_only.json)
- HVD_004: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ru:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 10 (term_only.json)
- HVD_005: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ru:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 10 (term_only.json)
- HVD_008: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ru:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 10 (term_only.json)
- HVD_009: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ru:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 10 (term_only.json)
- HVD_010: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ru:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 10 (term_only.json)
- NF1: searched {en:SEARCHED_NONE_FOUND}, window 2026-11-16…2026-11-30 · TERM_ONLY 95 (term_only.json)
- NF2: searched {en:SEARCHED_NONE_FOUND}, window 2026-11-16…2026-11-30 · TERM_ONLY 95 (term_only.json)
- NF3: searched {en:SEARCHED_NONE_FOUND}, window 2026-11-16…2026-11-30 · TERM_ONLY 95 (term_only.json)
- NF6: searched {en:SEARCHED_NONE_FOUND}, window 2026-11-16…2026-11-30
- NF7: searched {en:SEARCHED_NONE_FOUND}, window 2026-11-16…2026-11-30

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
