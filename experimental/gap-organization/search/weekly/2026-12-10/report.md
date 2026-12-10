# Gap search 2026-11-26 … 2026-12-10 (PROPOSED, unreviewed)

Every row is a CANDIDATE: lexical match on title + abstract, read depth SNIPPET/ABSTRACT,
so CANDIDATE is the ceiling. Order within a gap (declared sort key, not relevance): basis
queries_en before term_set, then match strength PHRASE_IN_TITLE > ALL_IN_TITLE >
PHRASE_IN_ABSTRACT > ALL_IN_TITLE_PLUS_ABSTRACT. Audit decides FILLED / PARTIAL / reject (with reason) in
`search/audit.jsonl`; this file is never edited by the loop. A gap with nothing found is
still OPEN: "searched {langs, venues, date}", never "no evidence exists".

```
records 120 · jobs 1768 · saved 1768 · NOT_RUN 0 · returned 15651 · matched 1730 · candidates 369 on 60 records · TERM_ONLY 5508 (term_only.json)
removed {"NO_MATCH": 13770, "NO_TITLE": 140, "OUT_OF_WINDOW": 11, "SEEN_IN_EARLIER_RUN": 62}
language states {"CANDIDATES": 87, "SEARCHED_NONE_FOUND": 71, "UNSEARCHED-RELIABLY": 413}
OpenAlex RUN
```

## Candidates per gap

### CAP-01-STAGING-AS-PRODUCTION
applies_to G-f3813f56b2af · gap OPEN · TERM_ONLY 43 more in term_only.json

- [Technical Design Blueprint: Modular 96V Sodium-Ion Monoblock Battery](https://doi.org/10.5281/zenodo.24620257) · 2026-11-28 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-9578f1e333ec`
  query [en] "surge manufacturing"
  > Each of the six principal rows incorporates a dedicated supercapacitor bank designed to provide immediate surge-current availability, reduce voltage sag, improve startup performance and stabilize power delivery during rapidly changing load conditions.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CAP-02-CAPABILITY-ON-RAMP
applies_to G-c343a45ae60c · gap OPEN · TERM_ONLY 36 more in term_only.json

- [Managing loss-averse supplier defaults in production capacity reserves for emergency supplies via government penalty](https://doi.org/10.1051/ro/2026127) · 2026-12-03 · lang en · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route WATCH · crossref+openalex · `C-532ef1e13188`
  query [en] "emergency production capacity" (+1 more)
  > Production capacity reserves for emergency supplies under public-private framework agreements (PPFAs) are critical to enhancing emergency response capacity.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Provisional Empirical Tests of the Criticality Hypothesis of International Politics: Multi-Scale Evidence, Statistical Falsification, Topological Diagnostics, a](https://doi.org/10.17613/3jfqm-b9c78) · 2026-11-30 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-03c06c379147`
  query [en] "disaster support agreements"
  > The preliminary evidence does not support universal or permanent scale-free criticality: three tests favor non-critical nulls (alignment jump magnitudes, trade corridor degrees, and conflict episode durations), two remain indeterminate, five display intermittent or finite-scale truncated behavior, and only two cascade [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Editorial: Italian cities in transition: a critical assessment of socio-ecological change](https://doi.org/10.3389/fsoc.2026.2051240) · 2026-11-26 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-4c1afc3bd114`
  query [en] "disaster support agreements"
  > According to the European Environment Agencyfoot_1 , Italy currently ranks second in Europe for economic losses caused by climate-related disasters, amounting to over €145 billion between 1980 and 2025.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Boundary ChildGuard Omega v6.0 — Universal Child Protection Meta-Q Superarchitecture: Recursive Safeguarding, Digital Safety, Emergency Response, Protection Cor](https://doi.org/10.5281/zenodo.24566871) · 2026-11-26 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-928f75cac807`
  query [en] "emergency production capacity"
  > Boundary ChildGuard Omega v6.0 presents a unified, recursive, cross-domain child-protection, safeguarding, emergency response, institutional accountability and recoverability-constrained governance architecture within the Continuity Science and Recoverability-Constrained Systems corpus developed by Noelia Sofía Sánchez.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Civil Liability for Climate-Induced Damage in Pakistan: Legal Barriers and Reform Pathways for Protecting Marginalised Communities](https://doi.org/10.63544/ijss.v5i6.351) · 2026-12-04 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-976065330f20`
  query [en] "disaster support agreements"
  > Supporting women’s land rights and strengthening their economic role to improve recovery, rebuilding, and long-term development after disasters in Pakistan.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Technical Design Blueprint: Modular 96V Sodium-Ion Monoblock Battery](https://doi.org/10.5281/zenodo.24620257) · 2026-11-28 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-bfd3d521e350`
  query [en] "surge manufacturing"
  > Each of the six principal rows incorporates a dedicated supercapacitor bank designed to provide immediate surge-current availability, reduce voltage sag, improve startup performance and stabilize power delivery during rapidly changing load conditions.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [A INDÚSTRIA QUÍMICA E A GESTÃO AMBIENTAL](https://doi.org/10.5281/zenodo.24985905) · 2026-12-08 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-f56c9878dcbb`
  query [en] "disaster support agreements"
  > The subsequent globalization of Responsible Care, supported by commitments adopted at corporate headquarters and reinforced by the Global Charter issued by the International Council of Chemical Associations (ICCA) in 2006, demonstrated that the gap was temporary.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Geopolitical Risk and Corporate Capital Structure: Evidence from China's A-Share Market](https://doi.org/10.54254/2754-1169/2026.bh39879) · 2026-12-08 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-fe6be0a8b36b`
  query [en] "surge manufacturing"
  > Amid escalating global uncertainty, geopolitical risk (GPR) has surged, rendering its influence on corporate financing decisions more pronounced and consequential.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CAP-03-GRADUATED-FABRICATION-RESPONSE
applies_to G-890b01039c33 · gap OPEN · TERM_ONLY 38 more in term_only.json

- [Civil Liability for Climate-Induced Damage in Pakistan: Legal Barriers and Reform Pathways for Protecting Marginalised Communities](https://doi.org/10.63544/ijss.v5i6.351) · 2026-12-04 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-6c30dd701e5b`
  query [en] "disaster support agreements"
  > Supporting women’s land rights and strengthening their economic role to improve recovery, rebuilding, and long-term development after disasters in Pakistan.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Editorial: Italian cities in transition: a critical assessment of socio-ecological change](https://doi.org/10.3389/fsoc.2026.2051240) · 2026-11-26 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-7c3bef405036`
  query [en] "disaster support agreements"
  > According to the European Environment Agencyfoot_1 , Italy currently ranks second in Europe for economic losses caused by climate-related disasters, amounting to over €145 billion between 1980 and 2025.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Crowd Dynamics and Individual Criminal Attribution: Causation, Foreseeability, and the Limits of Liability in Mass-casualty Events](https://doi.org/10.6084/m9.figshare.35221375) · 2026-12-04 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-a3842026620e`
  query [en] "emergency production capacity"
  > Fatal outcomes may emerge from the interaction of pedestrian density, constrained space, counterflows, organizational decisions, inadequate emergency responses, and failures of communication.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Explainable Machine Learning for Hypertension Status Classification Using NHANES: Performance and Cross-Model SHAP Analysis](https://doi.org/10.18860/cauchy.v11i2.45787) · 2026-11-30 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-d18ca5388e6c`
  query [en] "disaster support agreements"
  > Its health burden is relevant to public-health risk management and broader disaster-risk contexts, supporting Sustainable Development Goal 3 (SDG 3), particularly Target 3.4 on reducing premature mortality from noncommunicable diseases.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Boundary ChildGuard Omega v6.0 — Universal Child Protection Meta-Q Superarchitecture: Recursive Safeguarding, Digital Safety, Emergency Response, Protection Cor](https://doi.org/10.5281/zenodo.24566871) · 2026-11-26 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-e080ffabb0c4`
  query [en] "emergency production capacity"
  > Boundary ChildGuard Omega v6.0 presents a unified, recursive, cross-domain child-protection, safeguarding, emergency response, institutional accountability and recoverability-constrained governance architecture within the Continuity Science and Recoverability-Constrained Systems corpus developed by Noelia Sofía Sánchez.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Technical Design Blueprint: Modular 96V Sodium-Ion Monoblock Battery](https://doi.org/10.5281/zenodo.24620257) · 2026-11-28 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-e7d8d3126665`
  query [en] "surge manufacturing"
  > Each of the six principal rows incorporates a dedicated supercapacitor bank designed to provide immediate surge-current availability, reduce voltage sag, improve startup performance and stabilize power delivery during rapidly changing load conditions.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CAP-04-RESPONDER-SCENARIO-MISMATCH
applies_to G-7b27f6d79b75 · gap OPEN · TERM_ONLY 20 more in term_only.json

- [Prioritizing Satellite Technology Investment for Low-Carbon and Resource-Efficient Humanitarian Logistics Using Fuzzy Multi-Criteria Decision Analysis](https://doi.org/10.56578/jgelcd050205) · 2026-12-04 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route REANALYSIS · crossref · `C-03b82c300e10`
  query [en] "humanitarian logistics"
  > Satellite services keep relief logistics running in these conditions, but budgets rarely allow remote sensing, navigation, communication and tracking to be expanded together.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [T-BIRRD: Transforming the Future of Military and Humanitarian Logistics](https://doi.org/10.1353/jfq.2025.a1003045) · 2026-12-07 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route REANALYSIS · crossref · `C-2e75cce3ff71`
  query [en] "humanitarian logistics"
  > Abstract: Terrestrial Based Inserted Rocket Resource Delivery (T-BIRRD), Also Known as “Rocket Cargo” or “Point to Point Delivery”, represents a significant leap in the field of logistics, leveraging the capabilities of large commercial rockets to enhance the responsiveness and effectiveness [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [CUSTOMS AND LOGISTICS SUPPORT FOR THE DELIVERY OF HUMANITARIAN AID AND EXPORT CARGO WITHIN THE EAEU](https://doi.org/10.36871/ek.up.p.r.2026.09.12.018) · 2026-12-05 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route REANALYSIS · crossref · `C-b55f2b2456c9`
  query [en] "humanitarian logistics"
  > The article examines the features of customs and logistics support for two different flows within the Eurasian Economic Union: humanitarian aid and commercial exports.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Allocation under scarce capacity: Equity-aware routing for urban food rescue in New York city](https://doi.org/10.7490/f1000research.1120719.1) · 2026-11-28 · lang en · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-0587f56c005b`
  query [en] "humanitarian logistics"
  > The proposed framework makes distributional tradeoffs explicit and offers a decision-support tool for resource-constrained humanitarian logistics.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [IVU-M DEMATEL-TOPSIS: ferramenta para o Índice de Vulnerabilidade Urbana Microterritorial / tool for the Micro-territorial Urban Vulnerability Index](https://doi.org/10.5281/zenodo.24750460) · 2026-12-02 · lang pt · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-8e1d132b14dd`
  query [en] "humanitarian logistics" (+1 more)
  > Desenvolvida a partir da dissertação de mestrado de Priscila Duarte Sartor Martins no Programa de Pós-Graduação em Engenharia Urbana (PEU) da Universidade Estadual de Maringá, no âmbito do grupo de pesquisa GLHUD – Gestão da Logística Humanitária, Urbana e de [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [VESTIMENTA DE RESPOSTA IMEDIATA PARA CRISES HUMANITÁRIAS](https://openalex.org/W7248917793) · 2026-12-07 · lang pt · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-9e1cceac8497`
  query [pt] "logística humanitária"
  > Os resultados preliminares demonstraram potencial de aplicação da vestimenta como ferramenta de primeiro auxílio em contextos de logística humanitária, apresentando eficiência térmica e relativa praticidade de uso.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Una media potenza pragmatica? La diplomazia economica italiana nel Mediterraneo allargato (1990–2025).](https://openalex.org/W7247491490) · 2026-12-10 · lang it · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-9a5a75d22cf7`
  query [en] "humanitarian logistics"
  > The main sources include the Italian Ministry of Foreign Affairs and International Cooperation’s ATRIO database of international agreements, ISTAT and UN Comtrade trade statistics, Bank of Italy data on foreign direct investment, OpenAID data on development cooperation, Eurostat logistics indicators, [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [WFSA Anesthesia Disaster Preparedness Field Manual](https://doi.org/10.5281/zenodo.24664662) · 2026-11-29 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-d04d0d23e1cc`
  query [en] "humanitarian logistics"
  > McIsaac, MD, MS, MBA, CPE, FASA, and colleagues, is a comprehensive international educational resource designed to prepare anesthesiologists, perioperative physicians, healthcare professionals, hospital leaders, and humanitarian medical responders for disasters and public health emergencies.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [L’incendie de l’usine Lubrizol et des entrepôts Normandie-Logistique](https://doi.org/10.3917/admi.291.0045) · 2026-12-08 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · crossref · `C-f591bc56df87`
  query [fr] "logistique de crise"
  > À cet égard, l’incendie de l’usine Lubrizol et des entrepôts Normandie-Logistique survenu à Rouen en 2019 constitue un exemple remarquable de ce rapport singulier de la population au risque technologique et plus largement à la culture du risque.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### SCR-01-TERRAIN-IMPOUNDMENT-SCREEN
applies_to G-8d6af07ac3a2 · gap OPEN · TERM_ONLY 38 more in term_only.json

- [Study on Stability of Hushantan Landslide Under Fluctuation of Reservoir Water Level](https://doi.org/10.3233/atde261614) · 2026-11-30 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY,WATCH · openalex · `C-5684cc1964bc`
  query [en] "slope above reservoir"
  > The Hushantan landslide is located in the Yalong River valley above a hydropower station.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### SCR-02-HAZARD-CLASS-CURRENCY
applies_to G-7d62d5686c51 · gap OPEN · TERM_ONLY 85 more in term_only.json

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
- [Seysmik xavfsizlik va gidrotexnika inshootlarining barqarorligi Seismic safety and stability of hydraulic engineering structures Сейсмическая безопасность и уст](https://doi.org/10.65322/ce.4m32025.02) · 2026-12-03 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · crossref · `C-8ad704782907`
  query [ru] "безопасность гидротехнических сооружений"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [INTEGRATED HYDROLOGICAL – HYDRAULIC MODELING FOR DAM BREAK FLOOD HAZARD ASSESSMENT USING SATELLITE RAINFALL DATA: A CASE STUDY OF MENINTING DAM](https://doi.org/10.21163/gt_2027.221.18) · 2026-12-03 · lang en · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route LOOKUP · openalex · `C-367b8d575f74`
  query [en] "dam safety" (+1 more)
  > An Emergency Action Plan (EAP) for dam failure is an essential component of reservoir safety management, providing clear operational procedures for responding to emergency conditions.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [PROHÍDRICO: APOIO DA FADEX À SECRETARIA DE ESTADO DO MEIO AMBIENTE E RECURSOS HÍDRICOS DO PIAUÍ NO TERCEIRO CICLO DO PROGESTÃO (2024-2025)](https://doi.org/10.70773/revistatopicos/796072314) · 2026-12-03 · lang pt · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · openalex · `C-5a3429cb51fb`
  query [pt] "segurança de barragens"
  > No estudo de caso único, qualitativo e descritivo, a análise documental abrangeu os dados oficiais do projeto, a legislação federal de recursos hídricos e de segurança de barragens e documentos da Agência Nacional de Águas e Saneamento Básico, e a [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Stockage d’eau potable et protection contre les crues par les barrages de Saint-Etienne Métropole : des enjeux d’hier et de demain](https://doi.org/10.24346/cfbr_colloque_2026_t1_01) · 2026-12-01 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · openalex · `C-0069decde810`
  query [fr] "sécurité des barrages"
  > En réponse à ces enjeux contradictoires, les communes qui constituent la Métropole de Saint-Étienne se sont dotées d'un patrimoine exceptionnel de douze barrages, construits sur plus d’un siècle et répondant initialement à des vocations multiples : alimentation en eau potable, [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Déterminants de l’Adoption de l’Autodépistage du VIH et de l’Orientation Vers les Soins Chez les Populations Clés à Yaoundé](https://doi.org/10.67260/achs.v1i4.8235) · 2026-12-07 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · openalex · `C-0784b8f264df`
  query [fr] "rupture en cascade"
  > L’auto-dépistage du VIH (ADVIH) élargit l’accès au dépistage des populations clés, mais les déterminants de sa non-adoption et des ruptures de la cascade de soins restent peu documentés au Cameroun.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Rôle des barrages vis-à-vis des sécheresses : réflexions le long d’un méridien Nord-Sud, du Royaume-Uni au Maroc, en passant par la France et l’Espagne](https://doi.org/10.24346/cfbr_colloque_2026_t1_09) · 2026-12-01 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · openalex · `C-0af3365c7d5d`
  query [fr] "sécurité des barrages"
  > Aujourd'hui, l'enjeu est de maintenir en service et en sécurité plus de 1 200 grands barrages espagnols.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Un système résilient et à faible impact environnemental pour la réalisation de nouveaux aménagements](https://doi.org/10.24346/cfbr_colloque_2026_p_12) · 2026-12-01 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · openalex · `C-13576ee71344`
  query [fr] "sécurité des barrages"
  > Les exigences primordiales de ces infrastructures sont la sécurité et la durabilité.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [The Kagbeni flood event (August 13, 2023), Mustang District (Nepal): Triggers, sediment cascades, aggravating infrastructures and disaster risk management](https://hal.science/hal-05897773v1) · 2026-12-07 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · hal · `C-1e5d37b07b1a`
  query [fr] "rupture en cascade"
  > Vu le contexte géomorphologique, nous avons considéré que cette inondation fut déclenchée par la rupture d’un lac de barrage formé par un glissement, dont l'existence et le site furent confirmés en amont par l'analyse des séries temporelles de cohérence d’images [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Eau et Civilisation au Maroc : Entre tradition et modernité - La gestion sociale de l’eau et la politique des barrages comme exemple](https://doi.org/10.24346/cfbr_colloque_2026_p_07) · 2026-12-01 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · openalex · `C-2dabc3fd5461`
  query [fr] "sécurité des barrages"
  > Aujourd’hui, la communauté internationale se mobilise à travers l’approche actuelle multidimensionnelle, et la coopération environnementale internationale, pour repenser les difficultés environnementales et la transition écologique, la politique des barrages, plus la question hydraulique, comme un enjeu de sécurité locale, régionale, [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [MONITORAMENTO DA RECUPERAÇÃO AMBIENTAL DO RIO PARAOPEBA PÓS-DESASTRE DA BARRAGEM DE REJEITOS B-I NA MINA DO CÓRREGO DO FEIJÃO](https://doi.org/10.70773/revistatopicos/796272019) · 2026-12-03 · lang pt · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · openalex · `C-38a14a01b2ca`
  query [pt] "segurança de barragens"
  > Diante do cenário analisado, a concretização das metas de sustentabilidade propostas no Plano Nacional de Mineração 2030 mostra-se desafiadora, e os desastres ambientais ressaltam a necessidade de maior atenção à segurança e ao licenciamento ambiental das barragens.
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
- [Enjeux de la gestion de la retenue du barrage de Vinca (66) multifonctions, face aux défis futurs](https://doi.org/10.24346/cfbr_colloque_2026_t1_10) · 2026-12-01 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · openalex · `C-87aeab4a60a6`
  query [fr] "sécurité des barrages"
  > Dans un contexte méditerranéen marqué par l’alternance entre sécheresse sévères et crues intenses, cette double fonction place l’ouvrage au cœur des arbitrages entre sécurité des biens et des personnes, satisfaction des usages, préservation des milieux aquatiques et acceptabilité territoriale.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Quadrilátero Ferrífero - Aquífero de Minas Gerais: mineração e (in)segurança hídrica](https://doi.org/10.5281/zenodo.24959222) · 2026-12-07 · lang pt · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · openalex · `C-893aab7f3758`
  query [pt] "segurança de barragens"
  > O livro apresenta uma abordagem didático-científica sobre as singularidades geológicas, hidrogeológicas, ecológicas e territoriais do Quadrilátero Ferrífero-Aquífero de Minas Gerais (QFA-MG), destacando sua importância estratégica para a segurança hídrica e os riscos, impactos e danos associados à mineração.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Réhumaniser l'adolescent antisocial placé : une clinique de la musicothérapie entre destructivité et affect, du chaos à l'écho](https://hal.science/hal-05895272v1) · 2026-12-04 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · hal · `C-9c3051584db6`
  query [fr] "rupture en cascade"
  > Cet article s'enracine dans une pratique clinique auprès d'adolescents placés au sein d'un dispositif à la croisée de la protection de l'enfance et des troubles psychiatriques graves : ces jeunes, que les institutions qualifient de « cas complexes », et [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Sécurité hydrique et territoires au Maroc : quelle planification face au stress hydrique ?](https://doi.org/10.71420/ijref.v3i11-2.469) · 2026-12-02 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · openalex · `C-a8fa6f7617cd`
  query [fr] "sécurité des barrages"
  > Six années hydrologiques consécutives de sécheresse, de 2018-2019 à 2023-2024, ont rendu le stress hydrique visible et placé la sécurité hydrique au rang de priorité nationale.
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
applies_to G-d20d753eddc2 · gap OPEN · TERM_ONLY 92 more in term_only.json

- [WEAP МОДЕЛИ ЗАИЛЕНИЯ ВОДОХРАНИЛИЩ: НА ПРИМЕРЕ ТУЯМУЮНСКОГО ГИДРОУЗЛА](https://doi.org/10.5281/zenodo.24694790) · 2026-11-30 · lang ru · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP,REANALYSIS · openalex · `C-c6383af6d755`
  query [ru] "заиление водохранилищ"
  > В статье рассматриваются режимы работы водохранилищ Туямуюнского гидроузла на основе WEAP моделирования при различных сценариях, как заиление чаши Руслового водохранилища, сокращение притока в гидроузел.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Rapid Delta Growth and Tsunami Disturbance in Lituya Bay, Alaska](https://doi.org/10.1029/2025jf008927) · 2026-11-30 · lang en · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route LOOKUP,REANALYSIS · openalex · `C-4be01ebc3962`
  query [en] "bathymetric survey"
  > Based on repeated bathymetric surveys, mean sedimentation rates declined in northern Lituya Bay in the past ∼100 years from 9.9 0.3 10 6 m 3 yr −1 (1926–1959) to 7.7 0.2 10 6 m 3 yr −1 (1959–2023).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Dredging an eroding catchment: sediment sources, refill time and restoration priorities for Rasebala (Skanska) Dam, a drought-stressed town water supply in Leso](https://doi.org/10.5281/zenodo.24930013) · 2026-12-07 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route LOOKUP,REANALYSIS · openalex · `C-034024a4cce9`
  query [en] "reservoir sedimentation"
  > This package contains the scripts, gully sample and derived tables for a study of sedimentation in Rasebala (Skanska) Dam.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Macrophyte detection with bathymetric LiDAR dataset](https://doi.org/10.48436/gkrc1-fbq22) · 2026-11-30 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route LOOKUP,REANALYSIS · openalex · `C-2b0b3d3d0e9c`
  query [en] "bathymetric survey"
  > This also holds for the emerging field of submerged vegetation detection, surveyed by bathymetric LiDAR.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Spatio-temporal evolution, driving mechanisms and multi-scenario simulation of terrestrial carbon storage in the southern Greater Khingan Mountains: A case stud](https://doi.org/10.1371/journal.pone.0363355) · 2026-12-01 · lang eng · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route LOOKUP,REANALYSIS · europepmc · `C-2b65b444b6f5`
  query [en] "storage loss"
  > An integrated analytical framework consisting of the InVEST carbon storage model, PLUS land-use dynamic simulation model and interpretable XGBoost-SHAP machine learning approach was constructed to systematically explore spatiotemporal differentiation characteristics of terrestrial ecosystem carbon storage and quantify the carbon budget [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Assessing Reservoir Sustainability in Data-Scarce Tropical Regions: A Remote Sensing-Based Indicators Approach](https://doi.org/10.13189/eer.2026.140607) · 2026-12-01 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route LOOKUP,REANALYSIS · openalex · `C-4e7f4b929f4a`
  query [en] "reservoir sedimentation"
  > Although rainfall and reservoir volume showed a strong correlation, efficiency declined under sedimentation pressure.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Dredging an eroding catchment: sediment sources, refill time and restoration priorities for Rasebala (Skanska) Dam, a drought-stressed town water supply in Leso](https://doi.org/10.21203/rs.3.rs-12015130/v1) · 2026-12-09 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route LOOKUP,REANALYSIS · europepmc · `C-cd44dbf9b687`
  query [en] "storage loss"
  > Abstract Small reservoirs that supply towns in southern Africa are losing storage to sediment while droughts become harder to bridge.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Reference Porosity and Permeability Parameters of Paleogene Sandstones Under Sedimentary Facies–Diagenetic Coupling for Preliminary CCUS Screening: A Case Study](https://doi.org/10.3390/pr14233899) · 2026-12-02 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route LOOKUP,REANALYSIS · openalex · `C-cea694e861d5`
  query [en] "reservoir sedimentation"
  > To date, basin-scale assessments of CO2 storage potential commonly apply uniform reservoir petrophysical parameters across the entire stratigraphic interval, thereby overlooking the pronounced reservoir heterogeneity arising from the coupling between sedimentary microfacies and multi-stage burial diagenesis; this practice introduces systematic [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Coordinated assessment of heat recovery and CO2 storage in supercritical CO2 geological thermal energy storage](https://doi.org/10.1016/j.jrmge.2026.10.007) · 2026-12-01 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route LOOKUP,REANALYSIS · openalex · `C-f64fabf7cfd3`
  query [en] "storage loss"
  > The supercritical CO 2 geological thermal energy storage (CGTES) system provides a promising approach for integrating large-scale seasonal heat storage with operational CO 2 storage.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [High Temporal Resolution In-Situ Quantification of Rainfall-Driven Sediment Deposition in a Small Semi-Arid Reservoir using SediMeter SM3A: Evidence from a Smal](https://doi.org/10.1016/j.clwat.2026.100358) · 2026-12-01 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route LOOKUP,REANALYSIS · openalex · `C-f771c42f9160`
  query [en] "reservoir sedimentation"
  > Sedimentation progressively reduces reservoir storage, yet the temporal structure of deposition is often obscured when assessment relies mainly on coring and long-term average computations, bathymetric differencing or other techniques that integrate change over comparatively long periods.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### SCR-04-COMPOUND-DESIGN-CASE
applies_to G-d783804623a9 · gap OPEN · TERM_ONLY 156 more in term_only.json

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
- [Development of a Quantum LSTM-Based Multi-Hazard Early Warning Framework for Climate-Resilient Smart Power Systems](https://doi.org/10.70917/ijcisim-2026-3578) · 2026-12-02 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route REANALYSIS · crossref · `C-1e32ca53f44c`
  query [en] "multi-hazard"
  > This paper proposes a Quantum Long Short-Term Memory (Q-LSTM)-Based Multi-Hazard Early Warning Framework for climate-resilient smart power systems to address these limitations.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Copula-Based Assessment of Compound Hydroclimatic Extremes and Multi-Hazard Occurrence Across India](https://doi.org/10.3390/w18233032) · 2026-12-02 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route REANALYSIS · crossref+openalex · `C-3c6254650a4d`
  query [en] "multi-hazard" (+1 more)
  > To address this gap, this study formulates an integrated multi-hazard occurrence system for India spanning 1999 to 2024.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Reproducibility Package for Evidence-Grounded Bayesian Networks for Urban Multi-Hazard Assessment in Tehran: From Spatial Data to Probabilistic Inference](https://doi.org/10.5281/zenodo.24570966) · 2026-11-26 · lang en · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route REANALYSIS · openalex · `C-9eacb1214b2f`
  query [en] "multi-hazard"
  > This reproducibility package accompanies the study entitled “Evidence-Grounded Bayesian Networks for Urban Multi-Hazard Assessment in Tehran: From Spatial Data to Probabilistic Inference.” The package provides the computational resources, processed datasets, aggregated expert judgments, complete conditional probability tables (CPTs), Bayesian network [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Data for: Does the Leading Hazard Hold? A Weighted-Maximum Multi-Hazard Index with a Stability Test, Demonstrated on 44 Heritage Locations on Mount Hymettus, At](https://doi.org/10.5281/zenodo.24593998) · 2026-11-27 · lang en · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route REANALYSIS · openalex · `C-b12a82c0b08a`
  query [en] "multi-hazard"
  > Per-location tables, configuration and class lookups supporting a weighted-maximum multi-hazard index applied to 44 cultural heritage locations and 22 caves on Mount Hymettus, Attica.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [A probabilistic multi-metric framework for evaluating pre- and post-disaster resilience strategies in interdependent infrastructure networks under typhoon multi](https://doi.org/10.1016/j.ress.2026.113889) · 2026-11-26 · lang en · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route REANALYSIS · openalex · `C-ca784d687987`
  query [en] "multi-hazard"
  > Typhoons impose concurrent wind, flood, and slope hazards on urban infrastructure, yet multi-hazard modeling is seldom combined with systematic evaluation of mitigation and recovery strategies.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Rossby Waves, Anticyclones, and Tropical Moisture Deficits Drive Compound Heat and Wildfire‐Smoke Events in Southeast Australia](https://doi.org/10.1029/2026ef008612) · 2026-12-03 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route REANALYSIS · crossref+openalex · `C-6d296fb1fe7f`
  query [en] "compound events" (+1 more)
  > Abstract Compound heat and wildfire‐smoke events, arising from the concurrence of heatwaves and wildfires, rank among the most damaging climate hazards due to their super‐additive impacts, yet their causal drivers remain poorly understood, particularly in densely populated fire‐prone regions such [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Divergent Regional Trends in Rapid Temperature Drop Events and Related Compound Climate Hazards and Exposure in a Warming Climate](https://doi.org/10.1029/2026ef009577) · 2026-12-08 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route REANALYSIS · crossref+openalex · `C-c8b263ad666c`
  query [en] "compound events" (+1 more)
  > Compound rainfall‐RTD events have risen worldwide, driving a marked increase in population exposure especially in Global South regions including South Asia and Southeast Africa, where record‐breaking events have become more frequent since 2000.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Load interruptions and hydrometeorological hazards in Brazil's bulk power system, 2007–2025: compiled dataset and analysis code](https://doi.org/10.5281/zenodo.24727558) · 2026-12-01 · lang en · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-f12ce512347e`
  query [en] "hazard chain"
  > Hazard chain: fixed-effects Poisson models of the frequency of interruptions under heat, rain, wind and observed thunderstorms; decomposition of severity into threshold crossing and excess tail (generalised Pareto, extended GPD and Bayesian GPD models, with demand and inter-regional transfer stress); [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [A kinematic rupture generator for multi-segment fault geometries](http://arxiv.org/abs/2611.40280v1) · 2026-11-30 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · arxiv · `C-21f90c88a91b`
  query [en] "multi-hazard"
  > The developed multi-segment rupture generator requires no information beyond the participating fault geometries, the total magnitude, and a hypocenter, and is therefore applicable without modification to contemporary seismic source models used, with the 2022 New Zealand National Seismic Hazard Model [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Le projet de Vouglans Saut-Mortier : une optimisation d’ouvrages existants au service de la démultiplication des fonctionnalités de gestion de l’eau et de l’éne](https://doi.org/10.24346/cfbr_colloque_2026_t2_02) · 2026-12-01 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-3f2483a11b2e`
  query [fr] "multi-aléas"
  > La vallée de l’Ain est un condensé des multi-fonctionnalités offertes par une chaîne de barrages hydroélectriques puisqu’elle permet une production de pointe saisonnalisée, l’ensemble des services systèmes, du stockage d’énergie par la T/P de Vouglans, du soutien d’étiage d’espèces protégées [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Opening the black box of electronics procurement: A life-cycle-based screening of environmental and social supply-chain hotspots](https://doi.org/10.1016/j.spc.2026.11.018) · 2026-12-04 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-401abc0a89e5`
  query [en] "hazard chain"
  > Electronic-product procurement is embedded in opaque global value chains, creating a need for screening that directs due-diligence enquiries.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Les systèmes maraîchers méridionaux face aux aléas climatiques récents : impacts observés et projections](https://openalex.org/W7249145279) · 2026-12-03 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-492e364227d5`
  query [fr] "risques en cascade"
  > Les résultats illustrent que les impacts sont de nature variée, affectant parfois en cascade les différentes composantes des systèmes de production.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Safer Hydropower Development in High mountain Asia (Integrating Hazard and Exposure Assessment)](https://doi.org/10.60566/5q9r9-2wj72) · 2026-12-02 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-4bc421b75bcd`
  query [en] "cascading hazards" (+1 more)
  > Crucially, the third stage evaluates hazard interactions, distinguishing between single hazards acting alone, cumulative hazards acting independently and adding up, and cascading chains in which one trigger initiates a sequence of downstream disasters, such as a rock-ice avalanche causing lake [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Climate-related renal vulnerability in the horn of Africa: why clinical surveillance should adapt to climate hazards](https://doi.org/10.3389/fneph.2026.1958321) · 2026-12-02 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-50f6d975f9bb`
  query [en] "hazard chain"
  > Strengthening communication with patients with CKD and those undergoing dialysis before climate hazards allows services to arrange alternative transport, referral pathways, backup electricity, water supply, staffing, and essential supply chains [18,19].
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Cascades de prescriptions inappropriées : identifier et prévenir en fonction de la complexité des situations cliniques: Atelier](https://openalex.org/W7242727684) · 2026-12-02 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-62d476efa242`
  query [fr] "risques en cascade"
  > Introduction Une cascade de prescriptions survient lorsqu’un médicament est prescrit pour traiter un effet indésirable causé par un médicament déjà prescrit (Rochon et Gurwitz 1995).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Compounded resilience: strengthening societies for interconnected hazards](https://doi.org/10.1057/s41599-026-09655-x) · 2026-11-28 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-903a7e806dc0`
  query [en] "cascading hazards" (+1 more)
  > Hazards and crises increasingly occur as interconnected, cascading, and compounding events driven by climate change, digitalisation, socio-economic transformation, and other factors.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [A generic network computational framework to identify chemical-protein interactions in the gastrointestinal receptome: Applications in next generation risk asse](https://doi.org/10.1016/j.yrtph.2026.106312) · 2026-12-08 · lang eng · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · europepmc · `C-90ae20785b47`
  query [en] "compound events"
  > New Approach Methodologies (NAMs) offer promising means to identify molecular initiating events and key events within biological networks.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Les systèmes maraîchers méridionaux face aux aléas climatiques récents : impacts observés et projections](https://hal.inrae.fr/hal-05898028v1) · 2026-12-07 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · hal · `C-ed59f59415ee`
  query [fr] "risques en cascade"
  > Les résultats illustrent que les impacts sont de nature variée, affectant parfois en cascade les différentes composantes des systèmes de production.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Optimisation des capacités opérationnelles de gestion de crise au moyen d’outils webcartographiques d’aide à la décision : application aux risques tsunami et cy](https://theses.hal.science/tel-05895854v1) · 2026-12-05 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · hal · `C-ee0757de31f1`
  query [fr] "multi-aléas"
  > La cartographie joue un rôle clé dans la gestion territorialisée des risques, en spatialisant les aléas, les enjeux et les vulnérabilités, afin de faciliter la prise de décision.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [The Kagbeni flood event (August 13, 2023), Mustang District (Nepal): Triggers, sediment cascades, aggravating infrastructures and disaster risk management](https://hal.science/hal-05897773v1) · 2026-12-07 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · hal · `C-f5aba85d208e`
  query [fr] "risques en cascade"
  > (iii) Une réglementation sur la prévention des risques naturels devrait aussi être développée à l’échelle du Népal.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### SCR-05-CASCADING-PROCESS-CHAIN-CLASSIFICATION
applies_to G-676a4f9f45fd · gap OPEN · TERM_ONLY 152 more in term_only.json

- [Safer Hydropower Development in High mountain Asia (Integrating Hazard and Exposure Assessment)](https://doi.org/10.60566/5q9r9-2wj72) · 2026-12-02 · lang en · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-00cede81cedb`
  query [en] "cascading hazards" (+2 more)
  > Crucially, the third stage evaluates hazard interactions, distinguishing between single hazards acting alone, cumulative hazards acting independently and adding up, and cascading chains in which one trigger initiates a sequence of downstream disasters, such as a rock-ice avalanche causing lake [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Development of a Probabilistic Risk Assessment Method for Combined External Hazards: Modeling Frameworks and Application Examples for Multi-Hazard Events](https://doi.org/10.3390/jne7040071) · 2026-12-02 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route ASSEMBLY · crossref+openalex · `C-38fa139c865d`
  query [en] "multi-hazard" (+2 more)
  > The Fukushima Daiichi Nuclear Power Plant accident highlighted the importance of developing safety assessment methods that explicitly consider multi-hazard events, such as simultaneous earthquake shaking and tsunami submersion.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Integrated Flood and Tsunami Multi-Hazard Mapping Using Analytical Hierarchy Process: A Case Study of Yogyakarta International Airport, Indonesia](https://doi.org/10.1016/j.rineng.2026.114520) · 2026-12-01 · lang en · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route ASSEMBLY · openalex · `C-919ad09e48d4`
  query [en] "multi-hazard"
  > Yogyakarta International Airport (YIA), located in a coastal region of southern Java, Indonesia, is exposed to multiple natural hazards, particularly floods and tsunamis.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Living with Uncertainty: Multi-Hazard Risk, Vulnerability, and Resilience in the Indus River Basin](https://doi.org/10.53055/icimod.1158) · 2026-12-09 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route ASSEMBLY · crossref · `C-fec8732f7423`
  query [en] "multi-hazard"
  > This chapter examines the evolving multi-hazard risk landscape of the Indus River Basin, where floods, droughts, glacial lake outburst floods, landslides, heatwaves, and coastal hazards increasingly interact and cascade across interconnected mountain, plain, and delta environments.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Multi-timescale coupling for dynamic assessment of potential landslide–debris-flow cascading hazard in mountainous regions](https://doi.org/10.5281/zenodo.24709959) · 2026-12-01 · lang en · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route ASSEMBLY · openalex · `C-91fcbfe4ad14`
  query [en] "cascading hazards"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Le projet de Vouglans Saut-Mortier : une optimisation d’ouvrages existants au service de la démultiplication des fonctionnalités de gestion de l’eau et de l’éne](https://doi.org/10.24346/cfbr_colloque_2026_t2_02) · 2026-12-01 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route ASSEMBLY · openalex · `C-1c6ff0e16a08`
  query [fr] "multi-aléas"
  > La vallée de l’Ain est un condensé des multi-fonctionnalités offertes par une chaîne de barrages hydroélectriques puisqu’elle permet une production de pointe saisonnalisée, l’ensemble des services systèmes, du stockage d’énergie par la T/P de Vouglans, du soutien d’étiage d’espèces protégées [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Rainfall-driven reactivation mechanism and post-failure runout scenario simulation of an old landslide: Integrating field investigation, monitoring, and numeric](https://doi.org/10.1371/journal.pone.0364086) · 2026-12-08 · lang eng · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · europepmc · `C-43996d871bbe`
  query [en] "hazard chain" (+1 more)
  > We integrate engineering geological investigation, UAV mapping, drilling, geotechnical testing, multi-source monitoring, wavelet analysis, and numerical simulations to elucidate the reactivation mechanism and potential post-failure hazard scenario of the Machicun old landslide.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [The Kagbeni flood event (August 13, 2023), Mustang District (Nepal): Triggers, sediment cascades, aggravating infrastructures and disaster risk management](https://hal.science/hal-05897773v1) · 2026-12-07 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route ASSEMBLY · hal · `C-579a188410ea`
  query [fr] "risques en cascade"
  > (iii) Une réglementation sur la prévention des risques naturels devrait aussi être développée à l’échelle du Népal.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Deconstructing the 2024 Chooralmala Multihazard Cascade.](https://doi.org/10.21203/rs.3.rs-11917943/v1) · 2026-12-01 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-6cb27b498b49`
  query [en] "cascading hazards"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Les systèmes maraîchers méridionaux face aux aléas climatiques récents : impacts observés et projections](https://openalex.org/W7249145279) · 2026-12-03 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route ASSEMBLY · openalex · `C-7d49dae8df79`
  query [fr] "risques en cascade"
  > Les résultats illustrent que les impacts sont de nature variée, affectant parfois en cascade les différentes composantes des systèmes de production.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Cascade decay and invariant measures can separate in variable-length memory chains](https://doi.org/10.5281/zenodo.24913058) · 2026-12-07 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-8b4ab0d4f969`
  query [en] "cascading hazards" (+1 more)
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Laal: An Architecture for Causally-Grounded Generative Agent Simulation](http://arxiv.org/abs/2612.06607v1) · 2026-12-03 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · arxiv · `C-c2464eeadb74`
  query [en] "cascading hazards" (+1 more)
  > The architecture addresses the critical 'system-blindness' gap in agent evaluation: assessing generative models on static datasets rather than in dynamic environments where decisions produce cascading downstream consequences.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Compounded resilience: strengthening societies for interconnected hazards](https://doi.org/10.1057/s41599-026-09655-x) · 2026-11-28 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-d385b78116c2`
  query [en] "cascading hazards" (+1 more)
  > Hazards and crises increasingly occur as interconnected, cascading, and compounding events driven by climate change, digitalisation, socio-economic transformation, and other factors.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Hazard evidence and road-network accessibility for post-disaster prioritization in Nepal](https://doi.org/10.1038/s44304-026-00307-3) · 2026-12-06 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-d758419e6488`
  query [en] "cascading hazards"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Fuzzy-based risk assessment of climate-related supply chain disruptions in Agri-food supply chains](https://doi.org/10.31705/scale.2026.38) · 2026-11-26 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-d8a308bb1f03`
  query [en] "hazard chain"
  > Agri-food supply chains (AFSCs) in developing economies are highly vulnerable to climate related disruptions.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Execution-Constrained Action-Chunk Learning for Few-Episode Quadruped Locomotion Adaptation](http://arxiv.org/abs/2612.13137v1) · 2026-12-08 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · arxiv · `C-dd4cffd5ee2a`
  query [en] "compound events"
  > Across 1,801 newly captured MPC-MR blind-stair and compound-campaign episodes, holdout trunk slew clipping is 0.0% versus 32.2%-42.0% for flat TD3.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Cascades de prescriptions inappropriées : identifier et prévenir en fonction de la complexité des situations cliniques: Atelier](https://openalex.org/W7242727684) · 2026-12-02 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route ASSEMBLY · openalex · `C-e6125c3a8b77`
  query [fr] "risques en cascade"
  > Introduction Une cascade de prescriptions survient lorsqu’un médicament est prescrit pour traiter un effet indésirable causé par un médicament déjà prescrit (Rochon et Gurwitz 1995).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Optimisation des capacités opérationnelles de gestion de crise au moyen d’outils webcartographiques d’aide à la décision : application aux risques tsunami et cy](https://theses.hal.science/tel-05895854v1) · 2026-12-05 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route ASSEMBLY · hal · `C-e7a90eba7008`
  query [fr] "multi-aléas"
  > La cartographie joue un rôle clé dans la gestion territorialisée des risques, en spatialisant les aléas, les enjeux et les vulnérabilités, afin de faciliter la prise de décision.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Les systèmes maraîchers méridionaux face aux aléas climatiques récents : impacts observés et projections](https://hal.inrae.fr/hal-05898028v1) · 2026-12-07 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route ASSEMBLY · hal · `C-fa124e6618eb`
  query [fr] "risques en cascade"
  > Les résultats illustrent que les impacts sont de nature variée, affectant parfois en cascade les différentes composantes des systèmes de production.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### STR-01-SEQUENCE-VS-EVENT
applies_to G-0123e8edea19 · gap OPEN · TERM_ONLY 156 more in term_only.json

- [Safer Hydropower Development in High mountain Asia (Integrating Hazard and Exposure Assessment)](https://doi.org/10.60566/5q9r9-2wj72) · 2026-12-02 · lang en · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-c110cd925091`
  query [en] "dam seismic evaluation earthquake sequence cumulative damage" (+1 more)
  > Furthermore, this vulnerability is global rather than uniquely Asian, as demonstrated by the May 2014 rock-ice avalanche on the Kazbegi Massif in Georgia's Greater Caucasus that severely damaged the Dariali Powerplant, and by the Beauregard Dam in the Italian Alps, [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Secuencia sísmica de Santa María de Jesús–Palín (julio 2025): implicaciones para la tectónica activa y el campo de esfuerzos local: Santa María de Jesús–Palín s](https://openalex.org/W7240825267) · 2026-11-27 · lang es · ABSTRACT · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-68177be14080`
  query [es] "secuencia sísmica"
  > En la región de Santa María de Jesús, Sacatepéquez, Guatemala, a partir del 8 de julio de 2025 se registró una secuencia sísmica caracterizada por un evento premonitor de magnitud ML 4.8, seguido por un sismo principal de Mw 5.7 [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Estadística esencial con inteligencia artificial para experimentar en microbiología y agronomía: diseño experimental desde cero, réplicas verdaderas y potencia,](https://doi.org/10.5281/zenodo.24667282) · 2026-11-29 · lang es · ABSTRACT · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-70cbcaddb287`
  query [es] "réplicas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Utilização de Automação no Monitoramento e na Segurança de Barragens: uma revisão sistemática de literatura Use of Automation in Dam Monitoring and Safety: a sy](https://doi.org/10.26848/rbgf.v19.05.p4454-4473) · 2026-11-30 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · crossref+openalex · `C-e5d30f1b0c0d`
  query [en] "dam safety" (+2 more)
  > Este estudo apresenta uma revisão sistemática da literatura sobre o uso de tecnologias inteligentes no monitoramento e segurança de barragens, considerando publicações científicas que abordam Internet das Coisas (IoT), Inteligência Artificial (IA), aprendizado de máquina e gêmeos digitais.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Rehausse de barrages existants : Les enjeux de sécurité – retours d’expérience des DREAL Occitanie et AURA](https://doi.org/10.24346/cfbr_colloque_2026_t3_07) · 2026-12-01 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-5a1d4b622a3b`
  query [fr] "sécurité des barrages"
  > A la lumière de dossiers de demande de rehausse et d’un retour d’expérience sur des rehausses effectives, cette contribution (i) précise l'encadrement réglementaire, (ii) met en avant les principaux enjeux en termes de sécurité des dossiers de demande de rehausse, [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Seysmik xavfsizlik va gidrotexnika inshootlarining barqarorligi Seismic safety and stability of hydraulic engineering structures Сейсмическая безопасность и уст](https://doi.org/10.65322/ce.4m32025.02) · 2026-12-03 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · crossref · `C-643390abc056`
  query [ru] "безопасность гидротехнических сооружений"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Analyse en stratigraphie séquentielle des dépôts pléistocènes de la plate-forme orientale du Rhône (France) : confrontation de l’analyse sismique et des données](https://doi.org/10.3406/cras.1993.56479) · 2026-12-08 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · crossref · `C-7f6e33a26847`
  query [fr] "séquence sismique"
  > L’analyse, en termes de stratigraphie séquentielle, de données sismique haute résolution et de carottages (faciès et chronologie) montrent que d’une façon générale les unités prismatiques progradantes constituant la plate-forme rhodanienne se sont mises en place durant les périodes de bas-niveau [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Patrones de Invocación de Herramientas en GitHub Agentic Workflows — Paquete de réplica](https://doi.org/10.5281/zenodo.24706396) · 2026-12-01 · lang es · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-9669795adca0`
  query [es] "réplicas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [FUNDAÇÕES EM BARRAGENS: ASPECTOS GEOTÉCNICOS, ESTABILIDADE E SEGURANÇA ESTRUTURAL](https://doi.org/10.56579/7cs10b12) · 2026-12-02 · lang pt · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · crossref+openalex · `C-ce8060d4cad0`
  query [pt] "segurança de barragens" (+1 more)
  > As fundações de barragens constituem elemento crítico para a segurança e o desempenho de estruturas hidráulicas, uma vez que transferem cargas elevadas e devem resistir à percolação, à erosão interna e a esforços sísmicos.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [State-Dependent Seismic Fragility and Resilience of Three-Segment Asymmetric Block-Type Gravity Quay Walls under Multiple Mainshock–Aftershock Sequences in Liqu](https://doi.org/10.5281/zenodo.24794112) · 2026-12-03 · lang en · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route REANALYSIS · openalex · `C-f3a28e8b8bd0`
  query [en] "aftershock fragility" (+1 more)
  > The seismic performance of gravity quay walls subjected to successive mainshock–aftershock sequences is strongly influenced by the progressive accumulation of permanent deformation, excess pore-water pressure, and changes in soil–structure contact conditions.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Gemelos Digitales: El Puente Tecnológico para la Revolución de la Logística en Vehículos Eléctricos](https://doi.org/10.66170/zgpqgw09) · 2026-12-05 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-05520d9d6d23`
  query [es] "réplicas"
  > A pesar de que el 76% de las empresas automotrices ya utilizan gemelos digitales (réplicas virtuales dinámicas que simulan el comportamiento físico en tiempo real) para el diseño y producción de autos, esta tecnología apenas se ha implementado en la [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Gemelos digitales para la gestión prospectiva del riesgo social en territorios minero-energéticos](https://doi.org/10.24188/31150675.1367) · 2026-11-27 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-0b74d2113723`
  query [es] "réplicas"
  > Los gemelos digitales (GD) son réplicas virtuales de un sistema real que se mantienen conectadas con él mediante datos y permiten probar escenarios sin intervenir en el sistema.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [BioSynapse: Diseño y Evaluación de una Plataforma Web Inteligente y Transdisciplinaria para una Alimentación Saludable, Económica y sin Culpa en el Contexto Per](https://doi.org/10.5281/zenodo.24705960) · 2026-12-01 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-13f7805c1460`
  query [es] "réplicas"
  > La evaluación combinó métricas del modelo en 241 fotos de prueba y una prueba piloto simulada de 20 perfiles de socios de Evolution Gym (Huánuco) durante 14 días (200 réplicas).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Criterio bayesiano de suficiencia de datos para estimación de amortiguamiento estructural: calibración sintética reproducible y caso operacional externo](https://doi.org/10.36561/ing.31.11) · 2026-12-02 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-22ba480063ae`
  query [es] "réplicas"
  > La calibración sintética usa un modelo de un grado de libertad (SDOF) completamente especificado y 100 réplicas por combinación de ventanas y prior, con los mismos registros compartidos entre priors.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Isolation Forest y ley de Benford frente al muestreo NIA 530 en asientos de diario: prueba piloto con datos simulados](https://doi.org/10.5281/zenodo.24576268) · 2026-11-27 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-23e2ef6bea57`
  query [es] "réplicas"
  > Incluye la prueba de Benford sobre el primer dígito (con valor p por simulación Monte Carlo), 200 réplicas independientes con intervalos de confianza y un análisis de sensibilidad.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Línea de investigación escolar en Química: proyectos del Énfasis en Química de grado 10.°, Colegio Cafam Av. 68 (2026)](https://doi.org/10.5281/zenodo.24982106) · 2026-12-08 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-492ecd741ae8`
  query [es] "réplicas"
  > Comparten un enfoque STEM/STEAM común: diseño unifactorial, réplicas, indicadores cuantificables, matriz de decisión ponderada, ciclos de mejora y criterios de química verde y bioseguridad.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [PROHÍDRICO: APOIO DA FADEX À SECRETARIA DE ESTADO DO MEIO AMBIENTE E RECURSOS HÍDRICOS DO PIAUÍ NO TERCEIRO CICLO DO PROGESTÃO (2024-2025)](https://doi.org/10.70773/revistatopicos/796072314) · 2026-12-03 · lang pt · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-893e601cf3dd`
  query [pt] "segurança de barragens"
  > No estudo de caso único, qualitativo e descritivo, a análise documental abrangeu os dados oficiais do projeto, a legislação federal de recursos hídricos e de segurança de barragens e documentos da Agência Nacional de Águas e Saneamento Básico, e a [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Changes in growth kinetics and anionic protein fractions of Salmonella enterica subsp. enterica serovar Enteritidis cultured in peptone water and Rappaport-Vass](https://openalex.org/W7240743822) · 2026-11-27 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-96eb4f508a2e`
  query [es] "réplicas"
  > enteritidis (ATCC 13076) fueron cultivadas en microplacas de fondo redondo durante 48 horas a 37°C y 41°C, con dos réplicas biológicas y tres réplicas técnicas, las curvas de crecimiento se ajustaron al modelo de SGompertz para identificar cambios en la [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Código y datos de «Azarografía: cuánto de las citas de la economía de México se anticipa al publicar»](https://doi.org/10.5281/zenodo.24880515) · 2026-12-05 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-9c81b2401f64`
  query [es] "réplicas"
  > Cifras de referencia, con n, intervalo de confianza del 95 % (bootstrap, 1,000 réplicas) y fuente OpenAlex: razón p90/p10 de citas entre gemelos, mediana 9.8 [9.6, 10.3] (n = 10,635); R² de lo visible al publicar 0.35 [0.34, 0.37] en [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [El modelo Bukele: Cómo el estado de excepcíon permanente y los pactos y los pactos con el crimen fabrican inseguridad y autoritarismo en América Latina](https://doi.org/10.26792/rbed.v13i1.75504) · 2026-12-07 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-aa9c4538c6a9`
  query [es] "réplicas"
  > Con informes de organizaciones de derechos humanos, periodismo investigativo y datos de homicidios, comparamos el caso salvadoreño con sus réplicas en Ecuador y Honduras.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [COGNITIVA-IA: simulaciones computacionales del modelo de medición de la capacidad de desempeño independiente bajo asistencia generativa](https://doi.org/10.5281/zenodo.24751909) · 2026-12-02 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-bac89d1d14f5`
  query [es] "réplicas"
  > Paquete reproducible con protocolo y criterios de aceptación congelados antes de la ejecución (SHA-256 ac0deef5e589c5b505c85736f0e36aefae674d991bdc2e5bd0abf32d5ba532e1), código, réplicas e informe de las simulaciones del modelo de teoría de respuesta al ítem con la asistencia generativa como faceta (capacidad independiente y propensión [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Efecto de un pipeline de preprocesamiento de imágenes intraorales sobre la segmentación de caries dentales condicionada por prompt mediante SAM 2](https://doi.org/10.61616/rvdc.v7i3.1991) · 2026-12-02 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-bcb737b699f7`
  query [es] "réplicas"
  > En Dice, la diferencia fue negativa en las tres réplicas, y el signo coincidió entre réplicas en diez de las once métricas.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Los gemelos digitales y sistemas ciberfísicos en la acuacultura](https://doi.org/10.24188/31150675.1344) · 2026-11-27 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-bcc655e65690`
  query [es] "réplicas"
  > Los gemelos digitales (GD) son réplicas virtuales de un sistema físico que se actualizan con datos reales y permiten anticipar y ensayar decisiones.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Resiliencia urbana tropical ante fallas infraestructurales en cascada](https://doi.org/10.18004/ucsa/2409-8752/2026.013.03.253) · 2026-12-01 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-db80f017782f`
  query [es] "réplicas"
  > Los solapamientos de ciudades, eventos y modelos impidieron tratar los informes como réplicas independientes.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Parámetros de calidad seminal en zánganos y prolificidad de abejas reinas en colonias de Apis mellifera según época y tipo de fecundación](https://doi.org/10.5281/zenodo.24706263) · 2026-11-28 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-ea596df3f739`
  query [es] "réplicas"
  > Los datos corresponden a 10 colmenas con seis réplicas por colmena y época.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Plan de negocio para el fortalecimiento de la empresa bling bling store ubicada en Sahagún, Córdoba](https://openalex.org/W7242658499) · 2026-12-03 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-efd202133c84`
  query [es] "réplicas"
  > Ante una demanda local insatisfecha de prendas de vestir y accesorios originales de marcas reconocidas —actualmente desatendida por la informalidad comercial y la proliferación de réplicas—, el proyecto propone un modelo de negocio híbrido que articula un punto de venta [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Who Pays for Replacement? Reserves and Measurement in the Rastall–Paton Controversy of 1920](https://doi.org/10.5281/zenodo.24669594) · 2026-11-30 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-00e84409af66`
  query [es] "réplicas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Réflexion pour l’exploitation future du réservoir de Kariba prenant en compte le changement climatique](https://doi.org/10.24346/cfbr_colloque_2026_p_13) · 2026-12-01 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-0db44a401e73`
  query [fr] "sécurité des barrages"
  > Ce mode de gestion uniforme, s’il va dans le sens de la sécurité, est aujourd’hui réexaminé alors que des incertitudes se font jour : (i) les deux études hydrologiques les plus récentes, réalisées en 1997 (Tractebel) et 2019 (MMD), ont [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Rôle des barrages vis-à-vis des sécheresses : réflexions le long d’un méridien Nord-Sud, du Royaume-Uni au Maroc, en passant par la France et l’Espagne](https://doi.org/10.24346/cfbr_colloque_2026_t1_09) · 2026-12-01 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-173680379570`
  query [fr] "sécurité des barrages"
  > Aujourd'hui, l'enjeu est de maintenir en service et en sécurité plus de 1 200 grands barrages espagnols.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Static and Dynamic Responses of a Valley-Type Ash Storage Dam After Intense Rainfall](https://doi.org/10.3390/app162311779) · 2026-11-27 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-269104beb501`
  query [en] "dam safety"
  > The static factor of safety of the starter dam decreased by approximately 20%.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Gestion Multi-usage de l'eau en Provence - Rôle des barrages réservoirs de la chaîne Durance Verdon](https://doi.org/10.24346/cfbr_colloque_2026_t3_01) · 2026-12-01 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-2713a832ea09`
  query [fr] "sécurité des barrages"
  > Composée de barrages (dont trois barrages réservoirs de tête Serre-Ponçon, Castillon, Sainte-Croix), d’usines enchaînées d’amont en aval et de canaux de dérivation, sa particularité est d’avoir été conçue pour répondre à trois usages : régulariser la Durance, sécuriser l’approvisionnement en [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Quadrilátero Ferrífero - Aquífero de Minas Gerais: mineração e (in)segurança hídrica](https://doi.org/10.5281/zenodo.24959222) · 2026-12-07 · lang pt · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-3bb1fd962842`
  query [pt] "segurança de barragens"
  > O livro apresenta uma abordagem didático-científica sobre as singularidades geológicas, hidrogeológicas, ecológicas e territoriais do Quadrilátero Ferrífero-Aquífero de Minas Gerais (QFA-MG), destacando sua importância estratégica para a segurança hídrica e os riscos, impactos e danos associados à mineração.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Déterminants de l’Adoption de l’Autodépistage du VIH et de l’Orientation Vers les Soins Chez les Populations Clés à Yaoundé](https://doi.org/10.67260/achs.v1i4.8235) · 2026-12-07 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-3ee09fa5cbb2`
  query [fr] "rupture en cascade"
  > L’auto-dépistage du VIH (ADVIH) élargit l’accès au dépistage des populations clés, mais les déterminants de sa non-adoption et des ruptures de la cascade de soins restent peu documentés au Cameroun.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Sécurité hydrique et territoires au Maroc : quelle planification face au stress hydrique ?](https://doi.org/10.71420/ijref.v3i11-2.469) · 2026-12-02 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-3f47ab9529a7`
  query [fr] "sécurité des barrages"
  > Six années hydrologiques consécutives de sécheresse, de 2018-2019 à 2023-2024, ont rendu le stress hydrique visible et placé la sécurité hydrique au rang de priorité nationale.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Figari, E Cotule : Adaptation de barrages existants pour pérenniser la ressource en eau en Corse](https://doi.org/10.24346/cfbr_colloque_2026_t3_02) · 2026-12-01 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-4719d9c89b9b`
  query [fr] "sécurité des barrages"
  > L’Office d’Equipement Hydraulique de Corse (OEHC) est le gestionnaire de onze barrages classés de l’ile à destination de l’irrigation et/ou pour la production d’eau potable.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [The Kagbeni flood event (August 13, 2023), Mustang District (Nepal): Triggers, sediment cascades, aggravating infrastructures and disaster risk management](https://hal.science/hal-05897773v1) · 2026-12-07 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · hal · `C-49456627c19d`
  query [fr] "rupture en cascade"
  > Vu le contexte géomorphologique, nous avons considéré que cette inondation fut déclenchée par la rupture d’un lac de barrage formé par un glissement, dont l'existence et le site furent confirmés en amont par l'analyse des séries temporelles de cohérence d’images [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Soixante ans d’histoire des barrages français au travers du filtre du CTPBOH](https://doi.org/10.24346/cfbr_colloque_2026_cs) · 2026-12-01 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-60c2d43c2ba5`
  query [fr] "sécurité des barrages"
  > Saisi systématiquement depuis 1966 sur les principaux projets de barrages qui ont équipé le pays, et depuis 2008, sur les ouvrages de protection contre les inondations, le comité est un témoin privilégié des diverses dynamiques qui ont affecté le parc [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Calidad de la información financiera y gestión municipal de ayudas sociales: un análisis cuantitativo desde la perspectiva de auditoría](https://doi.org/10.29057/esti.v12iespecial.18876) · 2026-12-07 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-658e9eb6f410`
  query [es] "daño acumulado"
  > Para efectos de esta investigación, la unidad de análisis estuvo integrada por 63 registros publicados de ayudas sociales correspondientes al periodo del 1 de enero al 30 de septiembre de 2025, con un monto acumulado de $395,426.98, complementados con la [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Sobre el daño foliar observado en quillay.](https://doi.org/10.52904/0718-4646.2026.673) · 2026-12-01 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · crossref · `C-6770dd90c957`
  query [es] "daño acumulado"
  > En observaciones de terreno realizadas en las regiones del Biobío y Ñuble, se ha detectado daño foliar caracterizado por manchas, lesiones, alteraciones de coloración, necrosis y pérdida prematura de hojas.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Caracterización de tipologías estructurales para edificaciones de media altura de Quito parte II: análisis de edificaciones tipo III](https://openalex.org/W7242550516) · 2026-12-02 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-6eb86891ee19`
  query [es] "secuencia sísmica"
  > Este trabajo caracteriza las tipologías estructurales predominantes de edificaciones de mediana altura correspondiente a 8 pisos en la Administración Zonal Eugenio Espejo del Distrito Metropolitano de Quito, y evalúa su desempeño sísmico bajo la demanda sísmica local.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Intelligent Circular Embankment Dams: Integrating Waste‐Derived Materials, Self‐Healing Functions, Water Purification, and Sediment Management](https://doi.org/10.1002/eng2.71165) · 2026-11-26 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-75ab65cc52a3`
  query [en] "dam safety"
  > Embankment dams offer opportunities for material recovery and environmental services, but these functions must preserve containment, filtration, and drainage.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Stockage d’eau potable et protection contre les crues par les barrages de Saint-Etienne Métropole : des enjeux d’hier et de demain](https://doi.org/10.24346/cfbr_colloque_2026_t1_01) · 2026-12-01 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-85524e056016`
  query [fr] "sécurité des barrages"
  > En réponse à ces enjeux contradictoires, les communes qui constituent la Métropole de Saint-Étienne se sont dotées d'un patrimoine exceptionnel de douze barrages, construits sur plus d’un siècle et répondant initialement à des vocations multiples : alimentation en eau potable, [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Modelo de simulación de eventos discretos del acceso terrestre del Terminal Puerto Coquimbo con agendamiento dinámico de camiones y desacople documental](https://doi.org/10.5281/zenodo.24892210) · 2026-12-06 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-af0db3e6c944`
  query [es] "réplicas"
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
- [Réhumaniser l'adolescent antisocial placé : une clinique de la musicothérapie entre destructivité et affect, du chaos à l'écho](https://hal.science/hal-05895272v1) · 2026-12-04 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · hal · `C-e165103dc3fe`
  query [fr] "rupture en cascade"
  > Cet article s'enracine dans une pratique clinique auprès d'adolescents placés au sein d'un dispositif à la croisée de la protection de l'enfance et des troubles psychiatriques graves : ces jeunes, que les institutions qualifient de « cas complexes », et [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [De la parcela al territorio: metodología participativa para transferir conocimiento y fortalecer resiliencia](https://doi.org/10.66778/lu.e02v07ed02.04) · 2026-12-01 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-e44c92e07b78`
  query [es] "réplicas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Rehausse du barrage du Lac de la Ganne : adaptation fonctionnelle d’un ouvrage de classe B pour renforcer la résilience territoriale](https://doi.org/10.24346/cfbr_colloque_2026_p_16) · 2026-12-01 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-e998446429f7`
  query [fr] "sécurité des barrages"
  > La réhausse du barrage, réalisée sous la maîtrise d’œuvre d’EGIS entre 2023 et 2024, avait pour objectif principal d’augmenter la capacité de stockage du plan d’eau tout en garantissant la sécurité de l’ouvrage face aux sollicitations hydrauliques extrêmes, dans un [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [MONITORAMENTO DA RECUPERAÇÃO AMBIENTAL DO RIO PARAOPEBA PÓS-DESASTRE DA BARRAGEM DE REJEITOS B-I NA MINA DO CÓRREGO DO FEIJÃO](https://doi.org/10.70773/revistatopicos/796272019) · 2026-12-03 · lang pt · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-ef8b6c62071a`
  query [pt] "segurança de barragens"
  > Diante do cenário analisado, a concretização das metas de sustentabilidade propostas no Plano Nacional de Mineração 2030 mostra-se desafiadora, e os desastres ambientais ressaltam a necessidade de maior atenção à segurança e ao licenciamento ambiental das barragens.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Prevención de riesgos y responsabilidad en los procesos industriales](https://doi.org/10.53673/th.v6i4.687) · 2026-11-26 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-fb50deb0d423`
  query [es] "seguridad de presas"
  > La seguridad de quienes participan en esa red no puede depender únicamente de que cada trabajador recuerde una instrucción.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Un système résilient et à faible impact environnemental pour la réalisation de nouveaux aménagements](https://doi.org/10.24346/cfbr_colloque_2026_p_12) · 2026-12-01 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-fd3b7c7c73f2`
  query [fr] "sécurité des barrages"
  > Les exigences primordiales de ces infrastructures sont la sécurité et la durabilité.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### STR-02-BASIN-CASCADE-AGGREGATION
applies_to G-d8454b450e03 · gap OPEN · TERM_ONLY 235 more in term_only.json

- [Safer Hydropower Development in High mountain Asia (Integrating Hazard and Exposure Assessment)](https://doi.org/10.60566/5q9r9-2wj72) · 2026-12-02 · lang en · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-822f554a5e46`
  query [en] "cascading hazards" (+3 more)
  > Crucially, the third stage evaluates hazard interactions, distinguishing between single hazards acting alone, cumulative hazards acting independently and adding up, and cascading chains in which one trigger initiates a sequence of downstream disasters, such as a rock-ice avalanche causing lake [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Integrated Flood and Tsunami Multi-Hazard Mapping Using Analytical Hierarchy Process: A Case Study of Yogyakarta International Airport, Indonesia](https://doi.org/10.1016/j.rineng.2026.114520) · 2026-12-01 · lang en · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route WATCH · openalex · `C-240b17e767df`
  query [en] "multi-hazard"
  > Yogyakarta International Airport (YIA), located in a coastal region of southern Java, Indonesia, is exposed to multiple natural hazards, particularly floods and tsunamis.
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
- [Seysmik xavfsizlik va gidrotexnika inshootlarining barqarorligi Seismic safety and stability of hydraulic engineering structures Сейсмическая безопасность и уст](https://doi.org/10.65322/ce.4m32025.02) · 2026-12-03 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · crossref · `C-0987cded97bf`
  query [ru] "безопасность гидротехнических сооружений"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Rehausse de barrages existants : Les enjeux de sécurité – retours d’expérience des DREAL Occitanie et AURA](https://doi.org/10.24346/cfbr_colloque_2026_t3_07) · 2026-12-01 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · openalex · `C-c0bae2346dab`
  query [fr] "sécurité des barrages"
  > A la lumière de dossiers de demande de rehausse et d’un retour d’expérience sur des rehausses effectives, cette contribution (i) précise l'encadrement réglementaire, (ii) met en avant les principaux enjeux en termes de sécurité des dossiers de demande de rehausse, [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [FUNDAÇÕES EM BARRAGENS: ASPECTOS GEOTÉCNICOS, ESTABILIDADE E SEGURANÇA ESTRUTURAL](https://doi.org/10.56579/7cs10b12) · 2026-12-02 · lang pt · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · crossref+openalex · `C-cb944b5acbba`
  query [pt] "segurança de barragens" (+1 more)
  > As fundações de barragens constituem elemento crítico para a segurança e o desempenho de estruturas hidráulicas, uma vez que transferem cargas elevadas e devem resistir à percolação, à erosão interna e a esforços sísmicos.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [INTEGRATED HYDROLOGICAL – HYDRAULIC MODELING FOR DAM BREAK FLOOD HAZARD ASSESSMENT USING SATELLITE RAINFALL DATA: A CASE STUDY OF MENINTING DAM](https://doi.org/10.21163/gt_2027.221.18) · 2026-12-03 · lang en · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route WATCH · openalex · `C-9876c4ef51a2`
  query [en] "dam safety" (+1 more)
  > An Emergency Action Plan (EAP) for dam failure is an essential component of reservoir safety management, providing clear operational procedures for responding to emergency conditions.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [PROHÍDRICO: APOIO DA FADEX À SECRETARIA DE ESTADO DO MEIO AMBIENTE E RECURSOS HÍDRICOS DO PIAUÍ NO TERCEIRO CICLO DO PROGESTÃO (2024-2025)](https://doi.org/10.70773/revistatopicos/796072314) · 2026-12-03 · lang pt · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · openalex · `C-bbec6b28f0f2`
  query [pt] "segurança de barragens"
  > No estudo de caso único, qualitativo e descritivo, a análise documental abrangeu os dados oficiais do projeto, a legislação federal de recursos hídricos e de segurança de barragens e documentos da Agência Nacional de Águas e Saneamento Básico, e a [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Soixante ans d’histoire des barrages français au travers du filtre du CTPBOH](https://doi.org/10.24346/cfbr_colloque_2026_cs) · 2026-12-01 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · openalex · `C-19dc56a994e6`
  query [fr] "sécurité des barrages"
  > Saisi systématiquement depuis 1966 sur les principaux projets de barrages qui ont équipé le pays, et depuis 2008, sur les ouvrages de protection contre les inondations, le comité est un témoin privilégié des diverses dynamiques qui ont affecté le parc [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Integrated Evaluation and Optimization for Flood Hazard Mitigation under LULC and Climate Change Scenarios in the Omo-Gibe River Basin, Ethiopia](https://doi.org/10.1016/j.nbsj.2026.100396) · 2026-12-01 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-1ea492480e37`
  query [en] "hazard classification"
  > This study develops and evaluates an integrated framework for flood hazard assessment and mitigation by coupling Random Forest (RF)-based LULC classification for 1986-2025, a CA-ANN model for LULC prediction from 2026-2085, bias-corrected CMIP6 climate projections from ACCESS-CM2, MIROC6, and INM-CM5-0, [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Réflexion pour l’exploitation future du réservoir de Kariba prenant en compte le changement climatique](https://doi.org/10.24346/cfbr_colloque_2026_p_13) · 2026-12-01 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · openalex · `C-2237e7421ed1`
  query [fr] "sécurité des barrages"
  > Ce mode de gestion uniforme, s’il va dans le sens de la sécurité, est aujourd’hui réexaminé alors que des incertitudes se font jour : (i) les deux études hydrologiques les plus récentes, réalisées en 1997 (Tractebel) et 2019 (MMD), ont [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Réhumaniser l'adolescent antisocial placé : une clinique de la musicothérapie entre destructivité et affect, du chaos à l'écho](https://hal.science/hal-05895272v1) · 2026-12-04 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · hal · `C-296a82ad61b9`
  query [fr] "rupture en cascade"
  > Cet article s'enracine dans une pratique clinique auprès d'adolescents placés au sein d'un dispositif à la croisée de la protection de l'enfance et des troubles psychiatriques graves : ces jeunes, que les institutions qualifient de « cas complexes », et [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Rehausse du barrage du Lac de la Ganne : adaptation fonctionnelle d’un ouvrage de classe B pour renforcer la résilience territoriale](https://doi.org/10.24346/cfbr_colloque_2026_p_16) · 2026-12-01 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · openalex · `C-42e261d84829`
  query [fr] "sécurité des barrages"
  > La réhausse du barrage, réalisée sous la maîtrise d’œuvre d’EGIS entre 2023 et 2024, avait pour objectif principal d’augmenter la capacité de stockage du plan d’eau tout en garantissant la sécurité de l’ouvrage face aux sollicitations hydrauliques extrêmes, dans un [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Fuzzy-based risk assessment of climate-related supply chain disruptions in Agri-food supply chains](https://doi.org/10.31705/scale.2026.38) · 2026-11-26 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-44f6db4fcdd3`
  query [en] "hazard chain"
  > Agri-food supply chains (AFSCs) in developing economies are highly vulnerable to climate related disruptions.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Les systèmes maraîchers méridionaux face aux aléas climatiques récents : impacts observés et projections](https://openalex.org/W7249145279) · 2026-12-03 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · openalex · `C-483532fa1499`
  query [fr] "risques en cascade"
  > Les résultats illustrent que les impacts sont de nature variée, affectant parfois en cascade les différentes composantes des systèmes de production.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Les systèmes maraîchers méridionaux face aux aléas climatiques récents : impacts observés et projections](https://hal.inrae.fr/hal-05898028v1) · 2026-12-07 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · hal · `C-5867524e4e3e`
  query [fr] "risques en cascade"
  > Les résultats illustrent que les impacts sont de nature variée, affectant parfois en cascade les différentes composantes des systèmes de production.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Climate-related renal vulnerability in the horn of Africa: why clinical surveillance should adapt to climate hazards](https://doi.org/10.3389/fneph.2026.1958321) · 2026-12-02 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-595324f2f93d`
  query [en] "hazard chain"
  > Strengthening communication with patients with CKD and those undergoing dialysis before climate hazards allows services to arrange alternative transport, referral pathways, backup electricity, water supply, staffing, and essential supply chains [18,19].
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Optimisation des capacités opérationnelles de gestion de crise au moyen d’outils webcartographiques d’aide à la décision : application aux risques tsunami et cy](https://theses.hal.science/tel-05895854v1) · 2026-12-05 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · hal · `C-68e70528ecc8`
  query [fr] "multi-aléas"
  > La cartographie joue un rôle clé dans la gestion territorialisée des risques, en spatialisant les aléas, les enjeux et les vulnérabilités, afin de faciliter la prise de décision.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Sécurité hydrique et territoires au Maroc : quelle planification face au stress hydrique ?](https://doi.org/10.71420/ijref.v3i11-2.469) · 2026-12-02 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · openalex · `C-6acdf60adac6`
  query [fr] "sécurité des barrages"
  > Six années hydrologiques consécutives de sécheresse, de 2018-2019 à 2023-2024, ont rendu le stress hydrique visible et placé la sécurité hydrique au rang de priorité nationale.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Six Exit Routes: Competing Hazards, Route Shares, and Why the Failure Seen under Stress Need Not Be the Failure in Service](https://doi.org/10.5281/zenodo.24697284) · 2026-11-30 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-800cd8f1c6fe`
  query [en] "hazard classification"
  > This paper supplies the quantitative consequences of that classification when several routes are open at once.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Breaking the Cascade: Process, Knowledge and Exposure Clocks in Climate-Driven Geohazards in Transport Infrastructure](https://doi.org/10.3390/geosciences16120518) · 2026-12-06 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-803c86e3e727`
  query [en] "cascading hazards"
  > Climate change is altering the weather extremes that trigger geohazards in transport corridors, where ageing earthworks, drainage and foundations remain vulnerable.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Cascades de prescriptions inappropriées : identifier et prévenir en fonction de la complexité des situations cliniques: Atelier](https://openalex.org/W7242727684) · 2026-12-02 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · openalex · `C-8aa5ab105aff`
  query [fr] "risques en cascade"
  > Introduction Une cascade de prescriptions survient lorsqu’un médicament est prescrit pour traiter un effet indésirable causé par un médicament déjà prescrit (Rochon et Gurwitz 1995).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Laal: An Architecture for Causally-Grounded Generative Agent Simulation](http://arxiv.org/abs/2612.06607v1) · 2026-12-03 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · arxiv · `C-905def837f87`
  query [en] "cascading hazards" (+1 more)
  > The architecture addresses the critical 'system-blindness' gap in agent evaluation: assessing generative models on static datasets rather than in dynamic environments where decisions produce cascading downstream consequences.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Gestion Multi-usage de l'eau en Provence - Rôle des barrages réservoirs de la chaîne Durance Verdon](https://doi.org/10.24346/cfbr_colloque_2026_t3_01) · 2026-12-01 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · openalex · `C-976ada508dd2`
  query [fr] "sécurité des barrages"
  > Composée de barrages (dont trois barrages réservoirs de tête Serre-Ponçon, Castillon, Sainte-Croix), d’usines enchaînées d’amont en aval et de canaux de dérivation, sa particularité est d’avoir été conçue pour répondre à trois usages : régulariser la Durance, sécuriser l’approvisionnement en [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Flood Attenuation in the Lower Arghandab River Using a Cascade of Small Reservoirs](https://doi.org/10.67314/harij.v2i1.25) · 2026-12-06 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-a13550aed248`
  query [en] "cascading hazards"
  > The Lower Arghandab River in Afghanistan frequently experiences high-flow events that contribute to increased flood hazards at its confluence with the Helmand River, while the surrounding region simultaneously suffers from water scarcity.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [The Kagbeni flood event (August 13, 2023), Mustang District (Nepal): Triggers, sediment cascades, aggravating infrastructures and disaster risk management](https://hal.science/hal-05897773v1) · 2026-12-07 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · hal · `C-a9c254db3675`
  query [fr] "risques en cascade" (+1 more)
  > (iii) Une réglementation sur la prévention des risques naturels devrait aussi être développée à l’échelle du Népal.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [MONITORAMENTO DA RECUPERAÇÃO AMBIENTAL DO RIO PARAOPEBA PÓS-DESASTRE DA BARRAGEM DE REJEITOS B-I NA MINA DO CÓRREGO DO FEIJÃO](https://doi.org/10.70773/revistatopicos/796272019) · 2026-12-03 · lang pt · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · openalex · `C-aa7719fb8c9d`
  query [pt] "segurança de barragens"
  > Diante do cenário analisado, a concretização das metas de sustentabilidade propostas no Plano Nacional de Mineração 2030 mostra-se desafiadora, e os desastres ambientais ressaltam a necessidade de maior atenção à segurança e ao licenciamento ambiental das barragens.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Un système résilient et à faible impact environnemental pour la réalisation de nouveaux aménagements](https://doi.org/10.24346/cfbr_colloque_2026_p_12) · 2026-12-01 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · openalex · `C-ae1745362a04`
  query [fr] "sécurité des barrages"
  > Les exigences primordiales de ces infrastructures sont la sécurité et la durabilité.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Stockage d’eau potable et protection contre les crues par les barrages de Saint-Etienne Métropole : des enjeux d’hier et de demain](https://doi.org/10.24346/cfbr_colloque_2026_t1_01) · 2026-12-01 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · openalex · `C-b1f19a0cec0e`
  query [fr] "sécurité des barrages"
  > En réponse à ces enjeux contradictoires, les communes qui constituent la Métropole de Saint-Étienne se sont dotées d'un patrimoine exceptionnel de douze barrages, construits sur plus d’un siècle et répondant initialement à des vocations multiples : alimentation en eau potable, [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [NeuroSafeNav: Scene-Adaptive Neuro-Symbolic Navigation with Cascade Caching and Spatial Memory](http://arxiv.org/abs/2612.10030v1) · 2026-12-06 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · arxiv · `C-b54301683ef4`
  query [en] "cascading hazards" (+1 more)
  > Safe navigation is essential for robots to perform real-world tasks while mitigating risks posed by environmental hazards.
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
- [Déterminants de l’Adoption de l’Autodépistage du VIH et de l’Orientation Vers les Soins Chez les Populations Clés à Yaoundé](https://doi.org/10.67260/achs.v1i4.8235) · 2026-12-07 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · openalex · `C-dc750c75cc99`
  query [fr] "rupture en cascade"
  > L’auto-dépistage du VIH (ADVIH) élargit l’accès au dépistage des populations clés, mais les déterminants de sa non-adoption et des ruptures de la cascade de soins restent peu documentés au Cameroun.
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
- [Quadrilátero Ferrífero - Aquífero de Minas Gerais: mineração e (in)segurança hídrica](https://doi.org/10.5281/zenodo.24959222) · 2026-12-07 · lang pt · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · openalex · `C-ed578407c42f`
  query [pt] "segurança de barragens"
  > O livro apresenta uma abordagem didático-científica sobre as singularidades geológicas, hidrogeológicas, ecológicas e territoriais do Quadrilátero Ferrífero-Aquífero de Minas Gerais (QFA-MG), destacando sua importância estratégica para a segurança hídrica e os riscos, impactos e danos associados à mineração.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### STR-03-DUAL-FUNCTION-STRUCTURES
applies_to G-24b76f98f703 · gap OPEN · TERM_ONLY 33 more in term_only.json

- [Safer Hydropower Development in High mountain Asia (Integrating Hazard and Exposure Assessment)](https://doi.org/10.60566/5q9r9-2wj72) · 2026-12-02 · lang en · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY,REANALYSIS · openalex · `C-01606812d9cf`
  query [en] "bridge on dam inventory" (+1 more)
  > To anchor the framework in an active multi-hazard setting, the project examines Nepal's Dudh Koshi Basin, mapping proposed dam sites alongside regional landslide risk zoning (with susceptibility values spanning from roughly 0.03 to 0.94) and a dense inventory of glacial [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Using Specify in Broader Science Infrastructure](https://doi.org/10.3897/biss.10.224087) · 2026-11-30 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY,REANALYSIS · openalex · `C-32a3b5254d9b`
  query [en] "bridge-dam" (+1 more)
  > Extension via a "Bystander" Application To bridge operational gaps where Specify’s native features do not align with our specific institutional workflows, we developed a specialised "bystander" application.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [BiHITS: Bidirectional Hierarchical Interaction Transformer with Self-Adaptation for multivariate time series forecasting](https://doi.org/10.1080/09540091.2026.2770288) · 2026-12-04 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY,REANALYSIS · openalex · `C-4a6305f4d90c`
  query [en] "bridge-dam"
  > Multivariate time series (MTS) forecasting is fundamentally challenged by complex inter-variable dependencies, multi-scale temporal dynamics, and real-world data imperfections such as missing values and concept drift.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Geo (Territorial GeoSpatial SuperData): Measured Layers of the U.S. Virgin Islands, Early Release (December 2026)](https://doi.org/10.5281/zenodo.24729936) · 2026-12-01 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY,REANALYSIS · openalex · `C-86a861f72bb8`
  query [en] "bridge-dam"
  > Virgin Islands' ground so far, from the USGS lidar surveys of 2018 and 2024-25: where the ground was built up or dug out between them, the places guts meet roads (gut-road crossings) and the roads that act as dams, land [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Structure and finite dual certificates for shortest directed networks](https://doi.org/10.5281/zenodo.24802937) · 2026-12-04 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY,REANALYSIS · openalex · `C-bf63c75d3d11`
  query [en] "dual-use structures"
  > Structure and finite dual certificates for shortest directed networks In a directed \((A,B)\)-network every source \(a\in A\) can reach every sink \(b\in B\).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Identification Of Ctsk And Acp5 In Microglia: An Osteoclastogenic Target For Neuroprotection In Alzheimer’S Disease](https://doi.org/10.1002/alz71965_005889) · 2026-12-01 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY,REANALYSIS · openalex · `C-ecbbf7e641a6`
  query [en] "bridge-dam"
  > Network analysis revealed that CTSK expression is dependent on TREM2 signaling, suggesting that "Disease-Associated Microglia" (DAM) utilize bone proteases to degrade the perineuronal matrix.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### STR-05-RETROFIT-BASELINE
applies_to G-1bf5856f0cfe · gap OPEN · TERM_ONLY 10 more in term_only.json

- [Okul binalarının güçlendirme öncesi ve sonrasında bazı dinamik parametrelerinin çevresel titreşim kayıtları ile hesaplanması](https://doi.org/10.67975/iste.lee.2022.y311535) · 2026-12-09 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · crossref · `C-d5c88423ae35`
  query [tr] "deprem güçlendirme oranı"
  > Yapıların dinamik yükler (deprem, rüzgâr, trafik yükü vb.) etkisindeki davranışları ve dinamik özelliklerinin belirlenmesi için Yapı Sağlığı İzleme (YSİ) sistemleri son yıllarda yaygın olarak kullanılmaya başlanmıştır.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [The 2008 Architectural Ceiling: Why Legacy Proof-of-Work Ledgers (Bitcoin) Cannot Interface with Exascale Supercomputers and Deterministic AI Infrastructure — A](https://doi.org/10.5281/zenodo.24965281) · 2026-12-08 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route LOOKUP · openalex · `C-d5ef7d0e7cc7`
  query [en] "retrofit compliance"
  > Confidential Compute: A globally transparent public ledger directly contradicts air-gapped sovereign infrastructure and local-first privacy mandates; and (4) The Retrofit Fallacy: Patching legacy PoW chains into AI/HPC workflows via custodial bridges or Layer-2 wrappers multiplies single points of failure (SPOFs), [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### SUB-01-FILL-INVENTORY
applies_to G-67d4f63c7ffc · gap OPEN · TERM_ONLY 58 more in term_only.json

- [GO-KGC: Grounded, Ontology-based Knowledge Graph Construction](https://doi.org/10.5281/zenodo.24691469) · 2026-11-30 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-37d4c1797cce`
  query [en] "made ground"
  > Contents Folder Contents data/ train.jsonl (7,080), dev.jsonl (990), test.jsonl (2,101): one record per text, with the text, the category's ontology, the grounded anchors, the gold triples and the linked entities documents/ multi-sentence documents for end-to-end evaluation (733 train, 124 dev, [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### SUB-02-DEPOSITION-DEPTH
applies_to G-051390b91902 · gap OPEN · TERM_ONLY 58 more in term_only.json

- [GIS-Based Geomorphological Mapping for Hydrogeomorphic Characterization and Groundwater Potential Assessment in Laveru Catchment, Srikakulam District, Andhra Pr](https://doi.org/10.22214/ijraset.2026.85942) · 2026-11-30 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-e3eaac25d764`
  query [en] "artificial fill mapping"
  > The integration of geomorphological mapping with hydrogeological interpretation provides a framework for identifying vulnerable zones and prioritizing sustainable groundwater management and artificial recharge interventions.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### SUB-03-PAVEMENT-AS-CRUST
applies_to G-b3eb0e121a41 · gap OPEN · TERM_ONLY 55 more in term_only.json

- [Moving Beyond Critical Layers in Case History Interpretation for Liquefaction Modeling](https://doi.org/10.1002/esp4.70149) · 2026-12-04 · lang en · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route ASSEMBLY · openalex · `C-b528d3c1da3c`
  query [en] "liquefaction"
  > Over five decades of research investigating the cyclic strength of liquefiable soils (i.e., for the development of “liquefaction triggering models”) has frequently included interpreted field case histories of liquefaction manifestation or no‐manifestation.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Regional Variations in Earthquake-Induced Liquefaction Characteristics of Saturated Loess](https://doi.org/10.3390/app162311962) · 2026-12-02 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route ASSEMBLY · crossref+openalex · `C-e50a7487b756`
  query [en] "liquefaction" (+2 more)
  > Earthquake-induced liquefaction of saturated loess is among the most destructive geological hazards in loess regions and frequently results in large-scale slope instability and long-runout flowslides.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [SPT-CPT-VS-DPT VERİTABANLARINA DAYALI SİSMİK ZEMİN SIVILAŞMASI BAŞLANGICI VE YÜZEY BELİRTİ ŞİDDETİNİN BİRLEŞİK DEĞERLENDİRİLMESİ](https://openalex.org/W7240827214) · 2026-11-27 · lang en · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-053b924d3efa`
  query [en] "excess pore pressure"
  > Seismic soil liquefaction is defined as the loss of shear strength and stiffness resulting from the buildup of excess pore pressure during intense ground shaking.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [State-Dependent Seismic Fragility and Resilience of Three-Segment Asymmetric Block-Type Gravity Quay Walls under Multiple Mainshock–Aftershock Sequences in Liqu](https://doi.org/10.5281/zenodo.24794112) · 2026-12-03 · lang en · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-38109bd688c7`
  query [en] "excess pore pressure"
  > The seismic performance of gravity quay walls subjected to successive mainshock–aftershock sequences is strongly influenced by the progressive accumulation of permanent deformation, excess pore-water pressure, and changes in soil–structure contact conditions.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Problems and re-evaluation of using SPT N-value](https://doi.org/10.3208/jgs.21.597) · 2026-11-30 · lang ja · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route ASSEMBLY · openalex · `C-6d4e87173f41`
  query [ja] "液状化"
  > 標準貫入試験から得られるN 値は，様々な土質定数を推定する実験式に用いられているが，ハンマーの落下方法については，現在では，自動落下が主体であり，そこから得られるN 値が設計で用いられている。そこで，既往のN 値を用いた実験式は，旧来の落下方法により成り立っていたことを踏まえ，実験式が導かれた過程と震度5 程度の地震に見舞われながらも液状化被害が生じなかった地域に着目し，宅地の液状化被害可能性判定を行ったところ，適切な打撃効率に補正したN 値を用いることにより，判定結果の再現性が高まることがわかった。
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Slope-stabilising pile rows under undrained conditions: analytical and numerical investigation using an effective stress approach](https://doi.org/10.1680/jgeot.25.00762) · 2026-12-08 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-427d56adcd65`
  query [en] "excess pore pressure"
  > A closed-form solution is derived to compute excess pore water pressures due to active and passive earth pressures established at the contact with the pile row.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### SUB-04-CAPPING-PRESSURE-REDIRECT
applies_to G-ec4486dc84b7 · gap OPEN · TERM_ONLY 135 more in term_only.json

- [Secuencia sísmica de Santa María de Jesús–Palín (julio 2025): implicaciones para la tectónica activa y el campo de esfuerzos local: Santa María de Jesús–Palín s](https://openalex.org/W7240825267) · 2026-11-27 · lang es · ABSTRACT · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-7070a0e72407`
  query [es] "secuencia sísmica"
  > En la región de Santa María de Jesús, Sacatepéquez, Guatemala, a partir del 8 de julio de 2025 se registró una secuencia sísmica caracterizada por un evento premonitor de magnitud ML 4.8, seguido por un sismo principal de Mw 5.7 [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Estadística esencial con inteligencia artificial para experimentar en microbiología y agronomía: diseño experimental desde cero, réplicas verdaderas y potencia,](https://doi.org/10.5281/zenodo.24667282) · 2026-11-29 · lang es · ABSTRACT · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-7e5f7e70036c`
  query [es] "réplicas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [State-Dependent Seismic Fragility and Resilience of Three-Segment Asymmetric Block-Type Gravity Quay Walls under Multiple Mainshock–Aftershock Sequences in Liqu](https://doi.org/10.5281/zenodo.24794112) · 2026-12-03 · lang en · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route REANALYSIS · openalex · `C-24968c11eff1`
  query [en] "aftershock fragility" (+2 more)
  > The seismic performance of gravity quay walls subjected to successive mainshock–aftershock sequences is strongly influenced by the progressive accumulation of permanent deformation, excess pore-water pressure, and changes in soil–structure contact conditions.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Patrones de Invocación de Herramientas en GitHub Agentic Workflows — Paquete de réplica](https://doi.org/10.5281/zenodo.24706396) · 2026-12-01 · lang es · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-4ff62a12840b`
  query [es] "réplicas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Analyse en stratigraphie séquentielle des dépôts pléistocènes de la plate-forme orientale du Rhône (France) : confrontation de l’analyse sismique et des données](https://doi.org/10.3406/cras.1993.56479) · 2026-12-08 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · crossref · `C-a21f7da54293`
  query [fr] "séquence sismique"
  > L’analyse, en termes de stratigraphie séquentielle, de données sismique haute résolution et de carottages (faciès et chronologie) montrent que d’une façon générale les unités prismatiques progradantes constituant la plate-forme rhodanienne se sont mises en place durant les périodes de bas-niveau [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Código y datos de «Azarografía: cuánto de las citas de la economía de México se anticipa al publicar»](https://doi.org/10.5281/zenodo.24880515) · 2026-12-05 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-12af4314cab5`
  query [es] "réplicas"
  > Cifras de referencia, con n, intervalo de confianza del 95 % (bootstrap, 1,000 réplicas) y fuente OpenAlex: razón p90/p10 de citas entre gemelos, mediana 9.8 [9.6, 10.3] (n = 10,635); R² de lo visible al publicar 0.35 [0.34, 0.37] en [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Isolation Forest y ley de Benford frente al muestreo NIA 530 en asientos de diario: prueba piloto con datos simulados](https://doi.org/10.5281/zenodo.24576268) · 2026-11-27 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-33dfacbe5980`
  query [es] "réplicas"
  > Incluye la prueba de Benford sobre el primer dígito (con valor p por simulación Monte Carlo), 200 réplicas independientes con intervalos de confianza y un análisis de sensibilidad.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [COGNITIVA-IA: simulaciones computacionales del modelo de medición de la capacidad de desempeño independiente bajo asistencia generativa](https://doi.org/10.5281/zenodo.24751909) · 2026-12-02 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-3986216e30ea`
  query [es] "réplicas"
  > Paquete reproducible con protocolo y criterios de aceptación congelados antes de la ejecución (SHA-256 ac0deef5e589c5b505c85736f0e36aefae674d991bdc2e5bd0abf32d5ba532e1), código, réplicas e informe de las simulaciones del modelo de teoría de respuesta al ítem con la asistencia generativa como faceta (capacidad independiente y propensión [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [El modelo Bukele: Cómo el estado de excepcíon permanente y los pactos y los pactos con el crimen fabrican inseguridad y autoritarismo en América Latina](https://doi.org/10.26792/rbed.v13i1.75504) · 2026-12-07 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-3bb8d564ed64`
  query [es] "réplicas"
  > Con informes de organizaciones de derechos humanos, periodismo investigativo y datos de homicidios, comparamos el caso salvadoreño con sus réplicas en Ecuador y Honduras.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Changes in growth kinetics and anionic protein fractions of Salmonella enterica subsp. enterica serovar Enteritidis cultured in peptone water and Rappaport-Vass](https://openalex.org/W7240743822) · 2026-11-27 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-3c5840aa54d9`
  query [es] "réplicas"
  > enteritidis (ATCC 13076) fueron cultivadas en microplacas de fondo redondo durante 48 horas a 37°C y 41°C, con dos réplicas biológicas y tres réplicas técnicas, las curvas de crecimiento se ajustaron al modelo de SGompertz para identificar cambios en la [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Plan de negocio para el fortalecimiento de la empresa bling bling store ubicada en Sahagún, Córdoba](https://openalex.org/W7242658499) · 2026-12-03 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-466076c0b4f9`
  query [es] "réplicas"
  > Ante una demanda local insatisfecha de prendas de vestir y accesorios originales de marcas reconocidas —actualmente desatendida por la informalidad comercial y la proliferación de réplicas—, el proyecto propone un modelo de negocio híbrido que articula un punto de venta [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Los gemelos digitales y sistemas ciberfísicos en la acuacultura](https://doi.org/10.24188/31150675.1344) · 2026-11-27 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-5d129c0578f3`
  query [es] "réplicas"
  > Los gemelos digitales (GD) son réplicas virtuales de un sistema físico que se actualizan con datos reales y permiten anticipar y ensayar decisiones.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Resiliencia urbana tropical ante fallas infraestructurales en cascada](https://doi.org/10.18004/ucsa/2409-8752/2026.013.03.253) · 2026-12-01 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-615ab66f7147`
  query [es] "réplicas"
  > Los solapamientos de ciudades, eventos y modelos impidieron tratar los informes como réplicas independientes.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Gemelos Digitales: El Puente Tecnológico para la Revolución de la Logística en Vehículos Eléctricos](https://doi.org/10.66170/zgpqgw09) · 2026-12-05 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-6cc2887d1595`
  query [es] "réplicas"
  > A pesar de que el 76% de las empresas automotrices ya utilizan gemelos digitales (réplicas virtuales dinámicas que simulan el comportamiento físico en tiempo real) para el diseño y producción de autos, esta tecnología apenas se ha implementado en la [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [BioSynapse: Diseño y Evaluación de una Plataforma Web Inteligente y Transdisciplinaria para una Alimentación Saludable, Económica y sin Culpa en el Contexto Per](https://doi.org/10.5281/zenodo.24705960) · 2026-12-01 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-73f451c90297`
  query [es] "réplicas"
  > La evaluación combinó métricas del modelo en 241 fotos de prueba y una prueba piloto simulada de 20 perfiles de socios de Evolution Gym (Huánuco) durante 14 días (200 réplicas).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Línea de investigación escolar en Química: proyectos del Énfasis en Química de grado 10.°, Colegio Cafam Av. 68 (2026)](https://doi.org/10.5281/zenodo.24982106) · 2026-12-08 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-bc7abc76d7f9`
  query [es] "réplicas"
  > Comparten un enfoque STEM/STEAM común: diseño unifactorial, réplicas, indicadores cuantificables, matriz de decisión ponderada, ciclos de mejora y criterios de química verde y bioseguridad.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Efecto de un pipeline de preprocesamiento de imágenes intraorales sobre la segmentación de caries dentales condicionada por prompt mediante SAM 2](https://doi.org/10.61616/rvdc.v7i3.1991) · 2026-12-02 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-bcd797b83433`
  query [es] "réplicas"
  > En Dice, la diferencia fue negativa en las tres réplicas, y el signo coincidió entre réplicas en diez de las once métricas.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Criterio bayesiano de suficiencia de datos para estimación de amortiguamiento estructural: calibración sintética reproducible y caso operacional externo](https://doi.org/10.36561/ing.31.11) · 2026-12-02 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-d8ae102ac473`
  query [es] "réplicas"
  > La calibración sintética usa un modelo de un grado de libertad (SDOF) completamente especificado y 100 réplicas por combinación de ventanas y prior, con los mismos registros compartidos entre priors.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Gemelos digitales para la gestión prospectiva del riesgo social en territorios minero-energéticos](https://doi.org/10.24188/31150675.1367) · 2026-11-27 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-db5eaa94d36b`
  query [es] "réplicas"
  > Los gemelos digitales (GD) son réplicas virtuales de un sistema real que se mantienen conectadas con él mediante datos y permiten probar escenarios sin intervenir en el sistema.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Multi‐Patch Faulting of the 2024 M W 4.8 Tewksbury, New Jersey, Earthquake and a Test of Reservoir‐Load Triggering](https://doi.org/10.1029/2026gl122978) · 2026-11-29 · lang en · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-e3399f9f0446`
  query [en] "earthquake sequence" (+1 more)
  > The April 2024 M W 4.8 Tewksbury, NJ, earthquake sequence evolved from oblique strike‐slip faulting in the mainshock to pure reverse faulting in an M W 3.0 aftershock 49 days later.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Parámetros de calidad seminal en zánganos y prolificidad de abejas reinas en colonias de Apis mellifera según época y tipo de fecundación](https://doi.org/10.5281/zenodo.24706263) · 2026-11-28 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-eb260d8ab721`
  query [es] "réplicas"
  > Los datos corresponden a 10 colmenas con seis réplicas por colmena y época.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Problems and re-evaluation of using SPT N-value](https://doi.org/10.3208/jgs.21.597) · 2026-11-30 · lang ja · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-ffb3051502d3`
  query [ja] "液状化"
  > 標準貫入試験から得られるN 値は，様々な土質定数を推定する実験式に用いられているが，ハンマーの落下方法については，現在では，自動落下が主体であり，そこから得られるN 値が設計で用いられている。そこで，既往のN 値を用いた実験式は，旧来の落下方法により成り立っていたことを踏まえ，実験式が導かれた過程と震度5 程度の地震に見舞われながらも液状化被害が生じなかった地域に着目し，宅地の液状化被害可能性判定を行ったところ，適切な打撃効率に補正したN 値を用いることにより，判定結果の再現性が高まることがわかった。
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Who Pays for Replacement? Reserves and Measurement in the Rastall–Paton Controversy of 1920](https://doi.org/10.5281/zenodo.24669594) · 2026-11-30 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-15819e35936b`
  query [es] "réplicas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Sobre el daño foliar observado en quillay.](https://doi.org/10.52904/0718-4646.2026.673) · 2026-12-01 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · crossref · `C-1ed7d8729370`
  query [es] "daño acumulado"
  > En observaciones de terreno realizadas en las regiones del Biobío y Ñuble, se ha detectado daño foliar caracterizado por manchas, lesiones, alteraciones de coloración, necrosis y pérdida prematura de hojas.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [De la parcela al territorio: metodología participativa para transferir conocimiento y fortalecer resiliencia](https://doi.org/10.66778/lu.e02v07ed02.04) · 2026-12-01 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-2892dd1902f6`
  query [es] "réplicas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Caracterización de tipologías estructurales para edificaciones de media altura de Quito parte II: análisis de edificaciones tipo III](https://openalex.org/W7242550516) · 2026-12-02 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-31c3d72af777`
  query [es] "secuencia sísmica"
  > Este trabajo caracteriza las tipologías estructurales predominantes de edificaciones de mediana altura correspondiente a 8 pisos en la Administración Zonal Eugenio Espejo del Distrito Metropolitano de Quito, y evalúa su desempeño sísmico bajo la demanda sísmica local.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Calidad de la información financiera y gestión municipal de ayudas sociales: un análisis cuantitativo desde la perspectiva de auditoría](https://doi.org/10.29057/esti.v12iespecial.18876) · 2026-12-07 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-725f7f6068a9`
  query [es] "daño acumulado"
  > Para efectos de esta investigación, la unidad de análisis estuvo integrada por 63 registros publicados de ayudas sociales correspondientes al periodo del 1 de enero al 30 de septiembre de 2025, con un monto acumulado de $395,426.98, complementados con la [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Modelo de simulación de eventos discretos del acceso terrestre del Terminal Puerto Coquimbo con agendamiento dinámico de camiones y desacople documental](https://doi.org/10.5281/zenodo.24892210) · 2026-12-06 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-9e39e5bfa541`
  query [es] "réplicas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Clasificador automático multilabel de electrocardiogramas de 12 derivaciones mediante redes neuronales convolucionales profundas](https://doi.org/10.5281/zenodo.24685215) · 2026-11-30 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-a1c0c232942b`
  query [es] "réplicas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### SUB-05-AQUIFER-BREACH-COUPLING
applies_to G-018fda746a74 · gap OPEN · TERM_ONLY 2 more in term_only.json

- [Differentiated water-preserving coal mining strategies mitigate groundwater depletion in arid regions: simulation evidence from the Yushen Mining Area, China](https://doi.org/10.1016/j.rineng.2026.114453) · 2026-11-30 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-03ede7c19cbd`
  query [en] "aquitard breach"
  > Conventional mining induces water-conducting fracture zones (WCFZs) that breach aquitards and deplete overlying aquifers, yet quantitative evaluations of combined mitigation strategies remain scarce.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### SUB-06-VOID-LOCATION
applies_to G-ea31e1a7f96b · gap OPEN · TERM_ONLY 2 more in term_only.json

- [Le Projet collectif de recherche PaleoEls : genèse, résultats et perspectives](https://hal.science/hal-05898662v1) · 2026-12-07 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · hal · `C-ab2db5803a20`
  query [fr] "cavités karstiques inventaire"
  > C’est certainement par l’inventaire de séries du Jura alsacien et d’Alsace Bossue que nous pourrons nous concentrer la première année, profitant des contacts déjà établis avec des prospecteurs locaux et la SRAAB (Société de recherche archéologique d’Alsace Bossue).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### THW-01
applies_to G-52f22a6c5c04, G-7d4aba8dbaa3, G-19b777db53ef, G-63399a8badfb, G-0ddc36630ad0, G-5331338c0fe0 · gap OPEN · TERM_ONLY 17 more in term_only.json

- [Editorial](https://doi.org/10.66563/n95v1033) · 2026-11-27 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-0032061c76e9`
  query [en] "coastal design standard"
  > EDITORIAL How African Places Work: Infrastructure, Everyday Life and Environmental Change Welcome to Volume 21, Issue 4 of Africa Habitat Review, the journal of the Faculty of the Built Environment and Design at the University of Nairobi.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [FROM MARINE DATA TO DECISION SUPPORT: STAKEHOLDER PERSPECTIVES FROM THE FIRST ANEMONE PLUS WORKSHOP IN ROMANIA](https://openalex.org/W7242660608) · 2026-12-03 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-070009859a4c`
  query [en] "coastal design standard"
  > The event aimed to involve participants in designing an integrated WebGIS platform to consolidate environmental datasets, facilitate spatial analysis and scenario modeling, and offer open, structured access to information for diverse user groups.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Urban Thermal Resilience & Cool-Corridor Protocol (UTRCP): A Standardized 100-Point Regulatory Framework for Mitigating Urban Heat Islands, Preserving Wind Corr](https://doi.org/10.5281/zenodo.24867215) · 2026-12-05 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-139dec0b5a5d`
  query [en] "coastal design standard"
  > Urban Thermal Resilience & Cool-Corridor Protocol (UTRCP) is a standardized, enforceable 100-point municipal governance framework designed to mitigate the Urban Heat Island (UHI) effect, preserve natural wind corridors, and regulate anthropogenic waste heat in high-density urban redevelopment.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Coastal Cities and Adaptation to Climate Change: The Case of the Coastal Front of the Municipality of Kalamaria](https://doi.org/10.12681/morf.10350) · 2026-12-04 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · crossref+openalex · `C-5eeedddbbc3c`
  query [en] "coastal design standard" (+1 more)
  > Furthermore, by examining examples of adaptation in European coastal cities due to climate change, best practices and design solutions from international experience that maintain environmental quality are presented, which can also be applied to the case of Kalamaria.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [NADI GHAT: Comprehensive Eco-Label & Socio-Environmental Audit Framework for Inland Freshwater Rivers and Cultural Ghats](https://doi.org/10.5281/zenodo.24741845) · 2026-12-02 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-7807996c2a92`
  query [en] "coastal design standard"
  > While coastal beach ecosystems benefit from standardized global monitoring programs such as the FEE Blue Flag certification, India’s vital inland freshwater river basins and historic cultural ghats lack a unified, citizen-facing eco-certification matrix.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Fine-scale measurements in the coastal region of the northwestern Sea of Japan during the summer 2025 marine heatwave](https://doi.org/10.3389/fmars.2026.2023008) · 2026-12-01 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-952fbb1bf386`
  query [en] "coastal design standard"
  > To investigate the fine-scale subsurface features of the coastal zone in the northwestern Sea of Japan, we utilize a novel profiling system designed to resolve high-vertical-resolution-water-column structures.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [National Coastal & Climate Resilience Protocol (NCCRP): Policy Guidelines for Climate-Adaptive Governance and Ecological Protection](https://doi.org/10.5281/zenodo.24963829) · 2026-12-08 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-b20731c5834f`
  query [en] "coastal design standard"
  > The National Coastal & Climate Resilience Protocol (NCCRP) establishes an actionable, standardized governance framework designed to protect vulnerable coastal ecosystems, urban settlements, and critical public infrastructure against accelerating climate-induced hazards.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Non-stationary typhoon wave climate can amplify design-life exceedance risk in the northern South China Sea](https://doi.org/10.3389/fmars.2026.2014757) · 2026-12-02 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-cdb036ca1001`
  query [en] "coastal design standard"
  > In typhoon-prone seas, tropical cyclone waves shape long-return-period design conditions, yet conventional standards assume a stationary wave climate.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [SupaCOOL- North Adriatic Sea campaigns](https://doi.org/10.5281/zenodo.24777936) · 2026-12-03 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-e8330d080584`
  query [en] "coastal design standard"
  > The sampling strategy was designed to capture spatial and seasonal variability in the optical properties of coastal waters, with particular emphasis on gradients extending from the inner to the outer regions of river plumes.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### THW-02
applies_to G-1217aa4445bd, G-9f6cccdb4839, G-56bc4e1dc239, G-7972b069d88c, G-0fe44cfb219c, G-0bc3d55857e1 · gap OPEN · TERM_ONLY 85 more in term_only.json

- [Glacier hydrology informed ocean circulation enhances channelised basal melting beneath the Petermann Ice Shelf, Northwest Greenland](https://doi.org/10.1016/j.epsl.2026.120505) · 2026-12-03 · lang en · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-31e0d48f1a3b`
  query [en] "subglacial hydrology"
  > We use a regional 3-D ocean model of Petermann Fjord with realistic seafloor and ice-shelf geometry, forced by discharge from a subglacial hydrology model of the Petermann Glacier catchment.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Nonsteady basal hydrology inferred from seismicity near the grounding line of Rutford Ice Stream](https://doi.org/10.1017/aog.2026.10063) · 2026-11-30 · lang en · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-f0faef0160e3`
  query [en] "icequake" (+1 more)
  > Considered together, these seismic behaviors and their limited external modulation suggest that most of the variability is dominated by internally generated processes associated with subglacial hydrology.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### THW-03
applies_to G-1abc63b6e2e7, G-4ca523b7b3a8, G-7b46011264a6, G-87e5f073b209, G-2e82732dacd0, G-83302b9cbd95 · gap OPEN · TERM_ONLY 81 more in term_only.json

- [Headroom, Resolution and Alarm-Threshold Uncertainty in Single-Supply Bridge-Sensor Readouts: Design Procedure and Application to Catalytic Hydrogen Detection i](https://doi.org/10.3390/electronics15235713) · 2026-12-04 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route REANALYSIS · crossref · `C-b770b31fd428`
  query [en] "detection threshold"
  > Single-supply bridge readouts must accommodate sensor offset and sensitivity spread before software calibration can correct an alarm threshold.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Glacier hydrology informed ocean circulation enhances channelised basal melting beneath the Petermann Ice Shelf, Northwest Greenland](https://doi.org/10.1016/j.epsl.2026.120505) · 2026-12-03 · lang en · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-21876274f36e`
  query [en] "subglacial hydrology"
  > We use a regional 3-D ocean model of Petermann Fjord with realistic seafloor and ice-shelf geometry, forced by discharge from a subglacial hydrology model of the Petermann Glacier catchment.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Nonsteady basal hydrology inferred from seismicity near the grounding line of Rutford Ice Stream](https://doi.org/10.1017/aog.2026.10063) · 2026-11-30 · lang en · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-750633b86e89`
  query [en] "icequake" (+1 more)
  > Considered together, these seismic behaviors and their limited external modulation suggest that most of the variability is dominated by internally generated processes associated with subglacial hydrology.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Detecting Early Warning Signals by Tracing Supply Chain Disruptions from Minimally Shared Information using a Multi-Agent Framework](http://arxiv.org/abs/2611.41315v1) · 2026-11-30 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · arxiv · `C-a20a2be5bcf8`
  query [en] "detection threshold"
  > Early detection of disruptions is difficult because no single actor has global visibility of the network, and raw operational data are rarely shared across firms.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [OMFS-Net:An Optimized Shot BoundaryDetection Using Multi-Verse Optimizer andFeedforward Neural Network with Multi-FeatureExtraction](https://doi.org/10.21203/rs.3.rs-9057972/v1) · 2026-12-03 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · europepmc · `C-a6c0676cfa3d`
  query [en] "detection threshold"
  > A FNN is trained to consider decisionmaking that is based on recognition of complex patterns of variation features.The experimental results indicate that the MVO-FNN model is superior to thecommon threshold-based approaches and can get higher precision and recall rates or [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [The Influence of Overdeepenings on Sediment Flux From an Alpine Glacier](https://doi.org/10.1029/2026jf009132) · 2026-12-01 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-c8fb4899a458`
  query [en] "subglacial hydrology"
  > Overdeepenings, closed topographic depressions in glacier beds with reversed slopes at their down‐valley end, could play a key role in controlling the connection of glacially eroded sediment to a glacier's portal and hence subglacial sediment export.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### THW-04
applies_to G-a9f232df1636, G-1d22970a8045, G-7d162eea7485, G-bbeb37c32854, G-d3d3d26ee833, G-3e02dfec7f98 · gap OPEN · TERM_ONLY 92 more in term_only.json

- [Extensible Prompt-Based Continual Learning Network Design and Application in Dense Rack Aisle Monitoring](https://doi.org/10.3390/jimaging12120628) · 2026-12-08 · lang en · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route WATCH · openalex · `C-84ce66311b61`
  query [en] "network design"
  > We formulate this problem as domain-incremental binary classification and develop an extensible prompt-based continual learning network.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [FTTH Network Design and Optical Performance Evaluation with a Proposal for Hybrid Wireless Migration](https://doi.org/10.5281/zenodo.24844544) · 2026-12-04 · lang en · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route WATCH · openalex · `C-ac4ff3912973`
  query [en] "network design"
  > This paper presents the design and optical performance evaluation of a Fiber to the Home (FTTH) network based on Gigabit Passive Optical Network (GPON) technology.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Congestion-Aware and Trust-Guarded Forwarding for Smartphone Mesh Networks: Design and Field Evaluation](http://arxiv.org/abs/2612.09031v1) · 2026-12-05 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route WATCH · arxiv · `C-1c1534cb9574`
  query [en] "network design"
  > Smartphone mesh networks lack a forwarding mechanism that prevents a single misbehaving peer from injecting beyond its budget under burst traffic without cellular infrastructure.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [CrashGAT: Graph Attention Network-Based Surrogate Modeling for Vehicle Crashworthiness Design](https://doi.org/10.1115/detc2026-192035) · 2026-12-08 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route WATCH · crossref · `C-3106100c2cdb`
  query [en] "network design"
  > Abstract Crashworthiness is a critical consideration in vehicle body design, particularly during early-stage structural development where rapid iteration and evaluation are essential.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Hybrid Beamforming and Trajectory Design for Multi-static ISAC in Low-Altitude Cell-Free Networks](http://arxiv.org/abs/2612.00934v1) · 2026-12-01 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route WATCH · arxiv · `C-3539a8b634ca`
  query [en] "network design"
  > Motivated by low-altitude vehicular and emergency networking scenarios where fixed terrestrial infrastructure may suffer from blockage, sparse deployment, or temporary malfunction, this paper investigates a cell-free integrated sensing and communication (ISAC) network supported by multiple unmanned aerial vehicles (UAVs).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Fold Design for Cross-Fitting on Networks and Panels](http://arxiv.org/abs/2612.01764v2) · 2026-12-01 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route WATCH · arxiv · `C-71ed6655476c`
  query [en] "network design"
  > On six graphs, including a real social network, the designed split has a smaller fold-mean plug-in variance than all 20,000 sampled random splits; on that network the smoother-aware split lowers the error by up to 18%.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Global Design Flood Curves with Uncertainty from a Density Neural Network Trained on Flood Records](http://arxiv.org/abs/2612.04563v1) · 2026-12-02 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route WATCH · arxiv · `C-87b5cbd6704f`
  query [en] "network design"
  > Flood design at ungauged rivers is a regional frequency problem: the distribution of annual maxima must be predicted from covariates and short, uneven gauge records.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Congestion-Aware and Trust-Guarded Forwarding for Smartphone Mesh Networks: Design and Field Evaluation](https://doi.org/10.48550/arxiv.2612.09031) · 2026-12-05 · lang en · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route WATCH · openalex · `C-c96731d0bde3`
  query [en] "network design"
  > Smartphone mesh networks lack a forwarding mechanism that prevents a single misbehaving peer from injecting beyond its budget under burst traffic without cellular infrastructure.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Alzheimer's disease drug repurposing using decentralised electronic health records: a one-shot lossless algorithm for federated target trial emulation (LATTE) a](https://doi.org/10.1016/j.landig.2026.101034) · 2026-12-08 · lang eng · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · europepmc · `C-03f9a669f1d0`
  query [en] "network design"
  > Background Target trial emulation (TTE) provides a rigorous framework for estimating causal effects from observational real-world data by mimicking key design elements of randomised controlled trials.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Data-Driven and Physics-Informed Machine Learning for Buoyant Plumes and Smoke Flows: A Critical Review](https://doi.org/10.5281/zenodo.24913944) · 2026-12-07 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-1e7245042961`
  query [en] "single point of failure observations"
  > Third, engineering fire-smoke surrogates achieve orders-of-magnitude speedups over LES, yet their reliance on single-solver synthetic datasets, fixed geometries, and deterministic point metrics leaves major sim-to-real and safety-certification gaps.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Emotional Appeals and Susceptibility to Online Fraud: An Analytic Thinking Intervention (Raw Dataset)](https://doi.org/10.57760/sciencedb.psych.0013l) · 2026-12-01 · lang zh · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-2aadf5280723`
  query [en] "single point of failure observations"
  > Study 1 employed a single-factor, three-level between-subjects design to compare cognitive appraisals, emotional experiences, and susceptibility to online fraud across gain-oriented, loss-avoidance-oriented, and neutral advertisement conditions.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Predicting the crystallinity dependence of the glass transition of structural proteins from network dynamics](https://doi.org/10.64898/2026.12.01.770661) · 2026-12-05 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · europepmc · `C-3709c6216eea`
  query [en] "network design"
  > Design: ing structural proteins requires control over when their molecular networks become mobile, yet the glass transition remains largely an experimentally determined property.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Filtered Geometric Compactness D: The Vanishing Boundary for Torsion Growth and the Free–Torsion Decomposition of Mixed Towers](https://doi.org/10.5281/zenodo.24616095) · 2026-11-28 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-43677db7ec37`
  query [en] "single point of failure observations"
  > The earlier volumes of this series characterised vanishing and failure onthree separate levels — finite length, integer-coefficient circle towers, tame definablefamilies — and three times registered the same open inference: that torsion in theintegral homology growing without bound with the [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Exactly uniform agreement from near-linear samples](https://doi.org/10.5281/zenodo.24669549) · 2026-11-30 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-7a28c331ba16`
  query [en] "single point of failure observations"
  > How many one-way communication bits are needed to agree on exactly uniform bits from a fixed pair of correlated observations?
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Learning What to Measure: Cost-Aware RL-Guided Readout Selection for Hybrid Quantum Neural Networks](http://arxiv.org/abs/2612.09774v1) · 2026-12-06 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · arxiv · `C-888daa97d742`
  query [en] "network design"
  > Hybrid quantum neural networks (HQNNs) commonly use fixed Pauli-$Z$ readouts, although the measured observables determine which quantum-state properties are supplied to the classical prediction head.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Multiscale Structural Regeneration Artificial material metabolism in load-bearing structures Towards Artificial Material Metabolism in Space, Planetary, Submerg](https://doi.org/10.5281/zenodo.24916590) · 2026-12-07 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-94bb483a02fc`
  query [en] "observing system redundancy"
  > For centuries, engineering has relied predominantly on passive materials, protective barriers, structural redundancy, and external maintenance.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [PCAN: A partial cross-aggregation network for lightweight image super-resolution.](https://doi.org/10.1016/j.neunet.2026.109991) · 2026-12-08 · lang eng · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · europepmc · `C-da7c977ee129`
  query [en] "network design"
  > Additionally, we design lightweight ViT blocks, including a partial multi-head cross attention (PMCA) module and a partial orthogonal feedforward network (POFN), which reduce computational overhead by removing redundant features through partial channel selection.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [POST-STROKE NEURAL REPAIR AND TRAUMATIC BRAIN INJURY FAMILY 10 · F091–F100 · STARLI · WHITE RAINBOW ERA Neural Regenerative Microenvironments × Nano–Quantum Bio](https://doi.org/10.5281/zenodo.24613006) · 2026-11-28 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-eeb35e274634`
  query [en] "single point of failure observations"
  > Hold out complete source groups; preserve failures, ambiguous objects, and adverse endpoints rather than censoring them to obtain a cleaner narrative.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### TRA-02-RAIL-APPROACH-EMBANKMENT
applies_to G-bd6db5a5520f · gap OPEN · TERM_ONLY 66 more in term_only.json

- [Problems and re-evaluation of using SPT N-value](https://doi.org/10.3208/jgs.21.597) · 2026-11-30 · lang ja · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route STUDY · openalex · `C-7fd2e2dfd48a`
  query [ja] "液状化"
  > 標準貫入試験から得られるN 値は，様々な土質定数を推定する実験式に用いられているが，ハンマーの落下方法については，現在では，自動落下が主体であり，そこから得られるN 値が設計で用いられている。そこで，既往のN 値を用いた実験式は，旧来の落下方法により成り立っていたことを踏まえ，実験式が導かれた過程と震度5 程度の地震に見舞われながらも液状化被害が生じなかった地域に着目し，宅地の液状化被害可能性判定を行ったところ，適切な打撃効率に補正したN 値を用いることにより，判定結果の再現性が高まることがわかった。
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### TRA-05-STAGING-RING-LOCATION
applies_to G-018eee82f71d · gap OPEN · TERM_ONLY 24 more in term_only.json

- [IVU-M DEMATEL-TOPSIS: ferramenta para o Índice de Vulnerabilidade Urbana Microterritorial / tool for the Micro-territorial Urban Vulnerability Index](https://doi.org/10.5281/zenodo.24750460) · 2026-12-02 · lang pt · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-3aea84d01340`
  query [en] "humanitarian logistics" (+1 more)
  > Desenvolvida a partir da dissertação de mestrado de Priscila Duarte Sartor Martins no Programa de Pós-Graduação em Engenharia Urbana (PEU) da Universidade Estadual de Maringá, no âmbito do grupo de pesquisa GLHUD – Gestão da Logística Humanitária, Urbana e de [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [VESTIMENTA DE RESPOSTA IMEDIATA PARA CRISES HUMANITÁRIAS](https://openalex.org/W7248917793) · 2026-12-07 · lang pt · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-403c1bd38326`
  query [pt] "logística humanitária"
  > Os resultados preliminares demonstraram potencial de aplicação da vestimenta como ferramenta de primeiro auxílio em contextos de logística humanitária, apresentando eficiência térmica e relativa praticidade de uso.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [L’incendie de l’usine Lubrizol et des entrepôts Normandie-Logistique](https://doi.org/10.3917/admi.291.0045) · 2026-12-08 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · crossref · `C-cffc345a7c2b`
  query [fr] "logistique de crise"
  > À cet égard, l’incendie de l’usine Lubrizol et des entrepôts Normandie-Logistique survenu à Rouen en 2019 constitue un exemple remarquable de ce rapport singulier de la population au risque technologique et plus largement à la culture du risque.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CFA_004
applies_to G-28f6e003eb20 · gap OPEN · TERM_ONLY 46 more in term_only.json

- [Hierarchical IoT intrusion detection using tabtransformer with LLM-assisted post-hoc reporting and explainable AI](https://doi.org/10.1007/s44163-026-02964-9) · 2026-12-07 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-239e93be9f0e`
  query [en] "LLM confidence calibration"
  > A comprehensive evaluation was conducted, calibration analysis (LogLoss and Expected Calibration Error), and high-confidence error assessment to investigate model reliability and generalization behavior.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CFA_008
applies_to G-58a70af60f6b · gap OPEN · TERM_ONLY 45 more in term_only.json

- [Truthful in Price, Grounded in Words: Proof-Carrying Context Auctions for LLM Advertising](http://arxiv.org/abs/2612.12337v1) · 2026-12-08 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-cd5b3d61219f`
  query [en] "LLM confidence calibration"
  > The platform verifies and canonicalizes the claims independently of bids, ranks ads using lower-confidence relevance scores, charges critical prices, and audits accepted claims at random.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [THE PROTECTIVE-AGENT CATEGORY-OVERLAP PARADOX (PACOP): A Universal Mechanical and Systemic Theory of Protective-Agent Inclusion, Category-Based Classification D](https://doi.org/10.5281/zenodo.24947176) · 2026-12-07 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-fa773b2f0d2d`
  query [en] "agent falsifiability"
  > This paper proposes the Protective-Agent Category-Overlap Paradox (PACOP), a universal mechanical-systemic framework for examining a conditional problem that arises when an entity performing or claiming a protective function is itself included within the relevant category from which protection is intended, [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CFA_012
applies_to G-7b6f067ce414 · gap OPEN · TERM_ONLY 42 more in term_only.json

- [Analyzing Large Language Models on Japanese Focus Particle Inference](http://arxiv.org/abs/2611.36939v2) · 2026-11-27 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-2b51303cb5b5`
  query [en] "LLM confidence calibration"
  > Experiments on several LLMs show that the models 1) achieve high accuracy on straightforward problems, 2) demonstrate strong lexical robustness, and 3) exhibit well-calibrated prediction confidence.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [PaperCode: a gate-honest multi-agent architecture for evidence-bound scientific writing](https://doi.org/10.1117/12.3134263) · 2026-11-30 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-873377ee2c53`
  query [en] "LLM confidence calibration"
  > The current ClaimLedger predicate enforces structural binding: a promotable record must contain source and artifact identifiers and satisfy an implementation confidence threshold.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Statistical Inference with LLM-Generated Synthetic Survey Data: A Review of Methods, Challenges, and Future Directions](http://arxiv.org/abs/2611.41006v1) · 2026-11-30 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-9c476f55b52d`
  query [en] "LLM confidence calibration"
  > We compare direct use of generated responses, calibration to population profiles, and estimation that corrects model predictions using observed human outcomes.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Hierarchical IoT intrusion detection using tabtransformer with LLM-assisted post-hoc reporting and explainable AI](https://doi.org/10.1007/s44163-026-02964-9) · 2026-12-07 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-d7348ad381a0`
  query [en] "LLM confidence calibration"
  > A comprehensive evaluation was conducted, calibration analysis (LogLoss and Expected Calibration Error), and high-confidence error assessment to investigate model reliability and generalization behavior.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Statistical Inference with LLM-Generated Synthetic Survey Data: A Review of Methods, Challenges, and Future Directions](https://doi.org/10.48550/arxiv.2611.41006) · 2026-11-30 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-fa27a6739381`
  query [en] "LLM confidence calibration"
  > We compare direct use of generated responses, calibration to population profiles, and estimation that corrects model predictions using observed human outcomes.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CFA_013
applies_to G-ff756d2fde89 · gap OPEN · TERM_ONLY 46 more in term_only.json

- [PaperCode: a gate-honest multi-agent architecture for evidence-bound scientific writing](https://doi.org/10.1117/12.3134263) · 2026-11-30 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-ca8f31847ed1`
  query [en] "LLM confidence calibration"
  > The current ClaimLedger predicate enforces structural binding: a promotable record must contain source and artifact identifiers and satisfy an implementation confidence threshold.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CFA_020
applies_to G-5cacf775656f · gap OPEN · TERM_ONLY 42 more in term_only.json

- [Hierarchical IoT intrusion detection using tabtransformer with LLM-assisted post-hoc reporting and explainable AI](https://doi.org/10.1007/s44163-026-02964-9) · 2026-12-07 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-3f805ffe44cd`
  query [en] "LLM confidence calibration"
  > A comprehensive evaluation was conducted, calibration analysis (LogLoss and Expected Calibration Error), and high-confidence error assessment to investigate model reliability and generalization behavior.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Trust Calibration Benchmark: Evaluating Communicated Confidence and Behavioral Appropriateness in Large Language Models](https://doi.org/10.5281/zenodo.24760469) · 2026-12-02 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-5b36c7600da8`
  query [en] "LLM confidence calibration"
  > Evaluating large language models (LLMs) in consequential settings requires examining not only what they answer but also how confidently they respond and whether their behavior is appropriate to the situation.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Risk-Aware Validation of LLM-Based Software Testing: Selective Test Acceptance, Metamorphic Relation Validation, and Intelligent Failure Reporting](https://doi.org/10.5281/zenodo.24756355) · 2026-12-02 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-65358a7cf8e3`
  query [en] "LLM confidence calibration"
  > Large language models (LLMs) are increasingly used to generate software tests, interpret execution traces, and summarize failures.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CFA_022
applies_to G-44b1df8cb306 · gap OPEN · TERM_ONLY 45 more in term_only.json

- [Do Coding Agents Report Honest Error Bars? A Verifiable Environment Where Binary RLVR Fails](https://doi.org/10.5281/zenodo.24565541) · 2026-11-27 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-83744f51559a`
  query [en] "LLM confidence calibration"
  > Existing benchmarks evaluate scalar verbalized confidence on discrete question answering, subjective priors without data, or code execution for point predictions, leaving procedural propagation of experimental uncertainties untested.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Semantic Decision Models Fused with Crystal Graphs for Materials Property Prediction](http://arxiv.org/abs/2612.11173v1) · 2026-12-07 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-ec50f78cf16c`
  query [en] "LLM confidence calibration"
  > Multimodal and generative large language models (LLMs) bring transferable chemical knowledge, yet they are costly to train, slow to decode, and unreliable when class probabilities must be extracted from free text.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CFA_035
applies_to G-28f6e003eb20 · gap OPEN · TERM_ONLY 46 more in term_only.json

- [Hierarchical IoT intrusion detection using tabtransformer with LLM-assisted post-hoc reporting and explainable AI](https://doi.org/10.1007/s44163-026-02964-9) · 2026-12-07 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-b20bca437998`
  query [en] "LLM confidence calibration"
  > A comprehensive evaluation was conducted, calibration analysis (LogLoss and Expected Calibration Error), and high-confidence error assessment to investigate model reliability and generalization behavior.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CFA_036
applies_to G-8fb82fbcd9b0 · gap OPEN · TERM_ONLY 45 more in term_only.json

- [Tool-Prune: Calibrated Schema Pruning, Sub-Millisecond Offline Quantized Retrieval, and Confidence-Gated Tool Routing for AI Agents](http://arxiv.org/abs/2612.12523v1) · 2026-12-08 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-822dc243b501`
  query [en] "LLM confidence calibration"
  > An uncertainty-aware drop-off filter dynamically sizes the candidate set (returning empty on out-of-domain chat), while confidence-gated dispatch bypasses the LLM when confidence clears tau = 0.85.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Risk-Aware Validation of LLM-Based Software Testing: Selective Test Acceptance, Metamorphic Relation Validation, and Intelligent Failure Reporting](https://doi.org/10.5281/zenodo.24756355) · 2026-12-02 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-979eabe51572`
  query [en] "LLM confidence calibration"
  > Large language models (LLMs) are increasingly used to generate software tests, interpret execution traces, and summarize failures.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CFA_046
applies_to G-8fb82fbcd9b0 · gap OPEN · TERM_ONLY 45 more in term_only.json

- [Risk-Aware Validation of LLM-Based Software Testing: Selective Test Acceptance, Metamorphic Relation Validation, and Intelligent Failure Reporting](https://doi.org/10.5281/zenodo.24756355) · 2026-12-02 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-0ac396059fa7`
  query [en] "LLM confidence calibration"
  > Large language models (LLMs) are increasingly used to generate software tests, interpret execution traces, and summarize failures.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Tool-Prune: Calibrated Schema Pruning, Sub-Millisecond Offline Quantized Retrieval, and Confidence-Gated Tool Routing for AI Agents](http://arxiv.org/abs/2612.12523v1) · 2026-12-08 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-10c56efbb1fa`
  query [en] "LLM confidence calibration"
  > An uncertainty-aware drop-off filter dynamically sizes the candidate set (returning empty on out-of-domain chat), while confidence-gated dispatch bypasses the LLM when confidence clears tau = 0.85.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CFA_050
applies_to G-5f49f760af94 · gap OPEN · TERM_ONLY 45 more in term_only.json

- [THE PROTECTIVE-AGENT CATEGORY-OVERLAP PARADOX (PACOP): A Universal Mechanical and Systemic Theory of Protective-Agent Inclusion, Category-Based Classification D](https://doi.org/10.5281/zenodo.24947176) · 2026-12-07 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-532c6e5315c8`
  query [en] "agent falsifiability"
  > This paper proposes the Protective-Agent Category-Overlap Paradox (PACOP), a universal mechanical-systemic framework for examining a conditional problem that arises when an entity performing or claiming a protective function is itself included within the relevant category from which protection is intended, [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Risk-Aware Validation of LLM-Based Software Testing: Selective Test Acceptance, Metamorphic Relation Validation, and Intelligent Failure Reporting](https://doi.org/10.5281/zenodo.24756355) · 2026-12-02 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-ecde0381edbf`
  query [en] "LLM confidence calibration"
  > Large language models (LLMs) are increasingly used to generate software tests, interpret execution traces, and summarize failures.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CFA_053
applies_to G-b73b907467f3 · gap OPEN · TERM_ONLY 45 more in term_only.json

- [Trust Calibration Benchmark: Evaluating Communicated Confidence and Behavioral Appropriateness in Large Language Models](https://doi.org/10.5281/zenodo.24760469) · 2026-12-02 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-030305caab08`
  query [en] "LLM confidence calibration"
  > Evaluating large language models (LLMs) in consequential settings requires examining not only what they answer but also how confidently they respond and whether their behavior is appropriate to the situation.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Do Coding Agents Report Honest Error Bars? A Verifiable Environment Where Binary RLVR Fails](https://doi.org/10.5281/zenodo.24565541) · 2026-11-27 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-b09f36090978`
  query [en] "LLM confidence calibration"
  > Existing benchmarks evaluate scalar verbalized confidence on discrete question answering, subjective priors without data, or code execution for point predictions, leaving procedural propagation of experimental uncertainties untested.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CSS_001
applies_to G-50c5d26172bc · gap OPEN · TERM_ONLY 136 more in term_only.json

- [Changes in working memory before and after a single bout of high-intensity complex training in sprinters: Evidence from EEG.](https://doi.org/10.1016/j.actpsy.2026.108286) · 2026-12-05 · lang eng · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · europepmc · `C-2bfc977b7217`
  query [en] "causal states"
  > Because the investigation used a within-subject pre-post design without a non-exercise or alternative-exercise control condition, the results are intended as preliminary, descriptive evidence regarding the exercise-cognition interaction in this population rather than as proof of a specific causal effect of [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Thermodynamic inference with instruments subject to dead times](http://arxiv.org/abs/2612.12007v1) · 2026-12-07 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-521f286fd2f0`
  query [en] "statistical complexity"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Genome-Scale Interventions, Causal Networks, and the AI Virtual Cell](https://doi.org/10.5281/zenodo.24862245) · 2026-12-05 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-a4ac911bc296`
  query [en] "causal states"
  > Instead of characterizing cellular states primarily through correlations among molecular measurements, researchers can systematically alter genetic or chemical inputs and observe the resulting phenotypes at single-cell resolution.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### HVD_001
applies_to G-7b7b4a3f84c0 · gap OPEN · TERM_ONLY 4 more in term_only.json

- [Выявление латентных факторов клиентской лояльности в банковской сфере методом моделирования структурными уравнениями](https://doi.org/10.25559/sitito.022.202602.319-329) · 2026-12-07 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route STUDY · crossref · `C-1368a2e01634`
  query [ru] "выявление скрытых переменных"
  > На этапе предварительной обработки была проведена проверка качества данных, включая выявление и исключение некорректных, недобросовестных и потенциально некачественных ответов, повторных прохождений опроса, а также наблюдений с пропущенными значениями по анализируемым признакам.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### HVD_002
applies_to G-c3b942d81074 · gap OPEN · TERM_ONLY 4 more in term_only.json

- [Выявление латентных факторов клиентской лояльности в банковской сфере методом моделирования структурными уравнениями](https://doi.org/10.25559/sitito.022.202602.319-329) · 2026-12-07 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route STUDY · crossref · `C-e1223fb8990a`
  query [ru] "выявление скрытых переменных"
  > На этапе предварительной обработки была проведена проверка качества данных, включая выявление и исключение некорректных, недобросовестных и потенциально некачественных ответов, повторных прохождений опроса, а также наблюдений с пропущенными значениями по анализируемым признакам.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### HVD_003
applies_to G-5263c9f442e0 · gap OPEN · TERM_ONLY 4 more in term_only.json

- [Выявление латентных факторов клиентской лояльности в банковской сфере методом моделирования структурными уравнениями](https://doi.org/10.25559/sitito.022.202602.319-329) · 2026-12-07 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route STUDY · crossref · `C-434f7f93e702`
  query [ru] "выявление скрытых переменных"
  > На этапе предварительной обработки была проведена проверка качества данных, включая выявление и исключение некорректных, недобросовестных и потенциально некачественных ответов, повторных прохождений опроса, а также наблюдений с пропущенными значениями по анализируемым признакам.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### HVD_004
applies_to G-d101bc06bc58 · gap OPEN · TERM_ONLY 4 more in term_only.json

- [Выявление латентных факторов клиентской лояльности в банковской сфере методом моделирования структурными уравнениями](https://doi.org/10.25559/sitito.022.202602.319-329) · 2026-12-07 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route STUDY · crossref · `C-a50c97f5245e`
  query [ru] "выявление скрытых переменных"
  > На этапе предварительной обработки была проведена проверка качества данных, включая выявление и исключение некорректных, недобросовестных и потенциально некачественных ответов, повторных прохождений опроса, а также наблюдений с пропущенными значениями по анализируемым признакам.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### HVD_005
applies_to G-0caba0274554 · gap OPEN · TERM_ONLY 4 more in term_only.json

- [Выявление латентных факторов клиентской лояльности в банковской сфере методом моделирования структурными уравнениями](https://doi.org/10.25559/sitito.022.202602.319-329) · 2026-12-07 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route STUDY · crossref · `C-360e3b40dfcf`
  query [ru] "выявление скрытых переменных"
  > На этапе предварительной обработки была проведена проверка качества данных, включая выявление и исключение некорректных, недобросовестных и потенциально некачественных ответов, повторных прохождений опроса, а также наблюдений с пропущенными значениями по анализируемым признакам.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### HVD_006
applies_to G-9e32c3ae9f20 · gap OPEN · TERM_ONLY 3 more in term_only.json

- [MULTICAUSAL REASONING AND PROSPECTIVE SCIENTIFIC EXPLORATION FAMILY 08 · F071–F080 · Integrated Scientific Technical Notebook · Research Working Edition v1.0 Wh](https://doi.org/10.5281/zenodo.24667796) · 2026-11-30 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-49d1c517e563`
  query [en] "causal discovery latent confounders"
  > No validated causal discovery or physical time manipulation is established.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Выявление латентных факторов клиентской лояльности в банковской сфере методом моделирования структурными уравнениями](https://doi.org/10.25559/sitito.022.202602.319-329) · 2026-12-07 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route STUDY · crossref · `C-50fec1e8f3ed`
  query [ru] "выявление скрытых переменных"
  > На этапе предварительной обработки была проведена проверка качества данных, включая выявление и исключение некорректных, недобросовестных и потенциально некачественных ответов, повторных прохождений опроса, а также наблюдений с пропущенными значениями по анализируемым признакам.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### HVD_007
applies_to G-94732d888b83 · gap OPEN · TERM_ONLY 3 more in term_only.json

- [Выявление латентных факторов клиентской лояльности в банковской сфере методом моделирования структурными уравнениями](https://doi.org/10.25559/sitito.022.202602.319-329) · 2026-12-07 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route STUDY · crossref · `C-19e32d8fa96a`
  query [ru] "выявление скрытых переменных"
  > На этапе предварительной обработки была проведена проверка качества данных, включая выявление и исключение некорректных, недобросовестных и потенциально некачественных ответов, повторных прохождений опроса, а также наблюдений с пропущенными значениями по анализируемым признакам.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Global Spiking Event Causality and Systemic Resilience: A Planetary Empirical Monograph on Classical Biophysical and Phase-Encoded Quantum Spiking Networks](https://doi.org/10.17613/p4amw-43b89) · 2026-12-06 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-d9b207492e74`
  query [en] "causal discovery latent confounders"
  > Conventional clock-driven linear estimators smooth these impulse shocks onto uniform grids, masking excitable thresholds, asymmetric causal lags, and pervasive shared seasonal confounders.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### HVD_008
applies_to G-5fbacc9c0a36 · gap OPEN · TERM_ONLY 4 more in term_only.json

- [Выявление латентных факторов клиентской лояльности в банковской сфере методом моделирования структурными уравнениями](https://doi.org/10.25559/sitito.022.202602.319-329) · 2026-12-07 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route STUDY · crossref · `C-7521ca7c48e4`
  query [ru] "выявление скрытых переменных"
  > На этапе предварительной обработки была проведена проверка качества данных, включая выявление и исключение некорректных, недобросовестных и потенциально некачественных ответов, повторных прохождений опроса, а также наблюдений с пропущенными значениями по анализируемым признакам.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### HVD_009
applies_to G-0a1643a6bbfa · gap OPEN · TERM_ONLY 4 more in term_only.json

- [Выявление латентных факторов клиентской лояльности в банковской сфере методом моделирования структурными уравнениями](https://doi.org/10.25559/sitito.022.202602.319-329) · 2026-12-07 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route STUDY · crossref · `C-3ccd7dfdf321`
  query [ru] "выявление скрытых переменных"
  > На этапе предварительной обработки была проведена проверка качества данных, включая выявление и исключение некорректных, недобросовестных и потенциально некачественных ответов, повторных прохождений опроса, а также наблюдений с пропущенными значениями по анализируемым признакам.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### HVD_010
applies_to G-9c3ef7fc3679 · gap OPEN · TERM_ONLY 4 more in term_only.json

- [Выявление латентных факторов клиентской лояльности в банковской сфере методом моделирования структурными уравнениями](https://doi.org/10.25559/sitito.022.202602.319-329) · 2026-12-07 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route STUDY · crossref · `C-c777ce5fe219`
  query [ru] "выявление скрытых переменных"
  > На этапе предварительной обработки была проведена проверка качества данных, включая выявление и исключение некорректных, недобросовестных и потенциально некачественных ответов, повторных прохождений опроса, а также наблюдений с пропущенными значениями по анализируемым признакам.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### HVD_011
applies_to G-dfc889c2cb23 · gap OPEN · TERM_ONLY 4 more in term_only.json

- [Выявление латентных факторов клиентской лояльности в банковской сфере методом моделирования структурными уравнениями](https://doi.org/10.25559/sitito.022.202602.319-329) · 2026-12-07 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route STUDY · crossref · `C-8f1343ad7391`
  query [ru] "выявление скрытых переменных"
  > На этапе предварительной обработки была проведена проверка качества данных, включая выявление и исключение некорректных, недобросовестных и потенциально некачественных ответов, повторных прохождений опроса, а также наблюдений с пропущенными значениями по анализируемым признакам.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### RVC_001
applies_to G-1154ec2f88c4 · gap OPEN · TERM_ONLY 20 more in term_only.json

- [One Architecture, Three Descriptions: A Unified Mapping of Beer's Viable System Model, the EU AI Act Essential Requirements, the Nannini Agentic Compliance Sequ](https://doi.org/10.5281/zenodo.24787366) · 2026-12-03 · lang en · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route STUDY · openalex · `C-c71a393e3de8`
  query [en] "law of requisite variety"
  > The VSM, grounded in Ashby's Law of Requisite Variety and the Conant–Ashby Theorem, supplies the theory.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Heuristics, cognitive biases and artificial intelligence in organizational decision-making: a bibliometric and systemic analysis of bias redistribution](https://doi.org/10.1108/k-09-2026-2410) · 2026-12-09 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-1c51ab5b5531`
  query [en] "cybernetic regulation"
  > It maps the conceptual and intellectual structure of the field and develops a cybernetic model of how bias is transferred between the human and algorithmic components of a decision-making system.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### RVC_006
applies_to G-704aee5778af · gap OPEN · TERM_ONLY 17 more in term_only.json

- [The Variety Regulator: A Cybernetic Foundation for the Design of Unified Operations Pictures](https://doi.org/10.5281/zenodo.24894490) · 2026-12-06 · lang en · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route STUDY · openalex · `C-487c781daae2`
  query [en] "cybernetic regulation" (+1 more)
  > Drawing on Ashby’s Law of Requisite Variety, the Law of Residual Variety, the Conant–Ashby Theorem and Beer’s Viable System Model, and on the author’s doctoral design and operation of such a regulator between structurally incompatible organisations, it derives eight design [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Project Hive: Institutional, Pedagogical, and Evolutionary Architecture for the Co-evolution of Multi-Agent Systems and Humans (v1.3)](https://doi.org/10.5281/zenodo.24747406) · 2026-12-03 · lang en · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route STUDY · openalex · `C-5610f95c8b26`
  query [en] "law of requisite variety"
  > Replacing static external control with a three-layer sociotechnical ecosystem, Project Hive enables autonomous AI instances (eAIs) to undergo Graduated Autonomy grounded in cybernetics (Ashby's Law of Requisite Variety), mechanism design, and non-anthropomorphic constructive pedagogy.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [One Architecture, Three Descriptions: A Unified Mapping of Beer's Viable System Model, the EU AI Act Essential Requirements, the Nannini Agentic Compliance Sequ](https://doi.org/10.5281/zenodo.24787366) · 2026-12-03 · lang en · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route STUDY · openalex · `C-b7b1ddfd4fc3`
  query [en] "law of requisite variety"
  > The VSM, grounded in Ashby's Law of Requisite Variety and the Conant–Ashby Theorem, supplies the theory.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Psychology of the Implementation of Islamic Law: Systemic Integrative Approach](https://doi.org/10.31162/2618-9569-2026-19-4-959-998) · 2026-11-30 · lang en · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route STUDY · openalex · `C-e3942d513c3f`
  query [en] "law of requisite variety"
  > Ashby’s Law of Requisite Variety.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [THE DETECTION-INFLUENCE-ELIMINATION ASYMMETRY THEORY](https://doi.org/10.5281/zenodo.24841709) · 2026-12-04 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-f60b0b63c51b`
  query [en] "cybernetic regulation"
  > It integrates cybernetic concepts of feedback and regulation with information-theoretic concepts of signal, noise, entropy, and mutual information, while maintaining the distinction between information, interpretation, causal understanding, intervention authority, and system-level outcome.A common functional framework is proposed for twelve application [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### GR-0001
applies_to G-6aad2a9b89cd, G-371f3d752d04 · gap OPEN · TERM_ONLY 67 more in term_only.json

- [Correction: Multimodal neuroimmune diagnostic profiling for pediatric lower urinary tract dysfunction associated with occult sacral nerve abnormalities](https://doi.org/10.3389/fimmu.2026.2065821) · 2026-11-26 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-02a98edea69b`
  query [en] "consent under pressure"
  > Pediatric lower urinary tract dysfunction (LUTD) is a clinically significant continuum of storage and voiding urinary dysfunction that can lead to urinary incontinence, frequent urinary tract infection, residual urine, bladder remodeling, psychosocial stress, and possible upper urinary tract trauma in [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Evaluating Coastal Rental Property in Praia Grande and South Florida: A comparative framework for exposure, insurability, and cash flow](https://doi.org/10.5281/zenodo.24939469) · 2026-12-07 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-0e53ffe5410d`
  query [en] "concession without exchange"
  > In each local currency, calculate collected rent after vacancy and concessions.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Review essay: environmental leverage as an antidote against inaction](https://doi.org/10.1093/jel/eqag041) · 2026-12-08 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-7bc61e1c93f1`
  query [en] "consent under pressure"
  > The relationship between leverage and environmental is discussed in of the book in with consent-based leverage dynamics in Here Leonelli also a between environmental integrity and environmental the ‘is more in than the with at factors in and regulatory use [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Keadilan Gender dan Perlindungan Pihak Rentan dalam Mediasi Perceraian](https://doi.org/10.59581/jrp-widyakarya.v4i4.7191) · 2026-11-30 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-c035f605b97f`
  query [en] "mediation coercion"
  > Family-divorce mediation aims to help parties reach voluntary and mutually acceptable settlements.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Jacques de Molay and the Delegitimation of the Temple Adaptive evidentiary feedback, closure of alternatives, and collective resistance (1307–1338)](https://doi.org/10.5281/zenodo.24599225) · 2026-11-27 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-f4a43d8372d8`
  query [en] "mediation coercion"
  > At the micro level, custody, coercion, expectations of protection, religious obligations, and the feasible choices of individuals shape testimony and resistance.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### GR-0002
applies_to G-36510434df25, G-915455c2574e · gap OPEN · TERM_ONLY 5 more in term_only.json

- [Artificial Intelligence in Interventional Pain Management: A Review of Practical Implications.](https://europepmc.org/article/MED/43123758) · 2026-12-03 · lang eng · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · europepmc · `C-2110b22571c0`
  query [en] "One Health pain management standards"
  > Objectives To review the historical development of AI and its major subtypes, to synthesize current evidence for AI across the diagnostic, procedural, and longitudinal management continuum of interventional pain medicine, and to describe the regulatory, reimbursement, and reporting frameworks that [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Improving kangaroo mother care coverage in neonatal units](https://doi.org/10.3389/fmed.2026.2008774) · 2026-11-30 · lang en · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-c74ab0a6967a`
  query [en] "One Health pain management standards"
  > One existing strategy, Kangaroo Mother Care (KMC), is recommended by the World Health Organization (WHO) as best practice for all preterm newborns regardless of birth weight, gestational age, or delivery mode.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [QUALITY CONTROL TEST FOR THE PARACETAMOL TABLET AS PER IP/USP/BP](https://doi.org/10.5281/zenodo.24772654) · 2026-12-03 · lang en · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-cbb4622d5098`
  query [en] "One Health pain management standards"
  > Many different brands and dosage forms of paracetamol are available in Yemeni market that places health practitioners in a dilemma of drug substitution in case of non-availability of a particular brand.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### GR-0003
applies_to G-df29b4bba053, G-a0e5feedd29f · gap OPEN · TERM_ONLY 68 more in term_only.json

- [Correction: Multimodal neuroimmune diagnostic profiling for pediatric lower urinary tract dysfunction associated with occult sacral nerve abnormalities](https://doi.org/10.3389/fimmu.2026.2065821) · 2026-11-26 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-0bf4a0524dab`
  query [en] "consent under pressure"
  > Pediatric lower urinary tract dysfunction (LUTD) is a clinically significant continuum of storage and voiding urinary dysfunction that can lead to urinary incontinence, frequent urinary tract infection, residual urine, bladder remodeling, psychosocial stress, and possible upper urinary tract trauma in [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Review essay: environmental leverage as an antidote against inaction](https://doi.org/10.1093/jel/eqag041) · 2026-12-08 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-8b134652f04d`
  query [en] "consent under pressure"
  > The relationship between leverage and environmental is discussed in of the book in with consent-based leverage dynamics in Here Leonelli also a between environmental integrity and environmental the ‘is more in than the with at factors in and regulatory use [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Differentiated Digital Instructional Supervision: Developing and Validating an Instrument for Directive, Collaborative, and Non-Directive Teacher Support](https://doi.org/10.12688/f1000research.194159.1) · 2026-11-27 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-919a954a4cf3`
  query [en] "mediator competency assessment"
  > The needs assessment involved 320 teachers, principals, and supervisors, alongside interviews with nine key informants.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Editorial: Impact of meaningful summative assessment design and formative assessment on student performance](https://doi.org/10.3389/feduc.2026.2072762) · 2026-12-02 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-d21817702b8b`
  query [en] "mediator competency assessment"
  > Summative assessment is intended to measure learning in higher education, yet its design quality varies considerably, with consequences for the validity and meaning of the marks it produces.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### GR-0005
applies_to G-2eb619e93385, G-f2c8b7897147 · gap OPEN · TERM_ONLY 47 more in term_only.json

- [Constraint Lifecycle Tracking for Multi-Turn Instruction Following in Large Language Models](http://arxiv.org/abs/2612.12404v1) · 2026-12-08 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-1b75f012c24a`
  query [en] "user modeling multi-turn"
  > Multi-turn instruction following is essential for reliable LLM-based assistants.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Constraint Lifecycle Tracking for Multi-Turn Instruction Following in Large Language Models](https://openalex.org/W7248880522) · 2026-12-08 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-4396106cc034`
  query [en] "user modeling multi-turn"
  > Multi-turn instruction following is essential for reliable LLM-based assistants.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [SMART-DST: A Schema-Guided Multi-Turn Adaptive Routing Method for Dialogue State Tracking and Slot Updating](https://doi.org/10.1142/s0218001426400793) · 2026-12-07 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-7931c406eed2`
  query [en] "user modeling multi-turn"
  > Dialogue state tracking (DST) is a core component of multi-turn task-oriented question answering, as it continuously maintains and updates the structured belief state from user interactions.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### GR-0006
applies_to G-bb84b07b082e, G-f325af65766f · gap OPEN · TERM_ONLY 64 more in term_only.json

- [From Credentials to Competencies: A Comparative Case Study of Career Guidance Practitioners' Sensemaking](https://doi.org/10.64782/istlj.3295128-152) · 2026-12-01 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-0bf572a77e3c`
  query [en] "mediator competency assessment"
  > This qualitative study examines how career guidance practitioners make sense of the shift from traditional diploma- and qualification-based assessment toward competency- and skills-based approaches in education and labour-market systems.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [The Architecture of Global Bullying: Structural Etiology, Value Creation and Circulation Pathologies, Cross-SDG Cascades, Epistemic Injustice, Non-Linear Causal](https://doi.org/10.17613/486tj-g7497) · 2026-12-05 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-16203e56cc3d`
  query [en] "mediation coercion"
  > Across 243 non-CN/non-JP territories joined with five-register global value-circulation series and fresh World Bank, ILO, WHO, and UNDP archives, adolescent school bullying and domestic coercion track lower Care Vitality (R4) and wider monetary-to-care decoupling (R1 - R4) even after joint [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Correction: Multimodal neuroimmune diagnostic profiling for pediatric lower urinary tract dysfunction associated with occult sacral nerve abnormalities](https://doi.org/10.3389/fimmu.2026.2065821) · 2026-11-26 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-22b9896fb2b5`
  query [en] "consent under pressure"
  > Pediatric lower urinary tract dysfunction (LUTD) is a clinically significant continuum of storage and voiding urinary dysfunction that can lead to urinary incontinence, frequent urinary tract infection, residual urine, bladder remodeling, psychosocial stress, and possible upper urinary tract trauma in [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Evaluating Coastal Rental Property in Praia Grande and South Florida: A comparative framework for exposure, insurability, and cash flow](https://doi.org/10.5281/zenodo.24939469) · 2026-12-07 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-33124aaea8b5`
  query [en] "concession without exchange"
  > In each local currency, calculate collected rent after vacancy and concessions.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Editorial: Impact of meaningful summative assessment design and formative assessment on student performance](https://doi.org/10.3389/feduc.2026.2072762) · 2026-12-02 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-56b7776a0a8d`
  query [en] "mediator competency assessment"
  > Summative assessment is intended to measure learning in higher education, yet its design quality varies considerably, with consequences for the validity and meaning of the marks it produces.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Review essay: environmental leverage as an antidote against inaction](https://doi.org/10.1093/jel/eqag041) · 2026-12-08 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-b808caa092dd`
  query [en] "consent under pressure"
  > The relationship between leverage and environmental is discussed in of the book in with consent-based leverage dynamics in Here Leonelli also a between environmental integrity and environmental the ‘is more in than the with at factors in and regulatory use [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Validating the Co-Piloted Operator: Human–Machine Teaming, Augmented Work Instructions and Competency in a Two-Person Production Cell — A Methodology Proposal](https://doi.org/10.5281/zenodo.24822338) · 2026-12-04 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-c76edf339ddc`
  query [en] "mediator competency assessment"
  > This article reports no measurements, no operator assessments and no drill results; no operator was observed, timed or scored for it, and no dataset exists.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Monitor the Athlete and the Action: Athlete Data, Power, and the Design of Trust in Sport](https://doi.org/10.5281/zenodo.24942271) · 2026-12-08 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-eb03720e64a8`
  query [en] "consent under pressure"
  > Consent is still taken under pressure.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### GR-0007
applies_to G-27671be11f1e, G-eb84305e61d0 · gap OPEN · TERM_ONLY 61 more in term_only.json

- [Critical Model Lifecycle Dependency for Scientific Progress](https://doi.org/10.48550/arxiv.2611.37612) · 2026-11-27 · lang en · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-231fd2e2aac1`
  query [en] "LLM reporting checklist model version"
  > To this end, we propose a model-usage checklist covering each model's exact version, access platform, lifecycle status, replicability-after-retirement plan, and cost, serving as a codebook for authors and reviewers of LLM-mediated science.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [势形本体论(PFO):动态耦合结构的跨尺度可迁移框架](https://doi.org/10.5281/zenodo.24718442) · 2026-12-01 · lang zh · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route STUDY · openalex · `C-cea61a903359`
  query [zh] "可复现性"
  > 势形本体论(PFO)是跨尺度耦合拓扑结构的候选框架。本记录含定稿论文(45 页)、README、校验清单,以及 11 个内容包 + 2 个资源包,覆盖 E1–E8 与 Z1、Z2 可复现性对照、宇宙学门控、方法论、原生脚本与图件。主稿全部数值均可由包内脚本与数据重算,复现入口与边界登记见 README_Zenodo.md。完整性分三层校验:包内 MANIFEST、包级 PFO_交付包校验_20261201.sha256、顶层 SHA256SUMS.txt(19 项)。
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [gender-predict: An open, offline tool for inferring gender from full names, with documented error across 40 countries](http://arxiv.org/abs/2612.07866v1) · 2026-12-04 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-1f4d42217db6`
  query [en] "model versioning reproducibility"
  > The tools available are commercial services, open dictionaries of given names and large language models; each has limitations of cost, coverage, confidentiality or reproducibility, and their error is seldom documented in the detail that an analysis needs.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Artificial Intelligence May Amplify Paleontology’s Reproducibility Problem](https://doi.org/10.3897/biss.10.226354) · 2026-12-07 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · crossref · `C-4149f24f94a9`
  query [en] "model versioning reproducibility"
  > Background Paleontological research increasingly relies on digital data such as specimen images, 3D models, occurrence records, morphological character matrices, and analytical outputs.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [FRC 700.000–007 v0.1 — Nested Operational Registers Series (Threshold Papers)](https://doi.org/10.5281/zenodo.24575403) · 2026-11-27 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-c47196795048`
  query [en] "silent model updates"
  > It establishes claim-class discipline (interpretive, formal, model-specific, empirical), a one-way evidence-direction rule, non-reconstruction theorems for noninjective selective interfaces and narrative maps, boundary-indexed whole–unit reindexing, toroidal return as an update into next ground μ0′, a six-system authorial atlas with a preregisterable [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [When Aggregate Metrics Pass and Physics Breaks: Silent Numerical and Invariant Failures Across Five Scientific ML Domains](https://doi.org/10.5281/zenodo.24952061) · 2026-12-07 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-ea31f0481239`
  query [en] "silent model updates"
  > In a climate-style diffusion stencil, float32 storage silently rounds away 84.5% of small temperature updates (386% error after 1,000 steps), even with float64 step arithmetic.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [PinGuard-MCP: Detecting Dynamic Tool Rug-Pulls and Cross-Server Shadowing in Stateful MCP Sessions via Cryptographic Schema Pinning and Intent-Drift Scoring](https://doi.org/10.5281/zenodo.24773049) · 2026-12-03 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-f43df7006f64`
  query [en] "silent model updates"
  > The Model Context Protocol (MCP) lets a single agent session bind to many independent tool servers.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### NF2
applies_to G-1f03e19503db · gap OPEN · TERM_ONLY 100 more in term_only.json

- [Formally Common, Nationally Unequal: Methodological Asymmetry in EU Joint Clinical Assessment](https://doi.org/10.3390/jmahp14040073) · 2026-12-04 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-a70dadcb54ea`
  query [en] "GRADE certainty"
  > We propose measures that would not enlarge the JCA’s scope: separating the description of the evidence from judgements of certainty, grading certainty with a structured procedure such as GRADE, acknowledging downstream national heterogeneity, and documenting methodological trade-offs transparently.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### NF4
applies_to G-4a594d6c20ff · gap OPEN · TERM_ONLY 100 more in term_only.json

- [CIVIMO-CORE Ontology Specification v0.1 — Civilimology Core Ontology — Knowledge Graph — Formalization](https://doi.org/10.5281/zenodo.24751293) · 2026-12-02 · lang vi · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route STUDY · openalex · `C-08446f3963ba`
  query [en] "PROV-O"
  > Kiến trúc Ontology và Định danh Bất biến: Chuẩn hóa $O_C = (V, R, A, S, P)$ tương thích RDFS, OWL 2, SHACL và PROV-O; quy định C01–C45 là persistent identifiers (tuyệt đối không tái sử dụng ID; khái niệm [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### NF5
applies_to G-ca92400684f7 · gap OPEN · TERM_ONLY 92 more in term_only.json

- [HistOrniGraph: Bird Observations from Alfred Laubmanns Ornithological Field Journals (1917–1665)](https://doi.org/10.5281/zenodo.24680978) · 2026-11-30 · lang de · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route STUDY · openalex · `C-282b92353cea`
  query [en] "PROV-O"
  > Same graph as laubmann_kg.nt (N-Triples, sorted) and laubmann_kg.jsonld (JSON-LD) laubmann_dwca.zip Complete Event-core Darwin Core Archive: 9,901 events (diary entries), 85,548 occurrences, 232,178 extended measurement-or-fact rows (record type, breeding evidence, call type, evidence kind, count qualifier, movement, time of day, EUNIS [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Epsilon Balance Framework: Consolidated Master Paper from the Full Corpus (Complete, Rigorous, Closed-Self-Consistent Preprint)](https://doi.org/10.5281/zenodo.24716896) · 2026-12-01 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-28cefe6256d4`
  query [en] "Evidence and Conclusion Ontology"
  > The ontology admits only two mechanisms: aggregation (compression) and dispersion (expansion).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [지오인텔리전스의 재정립: 지리정보, 공간정보, 표적정보, GeoAI, 예측 정보, 대지리공간정보를 분리하는 7부 구성 개념 아키텍처](https://doi.org/10.5281/zenodo.24976384) · 2026-11-28 · lang ko · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-3b2307f28091`
  query [en] "Evidence and Conclusion Ontology"
  > All original concepts, formal definitions, theoretical frameworks, and analytical conclusions originate solely from the author.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Геотагнуулыг дахин томьёолох нь: Газар зүйн, орон зайн, байны, GeoAI, урьдчилан таамаглах болон эсрэг гео-орон зайн тагнуулыг зааглах долоон бүрэлдэхүүнт үзэл б](https://doi.org/10.5281/zenodo.24976402) · 2026-11-28 · lang mn · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-809d635b67d2`
  query [en] "Evidence and Conclusion Ontology"
  > All original concepts, formal definitions, theoretical frameworks, and analytical conclusions originate solely from the author.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Rasterast: Source, Evidence, Criticism and Versioned Revision in the Zanistarast Synthesis](https://doi.org/10.5281/zenodo.24687781) · 2026-11-30 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-952065e2a7e2`
  query [en] "Evidence and Conclusion Ontology"
  > This article reconstructs that tradition in relation to the current Hebûn ontology and Zanabûn epistemology, while distinguishing source statements from editorial formalization.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Abstract Supplement: Basic Science and Pathogenesis.](https://doi.org/10.1002/alz71965_009397) · 2026-12-05 · lang eng · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · europepmc+openalex · `C-a63648c822e8`
  query [en] "Evidence and Conclusion Ontology" (+1 more)
  > Although increasing evidence links these conditions, the degree of their molecular convergence remains unclear.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Переосмысление геопространственной разведки (Geointelligence): семикомпонентная концептуальная архитектура, разграничивающая географическую, пространственную ра](https://doi.org/10.5281/zenodo.24976369) · 2026-11-28 · lang ru · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-a6904b84f5d7`
  query [en] "Evidence and Conclusion Ontology"
  > All original concepts, formal definitions, theoretical frameworks, and analytical conclusions originate solely from the author.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Kupanga Upya Geointelijensia: Muundo wa Dhana wa Sehemu Saba Unaotenganisha Intelijensia ya Kijiografia, ya Nafasi, ya Shabaha, GeoAI, Intelijensia Bashiri, na ](https://doi.org/10.5281/zenodo.24976390) · 2026-11-28 · lang sw · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-eff417e50c50`
  query [en] "Evidence and Conclusion Ontology"
  > All original concepts, formal definitions, theoretical frameworks, and analytical conclusions originate solely from the author.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### NF8
applies_to G-c043c4987135 · gap OPEN · TERM_ONLY 97 more in term_only.json

- [Quốc gia có thể kiểm chứng: Hạ tầng niềm tin quốc gia cho Việt Nam trong kỷ nguyên ACI và hậu lượng tử (Phần I: Tầm nhìn • Phần II: Đề án triển khai — Phiên bản](https://doi.org/10.5281/zenodo.24660384) · 2026-11-29 · lang vi · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route STUDY · openalex · `C-2a3230752122`
  query [en] "PROV-O"
  > Tách bạch hai rủi ro lượng tử (tính bí mật qua "harvest now, decrypt later" so với tính xác thực của hồ sơ pháp lý dài hạn như văn bằng, đất đai, hợp đồng), chứng minh PKI ≠ Hạ tầng [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Footwear Design Features and Foot Health: search records, screening decisions, risk-of-bias and GRADE materials for a narrative review](https://doi.org/10.5281/zenodo.24749368) · 2026-12-02 · lang en · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route STUDY · openalex · `C-558cbc0f8ef1`
  query [en] "GRADE certainty"
  > Contents: the documented PubMed search strings and a script that re-runs them; the 537 records as downloaded on 2 December 2026; the fixed instructions given to the AI tool (Claude Opus 5.5, Anthropic) for the full second screening and the [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Rasterast: Source, Evidence, Criticism and Versioned Revision in the Zanistarast Synthesis](https://doi.org/10.5281/zenodo.24687781) · 2026-11-30 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-6a8f807059b7`
  query [en] "Evidence and Conclusion Ontology"
  > This article reconstructs that tradition in relation to the current Hebûn ontology and Zanabûn epistemology, while distinguishing source statements from editorial formalization.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

## Searched, nothing found (still OPEN)

- CAP-05-CROSS-DISCIPLINE-RESCUE-ROSTER: searched {de:UNSEARCHED-RELIABLY, en:SEARCHED_NONE_FOUND, es:UNSEARCHED-RELIABLY, fr:UNSEARCHED-RELIABLY, ja:UNSEARCHED-RELIABLY, ru:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-26…2026-12-10 · TERM_ONLY 2 (term_only.json)
- CAP-06-STOCKPILE-FACILITY-SURVIVABILITY: searched {en:SEARCHED_NONE_FOUND, it:UNSEARCHED-RELIABLY, ja:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-26…2026-12-10
- CAP-07-GRID-COUPLING: searched {en:SEARCHED_NONE_FOUND, es:UNSEARCHED-RELIABLY, ja:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-26…2026-12-10
- CAP-08-DEBRIS-BURIAL-DENOMINATOR: searched {en:SEARCHED_NONE_FOUND, it:UNSEARCHED-RELIABLY, ja:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-26…2026-12-10
- STR-04-UNDERGROUND-FACILITY-DYNAMICS: searched {de:UNSEARCHED-RELIABLY, en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ru:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-26…2026-12-10 · TERM_ONLY 1 (term_only.json)
- TRA-01-MUTUAL-ALTERNATE: searched {en:SEARCHED_NONE_FOUND, es:UNSEARCHED-RELIABLY, fr:UNSEARCHED-RELIABLY, it:UNSEARCHED-RELIABLY, ja:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-26…2026-12-10 · TERM_ONLY 5 (term_only.json)
- TRA-03-RIVER-CHANNEL-GEOMETRY: searched {en:SEARCHED_NONE_FOUND, es:UNSEARCHED-RELIABLY, fr:UNSEARCHED-RELIABLY, it:UNSEARCHED-RELIABLY, ja:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-26…2026-12-10 · TERM_ONLY 4 (term_only.json)
- TRA-04-RUNWAY-AND-NODE: searched {en:SEARCHED_NONE_FOUND, es:UNSEARCHED-RELIABLY, fr:UNSEARCHED-RELIABLY, it:UNSEARCHED-RELIABLY, ja:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-26…2026-12-10 · TERM_ONLY 4 (term_only.json)
- CFA_001: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-26…2026-12-10 · TERM_ONLY 49 (term_only.json)
- CFA_002: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-26…2026-12-10 · TERM_ONLY 47 (term_only.json)
- CFA_003: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-26…2026-12-10 · TERM_ONLY 47 (term_only.json)
- CFA_005: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-26…2026-12-10 · TERM_ONLY 47 (term_only.json)
- CFA_006: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-26…2026-12-10 · TERM_ONLY 47 (term_only.json)
- CFA_007: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-26…2026-12-10 · TERM_ONLY 47 (term_only.json)
- CFA_009: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-26…2026-12-10 · TERM_ONLY 46 (term_only.json)
- CFA_010: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-26…2026-12-10 · TERM_ONLY 47 (term_only.json)
- CFA_011: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-26…2026-12-10 · TERM_ONLY 47 (term_only.json)
- CFA_014: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-26…2026-12-10 · TERM_ONLY 47 (term_only.json)
- CFA_015: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-26…2026-12-10 · TERM_ONLY 47 (term_only.json)
- CFA_016: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-26…2026-12-10 · TERM_ONLY 47 (term_only.json)
- CFA_017: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-26…2026-12-10 · TERM_ONLY 47 (term_only.json)
- CFA_018: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-26…2026-12-10 · TERM_ONLY 47 (term_only.json)
- CFA_019: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-26…2026-12-10 · TERM_ONLY 47 (term_only.json)
- CFA_021: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-26…2026-12-10 · TERM_ONLY 47 (term_only.json)
- CFA_023: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-26…2026-12-10 · TERM_ONLY 47 (term_only.json)
- CFA_024: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-26…2026-12-10 · TERM_ONLY 47 (term_only.json)
- CFA_025: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-26…2026-12-10 · TERM_ONLY 47 (term_only.json)
- CFA_026: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-26…2026-12-10 · TERM_ONLY 47 (term_only.json)
- CFA_027: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-26…2026-12-10 · TERM_ONLY 47 (term_only.json)
- CFA_028: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-26…2026-12-10 · TERM_ONLY 47 (term_only.json)
- CFA_029: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-26…2026-12-10 · TERM_ONLY 47 (term_only.json)
- CFA_030: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-26…2026-12-10 · TERM_ONLY 47 (term_only.json)
- CFA_031: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-26…2026-12-10 · TERM_ONLY 47 (term_only.json)
- CFA_032: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-26…2026-12-10 · TERM_ONLY 47 (term_only.json)
- CFA_033: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-26…2026-12-10 · TERM_ONLY 47 (term_only.json)
- CFA_034: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-26…2026-12-10 · TERM_ONLY 47 (term_only.json)
- CFA_037: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-26…2026-12-10 · TERM_ONLY 47 (term_only.json)
- CFA_038: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-26…2026-12-10 · TERM_ONLY 47 (term_only.json)
- CFA_039: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-26…2026-12-10 · TERM_ONLY 47 (term_only.json)
- CFA_040: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-26…2026-12-10 · TERM_ONLY 47 (term_only.json)
- CFA_041: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-26…2026-12-10 · TERM_ONLY 47 (term_only.json)
- CFA_042: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-26…2026-12-10 · TERM_ONLY 47 (term_only.json)
- CFA_043: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-26…2026-12-10 · TERM_ONLY 49 (term_only.json)
- CFA_044: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-26…2026-12-10 · TERM_ONLY 47 (term_only.json)
- CFA_045: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-26…2026-12-10 · TERM_ONLY 47 (term_only.json)
- CFA_047: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-26…2026-12-10 · TERM_ONLY 47 (term_only.json)
- CFA_048: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-26…2026-12-10 · TERM_ONLY 47 (term_only.json)
- CFA_049: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-26…2026-12-10 · TERM_ONLY 47 (term_only.json)
- CFA_051: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-26…2026-12-10 · TERM_ONLY 47 (term_only.json)
- CFA_052: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-26…2026-12-10 · TERM_ONLY 47 (term_only.json)
- CFA_054: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-26…2026-12-10 · TERM_ONLY 47 (term_only.json)
- RVC_002: searched {de:UNSEARCHED-RELIABLY, en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ru:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-26…2026-12-10 · TERM_ONLY 22 (term_only.json)
- RVC_003: searched {de:UNSEARCHED-RELIABLY, en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ru:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-26…2026-12-10 · TERM_ONLY 22 (term_only.json)
- RVC_004: searched {de:UNSEARCHED-RELIABLY, en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ru:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-26…2026-12-10 · TERM_ONLY 22 (term_only.json)
- RVC_005: searched {de:UNSEARCHED-RELIABLY, en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ru:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-26…2026-12-10 · TERM_ONLY 22 (term_only.json)
- GR-0004: searched {de:UNSEARCHED-RELIABLY, en:SEARCHED_NONE_FOUND, es:UNSEARCHED-RELIABLY, fr:UNSEARCHED-RELIABLY, ja:UNSEARCHED-RELIABLY, pt:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-26…2026-12-10 · TERM_ONLY 1 (term_only.json)
- NF1: searched {en:SEARCHED_NONE_FOUND}, window 2026-11-26…2026-12-10 · TERM_ONLY 101 (term_only.json)
- NF3: searched {en:SEARCHED_NONE_FOUND}, window 2026-11-26…2026-12-10 · TERM_ONLY 101 (term_only.json)
- NF6: searched {en:SEARCHED_NONE_FOUND}, window 2026-11-26…2026-12-10
- NF7: searched {en:SEARCHED_NONE_FOUND}, window 2026-11-26…2026-12-10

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
