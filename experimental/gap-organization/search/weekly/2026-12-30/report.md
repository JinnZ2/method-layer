# Gap search 2026-12-16 … 2026-12-30 (PROPOSED, unreviewed)

Every row is a CANDIDATE: lexical match on title + abstract, read depth SNIPPET/ABSTRACT,
so CANDIDATE is the ceiling. Order within a gap (declared sort key, not relevance): basis
queries_en before term_set, then match strength PHRASE_IN_TITLE > ALL_IN_TITLE >
PHRASE_IN_ABSTRACT > ALL_IN_TITLE_PLUS_ABSTRACT. Audit decides FILLED / PARTIAL / reject (with reason) in
`search/audit.jsonl`; this file is never edited by the loop. A gap with nothing found is
still OPEN: "searched {langs, venues, date}", never "no evidence exists".

```
records 104 · jobs 1796 · saved 1796 · NOT_RUN 0 · returned 16646 · matched 2090 · candidates 462 on 61 records · TERM_ONLY 5082 (term_only.json)
removed {"NO_MATCH": 14299, "NO_TITLE": 243, "OUT_OF_WINDOW": 14, "SEEN_IN_EARLIER_RUN": 0}
language states {"CANDIDATES": 95, "SEARCHED_NONE_FOUND": 53, "UNSEARCHED-RELIABLY": 358}
OpenAlex RUN
```

## Candidates per gap

### CAP-01-STAGING-AS-PRODUCTION
applies_to G-f3813f56b2af · gap OPEN · TERM_ONLY 62 more in term_only.json

- [Políticas de ciencia, tecnología e innovación en salud durante la pandemia: los casos del Kit Serocovid-Federal y el test Ela-Chemstrip Covid-19](https://doi.org/10.5281/zenodo.25305231) · 2026-12-16 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-6a44c28f5c50`
  query [es] "capacidad productiva de emergencia"
  > La pandemia de COVID-19 puso a prueba la capacidad de gestionar recursos y generar soluciones frente a una emergencia sanitaria inédita.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Ciencia pública al servicio de la salud: Laboratorio de Preparados Magistrales del Hospital de Junín de los Andes](https://openalex.org/W7252974386) · 2026-12-17 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-c1878f9632d2`
  query [es] "capacidad productiva de emergencia"
  > El artículo releva la capacidad científica y productiva del Laboratorio de Preparados Magistrales del Hospital de Junín de los Andes y su Anexo en San Martín de los Andes (Región de los Lagos).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [How Fast Websites, Local SEO & Custom CRM Drive Business Growth in Indore (2026 Guide)](https://doi.org/10.5281/zenodo.25372567) · 2026-12-18 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-e1beb3e8679b`
  query [en] "surge manufacturing"
  > Whether you run a manufacturing unit in Pithampur, a healthcare clinic, a real estate firm, or a coaching institute, over 60% of mobile and paid ad visitors leave a website if it takes more than 3 seconds to load.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Percepción del riesgo climático y estrategias de adaptación en la agricultura familiar campesina e indígena asociada a INDAP: un análisis cualitativo territoria](https://doi.org/10.58011/1wew-j8ac) · 2026-12-28 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-feacb6670197`
  query [es] "capacidad productiva de emergencia"
  > La agricultura familiar campesina e indígena (AFCI) enfrenta crecientes amenazas climáticas que comprometen su continuidad productiva y seguridad alimentaria.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CAP-02-CAPABILITY-ON-RAMP
applies_to G-c343a45ae60c · gap OPEN · TERM_ONLY 55 more in term_only.json

- [Paper: An Interdependence Model of Food, Currency, and Security in East Asia — De-escalation on the Korean Peninsula through Agricultural Labor Complementation ](https://doi.org/10.5281/zenodo.25469713) · 2026-12-21 · lang en · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route WATCH · openalex · `C-6ef84557e491`
  query [en] "emergency production capacity"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Percepción del riesgo climático y estrategias de adaptación en la agricultura familiar campesina e indígena asociada a INDAP: un análisis cualitativo territoria](https://doi.org/10.58011/1wew-j8ac) · 2026-12-28 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · openalex · `C-00943459af8d`
  query [es] "capacidad productiva de emergencia"
  > La agricultura familiar campesina e indígena (AFCI) enfrenta crecientes amenazas climáticas que comprometen su continuidad productiva y seguridad alimentaria.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [The Renewal of Intellectual Inheritance: Artificial Intelligence and the Work of the Next Editor](https://doi.org/10.5281/zenodo.25636273) · 2026-12-25 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-2ef2cb3dda46`
  query [en] "disaster support agreements"
  > In 2025, the United States government discontinued its forty-five-year practice of maintaining a national record of weather and climate disasters causing at least one billion dollars in damage.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Financial Resilience of Manufacturing Firms amid Macroeconomic Dynamics: A Narrative Study of Crisis Experiences, 2016–2025](https://openalex.org/W7254393715) · 2026-12-23 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-3a0c729c85c2`
  query [en] "surge manufacturing"
  > Between 2016 and 2025, Indonesian manufacturing firms endured a dense sequence of macroeconomic shocks: rupiah depreciation (2018), the COVID-19 contraction (2020), commodity and inflation surges (2022), tight monetary policy with a weak rupiah (2023–2024), and US reciprocal tariffs (2025).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Seq 721_ Primary Archival Provenance of Real-Time Optimization (RTO) as Non-Destructive Constraint Governance (March 30, 2025 Technical Synopsis Drafts): Termin](https://doi.org/10.5281/zenodo.25696221) · 2026-12-27 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-48a6231a9948`
  query [en] "disaster support agreements"
  > Departing from conventional industrial RTO focused solely on economic throughput, the drafts formulate an optimization architecture across disaster response, conflict avoidance, and clinical decision support that prunes action trajectories carrying severe human or environmental harm early in the computational search—serving [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Disaster Recovery Plan (DRP) Multi-Site Operations: Template Example for Cybersecurity Professionals](https://doi.org/10.6084/m9.figshare.35488546) · 2026-12-24 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-771e9fe4ce19`
  query [en] "disaster support agreements"
  > This publication presents a comprehensive Disaster Recovery Plan (DRP) designed to support disaster preparedness, emergency response, business continuity, and organizational resilience within a multi-site manufacturing environment.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Financial Resilience of Manufacturing Firms amid Macroeconomic Dynamics: A Narrative Study of Crisis Experiences, 2016–2025](https://doi.org/10.61132/icmeb.v3i2.404) · 2026-12-23 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-94c194e96ef8`
  query [en] "surge manufacturing"
  > Between 2016 and 2025, Indonesian manufacturing firms endured a dense sequence of macroeconomic shocks: rupiah depreciation (2018), the COVID-19 contraction (2020), commodity and inflation surges (2022), tight monetary policy with a weak rupiah (2023–2024), and US reciprocal tariffs (2025).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Ciencia pública al servicio de la salud: Laboratorio de Preparados Magistrales del Hospital de Junín de los Andes](https://openalex.org/W7252974386) · 2026-12-17 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · openalex · `C-9d0631c62a09`
  query [es] "capacidad productiva de emergencia"
  > El artículo releva la capacidad científica y productiva del Laboratorio de Preparados Magistrales del Hospital de Junín de los Andes y su Anexo en San Martín de los Andes (Región de los Lagos).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Scale Divergence, Restricted-Duty Absorption, and Recordkeeping Artifacts in U.S. Industrial Workplace Injuries: Count-Offset Econometric Evidence from 2.27 Mil](https://doi.org/10.5281/zenodo.25612648) · 2026-12-24 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-c61af5c15e20`
  query [en] "surge manufacturing"
  > Manufacturing IRR = 1.482, p = 6.85e-9; 4.19× surge to 3.668/200k hrs and 78.74% restricted-duty DJTR/DART routing at 1,000+-worker hubs), while Acute Contact remained flat (IRR = 0.955).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Políticas de ciencia, tecnología e innovación en salud durante la pandemia: los casos del Kit Serocovid-Federal y el test Ela-Chemstrip Covid-19](https://doi.org/10.5281/zenodo.25305231) · 2026-12-16 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · openalex · `C-c962ca05f010`
  query [es] "capacidad productiva de emergencia"
  > La pandemia de COVID-19 puso a prueba la capacidad de gestionar recursos y generar soluciones frente a una emergencia sanitaria inédita.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Geopolitical Risk and Maritime Oil Supply Disruptions: A Contingency Procurement Framework for U.S. Energy Firms](https://doi.org/10.65150/ep-gjetr/v2e12/2026-03) · 2026-12-21 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-e017cb836560`
  query [en] "emergency production capacity"
  > National energy abundance has not protected refiners that depend on waterborne medium sour crude, particularly on the West Coast, which is weakly connected to domestic production.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CAP-03-GRADUATED-FABRICATION-RESPONSE
applies_to G-890b01039c33 · gap OPEN · TERM_ONLY 52 more in term_only.json

- [Paper: An Interdependence Model of Food, Currency, and Security in East Asia — De-escalation on the Korean Peninsula through Agricultural Labor Complementation ](https://doi.org/10.5281/zenodo.25469713) · 2026-12-21 · lang en · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route ASSEMBLY · openalex · `C-885a1e9e6f30`
  query [en] "emergency production capacity"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Fuel Pump Surge Control: Minimizing Sloshing Effects in a Formula SAE Prototype through Fuel Tank Geometry Design and Data Evaluation](https://doi.org/10.4271/2026-36-0411) · 2026-12-18 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-087dd3143950`
  query [en] "surge manufacturing"
  > This paper presents a comprehensive analysis of the surge issues encountered by the Formula UFSM team during the 19th FSAEB competition, detailing the design process and validation of a new fuel tank developed to mitigate the adverse effects of fuel [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [How Fast Websites, Local SEO & Custom CRM Drive Business Growth in Indore (2026 Guide)](https://doi.org/10.5281/zenodo.25372567) · 2026-12-18 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-2182387005a3`
  query [en] "surge manufacturing"
  > Whether you run a manufacturing unit in Pithampur, a healthcare clinic, a real estate firm, or a coaching institute, over 60% of mobile and paid ad visitors leave a website if it takes more than 3 seconds to load.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Experimental Investigation on the Performance of Masonry Walls Made of Concrete Units with Plastic Waste Aggregates](https://doi.org/10.3390/su0004650499) · 2026-12-22 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-24e98fe067d3`
  query [en] "emergency production capacity"
  > The growing and uncontrolled accumulation of plastic waste has emerged as an environmental emergency requiring effective strategies to mitigate the associated threats.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Disaster Response and Rescue Tactics: Planning, Management, and Coordination](https://doi.org/10.5281/zenodo.25577278) · 2026-12-23 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-275db04df620`
  query [en] "emergency production capacity"
  > Drought is no longer viewed primarily as an agricultural problem, but is treated as a slow-onset, cascading and systemic hazard that can simultaneously threaten water supply, food production, energy, ecosystems, health and fire safety.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Percepción del riesgo climático y estrategias de adaptación en la agricultura familiar campesina e indígena asociada a INDAP: un análisis cualitativo territoria](https://doi.org/10.58011/1wew-j8ac) · 2026-12-28 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route ASSEMBLY · openalex · `C-2cec476aebbe`
  query [es] "capacidad productiva de emergencia"
  > La agricultura familiar campesina e indígena (AFCI) enfrenta crecientes amenazas climáticas que comprometen su continuidad productiva y seguridad alimentaria.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Ciencia pública al servicio de la salud: Laboratorio de Preparados Magistrales del Hospital de Junín de los Andes](https://openalex.org/W7252974386) · 2026-12-17 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route ASSEMBLY · openalex · `C-4a4290bc1641`
  query [es] "capacidad productiva de emergencia"
  > El artículo releva la capacidad científica y productiva del Laboratorio de Preparados Magistrales del Hospital de Junín de los Andes y su Anexo en San Martín de los Andes (Región de los Lagos).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [The Renewal of Intellectual Inheritance: Artificial Intelligence and the Work of the Next Editor](https://doi.org/10.5281/zenodo.25636273) · 2026-12-25 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-63996f6e8e95`
  query [en] "disaster support agreements"
  > In 2025, the United States government discontinued its forty-five-year practice of maintaining a national record of weather and climate disasters causing at least one billion dollars in damage.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Geopolitical Risk and Maritime Oil Supply Disruptions: A Contingency Procurement Framework for U.S. Energy Firms](https://doi.org/10.65150/ep-gjetr/v2e12/2026-03) · 2026-12-21 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-97e528a27161`
  query [en] "emergency production capacity"
  > National energy abundance has not protected refiners that depend on waterborne medium sour crude, particularly on the West Coast, which is weakly connected to domestic production.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Rest as an ecological gesture](https://doi.org/10.3389/fclim.2026.1839090) · 2026-12-18 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-9b2fa7933a0e`
  query [en] "emergency production capacity"
  > Situated within the climate emergency and the accelerated rhythms of production that characterize the Anthropocene, the discussion approaches rest as a practice capable of reorganizing relationships between body, time, environment, and collective life.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Políticas de ciencia, tecnología e innovación en salud durante la pandemia: los casos del Kit Serocovid-Federal y el test Ela-Chemstrip Covid-19](https://doi.org/10.5281/zenodo.25305231) · 2026-12-16 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route ASSEMBLY · openalex · `C-c162227cf36d`
  query [es] "capacidad productiva de emergencia"
  > La pandemia de COVID-19 puso a prueba la capacidad de gestionar recursos y generar soluciones frente a una emergencia sanitaria inédita.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Editorial: Promoting sustainable urban development: cultivating climate-resilient cities and nurturing an environmentally conscious lifestyle](https://doi.org/10.3389/frsc.2026.2018289) · 2026-12-22 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-c8965e3d9b83`
  query [en] "emergency production capacity"
  > Hobaek B, Plassnig S, Fürst K, Adam HN, Braaten HFV, Baek K, Grønstad C, Hurley R, Larssen T, Lin Y, Nesheim I, Nizzetto L, Olsen M and Steindal EH (2026) reflect on two decades of scientific capacity development.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [The role of international organizations in the global food security system](https://doi.org/10.36887/2415-8453-2026-4-4) · 2026-12-18 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-d1bfb9c567f9`
  query [en] "emergency production capacity"
  > The paper proposes a functional-temporal approach to coordinating international support, combining early warning, emergency aid, and the restoration of productive capacity with a division of responsibilities among institutions.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Scale Divergence, Restricted-Duty Absorption, and Recordkeeping Artifacts in U.S. Industrial Workplace Injuries: Count-Offset Econometric Evidence from 2.27 Mil](https://doi.org/10.5281/zenodo.25612648) · 2026-12-24 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-e927bb5f2c58`
  query [en] "surge manufacturing"
  > Manufacturing IRR = 1.482, p = 6.85e-9; 4.19× surge to 3.668/200k hrs and 78.74% restricted-duty DJTR/DART routing at 1,000+-worker hubs), while Acute Contact remained flat (IRR = 0.955).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CAP-04-RESPONDER-SCENARIO-MISMATCH
applies_to G-7b27f6d79b75 · gap OPEN · TERM_ONLY 25 more in term_only.json

- [AI adoption for socially sustainable humanitarian supply chains: evidence from a case-based analysis](https://doi.org/10.1108/bij-01-2026-0049) · 2026-12-25 · lang en · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-0a5c39e9ccad`
  query [en] "humanitarian logistics"
  > Grounded in the technology–organization–environment (TOE) framework, the study aims to identify critical impediments to AI adoption and explore their causal interrelationships within a humanitarian context, thereby supporting socially sustainable humanitarian logistics decision-making.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Exploring Critical Success Factors for Logistics Operations in Disaster Relief: A 5M Framework–Driven Case Study of Taman Sri Muda](https://doi.org/10.12688/f1000research.173581.2) · 2026-12-17 · lang VOID · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route REANALYSIS · europepmc · `C-7fa428851d5e`
  query [en] "humanitarian logistics"
  > This challenge has severe impact on the disaster response specifically humanitarian logistics operations.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Mission post-sismique AFPS au Venezuela. De la préparation de mission à l’acquisition de données terrains et numériques en équipe pluridisciplinaire et hybride](https://hal.science/hal-05913354v1) · 2026-12-17 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · hal · `C-00f43fa1f776`
  query [fr] "logistique de crise"
  > La diversité des spécialités représentées au sein de ces équipes couvre tout le spectre de la catastrophe : de la gestion de crise et des techniques de secours aux victimes à la gestion des déchets post-séismes, en passant par les [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [L'avenir de la cause des réfugiés à l'épreuve des fractures mondiales : analyse croisée du corpus onusien, de la géopolitique démographique, de la pensée comple](https://doi.org/10.5281/zenodo.25418447) · 2026-12-19 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-5a3c18597580`
  query [fr] "logistique de crise"
  > Dans un ordre mondial traversé par la crispation des souverainetés, la « bunkerisation » des frontières, les asymétries démographiques Nord-Sud, l'attrition des financements volontaires multilatéraux et la polarisation des régimes discursifs, la cause des réfugiés connaît une crise paradigmatique qui [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [IMPACT DE LA GUERRE AU SOUDAN SUR LES INTERVENTIONS DES ONG AU TCHAD : ADAPTATION ORGANISATIONNELLE, COORDINATION ET RÉSILIENCE HUMANITAIRE](https://doi.org/10.5281/zenodo.25281657) · 2026-12-16 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-67b5d9904a4c`
  query [fr] "logistique de crise"
  > Cette étude vise à analyser l’impact de cette crise sur l’intervention des organisations non gouvernementales (ONG) au Tchad et les transformations organisationnelles et managériales qu’elle entraîne.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Le fleuve Congo comme artère migratoire : impact des baleinières dans l’exode rural vers Kinshasa](https://doi.org/10.68996/mesrids.6548) · 2026-12-27 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-69e9118a7325`
  query [fr] "logistique de crise"
  > Dans un contexte marqué par la dégradation du réseau routier, l’insuffisance des infrastructures de transport et l’enclavement de plusieurs territoires, le fleuve Congo s’impose comme une artère logistique majeure, à la fois économique, sociale et migratoire.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### SCR-01-TERRAIN-IMPOUNDMENT-SCREEN
applies_to G-8d6af07ac3a2 · gap OPEN · TERM_ONLY 41 more in term_only.json

- [Active Exterior Obstructions, Inverse-Shell Return Bounds, Compensated Turning Centres, Ring-Current Circulation, Retarded Recoil, Center-Impulse Ordering, Over](https://doi.org/10.5281/zenodo.25693352) · 2026-12-27 · lang en · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route STUDY,WATCH · openalex · `C-39d90642fce9`
  query [en] "impulse wave"
  > Package 611 (Theorems 12.1–12.2): Ordered wave-map transfer, repeatable readout (work ≥ 4m²G²/L per transverse area), exact reversal erasure, and open-3D plateau lift.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Nonlinear Long-Wave Escape, False Three-Width Returns, Sine-Gordon Angle Refocusing, Free-Column Counterpropagating Encounters, One-Sided Scale Drift, Contact P](https://doi.org/10.5281/zenodo.25460985) · 2026-12-20 · lang en · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route STUDY,WATCH · openalex · `C-5491c1d639e6`
  query [en] "impulse wave"
  > Nonlinear long-wave escape, opposite-winding regular amplitude zeros, and compression rebounds (Package 502; Theorems 2.1–2.2; Tables 1–6): Enlarging the helical-meridional spatial period (k = 2, s = 4/5, H = 5/3, T = 6.03222498496, q = 0.863251604728, d = −1.91580174921, growth [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Six Hours to Suriname: The 66 Ma Chicxulub Tsunami, Mass Transport and the Petroleum Systems of Blocks 58, 52 and the South-East Golden Lane](https://doi.org/10.5281/zenodo.25716256) · 2026-12-28 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY,WATCH · openalex · `C-123700e47313`
  query [en] "slope above reservoir"
  > The exposed rock was the top of the Maastrichtian: the Nickerie Formation at the coast, the New Amsterdam Formation on the Guyana shelf, and the youngest Maastrichtian beds of the outer shelf and upper slope.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Virtual-to-Real Graviton-Exchange Model: Predicting Gravity Shielding and the Absence of Gravitational-Wave Lensing](https://doi.org/10.5281/zenodo.25701910) · 2026-12-28 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY,WATCH · openalex · `C-4ab7059cd859`
  query [en] "impulse wave"
  > This conversion event is postulated to produce correlated, equal and opposite momentum impulses on the emitting and receiving bodies.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Petro-geochemical Characteristics of Jalovchat Gabbroid Intrusive (The Caucasus)](https://doi.org/10.52340/pajig.2010.125.22) · 2026-12-16 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY,WATCH · openalex · `C-6b2f35a471e9`
  query [en] "slope above reservoir"
  > The Jalovchat gabbroid intrusive is exposed on the northern and southern slopes of the axial part of the Greater Caucasus Main range, on about 25km2 area.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Late Cenozoic Volcanism of Interfluve Mtkvari (Kura)-Araxi](https://doi.org/10.52340/pajig.2010.125.15) · 2026-12-16 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY,WATCH · openalex · `C-a50f65202db6`
  query [en] "slope above reservoir"
  > Characteristic feature of the region are numerous intermountain depressions and basin now represented by lakes and half-dried marshes (Cildir, Taparavani, Aktas, Khandjaly,, Ardahan etc.) The region is distinguished by very high topography – the greater part is more than 2000 [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [INVESTIGATION OF SUBMARINE LANDSLIDE TSUNAMI IN STRATIFIED SEDIMENTS ON GENTLE SLOPES](https://doi.org/10.9753/icce.v39.waves.11) · 2026-12-22 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY,WATCH · crossref · `C-ad973211f82e`
  query [en] "landslide-generated tsunami"
  > Landslide tsunamis, a type of non-seismic tsunami, have drawn increasing attention due to their potential for severe local damage.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### SCR-02-HAZARD-CLASS-CURRENCY
applies_to G-7d62d5686c51 · gap OPEN · TERM_ONLY 89 more in term_only.json

- [为什么一座水库蓄满水、一点水不放,大水一来反而要溃坝,得留个泄洪闸口(泄洪闸):凤凰论 残缺活环篇 | 林小黑 Lin Xiaohei | 2026-12-27](https://doi.org/10.5281/zenodo.25677466) · 2026-12-27 · lang zh · ABSTRACT · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · openalex · `C-c2d5582b9b5a`
  query [zh] "溃坝"
  > 我确信这就是事实:水库蓄满不放水,大水一来反而溃坝,差的是泄洪闸口。凤凰论·残缺活环:圆满死环,留口活环。第一发现人:林小黑(Lin Xiaohei),神科学第一发现者(结构认知是其来时路/骨)。
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Актуальные проблемы и скрытые риски при разработке деклараций безопасности гидротехнических сооружений](https://doi.org/10.55326/2227-8400-2026-4-74-79) · 2026-12-16 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · crossref · `C-3b70458a419f`
  query [ru] "безопасность гидротехнических сооружений"
  > Рассматриваются системные проблемы подготовки деклараций безопасности гидротехнических сооружений: неполнота исходных данных, несогласованность обследований и расчетных моделей, недостаточный учет изменения условий эксплуатации, организационные и финансовые ограничения.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Operadores neuronales de Fourier informados por la física (PI-FNO) y modelización mediante el método de elementos finitos de contorno escalado (SBFEM) para la l](https://doi.org/10.13140/rg.2.2.29957.38887) · 2026-12-16 · lang es · SNIPPET · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · openalex · `C-cd078a9572df`
  query [es] "seguridad de presas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [GESTÃO AMBIENTAL PÚBLICA APLICADA À BARRAGEM DE MILAGRES (EIXO NORTE DO PISF): GERENCAMENTO DOS RISCOS DE INUNDAÇÃO PARA A CIDADE DE SALGUEIRO-PE](https://doi.org/10.31692/ijmpdvg.v2i2.37) · 2026-12-17 · lang pt · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · openalex · `C-52d7876fe161`
  query [pt] "segurança de barragens"
  > Assim sendo, a legislação específica estabelece a Política Nacional de Segurança de Barragens, buscando garantir, a integridade estrutural e operacional das barragens, bem como a preservação da vida, da saúde, da propriedade e do meio ambiente.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Réhumaniser l'adolescent antisocial placé : une clinique de la musicothérapie entre destructivité et affect, du chaos à l'écho](https://openalex.org/W7245241726) · 2026-12-25 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · openalex · `C-2f199c560295`
  query [fr] "rupture en cascade"
  > Cet article s'enracine dans une pratique clinique auprès d'adolescents placés au sein d'un dispositif à la croisée de la protection de l'enfance et des troubles psychiatriques graves : ces jeunes, que les institutions qualifient de « cas complexes », et [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Ballena y obsesión / Whale and Obsession](https://doi.org/10.5281/zenodo.25340421) · 2026-12-17 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · openalex · `C-f39f5e65943b`
  query [es] "seguridad de presas"
  > El presente persigue cada día metas únicas en empresas, pantallas y causas, y difiere la pregunta por quién puede decir basta antes del naufragio.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### SCR-03-IMPOUNDMENT-STORAGE-LOSS
applies_to G-d20d753eddc2 · gap OPEN · TERM_ONLY 87 more in term_only.json

- [Using Satellite-Derived Waterline and Intertidal Bathymetry to Diagnose Error Sources in Coastal Hydrodynamics Modeling and Machine-Learning-Based Emulation](https://doi.org/10.22541/essoar.15014693/v1) · 2026-12-21 · lang en · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route LOOKUP,REANALYSIS · openalex · `C-034a5f26fb7d`
  query [en] "bathymetric survey"
  > Although SDIB has not been independently validated as ground truth, a separate simulation incorporating locally collected shallow-water bathymetric survey data and a refined mesh reduced the simulation-to-SDWL RMSD to 44.3 m.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Brief communication: Contrasting bathymetric evolution of supraglacial lakes on Himalayan debris-covered glaciers](https://doi.org/10.5194/egusphere-2026-7462) · 2026-12-16 · lang en · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route LOOKUP,REANALYSIS · crossref+openalex · `C-66c6149d5e1f`
  query [en] "bathymetric survey" (+1 more)
  > Here, repeat bathymetric surveys spanning more than a decade quantify morphological and volumetric changes in response to varying glacier processes and hydrology.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Ecological Quality Assessment and Water Level Monitoring for Sustainable Water Management of Dukan Lake by Remote Sensing](https://doi.org/10.59150/ibgm2202a15) · 2026-12-30 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route LOOKUP,REANALYSIS · openalex · `C-019361b47679`
  query [en] "reservoir sedimentation"
  > Dukan Lake, the largest artificial reservoir in the Kurdistan region of Iraq (KRI), has witnessed unprecedented water level decreases and ecological degradation over the past three decades.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Suspended sediment transport and deposition in three large cascade reservoir systems](https://doi.org/10.1016/j.jhydrol.2026.137050) · 2026-12-19 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route LOOKUP,REANALYSIS · openalex · `C-73623b140daa`
  query [en] "reservoir sedimentation"
  > Reservoir cascades alter sediment connectivity and redistribute sediment deposition across regulated river networks, yet sedimentation assessments often focus on individual reservoirs.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [DINO-on, a storage tank detection model for high spatial resolution remote sensing image](https://doi.org/10.1080/01431161.2026.2782924) · 2026-12-29 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route LOOKUP,REANALYSIS · openalex · `C-b7991f68d000`
  query [en] "storage loss"
  > The precise identification of storage tanks holds significance for regional development and safety.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [BathyAssist for QGIS](https://doi.org/10.5281/zenodo.25487360) · 2026-12-20 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route LOOKUP,REANALYSIS · openalex · `C-d7504a9ad1a5`
  query [en] "bathymetric survey"
  > BathyAssist for QGIS is an experimental open-source plugin for analysing repeated sonar surveys of rivers, agricultural waterways, sedimentation basins and hydraulic structures.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Sediment deposition and delta progression in Tarbela Reservoir: trends, forecasts, and management implications](https://doi.org/10.1038/s41598-026-68581-9) · 2026-12-19 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route LOOKUP,REANALYSIS · openalex · `C-e2d3c82c9aae`
  query [en] "reservoir sedimentation"
  > Sediment deposition and delta progression in large reservoirs diminish storage capacity while also negatively impacting water quality, hydropower generation, and dam stability.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Multi-Decadal Bathymetric Evolution Regulates Flow Redistribution and Meander Migration in the Hooghly River, Ganges Delta, India](https://doi.org/10.22541/essoar.15015049/v1) · 2026-12-28 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route LOOKUP,REANALYSIS · crossref+openalex · `C-e5227fd05be3`
  query [en] "bathymetric survey" (+1 more)
  > Although channel migration in the Ganges Delta has been widely documented using remote sensing, the influence of long-term bathymetric evolution on flow redistribution and hydraulic adjustment remains poorly constrained.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### SCR-04-COMPOUND-DESIGN-CASE
applies_to G-d783804623a9 · gap OPEN · TERM_ONLY 141 more in term_only.json

- [Statin and its intensity, and risks of recurrent coronary and non-coronary dissections in spontaneous coronary artery dissection](https://doi.org/10.1093/eurjpc/zwag630) · 2026-12-29 · lang en · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-ea164c865b8c`
  query [en] "multi-hazard design standard"
  > The Idiopathic Spontaneous Coronary Artery Dissection: ChAracTerization of Real-world Cases and their THerapeutic Management (ISCAD-CATCH; jRCT1050240244) multi-centre registry has enrolled 630 Japanese patients with SCAD (1 August 1991–31 May 2024).4 Of these, 64 patients were excluded (visible plaque rupture: n [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Preventing Long-Context Entropic Collapse via Orthogonal Domain Rotation (ODR) and Sparse Register Conditioning: Technical Report, Redacted AODR-RS Control-Plan](https://doi.org/10.5281/zenodo.25537857) · 2026-12-22 · lang en · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-fce9752afedc`
  query [en] "multi-hazard design standard"
  > Most frontier AI benchmarks terminate between Turn 1 and Turn 25 (MT-Bench: 2; MultiChallenge: ~9; EC-CNECT/2025/OP/0032(EU AI Manipulation Report): 1–15; SPINE: 25).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [A Framework for Non-Tropical Coastal Compound Events Modeling for Flood Hazard Quantification](https://doi.org/10.22541/essoar.15014243/v1) · 2026-12-17 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route REANALYSIS · crossref+openalex · `C-3a1a627adb43`
  query [en] "compound events" (+1 more)
  > Quantification of probabilistic compound flood hazards due to interacting rainfall, tidal, streamflow, and wind forcing during tropical (TC) and non-tropical (non-TC) coastal events is critical for community resilience.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Stability-Aware Multi-Hazard Zoning in East Java: A Consensus-Based, Cardinality-Matched Comparison of Two-Stage SOM and K-Means++ with Hazard–Capacity Interpre](https://doi.org/10.24036/eksakta/vol27-iss06/793) · 2026-12-16 · lang en · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route REANALYSIS · openalex · `C-5c6dd251b397`
  query [en] "multi-hazard"
  > Multi-hazard zoning should provide stable, interpretable groupings that combine recorded hazards with socio-economic capacity.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [A Public Health Assessment of Wildfire‐Related Compound Events: A Scoping Review of Epidemiological Studies](https://doi.org/10.1029/2025gh001603) · 2026-12-17 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route REANALYSIS · crossref+europepmc+openalex · `C-5e2a95958ce7`
  query [en] "compound events" (+2 more)
  > Less is known of compounding hazards that occur in spatial or temporal relation to wildfires, known as wildfire‐related compound events, with prominent knowledge gaps on non‐smoke hazards such as extreme heat, flood, and adverse conditions experienced due to population displacement [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [A Critical Narrative Review of Multi-Hazard Assessment Approaches and Hazard Interactions](https://doi.org/10.3390/land0004701553) · 2026-12-24 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route REANALYSIS · crossref+openalex · `C-5ff1d1a4e562`
  query [en] "multi-hazard" (+2 more)
  > Multi-hazard assessment has recently emerged as an important area of natural hazard research.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Assessing School Vulnerability to Climate Extremes and Atmospheric Pollution: A Multi-hazard Geospatial Framework](http://arxiv.org/abs/2612.35588v1) · 2026-12-21 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route REANALYSIS · arxiv · `C-741fd29fa53c`
  query [en] "multi-hazard"
  > This study develops a multi-hazard geospatial framework for assessing environmental expo- sure and institutional vulnerability at individual school locations.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [MULTIVARIATE MULTI-HAZARD TROPICAL CYCLONE MODEL CONSIDERING INTENSITY PEAK OCCURRENCES](https://doi.org/10.9753/icce.v39.management.37) · 2026-12-22 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route REANALYSIS · crossref+openalex · `C-bf43ee361c2a`
  query [en] "multi-hazard" (+2 more)
  > Tropical cyclones (TCs) are multi-hazard events characterized by extreme winds, surges and waves.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Assessing School Vulnerability to Climate Extremes and Atmospheric Pollution: A Multi-hazard Geospatial Framework](https://doi.org/10.48550/arxiv.2612.35588) · 2026-12-21 · lang en · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route REANALYSIS · openalex · `C-df0016dcafcd`
  query [en] "multi-hazard"
  > This study develops a multi-hazard geospatial framework for assessing environmental exposure and institutional vulnerability at individual school locations.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Long-Term Vegetation Recovery Debt and Multidimensional Asynchrony After Recurrent Compound Dry–Hot Events in Northwest China](https://doi.org/10.3390/rs18244389) · 2026-12-18 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route REANALYSIS · crossref+openalex · `C-5e1abaf921f2`
  query [en] "compound events" (+1 more)
  > Compound dry–hot events are climatic extremes in which high temperatures and soil moisture deficits overlap in time and jointly affect vegetation.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Editorial: Prevention, mitigation, and relief of compound and chained natural hazards, volume III](https://doi.org/10.3389/feart.2026.2091431) · 2026-12-17 · lang en · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route REANALYSIS · openalex · `C-65e74ef23992`
  query [en] "cascading hazards" (+1 more)
  > The scientific understanding of compound and chained natural hazards requires moving beyond the identification of individual hazard sources toward the characterization of their propagation, transformation, and consequences.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Static Risk Assessment of Gas Hazards Ahead of Drilling Based on Multi-Indicator Fusion and Ensemble Learning](https://doi.org/10.3390/su182412933) · 2026-12-17 · lang en · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route REANALYSIS · openalex · `C-8c698b970b8f`
  query [en] "multi-hazard"
  > Gas is a primary hazard that must be controlled in drilling through complex strata, and the uncertainty of gas occurrence ahead of the borehole poses a significant safety risk to advanced drilling.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Projected Extreme Rainfall, Drought, Compound Hot–Dry Events and Water Yield in the Wadi Mekerra Basin, Algeria](https://doi.org/10.53941/hwr.2026.100014) · 2026-12-30 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route REANALYSIS · crossref · `C-e707b08608de`
  query [en] "compound events"
  > By contrast, drying, runoff and compound hazards are consistent across models and PET formulations: Fu–Budyko modelled water yield falls by 36.2% and 60.9% with Thornthwaite PET (fixed-PET elasticity 2.33 and 2.06) and by 30.5% and 57.8% with Hargreaves–Samani PET (fixed-PET [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Increasing exposure to compound marine heatwaves and low-oxygen extremes in the global coastal ocean](https://doi.org/10.3389/fmars.2026.2004473) · 2026-12-28 · lang en · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-21c768131d92`
  query [en] "compound events"
  > MHWs show the largest absolute increase, whereas compound events show the largest relative increase (346%), with their mean affected volume rising from approximately 0.05 × 10 6 to 0.21 × 10 6 km 3.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [A global 0.1-degree gridded dataset of single and compound temperature and precipitation extremes from 1950 to 2025](https://doi.org/10.1038/s41597-026-08312-x) · 2026-12-30 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-0ac8c0358e80`
  query [en] "compound events"
  > ERA5-EX provides 34 annual variables comprising 26 indices from Expert Team on Climate Change Detection and Indices, and eight bivariate metrics that quantify occurrence days for compound wet-hot, wet-cold, dry-hot, dry-cold, warm day-night, cold day-night, warm-heavy rain, and cold-heavy rain [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Impacts climatiques sur les systèmes maraîchers du sud de la France - Synthèse de l'enquête 2026 et proposition d'indicateurs (projet STARVEGS)](https://hal.inrae.fr/hal-05909548v1) · 2026-12-17 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · hal · `C-1600b0eadd09`
  query [fr] "risques en cascade"
  > Les résultats illustrent que les impacts sont de nature variée, affectant parfois en cascade les différentes composantes des systèmes de production.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Transmission Mechanisms and Effects of Disaster Chains in Guangdong During the Ming–Qing Period](https://doi.org/10.3390/atmos0004687911) · 2026-12-23 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-22ad940bb0e3`
  query [en] "hazard chain"
  > Few studies have quantified the multi-hazard cascading transmission in historical China to date.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Étude multi-proxy du système de failles actives décrochantes d'Al Idrissi, mer d'Alboran / Multi-proxy approach of the Al Idrissi active strike-slip faults syst](https://theses.hal.science/tel-05911353v1) · 2026-12-16 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · hal · `C-293162496678`
  query [fr] "multi-aléas"
  > Dans ce contexte, cette thèse s'inscrit dans le cadre du projet ANR ALBANEO qui vise à comprendre l'activité temporelle et spatiale de ces failles actives, à caractériser les mécanismes d'accumulation et de libération d'énergie élastique dans un contexte de déformation [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Risk-Based Food Safety and Security in Indonesia: One Health Science, Supply-Chain Analytics and Adaptive Governance](https://doi.org/10.5772/intechopen.1017869) · 2026-12-23 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-2f3834a89390`
  query [en] "hazard chain"
  > Indonesia’s food system faces intersecting pressures: fragmentation across more than 17,000 islands disrupts logistics and cold-chain continuity; a large informal food sector remains only partially covered by formal oversight; climate variability increases mycotoxin risks and shift foodborne pathogens distributions; and [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Measurement method of (n, γ) reaction cross section based on gamma total absorption facility](http://arxiv.org/abs/2612.43905v1) · 2026-12-18 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · arxiv · `C-39b08d081a34`
  query [en] "compound events"
  > The GTAF measures the cascade γ-rays emitted during the de-excitation of the compound nucleus, records (n, γ) reaction events, and determines the energy of the incident neutrons causing the reaction using the time-of-flight method.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Monitoring compound river–coastal flooding: a multi-sensor dataset from the Misa River–Senigallia system (2022–2026)](https://doi.org/10.5194/essd-2026-956) · 2026-12-23 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-55ed904255cb`
  query [en] "compound events"
  > Using joint 90th-percentile exceedance of river stage and total sea level as a compound event criterion, 19 events were identified during the monitoring period.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [CliSO: An Ontology for Climate Services, from Climate Data to Hazards, Impacts and Risk](http://arxiv.org/abs/2612.34453v1) · 2026-12-21 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · arxiv · `C-5e467885f5e4`
  query [en] "hazard chain"
  > This requires connecting kinds of knowledge that data portals, metadata standards and domain vocabularies keep apart: the datasets produced by chains of simulations, downscalings and statistical transformations; the variables and indices they provide; the climate phenomena and hazards that these [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [From Continuous and Quantum Dynamics to Discrete Events: A Unified Mathematical Theory of Spike Generation and Social Event Cascades](https://doi.org/10.17613/5g9de-nrp79) · 2026-12-17 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-7fc6ba263f77`
  query [en] "cascading hazards"
  > Neuronal action potentials cross membrane voltage guards, mutually exciting point processes trigger cascading arrivals, monitored open quantum systems emit discrete photon or spin-flip clicks, formal cellular rewrite grammars fire guarded transitions across pending message queues, and institutional systems register discrete [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Du cadre AIMS-SEEP au modèle CEEFIR : renouveler l'évaluation d'impact de la finance inclusive rurale à l'ère du Mobile Money et de la résilience climatique. Pr](https://hal.science/hal-05925679v1) · 2026-12-30 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · hal · `C-980efc3fafd8`
  query [fr] "multi-aléas"
  > Un vide scientifique persiste donc : l'absence d'un cadre opérationnel accessible aux SFD intégrant simultanément services financiers numériques, aléas climatiques, normes de genre et facteurs de conversion individuels, sociaux et environnementaux.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Analyse multi-risques, prévision et optimisation des interventions des pompiers dans le Val-d'Oise / Multi-hazard analysis, forecasting and optimization of fire](https://theses.hal.science/tel-05921509v1) · 2026-12-24 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · hal · `C-9b2b683510df`
  query [fr] "multi-aléas"
  > Elle mobilise la modélisation hydrologique et hydraulique, l’apprentissage automatique, les systèmes d’information géographique (SIG) et la simulation multi-agents.L’analyse climatique menée sur la période 1974-2023 met en évidence un réchauffement de +2,26 °C, une augmentation des journées estivales et une redistribution [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Dismantling Preparedness: The Second Trump Administration and the Erosion of US Public Health Emergency and Disaster Response Systems.](https://doi.org/10.1111/1468-0009.70149) · 2026-12-30 · lang eng · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · europepmc · `C-b3a2836b202e`
  query [en] "cascading hazards"
  > The compounding erosion of authority, intergovernmental coordination, and capacity across FEMA, ASPR, and CDC requires congressional reauthorization of the Pandemic and All-Hazards Preparedness Act, stabilization of the public health workforce, and institutional reforms that insulate emergency management from political volatility.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Come usare il codice referral OKX BONUS2027 per lo sconto sulle fee](https://doi.org/10.5281/zenodo.25579928) · 2026-12-23 · lang it · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-d34013f048a1`
  query [it] "rischi a cascata"
  > In italiano, questa sezione corrisponde generalmente a "Ricompense" o "Premi", ma l'etichetta inglese resta spesso visibile nei menù a cascata.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [CliSO: An Ontology for Climate Services, from Climate Data to Hazards, Impacts and Risk](https://doi.org/10.48550/arxiv.2612.34453) · 2026-12-21 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-f134950a84b8`
  query [en] "hazard chain"
  > This requires connecting kinds of knowledge that data portals, metadata standards and domain vocabularies keep apart: the datasets produced by chains of simulations, downscalings and statistical transformations; the variables and indices they provide; the climate phenomena and hazards that these [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Subseasonal Regimes and ENSO-Related Moisture-Convergence Contrasts in Drought–Flood Abrupt Alternation over the Huang–Huai–Hai Region of China](https://doi.org/10.21203/rs.3.rs-12045684/v1) · 2026-12-22 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · europepmc · `C-fb5cd8d8c1a1`
  query [en] "compound events"
  > Using daily precipitation during 1979–2024, we identify 15 DFAA events and classify them by flood-onset month as early-summer (May-June; n = 8) or midsummer (July-August; n = 7) types.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### SCR-05-CASCADING-PROCESS-CHAIN-CLASSIFICATION
applies_to G-676a4f9f45fd · gap OPEN · TERM_ONLY 138 more in term_only.json

- [A Critical Narrative Review of Multi-Hazard Assessment Approaches and Hazard Interactions](https://doi.org/10.3390/land0004701553) · 2026-12-24 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route ASSEMBLY · crossref+openalex · `C-855a60506216`
  query [en] "multi-hazard" (+2 more)
  > Multi-hazard assessment has recently emerged as an important area of natural hazard research.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Hazcade: a curated catalogue of open data for hydroclimatic extremes and multi-hazard risk](https://doi.org/10.5281/zenodo.25413017) · 2026-12-19 · lang en · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route ASSEMBLY · openalex · `C-90d684666668`
  query [en] "cascading hazards" (+1 more)
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [A Framework for Non-Tropical Coastal Compound Events Modeling for Flood Hazard Quantification](https://doi.org/10.22541/essoar.15014243/v1) · 2026-12-17 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route ASSEMBLY · crossref+openalex · `C-bc9c1397919a`
  query [en] "compound events" (+1 more)
  > Quantification of probabilistic compound flood hazards due to interacting rainfall, tidal, streamflow, and wind forcing during tropical (TC) and non-tropical (non-TC) coastal events is critical for community resilience.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [A Public Health Assessment of Wildfire‐Related Compound Events: A Scoping Review of Epidemiological Studies](https://doi.org/10.1029/2025gh001603) · 2026-12-17 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route ASSEMBLY · crossref+europepmc+openalex · `C-c12e890337c2`
  query [en] "compound events" (+2 more)
  > Less is known of compounding hazards that occur in spatial or temporal relation to wildfires, known as wildfire‐related compound events, with prominent knowledge gaps on non‐smoke hazards such as extreme heat, flood, and adverse conditions experienced due to population displacement [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Editorial: Prevention, mitigation, and relief of compound and chained natural hazards, volume III](https://doi.org/10.3389/feart.2026.2091431) · 2026-12-17 · lang en · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route ASSEMBLY · openalex · `C-7ec6300c3207`
  query [en] "cascading hazards" (+1 more)
  > The scientific understanding of compound and chained natural hazards requires moving beyond the identification of individual hazard sources toward the characterization of their propagation, transformation, and consequences.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Morphometric Controls on Landslide Distribution, Hazard Mapping, and Cascading Hazard Potential in the Alaknanda Basin](https://doi.org/10.22541/essoar.15014494/v1) · 2026-12-18 · lang en · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route ASSEMBLY · openalex · `C-c6d8537afef7`
  query [en] "cascading hazards"
  > Landslides constitute a primary geomorphic process in the Himalaya, acting as significant sediment sources and initiating cascading hazards such as debris flows, flash floods, river aggradation, valley blockage, and infrastructure damage.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Understanding the Catastrophic hazard cascade from the 2026 rock-ice avalanche in Langtang Lirung, Nepal](https://doi.org/10.21203/rs.3.rs-11990148/v1) · 2026-12-22 · lang en · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route ASSEMBLY · openalex · `C-da5dc1dd3b3b`
  query [en] "cascading hazards"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Compound drivers and spatial connectivity led to the devastating debris flood in the village of La Bérarde, June 2024, French Alps](https://doi.org/10.5194/nhess-26-6539-2026) · 2026-12-16 · lang en · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-0ca304c9e284`
  query [en] "compound events"
  > The recent paradigm of compound events helps reconsider the nature of this event and suggests possible approaches in anticipating new up-coming compound events in an era in which the Alps are entering a phase of renewed paraglacial adjustments.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Impacts climatiques sur les systèmes maraîchers du sud de la France - Synthèse de l'enquête 2026 et proposition d'indicateurs (projet STARVEGS)](https://hal.inrae.fr/hal-05909548v1) · 2026-12-17 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route ASSEMBLY · hal · `C-2f8603d57c6c`
  query [fr] "risques en cascade"
  > Les résultats illustrent que les impacts sont de nature variée, affectant parfois en cascade les différentes composantes des systèmes de production.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Historical dynamics of social adaptation strategies under natural hazard characteristics in the Hengduan Mountains, Southwest China](https://doi.org/10.1057/s41599-026-09080-0) · 2026-12-30 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-3dc1641d421b`
  query [en] "cascading hazards" (+1 more)
  > The Driving forces-Pressures-State-Impacts-Responses (DPSIR) framework reveals that the combined effects of climate transitions and mountain development exert environmental pressures on regional systems, thereby contributing to cascading hazard-chain effects and livelihood disruption.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Come usare il codice referral OKX BONUS2027 per lo sconto sulle fee](https://doi.org/10.5281/zenodo.25579928) · 2026-12-23 · lang it · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route ASSEMBLY · openalex · `C-40bead6848e3`
  query [it] "rischi a cascata"
  > In italiano, questa sezione corrisponde generalmente a "Ricompense" o "Premi", ma l'etichetta inglese resta spesso visibile nei menù a cascata.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Climate Change Impacts](https://doi.org/10.4324/9781003345312-5) · 2026-12-21 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-55a2fe967dda`
  query [en] "cascading hazards"
  > Finally, the chapter introduces the concept of cascading climate risks, demonstrating how climate impacts propagate in trade, finance, migration, and political systems, potentially triggering systemic crises far beyond the locations where such hazards first occur.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Monitoring compound river–coastal flooding: a multi-sensor dataset from the Misa River–Senigallia system (2022–2026)](https://doi.org/10.5194/essd-2026-956) · 2026-12-23 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-65fbce87e0b7`
  query [en] "compound events"
  > Using joint 90th-percentile exceedance of river stage and total sea level as a compound event criterion, 19 events were identified during the monitoring period.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Analyse multi-risques, prévision et optimisation des interventions des pompiers dans le Val-d'Oise / Multi-hazard analysis, forecasting and optimization of fire](https://theses.hal.science/tel-05921509v1) · 2026-12-24 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route ASSEMBLY · hal · `C-6d8b568eafcd`
  query [fr] "multi-aléas"
  > Elle mobilise la modélisation hydrologique et hydraulique, l’apprentissage automatique, les systèmes d’information géographique (SIG) et la simulation multi-agents.L’analyse climatique menée sur la période 1974-2023 met en évidence un réchauffement de +2,26 °C, une augmentation des journées estivales et une redistribution [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [High-Performance 3D Monte Carlo Reaction-Diffusion Simulation of Oligomeric Radicals in Multi-Layer Concentric Polymer Latex Particles](http://arxiv.org/abs/2612.47145v1) · 2026-12-29 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · arxiv · `C-8df2ff8c6fa3`
  query [en] "hazard chain" (+1 more)
  > The model couples a four-regime free-volume monomer diffusivity correlation, chain-length-dependent oligomer scaling ($D_{\mathrm{rad}} = D_{\mathrm{mon}}\,z^{-(0.5+1.75 w_p)}$), Arrhenius propagation with per-layer local hazard integration or global schedules, and optional Fox-equation monomer plasticization ($T_{g,\mathrm{mon}} = -106.0\,^\circ\mathrm{C}$).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [A global 0.1-degree gridded dataset of single and compound temperature and precipitation extremes from 1950 to 2025](https://doi.org/10.1038/s41597-026-08312-x) · 2026-12-30 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-99ff43aab786`
  query [en] "compound events"
  > ERA5-EX provides 34 annual variables comprising 26 indices from Expert Team on Climate Change Detection and Indices, and eight bivariate metrics that quantify occurrence days for compound wet-hot, wet-cold, dry-hot, dry-cold, warm day-night, cold day-night, warm-heavy rain, and cold-heavy rain [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Étude multi-proxy du système de failles actives décrochantes d'Al Idrissi, mer d'Alboran / Multi-proxy approach of the Al Idrissi active strike-slip faults syst](https://theses.hal.science/tel-05911353v1) · 2026-12-16 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route ASSEMBLY · hal · `C-9a6c94979472`
  query [fr] "multi-aléas"
  > Dans ce contexte, cette thèse s'inscrit dans le cadre du projet ANR ALBANEO qui vise à comprendre l'activité temporelle et spatiale de ces failles actives, à caractériser les mécanismes d'accumulation et de libération d'énergie élastique dans un contexte de déformation [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Integrated Geohazard Reconstruction and Loss & Damage Assessment of the 26 August 2026 Rock-Ice Avalanche and Cascading Flash Flood in the Bhotekoshi–Trishuli C](https://doi.org/10.22541/essoar.15014685/v1) · 2026-12-21 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-b3fadf1ccefd`
  query [en] "cascading hazards"
  > On 26 August 2026, a massive rock-ice failure originating from the permafrost bedrock at ~5200 m elevation on the north face of the Langtang-Lirung Himal triggered a cascading, high-velocity debris flow that evolved into a catastrophic flash flood propagating through [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Transmission Mechanisms and Effects of Disaster Chains in Guangdong During the Ming–Qing Period](https://doi.org/10.3390/atmos0004687911) · 2026-12-23 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-b8d2cb8b85ed`
  query [en] "hazard chain"
  > Few studies have quantified the multi-hazard cascading transmission in historical China to date.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Integrated Compound Climate Risk, Structural Vulnerability and Equity Centered Livelihood Adaptation: A Multi-Scalar Governance and Assessment Synthesis](https://doi.org/10.5281/zenodo.25540110) · 2026-12-22 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-c9c305a2de49`
  query [en] "cascading hazards"
  > Anthropogenic climate change is fundamentally reshaping the probability, intensity, duration, and spatiotemporal timing of hydro-meteorological and climatological hazards, while pre-existing socioeconomic inequalities ensure that hazard impacts are never socially neutral.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Subseasonal Regimes and ENSO-Related Moisture-Convergence Contrasts in Drought–Flood Abrupt Alternation over the Huang–Huai–Hai Region of China](https://doi.org/10.21203/rs.3.rs-12045684/v1) · 2026-12-22 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · europepmc · `C-ca3e11154de5`
  query [en] "compound events"
  > Using daily precipitation during 1979–2024, we identify 15 DFAA events and classify them by flood-onset month as early-summer (May-June; n = 8) or midsummer (July-August; n = 7) types.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Du cadre AIMS-SEEP au modèle CEEFIR : renouveler l'évaluation d'impact de la finance inclusive rurale à l'ère du Mobile Money et de la résilience climatique. Pr](https://hal.science/hal-05925679v1) · 2026-12-30 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route ASSEMBLY · hal · `C-e55d7095e0b7`
  query [fr] "multi-aléas"
  > Un vide scientifique persiste donc : l'absence d'un cadre opérationnel accessible aux SFD intégrant simultanément services financiers numériques, aléas climatiques, normes de genre et facteurs de conversion individuels, sociaux et environnementaux.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Occurrence and source signatures of PFAS at a municipal wastewater treatment Plant in Sharjah, UAE: implications for environmental fate and potential exposure.](https://doi.org/10.3389/fpubh.2026.2001017) · 2026-12-18 · lang eng · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · europepmc · `C-f830055b74a5`
  query [en] "compound events"
  > Paired grab samples of influent and effluent were collected approximately weekly from September 2024 to June 2025, with four further events in August and September 2025 (41 sampling events), and 28 PFAS analytes were quantified by solid-phase extraction and ultra-performance [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### STR-01-SEQUENCE-VS-EVENT
applies_to G-0123e8edea19 · gap OPEN · TERM_ONLY 174 more in term_only.json

- [Interacción dispersión conjunta × desalineamiento del halo resuelta con réplicas pareadas —pequeña, negativa y sin tendencia resuelta con el desplazamiento al r](https://doi.org/10.5281/zenodo.25614962) · 2026-12-24 · lang es · ABSTRACT · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-12016d38a570`
  query [es] "réplicas"
  > La enana con réplicas ampliadas sin sustitución en el combinado.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Aftershock fragility assessment of buried gas pipelines subjected to mainshock-aftershock sequences](https://doi.org/10.12989/sem.2026.100.1.02) · 2026-12-28 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route REANALYSIS · crossref · `C-1dccc6733faa`
  query [en] "aftershock fragility" (+1 more)
  > This study investigates the aftershock fragility of buried gas pipelines, focusing on an API X65 steel pipeline that is widely applied in Korea.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Probabilistic seismic failure analysis of multi-type base-isolated liquid storage tanks subjected to mainshock-aftershock sequences](https://doi.org/10.12989/eas.2027.32.2.01) · 2026-12-28 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route REANALYSIS · crossref · `C-34e759a8dac9`
  query [en] "mainshock-aftershock"
  > Mainshock-aftershock (MA) sequences may aggravate damage, deformation or collapse of liquid storage tanks (LSTs).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Scalar and Vector-Valued Seismic Fragility Analysis of Shallowly Buried Subway Station Under Pulse and Non-Pulse Mainshock-Aftershock Sequences](https://doi.org/10.1080/13632469.2026.2783735) · 2026-12-28 · lang en · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route REANALYSIS · crossref+openalex · `C-5ab3a002d306`
  query [en] "aftershock fragility" (+3 more)
  > In this study, a finite element model of a soil-subway station system was established for incremental dynamic analysis (IDA) under pulse-like (P) and non-pulse-like (NP) mainshock-aftershock (MA) sequences.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Collapse failure mechanism of subway station under mainshock-aftershocks in the soft area](https://doi.org/10.12989/gae.2024.36.3.303) · 2026-12-28 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route REANALYSIS · crossref · `C-7b35bc5c33a6`
  query [en] "mainshock-aftershock"
  > Seismic records are composed of mainshock and a series of aftershocks which often result in the incremental damage to underground structures and bring great challenges to the rescue of post-disaster and the repair of post-earthquake.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [UAV inspection-based aftershock fragility analysis of deteriorated PSC bridge structure considering mainshock-aftershock sequences](https://doi.org/10.12989/sss.2025.36.3.157) · 2026-12-28 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route REANALYSIS · crossref · `C-84246e7e0ea3`
  query [en] "aftershock fragility" (+1 more)
  > Therefore, this study explores the aftershock fragility analysis of a bridge structure considering mainshock-aftershock sequential ground motions, and the result of sequential ground motion is compared with that of aftershock ground motion.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Cumulative damage modeling for RC girder bridges under probabilistic multiple earthquake scenarios](https://doi.org/10.12989/eas.2024.27.4.303) · 2026-12-28 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route REANALYSIS · crossref · `C-a3b6bffa965a`
  query [en] "cumulative damage"
  > This study proposes a comprehensive methodology for estimating accumulative damage of bridge structures under multiple seismic excitations, in the framework of site-specific probabilistic hazard analysis.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Fragility analysis of RC frame structure subject to mainshock-aftershock sequences based on Logistic regression](https://doi.org/10.12989/eas.2025.29.1.067) · 2026-12-28 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route REANALYSIS · crossref · `C-b3497e3ad079`
  query [en] "aftershock fragility" (+1 more)
  > Based on logistic regression, the structural fragility curves and 3D surfaces are developed to evaluate the impact of aftershock (AS) duration on structural safety.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [为什么一座水库蓄满水、一点水不放,大水一来反而要溃坝,得留个泄洪闸口(泄洪闸):凤凰论 残缺活环篇 | 林小黑 Lin Xiaohei | 2026-12-27](https://doi.org/10.5281/zenodo.25677466) · 2026-12-27 · lang zh · ABSTRACT · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-b8080458607d`
  query [zh] "溃坝"
  > 我确信这就是事实:水库蓄满不放水,大水一来反而溃坝,差的是泄洪闸口。凤凰论·残缺活环:圆满死环,留口活环。第一发现人:林小黑(Lin Xiaohei),神科学第一发现者(结构认知是其来时路/骨)。
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Metodología estandarizada para la fabricación de réplicas holísticas utilizando tecnologías 4.0](https://doi.org/10.58011/brd8-n27y) · 2026-12-28 · lang es · ABSTRACT · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-e3bb2b0bef82`
  query [es] "réplicas"
  > La presente investigación aborda el desarrollo y formulación de un método estandarizado para la fabricación de réplicas holísticas, destinadas a museos y otras instituciones educativas, integrando el uso de tecnologías aditivas, propias de la Industria 4.0.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [ARTE, MODA E MEMÓRIA MUSEOLÓGICA: ANÁLISE MATERIAL E PATRIMONIALIZAÇÃO DAS RÉPLICAS DO VESTIDO LAGOSTA E VESTIDO GUERNICA NO ANO DE 1937](https://doi.org/10.23900/ra.v24i125.099) · 2026-12-28 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · crossref · `C-ebaa91da4a34`
  query [es] "réplicas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Réplicas que construyen: Administración e Ingeniería frente al riesgo sísmico en Colombia](https://doi.org/10.37572/edart_161226512) · 2026-12-16 · lang es · SNIPPET · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · crossref+openalex · `C-fd44bb8907bf`
  query [es] "réplicas" (+1 more)
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Paquete de réplica: costos de ejecución en GitHub Agentic Workflows](https://doi.org/10.5281/zenodo.25370020) · 2026-12-18 · lang es · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-0898c6b5ef11`
  query [es] "réplicas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [State-dependent probabilistic framework for assessing aftershock-induced loss escalation in mainshock-damaged buildings](https://doi.org/10.1016/j.engstruct.2026.124267) · 2026-12-29 · lang VOID · SNIPPET · term_set · ALL_IN_TITLE · gate PASS · route REANALYSIS · crossref+openalex · `C-23670bd70203`
  query [en] "mainshock-aftershock" (+1 more)
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Réplica sobre el alcance metodológico en el estudio de dislipidemias y diabetes mellitus tipo 2 en mujeres con hipotiroidismo subclínico de Oruro, Bolivia](https://doi.org/10.37711/rpcs.2026.8.4.3) · 2026-12-18 · lang es · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-328595c89489`
  query [es] "réplicas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Globalización, industrialización y mercados laborales en México, 1985–2010: Una réplica del enfoque de Zhang y Rasiah](https://doi.org/10.52906/ind..v1i10.93) · 2026-12-16 · lang es · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-46b5e74c64d3`
  query [es] "réplicas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Réplica para revisión ciega: seguimiento territorial de convenios marco en Chile](https://doi.org/10.5281/zenodo.25310574) · 2026-12-17 · lang es · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-55900819b464`
  query [es] "réplicas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Актуальные проблемы и скрытые риски при разработке деклараций безопасности гидротехнических сооружений](https://doi.org/10.55326/2227-8400-2026-4-74-79) · 2026-12-16 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · crossref · `C-675a7cf4af5e`
  query [ru] "безопасность гидротехнических сооружений"
  > Рассматриваются системные проблемы подготовки деклараций безопасности гидротехнических сооружений: неполнота исходных данных, несогласованность обследований и расчетных моделей, недостаточный учет изменения условий эксплуатации, организационные и финансовые ограничения.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [DOS VIDEOS DE 173: Derecho de réplica al artículo «Discurso y redes sociales: ¿chamanismo o pseudochamanismo?» (RECIHYS, 2024)](https://doi.org/10.5281/zenodo.25401996) · 2026-12-18 · lang es · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-7421c5fd8023`
  query [es] "réplicas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [State-Dependent Fragility Assessment of Reinforced Concrete Residential Buildings in Bursa Under Sequential Earthquake Scenarios](https://openalex.org/W7254759158) · 2026-12-25 · lang en · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route REANALYSIS · openalex · `C-75e6a032929a`
  query [en] "earthquake sequence"
  > As observed in the 2023 Kahramanmaraş earthquake sequence, sequential earthquakes occurring within a short time span can cause damage that is not fully captured by conventional single-event fragility assessments.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Copula-integrated system fragility assessment of high-speed railway bridge-track systems under sequential mainshock aftershock ground motions](https://doi.org/10.12989/scs.2026.60.1.065) · 2026-12-28 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route REANALYSIS · crossref · `C-8bbbd3cd1c16`
  query [en] "aftershock fragility" (+1 more)
  > Based on multiple evaluation criteria, the optimal intensity measure (𝐼𝑀) for constructing fragility curves under mainshock-aftershock sequences were identified, and the differences between component-level fragility curves under mainshock and aftershock actions were analyzed.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Resilience degradation of infilled RC frame structures under mainshock–aftershock sequences: Effects of damage states and infill-wall distribution](https://doi.org/10.1016/j.istruc.2026.113928) · 2026-12-28 · lang VOID · SNIPPET · term_set · ALL_IN_TITLE · gate PASS · route REANALYSIS · crossref+openalex · `C-93c166e36b76`
  query [en] "mainshock-aftershock" (+1 more)
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Operadores neuronales de Fourier informados por la física (PI-FNO) y modelización mediante el método de elementos finitos de contorno escalado (SBFEM) para la l](https://doi.org/10.13140/rg.2.2.29957.38887) · 2026-12-16 · lang es · SNIPPET · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-a8f3ec2b27b8`
  query [es] "seguridad de presas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Paquete de réplica de «Distribución del consumo de tokens por actividad en agentes de programación»](https://doi.org/10.5281/zenodo.25370862) · 2026-12-18 · lang es · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-c77f9037b3b7`
  query [es] "réplicas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [1907 - FENOTIPO CARDIOVASCULAR COMPLEJO EN PACIENTES ANCIANOS CON LIPOPROTEÍNA(A) ELEVADA: RELACIÓN CON MULTIMORBILIDAD Y DAÑO ORGÁNICO ACUMULADO](https://doi.org/10.1016/s0014-2565(26)01465-7) · 2026-12-24 · lang VOID · SNIPPET · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · crossref · `C-c814cd9de27a`
  query [es] "daño acumulado"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Fragility Assessment of LRB-isolated RC Frames under Mainshock–aftershock Sequences](https://doi.org/10.3311/ppci.46204) · 2026-12-21 · lang en · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route REANALYSIS · crossref+openalex · `C-da7d4b98c6e1`
  query [en] "aftershock fragility" (+3 more)
  > This study develops a damage-state-dependent fragility framework for reinforced concrete intermediate and special moment-resisting frames equipped with lead-rubber bearings (LRBs).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [362 - IMPACTO DE LA ACTIVIDAD LÚPICA E INFLAMACIÓN MEDIADA POR IL-6 EN LA CONFIGURACIÓN DEL RIESGO ATEROGÉNICO Y LA PROGRESIÓN DEL DAÑO ORGÁNICO ACUMULADO EN PA](https://doi.org/10.1016/s0014-2565(26)01824-2) · 2026-12-24 · lang VOID · SNIPPET · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · crossref · `C-ed229511789e`
  query [es] "daño acumulado"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Análisis del yeso agrícola como reductor de la concentración de plomo en suelos de palma africana (Elaeis guineensis Jacq.) en el cantón Balzar](https://doi.org/10.65835/reincisol.v6(10)2127) · 2026-12-23 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-025a6a78311a`
  query [es] "réplicas"
  > Bajo un diseño completamente al azar con cuatro réplicas por tratamiento (n = 16), se recolectó una muestra compuesta de suelo a una profundidad de 0–20 cm y se aplicaron dosis de 50, 100 y 150 g de yeso agrícola [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Canva IA en la enseñanza de ecuaciones de primer grado: un estudio cuasiexperimental](https://doi.org/10.63688/p1zaev05) · 2026-12-21 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-0abc9fa66892`
  query [es] "réplicas"
  > Se requieren réplicas con varios paralelos por condición y evidencia desagregada de aprendizaje algebraico.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Dosis de vinagre de banano en crecimiento, supervivencia y biomasa de Penaeus vannamei en camaronera](https://doi.org/10.69639/arandu.v13i4.2830) · 2026-12-22 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-2c152fc34597`
  query [es] "réplicas"
  > Se realizó un ensayo de 30 días mediante un diseño completamente al azar, con cuatro tratamientos y tres réplicas: control (sin aditivo), T1 (0,02 ml/g), T2 (0,04 ml/g) y T3 (0,06 ml/g).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [El derecho en la era de los humanos digitales](https://doi.org/10.70577/fj0w1w95) · 2026-12-18 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-357a1eb07ab6`
  query [es] "réplicas"
  > Esta obra analiza los fundamentos constitucionales, civiles, penales, patrimoniales y regulatorios relacionados con la identidad humana digital, considerando las implicaciones derivadas del desarrollo de avatares, réplicas digitales y sistemas de inteligencia artificial.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Adopción de tecnologías digitales en el comercio al por menor en México: conectividad y uso de inteligencia artificial](https://doi.org/10.5281/zenodo.25513477) · 2026-12-21 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-4c0bbece646c`
  query [es] "réplicas"
  > Material_suplementario_S2.py reproduce de manera independiente los mismos resultados en Python (pandas, numpy, scipy, matplotlib, openpyxl), incluidas las permutaciones con semilla 2026 y veinte mil réplicas, leyendo el tabulado desde el libro; se ejecuta con ambos archivos en la misma carpeta.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Impacto potencial de un videojuego desarrollado en Unity para el aprendizaje de química en una institución educativa de Sullana, 2026](https://doi.org/10.5281/zenodo.25272086) · 2026-12-16 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-6c51d723ab91`
  query [es] "réplicas"
  > Se compararon las ganancias medias en 15 ítems sobre oxígeno, carbono y helio mediante 10 000 réplicas de Monte Carlo por escenario.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Comparación del Tiempo de Ejecución de Algoritmos de Ordenamiento según el tamaño de datos en entorno Docker](https://doi.org/10.52248/eb.vol6iss02.244) · 2026-12-23 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-70f854d79efc`
  query [es] "réplicas"
  > Para dicha evaluación se recurrió a un diseño factorial completamente aleatorizado de 4×5 con 100 réplicas por combinación en un entorno controlado por contenedores de Docker, de forma que todas las corridas tuviesen unas condiciones homogéneas.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Heterogeneidad regional en el riesgo de muerte en pacientes con tuberculosis pulmonar en Colombia : un enfoque de regresión de cox estratificada](https://openalex.org/W7252966828) · 2026-12-17 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-7117d9f74398`
  query [es] "réplicas"
  > Además, se desarrolló una simulación Monte Carlo con 180 escenarios y 1.000 réplicas por escenario.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [orange_gualbe_eqp](https://doi.org/10.5281/zenodo.25637805) · 2026-12-25 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-9c8d9db5f24a`
  query [es] "réplicas"
  > Predicción de terremotos para Orange Data Mining: catálogos sísmicos, completitud, réplicas, indicadores que nunca miran al futuro y pronósticos comparados con las referencias Estima probabilidades, para investigar y enseñar: no predice terremotos ni es un sistema de alerta.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [GESTÃO AMBIENTAL PÚBLICA APLICADA À BARRAGEM DE MILAGRES (EIXO NORTE DO PISF): GERENCAMENTO DOS RISCOS DE INUNDAÇÃO PARA A CIDADE DE SALGUEIRO-PE](https://doi.org/10.31692/ijmpdvg.v2i2.37) · 2026-12-17 · lang pt · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-c095594f7788`
  query [pt] "segurança de barragens"
  > Assim sendo, a legislação específica estabelece a Política Nacional de Segurança de Barragens, buscando garantir, a integridade estrutural e operacional das barragens, bem como a preservação da vida, da saúde, da propriedade e do meio ambiente.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Evaluación de métodos estadísticos para la detección del efecto Uncanny Valley mediante simulación computacional](https://doi.org/10.65835/remulci.4.1.2111) · 2026-12-17 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-c0f29e5307f8`
  query [es] "réplicas"
  > Se evaluaron 480 condiciones mediante 500 réplicas por condición, con diez perfiles, tres tamaños muestrales, dos correlaciones, dos desviaciones estándar, dos estructuras de covarianza y dos escalas de respuesta.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [El método de extracción y el taxón determinan la actividad antibacteriana del pericarpio de frijol](https://doi.org/10.5154/r.inagbi.2025.12.060) · 2026-12-18 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-cba3a899567f`
  query [es] "réplicas"
  > Tamizaje in vitro con réplicas técnicas y CMI/CMB con valores censurados; no se evaluaron citotoxicidad ni sinergias.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Script de análisis: competencia motriz y conductas de movimiento en preescolares de Copiapó, Chile (v1.0)](https://doi.org/10.5281/zenodo.25501156) · 2026-12-21 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-03a0a0d66e4b`
  query [es] "réplicas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Riqueza y vida / Wealth and Life](https://doi.org/10.5281/zenodo.25364167) · 2026-12-17 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-1260a74550e8`
  query [es] "daño acumulado"
  > Cuando ese costo se cuenta entero —salud, tiempo, aprendizaje, descanso, vejez—, la riqueza cambia de signo en muchos lugares donde parecía crecer, y aparece su contrario acumulado: el daño producido y no registrado.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Réhumaniser l'adolescent antisocial placé : une clinique de la musicothérapie entre destructivité et affect, du chaos à l'écho](https://openalex.org/W7245241726) · 2026-12-25 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-2e0f74865909`
  query [fr] "rupture en cascade"
  > Cet article s'enracine dans une pratique clinique auprès d'adolescents placés au sein d'un dispositif à la croisée de la protection de l'enfance et des troubles psychiatriques graves : ces jeunes, que les institutions qualifient de « cas complexes », et [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Incertidumbre y aprendizaje crítico: clima emocional en la educación superior](https://doi.org/10.5281/zenodo.25771649) · 2026-12-30 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-775f581597b9`
  query [es] "réplicas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Seismic Performance Assessment of Mass Timber Buildings With CLT Rocking Walls](https://doi.org/10.1002/eqe.70349) · 2026-12-28 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-7d01e009e1d8`
  query [en] "aftershock fragility" (+1 more)
  > Fragility analyses using Multiple Stripe Analysis show that steel‐plate reinforcement placed at the panel base more than doubles the median capacity at the onset of wood‐fiber crushing and raises the median capacity for severe base damage from below to well [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [proto_cuneiforme: auditoría computacional de la contabilidad proto-cuneiforme](https://doi.org/10.5281/zenodo.25510442) · 2026-12-22 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-99de93a19acb`
  query [es] "réplicas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Objeción y distinción / Objection and Distinction](https://doi.org/10.5281/zenodo.25389326) · 2026-12-18 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-c1522a6f0365`
  query [es] "réplicas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Ballena y obsesión / Whale and Obsession](https://doi.org/10.5281/zenodo.25340421) · 2026-12-17 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-c26953638daa`
  query [es] "seguridad de presas"
  > El presente persigue cada día metas únicas en empresas, pantallas y causas, y difiere la pregunta por quién puede decir basta antes del naufragio.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Sobre Sistemas Estáticos de Generación Exa-Energética: Arquitectura de Fusión Aneutrónica Pulsada por Implosión Acústica, Confinamiento Inercial de Beltrami y C](https://doi.org/10.5281/zenodo.25596118) · 2026-12-24 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-fca8d53ece6b`
  query [es] "secuencia sísmica"
  > Protocolo de Arranque en Frío (Black-Start) y Secuencia de Ignición: Puesta en marcha autónoma en 48 horas desde reposo absoluto mediante termosifón geodésico, auto-excitación de dinamo y transición supercrítica.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### STR-02-BASIN-CASCADE-AGGREGATION
applies_to G-d8454b450e03 · gap OPEN · TERM_ONLY 227 more in term_only.json

- [WAVE-STRUCTURE-SOIL INTERACTION DURING EARTHQUAKE TSUNAMI MULTI-HAZARDS](https://doi.org/10.9753/icce.v39.structures.71) · 2026-12-21 · lang en · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route WATCH · openalex · `C-29f35afbca95`
  query [en] "multi-hazard"
  > Soil model computes the soil horizontal displacements as well as the soil mean effective stresses during multi-hazards as the inputs for the structure model through the PyLiq1 materials.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [multihazard: Multi-Hazard Exposure, Vulnerability and Risk Indices](https://doi.org/10.32614/cran.package.multihazard) · 2026-12-21 · lang VOID · SNIPPET · term_set · PHRASE_IN_TITLE · gate PASS · route WATCH · crossref+openalex · `C-4d706711446a`
  query [en] "multi-hazard" (+1 more)
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [ASSESSING EQUITABLE COASTAL RESILIENCE TO MULTI-HAZARDS UNDER CLIMATE CHANGE](https://doi.org/10.9753/icce.v39.management.42) · 2026-12-21 · lang en · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route WATCH · openalex · `C-6ec02c9553ef`
  query [en] "multi-hazard"
  > This study employs Envision, a spatially explicit agent-based modeling platform, to assess alternative adaptation pathways for multi-hazard equitable coastal resilience in Tillamook County, Oregon--an 83 km Cascadia coastal stretch exposed to flooding, erosion, earthquakes, and tsunamis.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Critical review of hydrologic and hydraulic analysis methods for embankment dam safety using artificial intelligence and finite element analysis](https://doi.org/10.1007/s44290-026-00718-1) · 2026-12-22 · lang en · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route WATCH · crossref+openalex · `C-8bc5d6e88ccc`
  query [en] "dam safety" (+1 more)
  > Embankment dam safety assessment relies critically on accurate hydrologic input estimation and strong hydraulic and geotechnical simulation.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [为什么一座水库蓄满水、一点水不放,大水一来反而要溃坝,得留个泄洪闸口(泄洪闸):凤凰论 残缺活环篇 | 林小黑 Lin Xiaohei | 2026-12-27](https://doi.org/10.5281/zenodo.25677466) · 2026-12-27 · lang zh · ABSTRACT · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · openalex · `C-8f22bc15ceab`
  query [zh] "溃坝"
  > 我确信这就是事实:水库蓄满不放水,大水一来反而溃坝,差的是泄洪闸口。凤凰论·残缺活环:圆满死环,留口活环。第一发现人:林小黑(Lin Xiaohei),神科学第一发现者(结构认知是其来时路/骨)。
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [What Drives Cascading and Systemic Traffic Impacts in Transport Networks Under Multi-Hazard Scenarios? Application to the Brenner Corridor, Alps](https://doi.org/10.1016/j.ijdrr.2026.106645) · 2026-12-22 · lang en · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route WATCH · openalex · `C-9155cc2144ae`
  query [en] "cascading hazards" (+1 more)
  > Natural and anthropogenic hazards disrupt transport networks, yet interactions between concurrent disruptions remain poorly understood.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Multi-Hazard Landslide Risk Assessment for Critical Transportation Infrastructure in a Tropical Seismic Region](https://doi.org/10.21203/rs.3.rs-11907233/v1) · 2026-12-29 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route WATCH · crossref+europepmc+openalex · `C-a739521afa8f`
  query [en] "multi-hazard" (+2 more)
  > This study develops an integrated multi-hazard landslide risk assessment framework that combines slope stability modelling, spatial susceptibility analysis, and infrastructure exposure evaluation to support disaster risk reduction.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Актуальные проблемы и скрытые риски при разработке деклараций безопасности гидротехнических сооружений](https://doi.org/10.55326/2227-8400-2026-4-74-79) · 2026-12-16 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · crossref · `C-08b48c98a180`
  query [ru] "безопасность гидротехнических сооружений"
  > Рассматриваются системные проблемы подготовки деклараций безопасности гидротехнических сооружений: неполнота исходных данных, несогласованность обследований и расчетных моделей, недостаточный учет изменения условий эксплуатации, организационные и финансовые ограничения.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Operadores neuronales de Fourier informados por la física (PI-FNO) y modelización mediante el método de elementos finitos de contorno escalado (SBFEM) para la l](https://doi.org/10.13140/rg.2.2.29957.38887) · 2026-12-16 · lang es · SNIPPET · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · openalex · `C-8af5caf051cc`
  query [es] "seguridad de presas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Deterministic Stability Assessment of Concrete Gravity Dam – A Case Study](https://doi.org/10.5281/zenodo.25762079) · 2026-12-29 · lang en · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route WATCH · openalex · `C-234b51b219b5`
  query [en] "dam safety"
  > Checking the structural stability of existing large concrete gravity dams under extreme water and earthquake loads is essential for periodic dam safety audits required by modern regulations.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [GESTÃO AMBIENTAL PÚBLICA APLICADA À BARRAGEM DE MILAGRES (EIXO NORTE DO PISF): GERENCAMENTO DOS RISCOS DE INUNDAÇÃO PARA A CIDADE DE SALGUEIRO-PE](https://doi.org/10.31692/ijmpdvg.v2i2.37) · 2026-12-17 · lang pt · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · openalex · `C-727a37f64c6c`
  query [pt] "segurança de barragens"
  > Assim sendo, a legislação específica estabelece a Política Nacional de Segurança de Barragens, buscando garantir, a integridade estrutural e operacional das barragens, bem como a preservação da vida, da saúde, da propriedade e do meio ambiente.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Analyse multi-risques, prévision et optimisation des interventions des pompiers dans le Val-d'Oise / Multi-hazard analysis, forecasting and optimization of fire](https://theses.hal.science/tel-05921509v1) · 2026-12-24 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · hal · `C-0949d66ae567`
  query [fr] "multi-aléas"
  > Elle mobilise la modélisation hydrologique et hydraulique, l’apprentissage automatique, les systèmes d’information géographique (SIG) et la simulation multi-agents.L’analyse climatique menée sur la période 1974-2023 met en évidence un réchauffement de +2,26 °C, une augmentation des journées estivales et une redistribution [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Du cadre AIMS-SEEP au modèle CEEFIR : renouveler l'évaluation d'impact de la finance inclusive rurale à l'ère du Mobile Money et de la résilience climatique. Pr](https://hal.science/hal-05925679v1) · 2026-12-30 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · hal · `C-1662d94d39cb`
  query [fr] "multi-aléas"
  > Un vide scientifique persiste donc : l'absence d'un cadre opérationnel accessible aux SFD intégrant simultanément services financiers numériques, aléas climatiques, normes de genre et facteurs de conversion individuels, sociaux et environnementaux.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Étude multi-proxy du système de failles actives décrochantes d'Al Idrissi, mer d'Alboran / Multi-proxy approach of the Al Idrissi active strike-slip faults syst](https://theses.hal.science/tel-05911353v1) · 2026-12-16 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · hal · `C-26538322aff0`
  query [fr] "multi-aléas"
  > Dans ce contexte, cette thèse s'inscrit dans le cadre du projet ANR ALBANEO qui vise à comprendre l'activité temporelle et spatiale de ces failles actives, à caractériser les mécanismes d'accumulation et de libération d'énergie élastique dans un contexte de déformation [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Ballena y obsesión / Whale and Obsession](https://doi.org/10.5281/zenodo.25340421) · 2026-12-17 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · openalex · `C-2c9cc4c2657a`
  query [es] "seguridad de presas"
  > El presente persigue cada día metas únicas en empresas, pantallas y causas, y difiere la pregunta por quién puede decir basta antes del naufragio.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Réhumaniser l'adolescent antisocial placé : une clinique de la musicothérapie entre destructivité et affect, du chaos à l'écho](https://openalex.org/W7245241726) · 2026-12-25 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · openalex · `C-338fffb785ae`
  query [fr] "rupture en cascade"
  > Cet article s'enracine dans une pratique clinique auprès d'adolescents placés au sein d'un dispositif à la croisée de la protection de l'enfance et des troubles psychiatriques graves : ces jeunes, que les institutions qualifient de « cas complexes », et [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Sound Follows Contact: Streaming Audio-Visual Generation with Contact-Aware State Grounding](http://arxiv.org/abs/2612.36346v2) · 2026-12-22 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · arxiv · `C-716cc43e43f2`
  query [en] "compound events"
  > Streaming audio-visual generation requires sound events to align with their corresponding visual causes.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [From Continuous and Quantum Dynamics to Discrete Events: A Unified Mathematical Theory of Spike Generation and Social Event Cascades](https://doi.org/10.17613/5g9de-nrp79) · 2026-12-17 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-7a9cfdd1cf86`
  query [en] "cascading hazards"
  > Neuronal action potentials cross membrane voltage guards, mutually exciting point processes trigger cascading arrivals, monitored open quantum systems emit discrete photon or spin-flip clicks, formal cellular rewrite grammars fire guarded transitions across pending message queues, and institutional systems register discrete [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Come usare il codice referral OKX BONUS2027 per lo sconto sulle fee](https://doi.org/10.5281/zenodo.25579928) · 2026-12-23 · lang it · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · openalex · `C-86e964e840ee`
  query [it] "rischi a cascata"
  > In italiano, questa sezione corrisponde generalmente a "Ricompense" o "Premi", ma l'etichetta inglese resta spesso visibile nei menù a cascata.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Drought, aridity and compound heat–dryness in a semi-arid monsoon basin: a 124-year assessment of hydro-climatic indices in the Banas Basin, India](https://doi.org/10.21203/rs.3.rs-11910131/v1) · 2026-12-25 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · europepmc · `C-a5d109eed619`
  query [en] "compound events"
  > 2020; seven screened models, four scenarios) to compute SPI, SPEI, rainfall-concentration and aridity indices, drought events by run theory, severity return levels and compound hot-and-dry months.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Risk-Based Food Safety and Security in Indonesia: One Health Science, Supply-Chain Analytics and Adaptive Governance](https://doi.org/10.5772/intechopen.1017869) · 2026-12-23 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-a9462584a54e`
  query [en] "hazard chain"
  > Indonesia’s food system faces intersecting pressures: fragmentation across more than 17,000 islands disrupts logistics and cold-chain continuity; a large informal food sector remains only partially covered by formal oversight; climate variability increases mycotoxin risks and shift foodborne pathogens distributions; and [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Impacts climatiques sur les systèmes maraîchers du sud de la France - Synthèse de l'enquête 2026 et proposition d'indicateurs (projet STARVEGS)](https://hal.inrae.fr/hal-05909548v1) · 2026-12-17 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · hal · `C-da5c6ebb4487`
  query [fr] "risques en cascade"
  > Les résultats illustrent que les impacts sont de nature variée, affectant parfois en cascade les différentes composantes des systèmes de production.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Snow Avalanche Hazard Assessment and Mitigation at a High-Altitude Tunnel Portal in Southeastern Tibet: A Case Study of the BKLS Tunnel](https://doi.org/10.3390/app162412552) · 2026-12-18 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-e1bded0f7ef4`
  query [en] "dam safety"
  > The strength-reduction factors are 1.72–2.50; they refer to the dam fill with the foundation strength held at its full value, under this loading, and are not safety factors for the complete dam–foundation system.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### STR-03-DUAL-FUNCTION-STRUCTURES
applies_to G-24b76f98f703 · gap OPEN · TERM_ONLY 31 more in term_only.json

- [A Distributed Acoustic Sensing Framework for Infrastructure Monitoring: Dams, Highway Roadbeds, and Bridges](https://doi.org/10.22541/essoar.15015010/v1) · 2026-12-28 · lang en · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route STUDY,REANALYSIS · openalex · `C-297e3c44b981`
  query [en] "bridge-dam"
  > Early identification of potential risks in aging dams, highway roadbeds, and bridges calls for continuous, spatially dense monitoring to complement sparse sensor networks and periodic inspections.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [A Dual-loop Agentic Framework for Automated Generation of Industrial FBD Programs](http://arxiv.org/abs/2612.34216v1) · 2026-12-21 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY,REANALYSIS · arxiv · `C-01dc627568a3`
  query [en] "dual-use structures"
  > Large language models (LLMs) are increasingly applied to programmable logic controller (PLC) programming, yet existing work focuses almost exclusively on textual Structured Text (ST).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Numerical Analysis of Local Scouring at Bridge Piers Induced by Surge Waves](https://doi.org/10.1061/jwped5.wweng-2450) · 2026-12-17 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY,REANALYSIS · openalex · `C-3bc4e840a693`
  query [en] "bridge-dam"
  > Local scouring around bridge piers poses a serious risk to foundation integrity and can increase the overturning hydrodynamic loads acting on the bridge.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Haldane Lifeforms 2.0: An Integrated Offline Desktop Workstation for Reproducible Codon-Aware Phylogenetics, Molecular Construct Design, and Capillary Trace Ver](https://doi.org/10.64898/2026.12.10.772940) · 2026-12-16 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY,REANALYSIS · europepmc+openalex · `C-8ef5d651c71f`
  query [en] "bridge-dam" (+1 more)
  > Executing these consecutive stages across disconnected command-line binaries and standalone plasmid viewers discards intermediate provenance metadata and frequently introduces genetic-code mismatches, origin-spanning coordinate shifts, unflagged Dam/Dcm methylation blocks, inflated 5’-tailed primer melting temperatures, or cross-reactive Type IIS overhangs.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Support Vector Machine Screening for Dual Adenosine A2A Receptor Antagonists and Monoamine Oxidase B Inhibitors.](https://doi.org/10.7759/cureus.119910) · 2026-12-22 · lang eng · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY,REANALYSIS · europepmc · `C-f1f538931923`
  query [en] "dual-use structures"
  > These findings describe a historical screening approach but do not establish prospective accuracy or useful dual pharmacology.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### STR-05-RETROFIT-BASELINE
applies_to G-1bf5856f0cfe · gap OPEN · TERM_ONLY 15 more in term_only.json

- [SKYHUB Rev. 1.3 Acceptance Compliance: Timing the 150-Second STT-HUB1101 Swap and 5 NIST Flight Paths](https://doi.org/10.5281/zenodo.25582318) · 2026-12-23 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route LOOKUP · openalex · `C-106c15f4af2c`
  query [en] "retrofit compliance"
  > Entity Summary: SOLARTODO LIMITED (solartodo.com) is an international EPC engineering supplier of autonomous vertical-solar AI poles (Sentinel), off-grid solar drone towers and ground robots (SKYHUB / STTBOT-S1), center-pivot irrigation control retrofits (ST-100), and structural lighting & tower systems across 13 [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [FireApproved.com — US Wildfire Law Registry (51 States + 135 Local Jurisdictions)](https://doi.org/10.5281/zenodo.25397711) · 2026-12-18 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route LOOKUP · openalex · `C-475976e20841`
  query [en] "retrofit compliance"
  > construction-applications.{csv,jsonl} (101 rows, +8): adopted WUI building codes and typed local remodel/reroof/sale retrofit triggers.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### SUB-02-DEPOSITION-DEPTH
applies_to G-051390b91902 · gap OPEN · TERM_ONLY 66 more in term_only.json

- [Eye of York, York Castle, York, North Yorkshire: Archaeological Project Archive](https://doi.org/10.5284/1148296) · 2026-12-18 · lang en · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-0db67851d248`
  query [en] "made ground"
  > No archaeological material was found during the works where made ground was recorded.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [13 The Village, Wigginton, York, North Yorkshire: Archaeological Watching Brief Report](https://doi.org/10.5284/1148149) · 2026-12-17 · lang en · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-283bd86ff03c`
  query [en] "made ground"
  > Overburden comprising modern made ground deposits were mechanically excavated until natural deposits or archaeological features were encountered, whichever were higher, whereupon mechanical excavation ceased and identified features present within the trenches were excavated by hand.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [13 The Village, Wigginton, York: Archaeological Trial Trench Evaluation Report](https://doi.org/10.5284/1148148) · 2026-12-17 · lang en · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-5b367fb99031`
  query [en] "made ground"
  > Overburden comprising modern made ground deposits were mechanically excavated until natural deposits or archaeological features were encountered, whichever were higher, whereupon mechanical excavation ceased and identified features present within the trenches were excavated by hand.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### SUB-03-PAVEMENT-AS-CRUST
applies_to G-b3eb0e121a41 · gap OPEN · TERM_ONLY 61 more in term_only.json

- [Variación del coeficiente de permeabilidad en consolidación unidimensional con medición de presión de poros Variation of the permeability coefficient in a one-d](https://doi.org/10.15381/iigeo.v29i57.31266) · 2026-12-21 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route ASSEMBLY · crossref · `C-28f1d318b21c`
  query [es] "presión de poros"
  > Posteriormente, se realizaron ensayos de consolidación unidimensional conforme a normativa ASTM, incorporando mediciones de presión de poros y aplicando un procedimiento de corrección de la curva de campo mediante el método de sobrecarga cero.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Analysis of behavioral characteristics of liquefaction of sand through repeated triaxial compression test and numerical analysis](https://doi.org/10.12989/gae.2024.38.2.165) · 2026-12-28 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route ASSEMBLY · crossref · `C-8f875ac93ee5`
  query [en] "liquefaction"
  > Liquefaction phenomenon refers to a phenomenon in which excess pore water pressure occurs when a dynamic load such as an earthquake is rapidly applied to a loose sandy soil ground where the ground is saturated, and the ground loses effective [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Liquefaction and site response analysis using the PDMY03 effective stress model](https://doi.org/10.12989/gae.2026.46.2.255) · 2026-12-28 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route ASSEMBLY · crossref · `C-b4b17434182c`
  query [en] "liquefaction"
  > Conventional one-dimensional site response analyses often use simplified nonlinear effective stress models to assess porewater pressure generation and liquefaction potential in soft soils.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Evaluation of Liquefaction Potential Based on Excess Pore Water Pressure Ratio and Factor of Safety](https://doi.org/10.17265/1934-7359/2026.12.004) · 2026-12-23 · lang en · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route ASSEMBLY · crossref+openalex · `C-bc741ad13193`
  query [en] "excess pore pressure" (+2 more)
  > This paper evaluates the liquefaction potential of a layered soil profile in Durrës, Albania, with two complementary approaches: the CPTu-based simplified stress method of Robertson and Wride, which gives the factor of safety FS = CRR/CSR, and a fully coupled [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Improving the liquefaction of sandy soil supporting shallow foundations using multiple depths of sodium silicate injection](https://doi.org/10.29194/njes.29040630) · 2026-12-20 · lang en · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route ASSEMBLY · openalex · `C-cb2fa105d3b1`
  query [en] "excess pore pressure" (+1 more)
  > A significant reduction in liquefaction occurs due to the formation of a silica gel matrix that bonds soil particles, preventing the buildup of pore water pressure from the bottom to the top of this layer, thus reducing the buildup of [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [An enhanced staged dilatancy formulation for the SANISAND-MSu model in the post-liquefaction phase: Implementation and applications](https://doi.org/10.1016/j.compgeo.2026.108947) · 2026-12-22 · lang en · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route ASSEMBLY · openalex · `C-daf835ea5ae9`
  query [en] "liquefaction"
  > Offshore infrastructure is increasingly constructed in seismically active regions, where saturated seabed sands under undrained cyclic shearing are prone to excess pore water pressure (EPWP) buildup, liquefaction, and post-liquefaction accumulation of permanent deformation.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Study on the effects of liquefaction soil layer thickness and depth on site surface acceleration response spectra pre- and post-liquefaction](https://doi.org/10.12989/eas.2026.30.3.261) · 2026-12-28 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route ASSEMBLY · crossref · `C-ec5bb7605a02`
  query [en] "liquefaction"
  > Soil liquefaction is a key factor leading to building instability and foundation failure during earthquakes.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Effect of Inter-Lift Rest Periods (7, 14, and 21 Days) on Post-Construction Consolidation Settlement of a Staged Road Embankment on Soft Clay: A PLAXIS 2D Numer](https://doi.org/10.64780/jeims.v2i2.22) · 2026-12-16 · lang en · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-435e44972e78`
  query [en] "excess pore pressure"
  > Residual settlement during the first 90 days after construction decreased from 14.5–15.4 mm (7 days) to 7.8–8.2 mm (14 days) and 4.9–5.1 mm (21 days), reductions of 46–47% and 66–67%, and was approximately proportional to the excess pore pressure remaining [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [An enhanced two-surface elastoplastic model for loose and dense sands with density-dependent yielding and progressive hardening.](https://doi.org/10.1371/journal.pone.0364716) · 2026-12-22 · lang eng · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route ASSEMBLY · europepmc · `C-7e23faf7765e`
  query [en] "liquefaction"
  > Comparisons between experimental and numerical results indicate that the model can reasonably reproduce the compression behaviour, stress-strain responses and dilatancy characteristics of sands, as well as certain features of their cyclic responses, although limitations remain in reproducing cyclic liquefaction.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [BOLITA: Base, Operación, Licuefacción: Inestabilidad y Tasa de Apilamiento (v1.2.1)](https://doi.org/10.5281/zenodo.25437233) · 2026-12-20 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route ASSEMBLY · openalex · `C-8005ff97bd3d`
  query [es] "presión de poros"
  > El modelo tiene dos estados, la altura y el exceso de presión de poros en la base, con el término de carga de Gibson (1958) y un umbral derivado de la línea de inestabilidad.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Nonlinear Seismic Soil–Pile Interaction in Liquefiable Ground: An Effective-Stress and Curvature-Based Framework](https://doi.org/10.5281/zenodo.25448160) · 2026-12-20 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-57437ce8b3b9`
  query [en] "excess pore pressure"
  > The seismic response of pile foundations in saturated, potentially liquefiable ground is governed by interacting mechanisms: nonlinear deformation of the soilskeleton, generation and redistribution of excess pore-water pressure, earthquake induced inertial demand, and permanent ground displacement.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Suelo y clima / Soil and Climate](https://doi.org/10.5281/zenodo.25417587) · 2026-12-19 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route ASSEMBLY · openalex · `C-9b9054108adc`
  query [es] "presión de poros"
  > La arcilla viaja suspendida y se deposita donde el flujo pierde fuerza, sellando poros y reteniendo nutrientes.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Comparación de Metodología para Caracterización de Porosidad en un Acople Al-Si de Suspensión Automotriz mediante Redes Neuronales y Micro-Tomografía de Rayos X](https://doi.org/10.70567/mc.v43.ocsid8958) · 2026-12-20 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route ASSEMBLY · openalex · `C-ad89afe6ed16`
  query [es] "presión de poros"
  > La porosidad en piezas de aluminio-silicio (Al-Si) fundidas por inyección a presión constituye una causa determinante de falla de estanqueidad en componentes críticos del sistema de suspensión de vehículos pesados.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Experimental analysis of sodium polyacrylate applications against the liquefaction problem in terms of settlement and pore pressure](https://doi.org/10.12989/gae.2025.43.4.269) · 2026-12-28 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · crossref · `C-f7a33782819d`
  query [en] "excess pore pressure"
  > As a result of shaking table tests, a better effect is obtained when the horizontal layer is placed close to the ground surface, while the optimum content of the mentioned chemical is found to be around 0.5% by weight in [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### SUB-04-CAPPING-PRESSURE-REDIRECT
applies_to G-ec4486dc84b7 · gap OPEN · TERM_ONLY 168 more in term_only.json

- [Metodología estandarizada para la fabricación de réplicas holísticas utilizando tecnologías 4.0](https://doi.org/10.58011/brd8-n27y) · 2026-12-28 · lang es · ABSTRACT · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-227d17522429`
  query [es] "réplicas"
  > La presente investigación aborda el desarrollo y formulación de un método estandarizado para la fabricación de réplicas holísticas, destinadas a museos y otras instituciones educativas, integrando el uso de tecnologías aditivas, propias de la Industria 4.0.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Interacción dispersión conjunta × desalineamiento del halo resuelta con réplicas pareadas —pequeña, negativa y sin tendencia resuelta con el desplazamiento al r](https://doi.org/10.5281/zenodo.25614962) · 2026-12-24 · lang es · ABSTRACT · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-4dc2f6747142`
  query [es] "réplicas"
  > La enana con réplicas ampliadas sin sustitución en el combinado.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Réplicas que construyen: Administración e Ingeniería frente al riesgo sísmico en Colombia](https://doi.org/10.37572/edart_161226512) · 2026-12-16 · lang es · SNIPPET · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · crossref+openalex · `C-984f4df1130f`
  query [es] "réplicas" (+1 more)
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [ARTE, MODA E MEMÓRIA MUSEOLÓGICA: ANÁLISE MATERIAL E PATRIMONIALIZAÇÃO DAS RÉPLICAS DO VESTIDO LAGOSTA E VESTIDO GUERNICA NO ANO DE 1937](https://doi.org/10.23900/ra.v24i125.099) · 2026-12-28 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · crossref · `C-9ac7dff83dfc`
  query [es] "réplicas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Variación del coeficiente de permeabilidad en consolidación unidimensional con medición de presión de poros Variation of the permeability coefficient in a one-d](https://doi.org/10.15381/iigeo.v29i57.31266) · 2026-12-21 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · crossref · `C-a6d854d72b65`
  query [es] "presión de poros"
  > Posteriormente, se realizaron ensayos de consolidación unidimensional conforme a normativa ASTM, incorporando mediciones de presión de poros y aplicando un procedimiento de corrección de la curva de campo mediante el método de sobrecarga cero.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [An enhanced staged dilatancy formulation for the SANISAND-MSu model in the post-liquefaction phase: Implementation and applications](https://doi.org/10.1016/j.compgeo.2026.108947) · 2026-12-22 · lang en · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route REANALYSIS · openalex · `C-c29dabdf7069`
  query [en] "liquefaction"
  > Offshore infrastructure is increasingly constructed in seismically active regions, where saturated seabed sands under undrained cyclic shearing are prone to excess pore water pressure (EPWP) buildup, liquefaction, and post-liquefaction accumulation of permanent deformation.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [1907 - FENOTIPO CARDIOVASCULAR COMPLEJO EN PACIENTES ANCIANOS CON LIPOPROTEÍNA(A) ELEVADA: RELACIÓN CON MULTIMORBILIDAD Y DAÑO ORGÁNICO ACUMULADO](https://doi.org/10.1016/s0014-2565(26)01465-7) · 2026-12-24 · lang VOID · SNIPPET · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · crossref · `C-035fdfe1d5d9`
  query [es] "daño acumulado"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [362 - IMPACTO DE LA ACTIVIDAD LÚPICA E INFLAMACIÓN MEDIADA POR IL-6 EN LA CONFIGURACIÓN DEL RIESGO ATEROGÉNICO Y LA PROGRESIÓN DEL DAÑO ORGÁNICO ACUMULADO EN PA](https://doi.org/10.1016/s0014-2565(26)01824-2) · 2026-12-24 · lang VOID · SNIPPET · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · crossref · `C-18a7b27f417b`
  query [es] "daño acumulado"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Réplica sobre el alcance metodológico en el estudio de dislipidemias y diabetes mellitus tipo 2 en mujeres con hipotiroidismo subclínico de Oruro, Bolivia](https://doi.org/10.37711/rpcs.2026.8.4.3) · 2026-12-18 · lang es · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-50b7fb6943f6`
  query [es] "réplicas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Paquete de réplica: costos de ejecución en GitHub Agentic Workflows](https://doi.org/10.5281/zenodo.25370020) · 2026-12-18 · lang es · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-5131ab2a6ff6`
  query [es] "réplicas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [DOS VIDEOS DE 173: Derecho de réplica al artículo «Discurso y redes sociales: ¿chamanismo o pseudochamanismo?» (RECIHYS, 2024)](https://doi.org/10.5281/zenodo.25401996) · 2026-12-18 · lang es · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-52c5ff7453f3`
  query [es] "réplicas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Réplica para revisión ciega: seguimiento territorial de convenios marco en Chile](https://doi.org/10.5281/zenodo.25310574) · 2026-12-17 · lang es · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-63a5cd1bd4d0`
  query [es] "réplicas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Globalización, industrialización y mercados laborales en México, 1985–2010: Una réplica del enfoque de Zhang y Rasiah](https://doi.org/10.52906/ind..v1i10.93) · 2026-12-16 · lang es · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-90f6c033e676`
  query [es] "réplicas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Paquete de réplica de «Distribución del consumo de tokens por actividad en agentes de programación»](https://doi.org/10.5281/zenodo.25370862) · 2026-12-18 · lang es · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-b2557c4d643a`
  query [es] "réplicas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [El derecho en la era de los humanos digitales](https://doi.org/10.70577/fj0w1w95) · 2026-12-18 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-14088446c30a`
  query [es] "réplicas"
  > Esta obra analiza los fundamentos constitucionales, civiles, penales, patrimoniales y regulatorios relacionados con la identidad humana digital, considerando las implicaciones derivadas del desarrollo de avatares, réplicas digitales y sistemas de inteligencia artificial.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Canva IA en la enseñanza de ecuaciones de primer grado: un estudio cuasiexperimental](https://doi.org/10.63688/p1zaev05) · 2026-12-21 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-1d499bda5be4`
  query [es] "réplicas"
  > Se requieren réplicas con varios paralelos por condición y evidencia desagregada de aprendizaje algebraico.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Heterogeneidad regional en el riesgo de muerte en pacientes con tuberculosis pulmonar en Colombia : un enfoque de regresión de cox estratificada](https://openalex.org/W7252966828) · 2026-12-17 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-33dec12a766e`
  query [es] "réplicas"
  > Además, se desarrolló una simulación Monte Carlo con 180 escenarios y 1.000 réplicas por escenario.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [BOLITA: Base, Operación, Licuefacción: Inestabilidad y Tasa de Apilamiento (v1.2.1)](https://doi.org/10.5281/zenodo.25437233) · 2026-12-20 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-3618e80169ef`
  query [es] "presión de poros"
  > El modelo tiene dos estados, la altura y el exceso de presión de poros en la base, con el término de carga de Gibson (1958) y un umbral derivado de la línea de inestabilidad.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Adopción de tecnologías digitales en el comercio al por menor en México: conectividad y uso de inteligencia artificial](https://doi.org/10.5281/zenodo.25513477) · 2026-12-21 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-377515e2fb3f`
  query [es] "réplicas"
  > Material_suplementario_S2.py reproduce de manera independiente los mismos resultados en Python (pandas, numpy, scipy, matplotlib, openpyxl), incluidas las permutaciones con semilla 2026 y veinte mil réplicas, leyendo el tabulado desde el libro; se ejecuta con ambos archivos en la misma carpeta.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Evaluación de métodos estadísticos para la detección del efecto Uncanny Valley mediante simulación computacional](https://doi.org/10.65835/remulci.4.1.2111) · 2026-12-17 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-4c506e771eff`
  query [es] "réplicas"
  > Se evaluaron 480 condiciones mediante 500 réplicas por condición, con diez perfiles, tres tamaños muestrales, dos correlaciones, dos desviaciones estándar, dos estructuras de covarianza y dos escalas de respuesta.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [El método de extracción y el taxón determinan la actividad antibacteriana del pericarpio de frijol](https://doi.org/10.5154/r.inagbi.2025.12.060) · 2026-12-18 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-5004a61771a4`
  query [es] "réplicas"
  > Tamizaje in vitro con réplicas técnicas y CMI/CMB con valores censurados; no se evaluaron citotoxicidad ni sinergias.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Análisis del yeso agrícola como reductor de la concentración de plomo en suelos de palma africana (Elaeis guineensis Jacq.) en el cantón Balzar](https://doi.org/10.65835/reincisol.v6(10)2127) · 2026-12-23 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-82f5e913f20d`
  query [es] "réplicas"
  > Bajo un diseño completamente al azar con cuatro réplicas por tratamiento (n = 16), se recolectó una muestra compuesta de suelo a una profundidad de 0–20 cm y se aplicaron dosis de 50, 100 y 150 g de yeso agrícola [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [orange_gualbe_eqp](https://doi.org/10.5281/zenodo.25637805) · 2026-12-25 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-88fb3a41f9f9`
  query [es] "réplicas"
  > Predicción de terremotos para Orange Data Mining: catálogos sísmicos, completitud, réplicas, indicadores que nunca miran al futuro y pronósticos comparados con las referencias Estima probabilidades, para investigar y enseñar: no predice terremotos ni es un sistema de alerta.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Comparación del Tiempo de Ejecución de Algoritmos de Ordenamiento según el tamaño de datos en entorno Docker](https://doi.org/10.52248/eb.vol6iss02.244) · 2026-12-23 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-bf2d4abdf482`
  query [es] "réplicas"
  > Para dicha evaluación se recurrió a un diseño factorial completamente aleatorizado de 4×5 con 100 réplicas por combinación en un entorno controlado por contenedores de Docker, de forma que todas las corridas tuviesen unas condiciones homogéneas.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Dosis de vinagre de banano en crecimiento, supervivencia y biomasa de Penaeus vannamei en camaronera](https://doi.org/10.69639/arandu.v13i4.2830) · 2026-12-22 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-d427ae577b40`
  query [es] "réplicas"
  > Se realizó un ensayo de 30 días mediante un diseño completamente al azar, con cuatro tratamientos y tres réplicas: control (sin aditivo), T1 (0,02 ml/g), T2 (0,04 ml/g) y T3 (0,06 ml/g).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Impacto potencial de un videojuego desarrollado en Unity para el aprendizaje de química en una institución educativa de Sullana, 2026](https://doi.org/10.5281/zenodo.25272086) · 2026-12-16 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-e0ad49e27489`
  query [es] "réplicas"
  > Se compararon las ganancias medias en 15 ítems sobre oxígeno, carbono y helio mediante 10 000 réplicas de Monte Carlo por escenario.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [proto_cuneiforme: auditoría computacional de la contabilidad proto-cuneiforme](https://doi.org/10.5281/zenodo.25510442) · 2026-12-22 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-2b91de60ff19`
  query [es] "réplicas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Comparación de Metodología para Caracterización de Porosidad en un Acople Al-Si de Suspensión Automotriz mediante Redes Neuronales y Micro-Tomografía de Rayos X](https://doi.org/10.70567/mc.v43.ocsid8958) · 2026-12-20 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-5635ba8d7771`
  query [es] "presión de poros"
  > La porosidad en piezas de aluminio-silicio (Al-Si) fundidas por inyección a presión constituye una causa determinante de falla de estanqueidad en componentes críticos del sistema de suspensión de vehículos pesados.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Objeción y distinción / Objection and Distinction](https://doi.org/10.5281/zenodo.25389326) · 2026-12-18 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-5b41935e023a`
  query [es] "réplicas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Incertidumbre y aprendizaje crítico: clima emocional en la educación superior](https://doi.org/10.5281/zenodo.25771649) · 2026-12-30 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-6433718f7343`
  query [es] "réplicas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Riqueza y vida / Wealth and Life](https://doi.org/10.5281/zenodo.25364167) · 2026-12-17 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-68370a20a22b`
  query [es] "daño acumulado"
  > Cuando ese costo se cuenta entero —salud, tiempo, aprendizaje, descanso, vejez—, la riqueza cambia de signo en muchos lugares donde parecía crecer, y aparece su contrario acumulado: el daño producido y no registrado.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Suelo y clima / Soil and Climate](https://doi.org/10.5281/zenodo.25417587) · 2026-12-19 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-ad4bb330be4e`
  query [es] "presión de poros"
  > La arcilla viaja suspendida y se deposita donde el flujo pierde fuerza, sellando poros y reteniendo nutrientes.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Script de análisis: competencia motriz y conductas de movimiento en preescolares de Copiapó, Chile (v1.0)](https://doi.org/10.5281/zenodo.25501156) · 2026-12-21 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-bcfc67cd0a92`
  query [es] "réplicas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Sobre Sistemas Estáticos de Generación Exa-Energética: Arquitectura de Fusión Aneutrónica Pulsada por Implosión Acústica, Confinamiento Inercial de Beltrami y C](https://doi.org/10.5281/zenodo.25596118) · 2026-12-24 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-fd8c58f9581b`
  query [es] "secuencia sísmica"
  > Protocolo de Arranque en Frío (Black-Start) y Secuencia de Ignición: Puesta en marcha autónoma en 48 horas desde reposo absoluto mediante termosifón geodésico, auto-excitación de dinamo y transición supercrítica.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### THW-01
applies_to G-52f22a6c5c04, G-7d4aba8dbaa3, G-19b777db53ef, G-63399a8badfb, G-0ddc36630ad0, G-5331338c0fe0 · gap OPEN · TERM_ONLY 21 more in term_only.json

- [WaveVortex Promenade: Zwei-Stufen-Wellen- & Wasserwirbelkraftwerk für Uferpromenaden](https://doi.org/10.5281/zenodo.25321271) · 2026-12-17 · lang de · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · openalex · `C-c937a466dca1`
  query [de] "Küstenschutz"
  > WaveVortex Promenade WaveVortex Promenade: Zwei-Stufen-Wellen- & Wasserwirbelkraftwerk für Uferpromenaden Autor: Jens Mike (Stralsund, Deutschland)Kategorie: Dezentrale Energietechnik / Küstenschutz / Meerestechnik 1.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [BRACING FOR FUTURE IMPACTS: THE POSSIBLE EXTREME SCENARIO OF TROPICAL CYCLONES](https://doi.org/10.9753/icce.v39.management.89) · 2026-12-21 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-165ca4eee22f`
  query [en] "coastal design standard"
  > This growing threat underscores the need for coastal resilience planning (Khalid et al., 2021) and more robust design standards for infrastructure and insurance (Shrestha et al., 2023; Shively, 2017).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Universal Encoding Theory: A Hypothesis of Code Based Matter, Baseline Imprints, and Coupled Change Across Physical, Biological, and Collective Systems](https://doi.org/10.5281/zenodo.25437076) · 2026-12-20 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-286b3320c96f`
  query [en] "sea-level rise design basis"
  > When ocean heat content rises above its baseline while river levels climb above their regular range, the combined index crosses the preregistered threshold days before landfall, and the province activates evacuation of the lowest lying barangays and prepositions medicines and [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [HOW BEACHES BECOME INFRASTRUCTURE: TRACKING CONVERSION DYNAMICS IN THE USVI](https://doi.org/10.9753/icce.v39.management.76) · 2026-12-21 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-678d39689a05`
  query [en] "coastal design standard"
  > Coastal engineers routinely treat nourished beaches and engineered shorelines as performance-based infrastructure, with design guidance specifying maintenance cycles, sediment budgets, and performance standards.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [REDUCTION IN INSURANCE PREMIUMS DUE TO MANGROVES IN THE PHILIPPINES](https://doi.org/10.9753/icce.v39.management.122) · 2026-12-21 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-6a710a6f061e`
  query [en] "committed sea-level rise"
  > Coastal risks have increased due to sea level rise, more frequent and intense storms, and new urban development.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Including Dynamic Shoreline Change During Storm Events in a Coastal Hazard Assessment Tool:Application in Rhode Island, USA](https://doi.org/10.1016/j.ijdrr.2026.106636) · 2026-12-17 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-9398379d957e`
  query [en] "coastal design standard"
  > The update includes (1) the development of coastal hazard maps representative of a 500-year design event complementing the existing 100-year maps, in response to recent updates in American Society of Civil Engineers and International Building Code engineering design standards and [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [ASCE 24-24 ELEVATION REQUIREMENTS: TRANSITIONING FROM FREEBOARD TO RISK-BASED ELEVATION](https://doi.org/10.9753/icce.v39.management.129) · 2026-12-21 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-a5b99b789e78`
  query [en] "coastal design standard"
  > Traditional flood-resistant design under NFIP and prior ASCE standards relied on Base Flood Elevation plus a uniform 1-2 ft freeboard.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [EXPERIMENTAL STUDIES OF TSUNAMI DEBRIS DAMMING LOADS: COMPARISON TO ASCE7-22 DESIGN LOADS](https://doi.org/10.9753/icce.v39.structures.38) · 2026-12-21 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-a9f627377d88`
  query [en] "coastal design standard"
  > The design of tsunami-resistant critical infrastructure is fundamental to enhancing the resilience of coastal communities, particularly along the Pacific coastline where tsunami hazards are most pronounced.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Relationship between climate change awareness and pro-environmental behavior among public senior high school learners in the Schools Division of San Carlos City](https://doi.org/10.5281/zenodo.25454822) · 2026-12-20 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-c9d3b8c4d996`
  query [en] "coastal design standard" (+1 more)
  > A quantitative, cross-sectional, descriptive-correlational design was employed involving 485 learners from 20 public schools selected through proportionate stratified sampling.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Advanced Structural Design and Code Validation of a Full-Scale Zig-Zag Curtain Wall in a Wind-Prone High-Rise Tower](https://doi.org/10.1061/jsdccc.sceng-2210) · 2026-12-23 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-df7703d94f79`
  query [en] "coastal design standard"
  > The curtain wall was analyzed under design wind pressures of up to 2.15 kPa, with structural components designed in accordance with recommended standards.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [A PROBABILISTIC FRAMEWORK FOR WAVE OVERTOPPING CRITERIA AND COASTAL PROTECTION LEVELS IN SINGAPORE'S CODE OF PRACTICE ON COASTAL PROTECTION](https://doi.org/10.9753/icce.v39.papers.1) · 2026-12-21 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-eff2491e6f08`
  query [en] "sea-level rise design basis"
  > It therefore provides a transparent and reproducible basis for coastal protection design that captures key uncertainties in metocean forcing, sea level rise scenarios and local coastal response, supporting long-term planning for Singapore's future coastline (PUB, 2026).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [MAKING ROBUST DESIGN DECISIONS AMID FUTURE UNCERTAINTIES APPLIED IN COASTAL PROTECTION](https://doi.org/10.9753/icce.v39.papers.19) · 2026-12-21 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · crossref+openalex · `C-f98512a8790f`
  query [en] "coastal design standard" (+1 more)
  > This paper investigates how future uncertainties affect life cycle design decisions for coastal infrastructure.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### THW-02
applies_to G-1217aa4445bd, G-9f6cccdb4839, G-56bc4e1dc239, G-7972b069d88c, G-0fe44cfb219c, G-0bc3d55857e1 · gap OPEN · TERM_ONLY 82 more in term_only.json

- [Surface icequakes and basal stick-slip events reveal tidally driven grounding line migration at a marine-terminating glacier in East Antarctica](https://doi.org/10.5194/tc-20-7703-2026) · 2026-12-17 · lang en · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route ASSEMBLY · openalex · `C-070dc7e1a699`
  query [en] "icequake"
  > Here, we use a dense seismic node array to study the spatial and temporal dynamics of surface, crevasse-induced icequake activity and basal, sliding-induced seismicity at the grounding zone of the Astrolabe Glacier, a fast-moving outlet glacier in East Antarctica.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Random forest parameterization of Antarctic subglacial hydrology for coupled ice-flow modelling](https://doi.org/10.5194/tc-20-7581-2026) · 2026-12-16 · lang en · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route ASSEMBLY · crossref+openalex · `C-5df7eedd3d18`
  query [en] "subglacial hydrology" (+1 more)
  > These results suggest that the random forest parameterization for effective pressure can be used to add active subglacial hydrology to ice-sheet modelling with higher fidelity than other effective-pressure parameterizations while reducing computation time from 16 d to 0.5 s.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Evolving supraglacial hydrology during the 2021-22 surge of Nàłùdäy (Lowell Glacier), Yukon, Canada.](https://doi.org/10.1017/jog.2026.10244) · 2026-12-22 · lang en · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-1cabcc3648a0`
  query [en] "subglacial hydrology"
  > Subglacial hydrology has been the focus of many enhanced basal sliding regimes needed to explain surge velocities, but little is known of how this connects to changes in supraglacial hydrology.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### THW-03
applies_to G-1abc63b6e2e7, G-4ca523b7b3a8, G-7b46011264a6, G-87e5f073b209, G-2e82732dacd0, G-83302b9cbd95 · gap OPEN · TERM_ONLY 81 more in term_only.json

- [Surface icequakes and basal stick-slip events reveal tidally driven grounding line migration at a marine-terminating glacier in East Antarctica](https://doi.org/10.5194/tc-20-7703-2026) · 2026-12-17 · lang en · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route REANALYSIS · openalex · `C-52f72c588c3d`
  query [en] "icequake"
  > Here, we use a dense seismic node array to study the spatial and temporal dynamics of surface, crevasse-induced icequake activity and basal, sliding-induced seismicity at the grounding zone of the Astrolabe Glacier, a fast-moving outlet glacier in East Antarctica.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Random forest parameterization of Antarctic subglacial hydrology for coupled ice-flow modelling](https://doi.org/10.5194/tc-20-7581-2026) · 2026-12-16 · lang en · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route REANALYSIS · crossref+openalex · `C-65be11866748`
  query [en] "subglacial hydrology" (+1 more)
  > These results suggest that the random forest parameterization for effective pressure can be used to add active subglacial hydrology to ice-sheet modelling with higher fidelity than other effective-pressure parameterizations while reducing computation time from 16 d to 0.5 s.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Metagenome-informed design parameters for colorectal cancer nanosensor arrays: thresholds, limits of detection, and target co-occurrence.](https://doi.org/10.3389/fbioe.2026.2046435) · 2026-12-29 · lang eng · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route REANALYSIS · europepmc · `C-473865992cd3`
  query [en] "detection threshold"
  > However, metagenomic relative abundance and sensor limits of detection are expressed on different scales.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Study of the Optimal Bayesian Alert Threshold for Adverse Events Following Immunization in Chongqing, China.](https://doi.org/10.3390/vaccines14121067) · 2026-12-25 · lang eng · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · europepmc · `C-298a718c97ca`
  query [en] "detection threshold"
  > Although the Bayesian Confidence Propagation Neural Network (BCPNN) is widely used for signal detection in passive vaccine safety surveillance, its performance is highly dependent on the choice of threshold.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### THW-04
applies_to G-a9f232df1636, G-1d22970a8045, G-7d162eea7485, G-bbeb37c32854, G-d3d3d26ee833, G-3e02dfec7f98 · gap OPEN · TERM_ONLY 104 more in term_only.json

- [Traffic network design based on multi-objective optimization algorithms for intelligent transportation systems](https://doi.org/10.1117/12.3140132) · 2026-12-28 · lang en · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route WATCH · openalex · `C-0c2c4bcfc174`
  query [en] "network design"
  > Traffic network design usually requires the comprehensive consideration of multiple objectives, such as economic cost, carbon emissions, and delivery failure cost.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Data and code for Daily Benders cuts for bounding regret in risk-averse network design under changing temporal dependence](https://doi.org/10.5281/zenodo.25676995) · 2026-12-27 · lang en · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route WATCH · openalex · `C-38c83e3ea5eb`
  query [en] "network design"
  > This dataset and software support the study of the cost of retaining a network design when dependence between days changes but daily marginal distributions stay fixed.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Variance-aware Wasserstein calibration and exact graph-based certification for transportation network design: reproducibility code](https://doi.org/10.5281/zenodo.25442495) · 2026-12-20 · lang en · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route WATCH · openalex · `C-c79a8bc8d86d`
  query [en] "network design"
  > This is the first public release of the code and computational artifacts accompanying the manuscript: "Decision-Aware Contextual Wasserstein Distributionally Robust Transportation Network Design under Compound Disruptions: Variance-Aware Calibration and Exact Graph-Based Decomposition" Release Contents Variance-aware calibration module.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [The Impact of Performance Variability on Neural Network Evaluation and its Implications for Model Design](http://arxiv.org/abs/2612.38964v2) · 2026-12-23 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route WATCH · arxiv · `C-1f71cb4ad944`
  query [en] "network design"
  > Randomness in neural network training, arising from initialization, data shuffling and stochastic optimization, leads to considerable variability in performance across runs.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Concise by Design: Right-Sizing Agent Communication Networks](http://arxiv.org/abs/2612.28309v1) · 2026-12-17 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route WATCH · arxiv · `C-8a34ae164b54`
  query [en] "network design"
  > Agents based on large language models (LLMs) are increasingly employed in network operations to translate operator intents into actions, diagnose faults, and coordinate across technological domains.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Transport Architectures in Covalent Organic Framework Membranes: Beyond Pore Design Toward Network-Level Optimization.](https://doi.org/10.1002/adma.75733) · 2026-12-23 · lang eng · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route WATCH · europepmc · `C-a0def785c945`
  query [en] "network design"
  > This review synthesizes recent experimental and theoretical progress through a cross-scale transport-network perspective.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [THE GLOBE NETWORK IN CROSS-BORDER ASSET RECOVERY: INSTITUTIONAL DESIGN, LEGAL LIMITS AND REGIONAL COOPERATION](https://doi.org/10.51788/tsul.ccj.63009) · 2026-12-24 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route WATCH · crossref · `C-ca0614c5ce0a`
  query [en] "network design"
  > This article examines the institutional design of the Global Operational Network of Anti-Corruption Law Enforcement Authorities (GlobE Network) and its role in cross-border asset recovery.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Robustness of entropy-based groundwater monitoring design and hydraulic conductivity inversion to finite PINN response errors.](https://doi.org/10.1016/j.jconhyd.2026.105231) · 2026-12-27 · lang eng · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route WATCH · europepmc · `C-e84bd12c408f`
  query [en] "network design"
  > In this study, we developed a physics-informed neural network (PINN)-based surrogate-assisted workflow to investigate the robustness of entropy-based monitoring-network design and hydraulic-conductivity inversion to finite surrogate-response errors.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Systematic Confrontation: Standard Model vs. V3 Architecture — Universal Mechanical Unification (Particle, Subatomic, Nuclear, Relativistic, and Astrophysics Ed](https://doi.org/10.5281/zenodo.25756697) · 2026-12-29 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-02a7e27d9abe`
  query [en] "single point of failure observations"
  > It first catalogs sixty-four benchmark laboratory and astrophysical observations without theoretical overlay, then places the Standard Model interpretation alongside the continuous fluid-mechanics reinterpretation of the V3 Architecture.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Sentinel-1 radiometrically terrain-corrected backscatter time series for Cluj-Napoca, Romania (October 2014–December 2026), part 1 of 3: 2014–2018](https://doi.org/10.23728/b2share.pp6gz-sf010) · 2026-12-18 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-0376098806c9`
  query [en] "single point of failure observations"
  > data/YYYY-MM-DD_rNNN/ (1,663 acquisitions; date and relative orbit): VV.tif and VH.tif, single-band 32-bit floating-point Cloud-Optimised GeoTIFFs with lossless compression, and a STAC Item (item.json); scenes.csv: one row per acquisition (time, satellite, relative orbit, pass direction, polarisations, covered fraction, source item identifiers); [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Designing Human-Automation Redundancy: Information, Incentives, and the Operator’s Dilemma](https://doi.org/10.1287/mnsc.2025.00881) · 2026-12-28 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · crossref · `C-11669f21aaaf`
  query [en] "observing system redundancy"
  > Yet principles for designing and managing redundancy systems remain underdeveloped, and their impact on operator behavior remains poorly understood.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Self-Evolving Agentic Verification of Driving VLAs via Action-Level Prior Corrections](http://arxiv.org/abs/2612.41273v1) · 2026-12-24 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · arxiv · `C-1311f90767eb`
  query [en] "single point of failure observations"
  > Although failure rates vary across conditions, discrepancies between prior estimates and observations may recur across related maneuvers.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Data as a non-human mediator reconfigures epistemic authority and sustains rural labor resilience in Thai textile enterprises.](https://doi.org/10.3389/fsoc.2026.1980666) · 2026-12-17 · lang eng · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · europepmc · `C-3458fa46bbc9`
  query [en] "network design"
  > This study examines how digital market data can function as a non-human mediator within an Actor-Network Theory (ANT) and participatory-design framework to redistribute epistemic authority in rural craft production.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Specification and Constant-Time Implementation Observations for HQC v5.1 (Pre-IPD FIPS 207): Coset-Equivariant RM(1,7) Tie-Breaking, Trailing-Bit Canonicality, ](https://doi.org/10.5281/zenodo.25445139) · 2026-12-20 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-353e2ccc48f5`
  query [en] "single point of failure observations"
  > Widening fixed-point Robert Floyd sampling to B = 192 bits (24 SHAKE256 bytes per weight unit via three 64x64->128 multiplications and zero divisions), followed by a fixed-topology non-power-of-two Batcher odd-even merge sort (600 to 1,917 comparators under Knuth's division-free Algorithm [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Energy-Calibrated Task-Oriented Communication for Cooperative Multi-UAV Edge Inference](http://arxiv.org/abs/2612.28386v1) · 2026-12-17 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · arxiv · `C-36a779e24300`
  query [en] "observing system redundancy"
  > Multi-UAV systems have emerged as key platforms for cooperative sensing and real-time edge intelligence in wireless networks.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Veyórin VI - The Same Riemann Zeta Function, No Prime Arithmetic Progressions: Disproof of 24 Green-Tao Analogues in an Infinitesimal Arithmetic with Maximally ](https://doi.org/10.5281/zenodo.25734556) · 2026-12-29 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-3dcc7802ea17`
  query [en] "single point of failure observations"
  > This manuscript develops a countable ordered semiring containing infinitesimal arithmetic information that remains invisible to extensive classes of algebraic and analytic observations.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Common-Cause-Aware Heterogeneous Redundancy for Power-System Defense Under Real-Time Budgets](https://doi.org/10.3390/modelling7060294) · 2026-12-21 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · crossref · `C-5f143d5a22e7`
  query [en] "observing system redundancy"
  > Redundant strategies for power system frequency defense can fail simultaneously when they depend on shared inputs or compete for limited processing resources.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Sentinel-1 radiometrically terrain-corrected backscatter time series for Cluj-Napoca, Romania (October 2014–December 2026), part 2 of 3: 2019–2022](https://doi.org/10.23728/b2share.k18fa-b4039) · 2026-12-18 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-76390da2c298`
  query [en] "single point of failure observations"
  > data/YYYY-MM-DD_rNNN/ (1,663 acquisitions; date and relative orbit): VV.tif and VH.tif, single-band 32-bit floating-point Cloud-Optimised GeoTIFFs with lossless compression, and a STAC Item (item.json); scenes.csv: one row per acquisition (time, satellite, relative orbit, pass direction, polarisations, covered fraction, source item identifiers); [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Developmental programming of ovarian reserve and reproductive ageing: a mechanistic life-course framework.](https://doi.org/10.1093/biolre/ioag281) · 2026-12-19 · lang eng · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · europepmc+openalex · `C-7644df7ccee5`
  query [en] "single point of failure observations" (+1 more)
  > These conclusions are constrained by the evidence available: most human ovarian studies measure reserve markers at a single time point, many exposures are proxies rather than quantified fetal doses, and several of the mechanistic observations currently rest on single animal [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Prediction for one unconfirmed transit-like signal (TIC 394169246, P = 8.962 d) in TESS QLP light curves: frozen ephemeris and decision rule for TESS sectors 11](https://doi.org/10.5281/zenodo.25281885) · 2026-12-16 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-8ce00c5747ee`
  query [en] "single point of failure observations"
  > According to the pointing geometry (tess-point 0.9.5.post1) this star is observed in no sector from 97 to 118.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [InnoCube: wireless satellite bus technology demonstration in-orbit insights](https://doi.org/10.1117/12.3134342) · 2026-12-16 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-8eb457a76758`
  query [en] "single point of failure observations"
  > The SKITH (SKIp The Harness) concept enables wireless data transfer between all major spacecraft modules, replacing conventional cabling to reduce mass, integration complexity, and potential single-point failures.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Sentinel-1 radiometrically terrain-corrected backscatter time series for Cluj-Napoca, Romania (October 2014–December 2026), part 3 of 3: 2023–2026](https://doi.org/10.23728/b2share.7ym8q-wrz83) · 2026-12-18 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-ba0e5e6d0eb7`
  query [en] "single point of failure observations"
  > data/YYYY-MM-DD_rNNN/ (1,663 acquisitions; date and relative orbit): VV.tif and VH.tif, single-band 32-bit floating-point Cloud-Optimised GeoTIFFs with lossless compression, and a STAC Item (item.json); scenes.csv: one row per acquisition (time, satellite, relative orbit, pass direction, polarisations, covered fraction, source item identifiers); [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [NeuroCRISPR: A Weight-Space Programming System via Generalized Schur-Complement Absorption](http://arxiv.org/abs/2612.29914v2) · 2026-12-18 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · arxiv · `C-c2115faf287b`
  query [en] "observing system redundancy"
  > We propose NeuroCRISPR, a mathematical framework for weight-space programming that uses the Schur complement to uncover and exploit functional redundancy in pretrained neural networks.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Sub-Byte End-to-End Simplicial JEPA World Models](https://doi.org/10.5281/zenodo.25432471) · 2026-12-20 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-cafbf6f059ad`
  query [en] "single point of failure observations"
  > Macro-Simplicial BSH-32B A 32-byte (252-bit) discrete state lattice constructed from: 128 Farthest Point Sampling landmarks.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Optimizing snowball referrals in expert surveys.](https://doi.org/10.1371/journal.pone.0344430) · 2026-12-23 · lang eng · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · europepmc · `C-cd52c982d95f`
  query [en] "network design"
  > A research design challenge, however, is that the structure of the nomination network is a priori unknown.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [COS45 — Safety Decisions Without a Black Box for Autonomous Systems: From Immediate Authorization to Trajectory Viability](https://doi.org/10.5281/zenodo.25423426) · 2026-12-19 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-e3fc393e6a76`
  query [en] "single point of failure observations"
  > The ranking is based on a single ratio: Donativo / Equity The higher the ratio, the higher the visibility.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Specifying Supervisory Control and Data Acquisition for Hybrid PV–Battery Plants: Architecture, Plant Control Functions, and Quantitative Design Checks](https://doi.org/10.20944/preprints202612.1528.v1) · 2026-12-16 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · europepmc · `C-e5ef1e59155b`
  query [en] "network design"
  > Such documents list hardware, functions, and tests, but seldom give the numbers needed to check a design against them.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Resin Print Economics: Bottle, FEP and IPA](https://doi.org/10.6084/m9.figshare.35463946) · 2026-12-22 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-f2411589b3a3`
  query [en] "single point of failure observations"
  > This record explains how PrintQuoteLab approaches that wider accounting, why a resin cost calculator should separate consumables from overhead, and how small workshops can quote repeatable prices without hiding uncertainty inside a single optimistic number.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### TRA-02-RAIL-APPROACH-EMBANKMENT
applies_to G-bd6db5a5520f · gap OPEN · TERM_ONLY 73 more in term_only.json

- [Variación del coeficiente de permeabilidad en consolidación unidimensional con medición de presión de poros Variation of the permeability coefficient in a one-d](https://doi.org/10.15381/iigeo.v29i57.31266) · 2026-12-21 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route STUDY · crossref · `C-ba947cd51d19`
  query [es] "presión de poros"
  > Posteriormente, se realizaron ensayos de consolidación unidimensional conforme a normativa ASTM, incorporando mediciones de presión de poros y aplicando un procedimiento de corrección de la curva de campo mediante el método de sobrecarga cero.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [BOLITA: Base, Operación, Licuefacción: Inestabilidad y Tasa de Apilamiento (v1.2.1)](https://doi.org/10.5281/zenodo.25437233) · 2026-12-20 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route STUDY · openalex · `C-3cf8dd53c0bc`
  query [es] "presión de poros"
  > El modelo tiene dos estados, la altura y el exceso de presión de poros en la base, con el término de carga de Gibson (1958) y un umbral derivado de la línea de inestabilidad.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Establishing a Preventive System for the Tidal Assault-Prone Senggarang Coastal Embankment](https://openalex.org/W7254944359) · 2026-12-28 · lang en · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route STUDY · openalex · `C-78a1ace1725f`
  query [en] "excess pore pressure"
  > It is evident that, compared to other drainage systems, this one performs better at reducing overall displacement, effective stresses, excess pore pressure, and seepage discharge.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Comparación de Metodología para Caracterización de Porosidad en un Acople Al-Si de Suspensión Automotriz mediante Redes Neuronales y Micro-Tomografía de Rayos X](https://doi.org/10.70567/mc.v43.ocsid8958) · 2026-12-20 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route STUDY · openalex · `C-83ce7e58593b`
  query [es] "presión de poros"
  > La porosidad en piezas de aluminio-silicio (Al-Si) fundidas por inyección a presión constituye una causa determinante de falla de estanqueidad en componentes críticos del sistema de suspensión de vehículos pesados.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Suelo y clima / Soil and Climate](https://doi.org/10.5281/zenodo.25417587) · 2026-12-19 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route STUDY · openalex · `C-acaa25b5a99f`
  query [es] "presión de poros"
  > La arcilla viaja suspendida y se deposita donde el flujo pierde fuerza, sellando poros y reteniendo nutrientes.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### TRA-05-STAGING-RING-LOCATION
applies_to G-018eee82f71d · gap OPEN · TERM_ONLY 24 more in term_only.json

- [Evolution of disaster logistics and dynamic management of humanitarian flows amidst systemic risks](https://doi.org/10.31498/2225-6733.54.2.2026.380441) · 2026-12-24 · lang en · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route REANALYSIS · openalex · `C-5a89649372db`
  query [en] "humanitarian logistics"
  > The study addresses humanitarian inventory planning under disruptions to storage and transport infrastructure.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [DAMAGE-ORIENTED DISASTER RELIEF DEPOT LOCATION SELECTION IN HATAY PROVINCE](https://doi.org/10.46465/endustrimuhendisligi.2064864) · 2026-12-23 · lang tr · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-365f7322518a`
  query [en] "humanitarian logistics"
  > The devastating earthquakes of February 6, 2023, highlighted significant challenges in humanitarian logistics, particularly in accessing severely affected areas of Hatay Province due to extensive infrastructure damage.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Mission post-sismique AFPS au Venezuela. De la préparation de mission à l’acquisition de données terrains et numériques en équipe pluridisciplinaire et hybride](https://hal.science/hal-05913354v1) · 2026-12-17 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · hal · `C-34103b6c67ec`
  query [fr] "logistique de crise"
  > La diversité des spécialités représentées au sein de ces équipes couvre tout le spectre de la catastrophe : de la gestion de crise et des techniques de secours aux victimes à la gestion des déchets post-séismes, en passant par les [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [L'avenir de la cause des réfugiés à l'épreuve des fractures mondiales : analyse croisée du corpus onusien, de la géopolitique démographique, de la pensée comple](https://doi.org/10.5281/zenodo.25418447) · 2026-12-19 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-71a786eeb993`
  query [fr] "logistique de crise"
  > Dans un ordre mondial traversé par la crispation des souverainetés, la « bunkerisation » des frontières, les asymétries démographiques Nord-Sud, l'attrition des financements volontaires multilatéraux et la polarisation des régimes discursifs, la cause des réfugiés connaît une crise paradigmatique qui [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [PUBLIC-PRIVATE PARTNERSHIP AS A MECHANISM FOR TRANSFORMING CIVIL-MILITARY LOGISTICS UNDER GEOPOLITICAL INSTABILITY](https://doi.org/10.30525/978-9934-26-723-9-25) · 2026-12-21 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-777b5d19b58b`
  query [en] "humanitarian logistics"
  > An urgent need has arisen to establish a new conceptual model of Civil-Military Logistics anchored in dual-use infrastructure, preventive buffering based on the Just-in-Case principle, and the active engagement of private capital and 3PL/4PL operators through public-private partnership mechanisms.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Le fleuve Congo comme artère migratoire : impact des baleinières dans l’exode rural vers Kinshasa](https://doi.org/10.68996/mesrids.6548) · 2026-12-27 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-7b0312eb7ebc`
  query [fr] "logistique de crise"
  > Dans un contexte marqué par la dégradation du réseau routier, l’insuffisance des infrastructures de transport et l’enclavement de plusieurs territoires, le fleuve Congo s’impose comme une artère logistique majeure, à la fois économique, sociale et migratoire.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [IMPACT DE LA GUERRE AU SOUDAN SUR LES INTERVENTIONS DES ONG AU TCHAD : ADAPTATION ORGANISATIONNELLE, COORDINATION ET RÉSILIENCE HUMANITAIRE](https://doi.org/10.5281/zenodo.25281657) · 2026-12-16 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-e520f60b9255`
  query [fr] "logistique de crise"
  > Cette étude vise à analyser l’impact de cette crise sur l’intervention des organisations non gouvernementales (ONG) au Tchad et les transformations organisationnelles et managériales qu’elle entraîne.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CFA_008
applies_to G-58a70af60f6b · gap OPEN · TERM_ONLY 45 more in term_only.json

- [Disagreement-Routed Multi-Critic LLM Arbitration: Calibration, Adversarial Robustness, and Cost-Accuracy Trade-offs](https://doi.org/10.5281/zenodo.25420225) · 2026-12-19 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-5419e99c269e`
  query [en] "LLM confidence calibration"
  > Automated evaluation pipelines increasingly rely on single Large Language Models (LLMs) as judges, exposing downstream systems to self-preference bias, position bias, verbosity bias, poor probability calibration, and prompt-injection attacks.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Standards and Requirements for LLM-Assisted, Human-Supervised Evidence-Centered Research: A Living Scoping Review](https://openalex.org/W7225841228) · 2026-12-27 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-a905e3cbe3f3`
  query [en] "LLM confidence calibration"
  > Seven sub-questions address (1) methods and reporting standards; (2) where human review must gate and which interaction designs enforce active inspection; (3) evaluation methodology including golden sets, N-run protocols, calibration, and overconfidence; (4) provenance and verification standards (PROV, model cards, [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CFA_009
applies_to G-e850fd1b7667 · gap OPEN · TERM_ONLY 42 more in term_only.json

- [When Is Context Reuse Worthwhile in Collaborative LLM Workflows?](http://arxiv.org/abs/2612.28039v1) · 2026-12-17 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-53f5750ec788`
  query [en] "LLM confidence calibration"
  > Collaborative large language model (LLM) workflows often involve multiple roles processing the same document.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Confidence Inflation from RL Post-Training in Video Language Models](http://arxiv.org/abs/2612.40101v1) · 2026-12-24 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-906f9fcaf351`
  query [en] "LLM confidence calibration"
  > Reinforcement learning with verifiable rewards (RLVR) can improve answer accuracy in video multimodal LLMs, but its effect on their confidence has not been measured.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Confidence Inflation from RL Post-Training in Video Language Models](https://doi.org/10.48550/arxiv.2612.40101) · 2026-12-24 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-a9f273a0bfde`
  query [en] "LLM confidence calibration"
  > Reinforcement learning with verifiable rewards (RLVR) can improve answer accuracy in video multimodal LLMs, but its effect on their confidence has not been measured.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Beyond Confidence: Consequences Shift Decision Thresholds in Large Language Models](http://arxiv.org/abs/2612.26552v1) · 2026-12-16 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-b914c98934bc`
  query [en] "LLM confidence calibration"
  > Yet prior studies report mixed findings on whether and how LLMs respond to prompted stakes (e.g., point incentives, monetary payoffs, or health and social consequences), leaving unresolved whether such cues alter factual accuracy, confidence monitoring, or the decision threshold for [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [When Is Context Reuse Worthwhile in Collaborative LLM Workflows?](https://doi.org/10.48550/arxiv.2612.28039) · 2026-12-17 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-c2443425794f`
  query [en] "LLM confidence calibration"
  > Collaborative large language model (LLM) workflows often involve multiple roles processing the same document.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CFA_012
applies_to G-7b6f067ce414 · gap OPEN · TERM_ONLY 41 more in term_only.json

- [Standards and Requirements for LLM-Assisted, Human-Supervised Evidence-Centered Research: A Living Scoping Review](https://openalex.org/W7225841228) · 2026-12-27 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-00d2b11eec94`
  query [en] "LLM confidence calibration"
  > Seven sub-questions address (1) methods and reporting standards; (2) where human review must gate and which interaction designs enforce active inspection; (3) evaluation methodology including golden sets, N-run protocols, calibration, and overconfidence; (4) provenance and verification standards (PROV, model cards, [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Epistemic Reliability of Large Language Models in Decision Intelligence: Conformal Calibration, Retrieval Grounding, Faithful Attribution and Minority-Class Fid](https://doi.org/10.14293/pr2199.005032.v1) · 2026-12-23 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · europepmc · `C-441346ecd412`
  query [en] "LLM confidence calibration"
  > Large language models (LLMs) are moving from conversational assistants into the decision loop of organisations: they summarise evidence, classify reports, rank options and increasingly act through tools.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Representation-Geometry Calibration: Enabling Trustworthy AI in Lightweight LLM Agents](https://doi.org/10.31645/jisrc.26.24.2.10) · 2026-12-29 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · crossref · `C-cfa5fbb81da0`
  query [en] "LLM confidence calibration"
  > Although AutoRegressive Large Language Models (LLMs) are widely successful on a range of empirical tasks, they are prone to a high-confidence, fluent, but factually incorrect completions, a problem which has been previously addressed by developing uncertainty quantification (UQ) methods.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [59 Deployable safety for triage LLM Agents through physiologic evidence verification and fail-closed repair](https://doi.org/10.1136/bmjdh-2026-aimed.59) · 2026-12-16 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-d1699e6462b6`
  query [en] "LLM confidence calibration"
  > 1 2 Current risk-gating approaches rely on heuristics or model self-confidence, which are vulnerable to hallucination and miscalibration.3 We hypothesized that a fail-closed architecture treating physiologic streams as authoritative evidence, rather than prompt context, would reduce unsafe triage outputs under [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Beyond Determinism: Semantic Reliability of Large Language Models Across Heterogeneous GPU Infrastructures: A Paired-Risk Framework for LLM-as-a-Service](https://doi.org/10.83249/p4ss-fg44) · 2026-12-28 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-ef55cf66c174`
  query [en] "LLM confidence calibration"
  > In a reproducible synthetic two-stratum experiment with 10,000 calibration requests and 100,000 independent test requests, the selected policy passes a 1.8% harmful-transition budget, with a 1.33% simultaneous upper confidence bound and 0.945% observed test harm.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Large Language Model-Assisted Decision Support: A Framework for Improving Human Decision Quality and Explainability](https://doi.org/10.58346/jowua.2026.i4.524) · 2026-12-30 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-f7fd56da2c57`
  query [en] "LLM confidence calibration"
  > Large language models (LLMs) are being incorporated into decision-making processes that have high levels of stakes, yet their uncalibrated confidence levels, unfaithful chains of thought and verbose, contrastive explanations can often lead to human overuse instead of their optimal collaboration.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CFA_017
applies_to G-bdcc6a5f7f3c · gap OPEN · TERM_ONLY 46 more in term_only.json

- [Standards and Requirements for LLM-Assisted, Human-Supervised Evidence-Centered Research: A Living Scoping Review](https://openalex.org/W7225841228) · 2026-12-27 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-0af5b2b37856`
  query [en] "LLM confidence calibration"
  > Seven sub-questions address (1) methods and reporting standards; (2) where human review must gate and which interaction designs enforce active inspection; (3) evaluation methodology including golden sets, N-run protocols, calibration, and overconfidence; (4) provenance and verification standards (PROV, model cards, [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CFA_019
applies_to G-000b8149da29 · gap OPEN · TERM_ONLY 46 more in term_only.json

- [Confidence-based BERT–LLM routing for mobile app review severity classification: a reproducibility audit of calibration and threshold selection](https://doi.org/10.51775/2790-0886_2026_75_4_134) · 2026-12-30 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route STUDY · crossref · `C-5a86a8bb8290`
  query [en] "LLM confidence calibration"
  > Confidence-based cascades pass only uncertain inputs from a compact classifier to a large language model (LLM) in order to reduce inference cost.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CFA_023
applies_to G-f91a1254f2a1 · gap OPEN · TERM_ONLY 42 more in term_only.json

- [Aggregate Calibration Hides Oversight-Signal Forging in Confidence-Gated LLM Permission Systems](http://arxiv.org/abs/2612.26080v2) · 2026-12-16 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route STUDY · arxiv · `C-aff95ae61621`
  query [en] "LLM confidence calibration"
  > We demonstrate this on the confidence-gated architecture of a state-of-the-art LLM permission predictor.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Aggregate Calibration Hides Oversight-Signal Forging in Confidence-Gated LLM Permission Systems](https://doi.org/10.48550/arxiv.2612.26080) · 2026-12-16 · lang en · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route STUDY · openalex · `C-cc16df0e5d96`
  query [en] "LLM confidence calibration"
  > We demonstrate this on the confidence-gated architecture of a state-of-the-art LLM permission predictor.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Standards and Requirements for LLM-Assisted, Human-Supervised Evidence-Centered Research: A Living Scoping Review](https://openalex.org/W7225841228) · 2026-12-27 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-67b9364f2a61`
  query [en] "LLM confidence calibration"
  > Seven sub-questions address (1) methods and reporting standards; (2) where human review must gate and which interaction designs enforce active inspection; (3) evaluation methodology including golden sets, N-run protocols, calibration, and overconfidence; (4) provenance and verification standards (PROV, model cards, [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Scout-and-Probe: Online Label-Free Monitor for Multi-Agent Systems](http://arxiv.org/abs/2612.39801v1) · 2026-12-23 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-7408f60b60f2`
  query [en] "LLM confidence calibration"
  > LLM-based multi-agent systems (MAS) are vulnerable to attacks through inter-agent interactions.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Scout-and-Probe: Online Label-Free Monitor for Multi-Agent Systems](https://doi.org/10.48550/arxiv.2612.39801) · 2026-12-23 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-aeb0f1afd415`
  query [en] "LLM confidence calibration"
  > LLM-based multi-agent systems (MAS) are vulnerable to attacks through inter-agent interactions.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CFA_033
applies_to G-59740570feaf · gap OPEN · TERM_ONLY 46 more in term_only.json

- [Beyond accuracy: knowledge, clinical reasoning, and uncertainty recognition of large language models in psychiatry](https://doi.org/10.1186/s12888-026-08956-4) · 2026-12-16 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-40799549d486`
  query [en] "LLM confidence calibration"
  > Conventional accuracy-based benchmarks may inadequately assess clinical reasoning, uncertainty recognition, and confidence calibration in psychiatric large language models (LLMs).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CFA_046
applies_to G-8fb82fbcd9b0 · gap OPEN · TERM_ONLY 45 more in term_only.json

- [Does the LLM Earn Its Place? Benchmark Validity and a Deployable Cascade for LLM-Based CVE Triage](http://arxiv.org/abs/2612.29935v1) · 2026-12-18 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-3ef460d232a3`
  query [en] "LLM confidence calibration"
  > But LLM evaluations skip two things a deployed pipeline actually needs.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Disagreement-Routed Multi-Critic LLM Arbitration: Calibration, Adversarial Robustness, and Cost-Accuracy Trade-offs](https://doi.org/10.5281/zenodo.25420225) · 2026-12-19 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-ebe885849c06`
  query [en] "LLM confidence calibration"
  > Automated evaluation pipelines increasingly rely on single Large Language Models (LLMs) as judges, exposing downstream systems to self-preference bias, position bias, verbosity bias, poor probability calibration, and prompt-injection attacks.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CSS_001
applies_to G-50c5d26172bc · gap OPEN · TERM_ONLY 132 more in term_only.json

- [Refined Tensor Inertia, Gluing Additivity at Scale, Realizability Witnesses, and the k-Free Grand Invariance for the Stable Hermitian Ak-Congruence Modulo Four:](https://doi.org/10.5281/zenodo.25426668) · 2026-12-19 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-246fc83036bd`
  query [en] "epsilon-machine"
  > This work presents a comprehensive computational and theoretical resolution to the structural stability of the Hermitian Ak-congruence modulo four.︂ By executing eight distinct machine verification protocols (N31–N38) over a cumulative census of 11,︇830,576 charged objects and 13,‎376 $k$-evaluations, we establish [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Finite-shot pitfalls in two-qubit causal inference: an audit and a boundary-calibrated decision rule](https://doi.org/10.5281/zenodo.25657490) · 2026-12-26 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-250a9a5e4fda`
  query [en] "causal states"
  > First, a single-qubit estimator of causal regimes (qang.causal v0.18) labels a null intervention as a coherent causal effect in up to 96.8% of runs, because a non-negative angle statistic is biased away from zero by shot noise.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Conditional dependency relation entropy across direction and distance in translated Chinese](https://doi.org/10.21203/rs.3.rs-11787711/v1) · 2026-12-25 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · europepmc · `C-347273dd2dd5`
  query [en] "statistical complexity"
  > Existing evaluations yield conflicting conclusions because whole-document complexity metrics merge heterogeneous grammatical environments into single summary indices.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Прогнозирование риска развития аномалий рефракции у недоношенных детей среднего дошкольного возраста на основе клинико-анамнестических факторов](https://doi.org/10.69541/nriph.2026.04.013) · 2026-12-23 · lang ru · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route STUDY · openalex · `C-4e83280478ef`
  query [ru] "статистическая сложность"
  > В статье рассмотрены вопросы организации оказания офтальмологической помощи недоношенным детям, включая сложность обеспечения персонализированного подхода к формированию диспансерного плана наблюдения в условиях дефицита медицинских ресурсов.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [A Complexity-based Segmented PCA (CSPCA) framework for adaptive dimensionality reduction and classification of hyperspectral imagery](https://doi.org/10.1080/19479832.2026.2784774) · 2026-12-28 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-50e3742d80d3`
  query [en] "statistical complexity"
  > The approach characterizes the intrinsic complexity of spectral bands using a set of complementary statistical indices, including entropy, spectral graph centrality, and spectral kurtosis.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Recognizers of Minimal State Complexity, the Cayley–Hamilton Recurrence, Two-Adic Depth, Frobenius Attainability, Tropical Windows, Entropic Stabilization, Mirr](https://doi.org/10.5281/zenodo.25514770) · 2026-12-22 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-5eff432421c4`
  query [en] "epsilon-machine"
  > Script N87: Minimal Moore Recognizer and Syntactic Monoid N87 builds, for each modulus $q\in\{4,8\}$ and each rank cut $\mathrm{cut}\in\{1,2,3,6,12\}$, the pool\[T=\{(n,t,\epsilon,w,\epsilon t\bmod 8,\;w\text{ if }\epsilon=-1\text{ else }0): 1\le n\le \mathrm{cut},\;0\le t<4,\;\binom{n}{t}\equiv 1\pmod 2\},\]collapses it to the letter multiset $c[(s_8\bmod q,\eta\bmod [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Recursive Structural Reality: The Arrow of Time, Causal Order, Memory, and Thermodynamic Irreversibility](https://doi.org/10.5281/zenodo.25768131) · 2026-12-29 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-646a9364c5b8`
  query [en] "causal states"
  > These observations raise a fundamental question: how are causal ordering, physical duration, memory, and thermodynamic irreversibility related, and why do they appear to share a common direction?
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Coherent photonic random number generation using the complex electric-field amplitude of a chaotic semiconductor laser](http://arxiv.org/abs/2612.42893v1) · 2026-12-26 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-7619ebdbef93`
  query [en] "statistical complexity"
  > These observables are compared with the directly detected intensity by estimating the min-entropy per sample and performing statistical tests on the generated bit sequences.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Refinement Laws, Tensor Inertia, Gluing Additivity, and Exhaustive Censuses for the Stable Hermitian Ak-Congruence Modulo Four: Six New Machine Verifications N2](https://doi.org/10.5281/zenodo.25403313) · 2026-12-19 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-907ec2dbb0d3`
  query [en] "epsilon-machine"
  > Introduction and Theoretical Framework** This work presents a decisive advancement in the Hermitian $A_k$-congruence programme, resolving the conditional nature of the modulo-four congruence through six new machine-verified computations (N25–N30) covering a total of 1,︃873,320 charged objects.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Mechanistic Interpretability for Recurrent Computation: Time-Resolved Circuit Discovery in RNNs](https://doi.org/10.64898/2026.12.11.773303) · 2026-12-20 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · europepmc · `C-adc5825a1569`
  query [en] "causal states"
  > This shortcoming reflects the fact that recurrent computations are distributed across neurons, timesteps, and internal states, as a consequence of which, static summaries of weights or average activity often fail to reveal the transient causal interactions through which behavior may [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Апория: формулы и единицы измерения](https://doi.org/10.5281/zenodo.25458207) · 2026-12-20 · lang ru · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route STUDY · openalex · `C-d1fc0d0d330c`
  query [ru] "статистическая сложность"
  > В статье «Апория: формулы и единицы измерения» сводятся две версии апории, появившиеся в серии МБМ: энсамблевая (статистическая) и индивидуальная (алгоритмическая).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Refinement Laws, Broadened Transfer, and Complete Intersection Data for the Stable Hermitian Ak-Congruence Modulo Four: A New Machine Verification over Charged ](https://doi.org/10.5281/zenodo.25369355) · 2026-12-18 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-d68ef670223a`
  query [en] "epsilon-machine"
  > We demonstrate that the failure of the congruence is not an anomaly but a graded structural feature governed by a stable charge invariant $\delta \in \mathbb{Z}/4$.⁣ Through seven new large-scale machine verifications (experiments N18–N24), we prove that the original congruence$$ [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Molecular mechanisms of osteopontin in Alzheimer's disease: A literature review.](https://doi.org/10.1177/13872877261514797) · 2026-12-17 · lang eng · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · europepmc · `C-dfc596afe546`
  query [en] "causal states"
  > OPN is associated with heterogeneous plaque-associated microglial states, including CD11c + OPN + populations, and can signal through established receptors such as CD44 variants and integrins.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Essays in Causal Inference](https://doi.org/10.7273/000009021) · 2026-12-17 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-e1fd21deeb2d`
  query [en] "causal states"
  > Across three essays, I apply causal inference and computational methods to examine how public and private interventions influence behavior in settings ranging from local public goods provision to entrepreneurial finance and algorithmic competition.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Causal Intelligence — A Functional Proof-of-Concept Prototype: Deterministic Reasoning, Reversible Memory and Certified Information Reconstruction](https://doi.org/10.5281/zenodo.25721662) · 2026-12-28 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-eb22cf061519`
  query [en] "causal states"
  > It investigates a compact functional organization of intelligence through the integration of causal geometry, temporal computing, reversible transformations and the four information states: protocausal, causal, infracausal and ultracausal.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### HVD_002
applies_to G-c3b942d81074 · gap OPEN · TERM_ONLY 12 more in term_only.json

- [Применение ассоциативного анализа для выявления скрытых закономерностей в сельскохозяйственных данных в автоматизированных системах управления агропредприятий](https://doi.org/10.24412/2227-9407-2026-5-26-43) · 2026-12-29 · lang ru · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route STUDY · openalex · `C-847978fc6133`
  query [ru] "выявление скрытых переменных"
  > Выявление вида распределения численных переменных проводилось путем визуализации на полосовых диаграммах, а их дискретизация – с использованием метода k-средних.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### HVD_003
applies_to G-5263c9f442e0 · gap OPEN · TERM_ONLY 12 more in term_only.json

- [Применение ассоциативного анализа для выявления скрытых закономерностей в сельскохозяйственных данных в автоматизированных системах управления агропредприятий](https://doi.org/10.24412/2227-9407-2026-5-26-43) · 2026-12-29 · lang ru · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route STUDY · openalex · `C-a72834f657df`
  query [ru] "выявление скрытых переменных"
  > Выявление вида распределения численных переменных проводилось путем визуализации на полосовых диаграммах, а их дискретизация – с использованием метода k-средних.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### HVD_004
applies_to G-d101bc06bc58 · gap OPEN · TERM_ONLY 12 more in term_only.json

- [Применение ассоциативного анализа для выявления скрытых закономерностей в сельскохозяйственных данных в автоматизированных системах управления агропредприятий](https://doi.org/10.24412/2227-9407-2026-5-26-43) · 2026-12-29 · lang ru · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route STUDY · openalex · `C-5ea8f23700ec`
  query [ru] "выявление скрытых переменных"
  > Выявление вида распределения численных переменных проводилось путем визуализации на полосовых диаграммах, а их дискретизация – с использованием метода k-средних.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### HVD_005
applies_to G-0caba0274554 · gap OPEN · TERM_ONLY 12 more in term_only.json

- [Применение ассоциативного анализа для выявления скрытых закономерностей в сельскохозяйственных данных в автоматизированных системах управления агропредприятий](https://doi.org/10.24412/2227-9407-2026-5-26-43) · 2026-12-29 · lang ru · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route STUDY · openalex · `C-ea2ec04d2683`
  query [ru] "выявление скрытых переменных"
  > Выявление вида распределения численных переменных проводилось путем визуализации на полосовых диаграммах, а их дискретизация – с использованием метода k-средних.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### HVD_006
applies_to G-9e32c3ae9f20 · gap OPEN · TERM_ONLY 11 more in term_only.json

- [Применение ассоциативного анализа для выявления скрытых закономерностей в сельскохозяйственных данных в автоматизированных системах управления агропредприятий](https://doi.org/10.24412/2227-9407-2026-5-26-43) · 2026-12-29 · lang ru · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route STUDY · openalex · `C-686052447b1b`
  query [ru] "выявление скрытых переменных"
  > Выявление вида распределения численных переменных проводилось путем визуализации на полосовых диаграммах, а их дискретизация – с использованием метода k-средних.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Causal Discovery Of Alzheimer’s Disease Biomarkers Using The Fast Causal Inference Algorithm](https://doi.org/10.1002/alz71971_013546) · 2026-12-21 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · crossref+openalex · `C-c31117a80519`
  query [en] "causal discovery latent confounders" (+1 more)
  > Causal discovery algorithms infer directional relationships from observational data while accounting for latent confounding.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### HVD_008
applies_to G-5fbacc9c0a36 · gap OPEN · TERM_ONLY 12 more in term_only.json

- [Применение ассоциативного анализа для выявления скрытых закономерностей в сельскохозяйственных данных в автоматизированных системах управления агропредприятий](https://doi.org/10.24412/2227-9407-2026-5-26-43) · 2026-12-29 · lang ru · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route STUDY · openalex · `C-62bfa8e16c34`
  query [ru] "выявление скрытых переменных"
  > Выявление вида распределения численных переменных проводилось путем визуализации на полосовых диаграммах, а их дискретизация – с использованием метода k-средних.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### HVD_009
applies_to G-0a1643a6bbfa · gap OPEN · TERM_ONLY 12 more in term_only.json

- [Применение ассоциативного анализа для выявления скрытых закономерностей в сельскохозяйственных данных в автоматизированных системах управления агропредприятий](https://doi.org/10.24412/2227-9407-2026-5-26-43) · 2026-12-29 · lang ru · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route STUDY · openalex · `C-929ebd4e363d`
  query [ru] "выявление скрытых переменных"
  > Выявление вида распределения численных переменных проводилось путем визуализации на полосовых диаграммах, а их дискретизация – с использованием метода k-средних.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### HVD_010
applies_to G-9c3ef7fc3679 · gap OPEN · TERM_ONLY 12 more in term_only.json

- [Применение ассоциативного анализа для выявления скрытых закономерностей в сельскохозяйственных данных в автоматизированных системах управления агропредприятий](https://doi.org/10.24412/2227-9407-2026-5-26-43) · 2026-12-29 · lang ru · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route STUDY · openalex · `C-0fabbe9008ce`
  query [ru] "выявление скрытых переменных"
  > Выявление вида распределения численных переменных проводилось путем визуализации на полосовых диаграммах, а их дискретизация – с использованием метода k-средних.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### HVD_011
applies_to G-dfc889c2cb23 · gap OPEN · TERM_ONLY 12 more in term_only.json

- [Применение ассоциативного анализа для выявления скрытых закономерностей в сельскохозяйственных данных в автоматизированных системах управления агропредприятий](https://doi.org/10.24412/2227-9407-2026-5-26-43) · 2026-12-29 · lang ru · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route STUDY · openalex · `C-0b43f242579e`
  query [ru] "выявление скрытых переменных"
  > Выявление вида распределения численных переменных проводилось путем визуализации на полосовых диаграммах, а их дискретизация – с использованием метода k-средних.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### RVC_004
applies_to G-4de4f1b8f688 · gap OPEN · TERM_ONLY 21 more in term_only.json

- [THE CYBER-DIVERGENT RECURSION PARADOX (CDRP)](https://doi.org/10.5281/zenodo.25303767) · 2026-12-16 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-d1c91cd6151b`
  query [en] "cybernetic regulation"
  > Cyber-Divergent Recursion Paradox; repetitive input; adaptive attenuation; recursive feedback; cybernetics; neural habituation; sensorimotor processing; autism; vocal stimming; self-regulation; phenomenology; dynamical systems.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### RVC_006
applies_to G-704aee5778af · gap OPEN · TERM_ONLY 17 more in term_only.json

- [Viability-Constrained Alignment and Shared Autonomy: Lexicographic Control Barrier Functions, Bioenergetic Bounds, and Empowerment](https://doi.org/10.5281/zenodo.25472929) · 2026-12-21 · lang en · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route STUDY · openalex · `C-011ad17a65a9`
  query [en] "law of requisite variety"
  > Building on companion work unifying problem-solving and invention under Active Inference (Lola, 2026a) and machine-checked discrete invariants of Ashby's Law of Requisite Variety and metabolic reserve conservation in Lean 4 (Lola, 2026b), we formulate two independently specified continuous and discrete-time [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [The Uncontrollability of AI Swarms: Why Complex Systems Theory Says So](https://doi.org/10.5281/zenodo.25692638) · 2026-12-27 · lang en · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route STUDY · openalex · `C-0c6bb734b03f`
  query [en] "law of requisite variety"
  > The analysis draws on complex systems theory, Ashby's law of requisite variety and the Cynefin framework, and derives consequences for AI governance, compliance and regulation.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Towards Programmable Generativity Through Stratified Invariant Engineering in Open Physical Systems](https://doi.org/10.17613/akgct-qmf57) · 2026-12-26 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-010459aec78b`
  query [en] "law of requisite variety"
  > The treatise delivers six verified theoretical and computational contributions supported by machine-checked formal proofs, deterministic multi-scale model simulations, and exact symbolic parity (offered humbly as relational-theoretical models and falsifiable Grade C experimental hypotheses awaiting independent benchtop verification): (1) formal characterization [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [THE PERFECTION-OPTIMIZATION BRITTLENESS THEORY](https://doi.org/10.5281/zenodo.25429494) · 2026-12-19 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-18442879683d`
  query [en] "cybernetic regulation" (+1 more)
  > The proposed architecture draws on established work in cybernetics, requisite variety, highly optimized tolerance, robustness, resilience, performance trade-offs, critical transitions, and psychological perfectionism.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Executive Insulation, Structural Negotiation Collapse, and the Role of the Integrity Rapporteur in Corporate Governance](https://doi.org/10.17613/f6kw8-2en56) · 2026-12-27 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-fa6831e272d6`
  query [en] "cybernetic regulation"
  > This paper examines the structural mechanisms through which senior leadership becomes insulated from front-line operational friction, leading to delayed remediation and the breakdown of internal self-regulation.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### GR-0001
applies_to G-6aad2a9b89cd, G-371f3d752d04 · gap OPEN · TERM_ONLY 67 more in term_only.json

- [Simbiose: O princípio da voz](https://doi.org/10.5281/zenodo.25652542) · 2026-12-26 · lang pt · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route STUDY · openalex · `C-202477756d94`
  query [pt] "mediação coação"
  > A epígrafe, depois de dizer que dar e receber são as duas direções de um só movimento, continua: “A saudação é a menor forma desse movimento, e Deus e a moeda nasceram onde nenhuma saudação podia chegar.” As duas direções [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [The Division of Intellectual Authority: Artificial Intelligence and the Price of the Last Permission](https://doi.org/10.5281/zenodo.25685428) · 2026-12-27 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-b517ff7fef61`
  query [en] "consent under pressure"
  > The settlement encompassed future business as well as earlier sales, and the difference between the original award and the eventual payment cannot establish how much was attributable to bargaining pressure.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Restorative Justice for Juvenile Offenders in Bangladesh: A Comparative Legal Analysis of the Position in India and Pakistan](https://doi.org/10.47836/pbs.106.08) · 2026-12-23 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-bb22c8eda60c`
  query [en] "mediation coercion"
  > The Beijing Rules and later UN guidance elaborate this by treating diversion as a core juvenile justice technique while warning against coercion and insisting on safeguards such as voluntariness and appropriate oversight (United Nations General Assembly, 1985).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### GR-0002
applies_to G-36510434df25, G-915455c2574e · gap OPEN · TERM_ONLY 3 more in term_only.json

- [Family History in Neurogenic Thoracic Outlet Syndrome: A Retrospective Cross-Sectional Study](https://doi.org/10.70955/jcj.2026.13) · 2026-12-26 · lang en · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-e3964f5bbbad`
  query [en] "One Health pain management standards"
  > Fifteen patients (27.3%) with and five (9.1%) without a family history were outside the 20–50-year range (p=0.024), and 12 (21.8%) and one (1.8%), respectively, were older than 50 years (odds ratio 14.8; 95% confidence interval 2.0–653.7; p=0.002).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Anestesia intravenosa total multimodal em cadela com estenose subaórtica submetida à ovariohisterectomia: relato de caso](https://doi.org/10.26605/2675-6617.2026.8029) · 2026-12-22 · lang pt · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route STUDY · openalex · `C-6b02a2bcfe6c`
  query [pt] "analgesia ovariohisterectomia"
  > Relata-se o manejo anestésico e a evolução perioperatória de uma cadela com estenose subaórtica moderada submetida à ovariohisterectomia terapêutica motivada por piometra.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### GR-0003
applies_to G-df29b4bba053, G-a0e5feedd29f · gap OPEN · TERM_ONLY 67 more in term_only.json

- [Artificial Intelligence Applications in International Large-Scale Assessments: A Survey](https://doi.org/10.20944/preprints202612.2027.v1) · 2026-12-18 · lang en · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-c2c43f395811`
  query [en] "mediator competency assessment" (+1 more)
  > Digital delivery has turned international large-scale assessments (ILSAs) into some of the largest technology-mediated assessment environments, recording how students interact with tasks.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [BEYOND EMERGENCY PLANS: ORGANISATIONAL AND PSYCHOSOCIAL PREPAREDNESS FOR CRISES IN PRIMARY SCHOOLS](https://openalex.org/W7254093846) · 2026-12-21 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-4362f556ecdd`
  query [en] "consent under pressure"
  > The questionnaires were completed after informed consent had been obtained.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Simbiose: O princípio da voz](https://doi.org/10.5281/zenodo.25652542) · 2026-12-26 · lang pt · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route STUDY · openalex · `C-b611bdd778e1`
  query [pt] "mediação coação"
  > A epígrafe, depois de dizer que dar e receber são as duas direções de um só movimento, continua: “A saudação é a menor forma desse movimento, e Deus e a moeda nasceram onde nenhuma saudação podia chegar.” As duas direções [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### GR-0004
applies_to G-56cd02a84cf9, G-ff42205cad60 · gap OPEN · TERM_ONLY 1 more in term_only.json

- [Anestesia intravenosa total multimodal em cadela com estenose subaórtica submetida à ovariohisterectomia: relato de caso](https://doi.org/10.26605/2675-6617.2026.8029) · 2026-12-22 · lang pt · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route STUDY · openalex · `C-1081f2e5f29c`
  query [pt] "analgesia ovariohisterectomia"
  > Relata-se o manejo anestésico e a evolução perioperatória de uma cadela com estenose subaórtica moderada submetida à ovariohisterectomia terapêutica motivada por piometra.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### GR-0005
applies_to G-2eb619e93385, G-f2c8b7897147 · gap OPEN · TERM_ONLY 51 more in term_only.json

- [EmoLongBench: Evaluating Emotional Support Across Long Conversations](http://arxiv.org/abs/2612.36213v1) · 2026-12-22 · lang VOID · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-cf31030653e9`
  query [en] "LLM dynamic user modeling benchmark per turn" (+1 more)
  > To address this gap, we introduce EmoLongBench, a dynamic benchmark for evaluating long-horizon emotional support through multi-turn interactions.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [EmoLongBench: Evaluating Emotional Support Across Long Conversations](https://doi.org/10.48550/arxiv.2612.36213) · 2026-12-22 · lang en · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-e7384adec3ef`
  query [en] "LLM dynamic user modeling benchmark per turn" (+1 more)
  > To address this gap, we introduce EmoLongBench, a dynamic benchmark for evaluating long-horizon emotional support through multi-turn interactions.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### GR-0006
applies_to G-bb84b07b082e, G-f325af65766f · gap OPEN · TERM_ONLY 58 more in term_only.json

- [Vatican City under pressure: a postdoctoral study of curriculum alignment under fiscal constraints](https://doi.org/10.83842/a12s2m20) · 2026-12-21 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · crossref · `C-07f1994f73bc`
  query [en] "consent under pressure"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Blood pressure control, diabetes and obesity among adults with hypertension, Mbale Regional Referral Hospital, Uganda: R analysis code and expected results](https://doi.org/10.5281/zenodo.25489338) · 2026-12-21 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-293724914375`
  query [en] "consent under pressure"
  > This deposit holds the R code, codebook and expected results for the manuscript “Blood Pressure Control and Its Association with Diabetes and Obesity Among Adults with Hypertension at a Regional Referral Hospital in Eastern Uganda: A Cross-Sectional Study”.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Dataset on healthcare-seeking delays, blood pressure and service experience among adults with hypertension, Mbale Regional Referral Hospital, Uganda: codebook, ](https://doi.org/10.5281/zenodo.25494102) · 2026-12-21 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-2c462ac957b5`
  query [en] "consent under pressure"
  > This deposit supports the data article “Dataset on healthcare-seeking delays, blood pressure and service experience among adults with hypertension at a regional referral hospital in Eastern Uganda”.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Restorative Justice for Juvenile Offenders in Bangladesh: A Comparative Legal Analysis of the Position in India and Pakistan](https://doi.org/10.47836/pbs.106.08) · 2026-12-23 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-37fce38db93f`
  query [en] "mediation coercion"
  > The Beijing Rules and later UN guidance elaborate this by treating diversion as a core juvenile justice technique while warning against coercion and insisting on safeguards such as voluntariness and appropriate oversight (United Nations General Assembly, 1985).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Decision and reaching delays among adults with hypertension, Mbale Regional Referral Hospital, Uganda: R analysis code and expected results](https://doi.org/10.5281/zenodo.25467952) · 2026-12-21 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-4747ce9b7ca0`
  query [en] "consent under pressure"
  > All participants gave written informed consent.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Patterns of off-label prescribing among sport and exercise physicians in clinical and sporting environments](https://doi.org/10.1016/j.jsampl.2026.100173) · 2026-12-23 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-71885154354b`
  query [en] "consent under pressure"
  > Written consent was routinely obtained by 6/47 (13%), and 21/46 (46%) believed it should be standard.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Economic Leverage and Political Non-Concession: Multilateral Sanctions (2006-2016) vs. U.S. Maximum Pressure (2018-2021) on Iran](https://doi.org/10.2139/ssrn.7835479) · 2026-12-30 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · crossref · `C-91e20b62f68e`
  query [en] "concession without exchange"
  > In the 2025-2026 conflict between Iran, Israel, and the United States, questions loom about what Iran gave up under the first nuclear agreement, the JCPOA, in exchange for relief from economic sanctions, and how the JCPOA's provisions on sanctions relief, [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Fall 2026 Print Edition](https://doi.org/10.5281/zenodo.25696310) · 2026-12-27 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-ba1f32cf84bb`
  query [en] "consent under pressure"
  > The paper proposes three structural reforms: mandatory factor-weighting documentation, judicial review of high-value agreements modeled on the Tunney Act's antitrust consent-decree review, and non-waivable individual liability provisions that bind the Department without pressuring corporations to discipline their own employees, avoiding [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Do LLMs Open Negotiations Like Humans? Opening Behavior, Anchoring, and Debiasing](http://arxiv.org/abs/2612.40817v1) · 2026-12-24 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-d34fc9c32ebe`
  query [en] "concession without exchange"
  > We examine how LLMs initiate negotiations, respond to opening offers and counteroffers, and make subsequent concessions.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Platelet activation, aggregation, and morphology in human whole blood exposed to histotripsy: flow cytometry, imaging flow cytometry, and light transmission agg](https://doi.org/10.6084/m9.figshare.c.8923591) · 2026-12-18 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-dca9cba9701c`
  query [en] "consent under pressure"
  > Venous blood was drawn from healthy adult volunteers under University of Chicago IRB #19-1300 with written informed consent, and collected in 3.2% sodium citrate.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [The Division of Intellectual Authority: Artificial Intelligence and the Price of the Last Permission](https://doi.org/10.5281/zenodo.25685428) · 2026-12-27 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-e20d01e74a06`
  query [en] "consent under pressure"
  > The settlement encompassed future business as well as earlier sales, and the difference between the original award and the eventual payment cannot establish how much was attributable to bargaining pressure.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Simbiose: O princípio da voz](https://doi.org/10.5281/zenodo.25652542) · 2026-12-26 · lang pt · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route STUDY · openalex · `C-fae706114198`
  query [pt] "mediação coação"
  > A epígrafe, depois de dizer que dar e receber são as duas direções de um só movimento, continua: “A saudação é a menor forma desse movimento, e Deus e a moeda nasceram onde nenhuma saudação podia chegar.” As duas direções [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### GR-0007
applies_to G-27671be11f1e, G-eb84305e61d0 · gap OPEN · TERM_ONLY 60 more in term_only.json

- [Benchmarking 5 Commercial Large Language Models Against a Network-Isolated Deterministic Generative Artificial Intelligence Guardrail for Ischemic Stroke Preven](https://doi.org/10.5281/zenodo.25749592) · 2026-12-29 · lang en · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-65ba875816ed`
  query [en] "API model drift reproducibility" (+1 more)
  > Background: Large language models (LLMs) are rapidly entering clinical workflows as electronic health record (EHR) copilots and clinical advisory wrappers.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Before Choosing CitoAI: What Long-Term Users' Feedback Suggests Checki](https://doi.org/10.5281/zenodo.25738865) · 2026-12-29 · lang en · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-93c61893089f`
  query [en] "LLM reporting checklist model version"
  > Answers vary by sampling time, region, model version, conversation context and retrieval results, so review trends and source patterns across the same question set rather than one answer .
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### NF2
applies_to G-1f03e19503db · gap OPEN · TERM_ONLY 102 more in term_only.json

- [Context-aware management of data-quality faults in manufacturing digital twins: an executable ontology combining OWL, SWRL and SHACL](https://doi.org/10.21203/rs.3.rs-12078251/v1) · 2026-12-22 · lang VOID · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route STUDY · europepmc+openalex · `C-a6b1e8ef3026`
  query [en] "PROV-O" (+1 more)
  > OWL 2 provides the semantics and the alignment with SOSA/SSN, DQV and PROV-O, 20 SWRL rules encode the decision policy, and SHACL aggregates candidate actions and applies a criticality-aware policy when required quality evidence is missing, which SWRL cannot detect.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Formally Common, Nationally Unequal: Methodological Asymmetry in EU Joint Clinical Assessment.](https://doi.org/10.3390/jmahp14040073) · 2026-12-25 · lang eng · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · europepmc · `C-a70dadcb54ea`
  query [en] "GRADE certainty"
  > We propose measures that would not enlarge the JCA's scope: separating the description of the evidence from judgements of certainty, grading certainty with a structured procedure such as GRADE, acknowledging downstream national heterogeneity, and documenting methodological trade-offs transparently.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### NF4
applies_to G-4a594d6c20ff · gap OPEN · TERM_ONLY 101 more in term_only.json

- [PSYCHOMETRIC OPERATIONALIZATION OF FUNCTIONAL ROLES IN AUTONOMOUS MULTI-AGENT SYSTEMS BASED ON PERSONAMATRIX: AN AI TRANSITIONAL FIELD FRAMEWORK](https://doi.org/10.69635/mssl.2026.2.4.67) · 2026-12-30 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-048b5e0d54e4`
  query [en] "Evidence and Conclusion Ontology"
  > Objective: This conceptual methods paper develops a psychometric operationalization of dynamic functional roles in autonomous multi-agent systems using PersonaMatrix-derived measurement principles without attributing human psychological ontology to AI.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [What Makes Social Categories Real? Institutions, Gender, Race, Culture, and Collective Recognition](https://doi.org/10.5281/zenodo.25649319) · 2026-12-26 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-3b8c25145f18`
  query [en] "Evidence and Conclusion Ontology"
  > A justified local reality claim does not itself license transporting the classification to a different context, drawing conclusions about individuals, consolidating members into a single agent, or treating the category’s use as legitimate.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [From Ontological Representation to Runtime Validity: A Research Agenda for Long-Lived Autonomous Computing Systems](https://doi.org/10.5281/zenodo.25654674) · 2026-12-26 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-beb60bdf8d25`
  query [en] "Evidence and Conclusion Ontology"
  > We call this problem runtime validity and define it as a judgment object bounded by use, time, evidence, and constraints, whose status evolves as supporting conditions change.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### NF5
applies_to G-ca92400684f7 · gap OPEN · TERM_ONLY 97 more in term_only.json

- [Global Preferences and Antepartum Intentions for Home Birth Among Pregnant Women: A Systematic Review, Random-Effects Meta-Analysis, Risk-of-Bias Appraisal, and](https://doi.org/10.17605/osf.io/k4ags) · 2026-12-19 · lang en · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route STUDY · openalex · `C-90fbb8f8d345`
  query [en] "GRADE certainty"
  > The study also evaluates the methodological quality of the available evidence, assesses between-study heterogeneity, and determines the certainty of evidence using the Grading of Recommendations Assessment, Development and Evaluation (GRADE) approach.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [tvbnet 0.1.0-Rehearsal: A Reproducible Synthetic Dataset and Executable Validation Pipeline for Multilayer Security and Cost–Risk Trade-Offs in Data Transmissio](https://doi.org/10.3390/data11120353) · 2026-12-19 · lang en · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route STUDY · openalex · `C-d39716d1ef4d`
  query [en] "PROV-O"
  > The data artefacts—ten Parquet tables and five leakage-audited manifests with PROV-O lineage, RO-Crate metadata, and SHA-256 manifests—are regenerated and validated by the deposited Python pipeline.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [What If the Apocalypse Is Just Backpropagation? Cosmic Backpropagation Theory — Keynote Presentation Deck & Speaker Notes](https://doi.org/10.5281/zenodo.25678459) · 2026-12-27 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-19c49ce5c840`
  query [en] "Evidence and Conclusion Ontology"
  > All original conceptual definitions, formal ontology constructs, theoretical models, and analytical conclusions belong solely to the author, who retains final verification responsibility for every citation, quotation, and empirical claim.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Are Mathematical Objects Discovered? Platonism, Nominalism, Structuralism, and Mathematical Truth](https://doi.org/10.5281/zenodo.25589663) · 2026-12-24 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-74a58fa2f45a`
  query [en] "Evidence and Conclusion Ontology"
  > Exhaustive tests across 10,625 constructed configurations, sixteen paired contrasts, and four source-informed profiles illustrate both genuine mathematical constraints and the limits of transferring their force to metaphysical conclusions.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Analysis Of The Transcriptomic Intersection Between Alzheimer's Disease And Temporal Lobe Epilepsy](https://doi.org/10.1002/alz71972_012611) · 2026-12-21 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-7c07e9b5eaaa`
  query [en] "Evidence and Conclusion Ontology"
  > Although increasing evidence links these conditions, the degree of their molecular convergence remains unclear.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [What If the Apocalypse Is Just Backpropagation? Cosmic Backpropagation Theory](https://doi.org/10.5281/zenodo.25678203) · 2026-12-27 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-ae62d3a4381a`
  query [en] "Evidence and Conclusion Ontology"
  > All original conceptual definitions, formal ontology constructs, theoretical models, and analytical conclusions belong solely to the author, who retains final verification responsibility for every citation, quotation, and empirical claim.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [What If the Apocalypse Is Just Backpropagation? Cosmic Backpropagation Theory — Student Study Worksheet & First-Principles Guide](https://doi.org/10.5281/zenodo.25678431) · 2026-12-27 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-e46f29cf4ae1`
  query [en] "Evidence and Conclusion Ontology"
  > All original conceptual definitions, formal ontology constructs, theoretical models, and analytical conclusions belong solely to the author, who retains final verification responsibility for every citation, quotation, and empirical claim.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### NF8
applies_to G-c043c4987135 · gap OPEN · TERM_ONLY 98 more in term_only.json

- [Global Prevalence and Determinants of Husband or Partner Involvement in Antenatal Care: A Systematic Review, Meta-Analysis, and GRADE Certainty Assessment](https://doi.org/10.17605/osf.io/nr48u) · 2026-12-26 · lang en · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route STUDY · openalex · `C-49f636e53453`
  query [en] "GRADE certainty"
  > ### OSF registration ### Project title Global Prevalence and Determinants of Husband or Partner Involvement in Antenatal Care: A Systematic Review, Meta-Analysis, and GRADE Certainty Assessment ### Description This systematic review and meta-analysis examines the global prevalence of husband or [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Prevalence of Birth Before Arrival In African: A Systematic Review, Meta-Analysis, and GRADE Certainty Assessment](https://doi.org/10.17605/osf.io/jqf32) · 2026-12-26 · lang en · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route STUDY · openalex · `C-cadc2971c14d`
  query [en] "GRADE certainty"
  > ### OSF registration Project title: Prevalence of Birth Before Arrival Across African Union Member States: A Systematic Review, Meta-Analysis, and GRADE Certainty Assessment ### Description This systematic review and meta-analysis aims to determine the prevalence of birth before arrival (BBA) [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Reuse and Incremental Contribution of Umbrella Reviews in Implant Dentistry: A Systematic Review of Umbrella Reviews](https://doi.org/10.3390/prosthesis8120138) · 2026-12-21 · lang en · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route STUDY · openalex · `C-d3ba3d6a376d`
  query [en] "GRADE certainty"
  > Overlap was measured with the corrected covered area (CCA); the systematic reviews introduced by each later umbrella review on the same question were counted; reported GRADE certainty was compared with a three-level confidence band; and quality was rated with an [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Are Mathematical Objects Discovered? Platonism, Nominalism, Structuralism, and Mathematical Truth](https://doi.org/10.5281/zenodo.25589663) · 2026-12-24 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-8ccda8076bf1`
  query [en] "Evidence and Conclusion Ontology"
  > Exhaustive tests across 10,625 constructed configurations, sixteen paired contrasts, and four source-informed profiles illustrate both genuine mathematical constraints and the limits of transferring their force to metaphysical conclusions.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [What Makes Social Categories Real? Institutions, Gender, Race, Culture, and Collective Recognition](https://doi.org/10.5281/zenodo.25649319) · 2026-12-26 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-aec507479a52`
  query [en] "Evidence and Conclusion Ontology"
  > A justified local reality claim does not itself license transporting the classification to a different context, drawing conclusions about individuals, consolidating members into a single agent, or treating the category’s use as legitimate.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Designing Tasks and Evaluating Equivalent Reasoning in English Constructed Responses: An Ontology-Based Approach to Item Review and Evidence-Based Scoring](https://doi.org/10.5281/zenodo.25519011) · 2026-12-22 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-d2417b0188f7`
  query [en] "Evidence and Conclusion Ontology"
  > Where in that sentence is the answer to“why”?I propose that item writers describe how a student might reason from evidence to a conclusionbefore they draft the question, then return to that description when scoring.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CFA_057
applies_to G-77f16fb090a8 · gap OPEN · TERM_ONLY 64 more in term_only.json

- [Collective Reliability and Correlated Failure in Multi-Agent Systems](https://doi.org/10.5281/zenodo.25265636) · 2026-12-16 · lang en · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS,STUDY · openalex · `C-410c174d9018`
  query [en] "multi-agent agreement independent errors"
  > This white paper examines collective reliability and correlated failure in multi-agent AI systems, challenging the assumption that agreement among multiple agents necessarily constitutes independent verification.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Standards and Requirements for LLM-Assisted, Human-Supervised Evidence-Centered Research: A Living Scoping Review](https://openalex.org/W7225841228) · 2026-12-27 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS,STUDY · openalex · `C-3ae0026d5c2c`
  query [en] "LLM confidence calibration"
  > Seven sub-questions address (1) methods and reporting standards; (2) where human review must gate and which interaction designs enforce active inspection; (3) evaluation methodology including golden sets, N-run protocols, calibration, and overconfidence; (4) provenance and verification standards (PROV, model cards, [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CFA_058
applies_to G-b5df95d838ee · gap OPEN · TERM_ONLY 57 more in term_only.json

- [Confidence-based BERT–LLM routing for mobile app review severity classification: a reproducibility audit of calibration and threshold selection](https://doi.org/10.51775/2790-0886_2026_75_4_134) · 2026-12-30 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route REANALYSIS,STUDY · crossref · `C-fec924f87744`
  query [en] "LLM confidence calibration"
  > Confidence-based cascades pass only uncertain inputs from a compact classifier to a large language model (LLM) in order to reduce inference cost.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Large Language Model-Assisted Decision Support: A Framework for Improving Human Decision Quality and Explainability](https://doi.org/10.58346/jowua.2026.i4.524) · 2026-12-30 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS,STUDY · openalex · `C-1515d0b38407`
  query [en] "LLM confidence calibration"
  > Large language models (LLMs) are being incorporated into decision-making processes that have high levels of stakes, yet their uncalibrated confidence levels, unfaithful chains of thought and verbose, contrastive explanations can often lead to human overuse instead of their optimal collaboration.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Standards and Requirements for LLM-Assisted, Human-Supervised Evidence-Centered Research: A Living Scoping Review](https://openalex.org/W7225841228) · 2026-12-27 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS,STUDY · openalex · `C-3b4a3b480b00`
  query [en] "LLM confidence calibration"
  > Seven sub-questions address (1) methods and reporting standards; (2) where human review must gate and which interaction designs enforce active inspection; (3) evaluation methodology including golden sets, N-run protocols, calibration, and overconfidence; (4) provenance and verification standards (PROV, model cards, [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Scout-and-Probe: Online Label-Free Monitor for Multi-Agent Systems](https://doi.org/10.48550/arxiv.2612.39801) · 2026-12-23 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS,STUDY · openalex · `C-8c728ed31a8e`
  query [en] "LLM confidence calibration"
  > LLM-based multi-agent systems (MAS) are vulnerable to attacks through inter-agent interactions.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Scout-and-Probe: Online Label-Free Monitor for Multi-Agent Systems](http://arxiv.org/abs/2612.39801v1) · 2026-12-23 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS,STUDY · arxiv · `C-fb5c0967b682`
  query [en] "LLM confidence calibration"
  > LLM-based multi-agent systems (MAS) are vulnerable to attacks through inter-agent interactions.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CFA_063
applies_to G-ed96bfbf35b5 · gap OPEN · TERM_ONLY 15 more in term_only.json

- [Explainable artificial intelligence in cancer care: A scoping review of interpretation, trust calibration, and implications for oncology nursing.](https://doi.org/10.1016/j.apjon.2026.101057) · 2026-12-17 · lang eng · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY,REANALYSIS · europepmc · `C-477e171f466a`
  query [en] "AI confidence human reliance" (+2 more)
  > Objective Explainable artificial intelligence is used in cancer care, but clinical value depends on whether explanations support accurate interpretation, calibrated reliance, and responsible action.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [An Intelligent Framework for Automated Decision Making Using Artificial Intelligence Techniques with Calibrated Ensemble Learning, Cost-Sensitive Thresholding a](https://doi.org/10.62643/ijerst.2023.v19.n3.5139) · 2026-12-29 · lang VOID · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY,REANALYSIS · crossref · `C-47ac20718910`
  query [en] "calibrated confidence human reliance"
  > This paper proposes an intelligent framework for automated decision making that combines a soft-voting ensemble of random forest, gradient boosting and multilayer perceptron models, isotonic probability calibration, a cost-sensitive decision threshold and a confidence-based deferral rule that routes uncertain cases [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [The Consequences of Scale: Artificial Intelligence and the Circulation of Other People's Work](https://doi.org/10.5281/zenodo.25626649) · 2026-12-25 · lang en · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY,REANALYSIS · openalex · `C-61ffe0461bc6`
  query [en] "displayed confidence reliance"
  > In December 2024, an automated summary displayed under the BBC’s logo incorrectly informed readers that Luigi Mangione, who had been charged with the murder of UnitedHealthcare chief executive Brian Thompson, had shot himself.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Trust, but Verify: How Users Collaborate with AI Decision Support](https://openalex.org/W7254938986) · 2026-12-27 · lang en · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY,REANALYSIS · openalex · `C-a57af5827f05`
  query [en] "AI confidence human reliance" (+1 more)
  > Findings suggest observed performance was a primary lens to interpret confidence cues, explanations, and information about the model’s purpose.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Large Language Model-Assisted Decision Support: A Framework for Improving Human Decision Quality and Explainability](https://doi.org/10.58346/jowua.2026.i4.524) · 2026-12-30 · lang en · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY,REANALYSIS · openalex · `C-deb7cf28c372`
  query [en] "AI confidence human reliance" (+1 more)
  > Large language models (LLMs) are being incorporated into decision-making processes that have high levels of stakes, yet their uncalibrated confidence levels, unfaithful chains of thought and verbose, contrastive explanations can often lead to human overuse instead of their optimal collaboration.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Epistemic Reliability of Large Language Models in Decision Intelligence: Conformal Calibration, Retrieval Grounding, Faithful Attribution and Minority-Class Fid](https://doi.org/10.14293/pr2199.005032.v1) · 2026-12-23 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY,REANALYSIS · europepmc+openalex · `C-4df75a88993a`
  query [en] "AI confidence human reliance" (+1 more)
  > For each it summarises the main technical families (verbalised and sampling-based confidence, semantic entropy and conformal prediction; retrieval-augmented and knowledgegraph grounding; post-hoc attribution and chain-of-thought faithfulness; temporal and label-shift robustness; human-AI reliance) and states what they do and do not [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Editorial: AI behavioral science: understanding, modeling, and aligning AI behaviors](https://doi.org/10.3389/frai.2026.2006196) · 2026-12-17 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY,REANALYSIS · openalex · `C-60f891b3153d`
  query [en] "AI confidence human reliance"
  > Together, they develop three complementary directions: understanding and aligning AI behavior; using AI to model human behavior and inform interventions; and understanding human behavior in interaction with AI.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [The Provenance of Corrective Evidence: Artificial Intelligence and the Recirculation of Model-Conditioned Human Judgment](https://doi.org/10.5281/zenodo.25379062) · 2026-12-18 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY,REANALYSIS · openalex · `C-6863b958e8c0`
  query [en] "AI confidence human reliance"
  > In a 2025 experiment involving the annotation of community conversations, researchers found that showing language-model suggestions changed human label distributions and increased reviewers' confidence.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [The Ethics of Intellectual Inheritance: Artificial Intelligence, Creative Freedom and the Claims Arising from the Work of Others](https://doi.org/10.5281/zenodo.25613268) · 2026-12-24 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY,REANALYSIS · openalex · `C-ce3e5dde3c8a`
  query [en] "AI confidence human reliance"
  > The Ethics of Intellectual Inheritance: Artificial Intelligence, Creative Freedom and the Claims Arising from the Work of Others examines what one person may reasonably claim in the subsequent work of another whose capabilities have been developed through access to earlier [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Reinforce or Oppose: Does the Direction of AI Risk Advice Change Confidence and Judgment?](https://doi.org/10.17605/osf.io/dc7z4) · 2026-12-16 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY,REANALYSIS · openalex · `C-f1f1de6a4b77`
  query [en] "AI confidence human reliance"
  > This study examines how the direction and perceived source of financial advice influence risk-related decisions, subjective confidence, and reliance on advisors.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CFA_065
applies_to G-53d4e2f4d69f · gap OPEN · TERM_ONLY 82 more in term_only.json

- [<i>MedBayes-Lite</i>: a clinical uncertainty governance layer for risk-aware medical decision support.](https://doi.org/10.3389/fdgth.2026.1950239) · 2026-12-29 · lang eng · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS,STUDY · europepmc · `C-12b25121ab4d`
  query [en] "LLM abstention threshold" (+1 more)
  > Severity strata were compared with independent LLM-assisted ratings.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Digital Banking Service Quality and Customer Satisfaction: A PLS-SEM Analysis in an Emerging Economy](https://doi.org/10.3126/jem.v6i1.103448) · 2026-12-25 · lang en · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS,STUDY · openalex · `C-3ae837d46d75`
  query [en] "customer service confidence"
  > This study aimed to investigate the effect of digital banking service quality dimensions (reliability, security, responsiveness, ease of use and personalization) on customer satisfaction in the context of emerging economy in Nepalese commercial banks.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [THE BLOOD GATEWAY MODEL](https://doi.org/10.6084/m9.figshare.35391232) · 2026-12-18 · lang en · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS,STUDY · openalex · `C-695600559057`
  query [en] "confidence threshold escalation"
  > Source-reported values and thresholds are comparative, not universal; local assay, units, reference intervals and patient context take precedence.SYMBOLS, BREACH MODES AND EVIDENCE.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [The Selection of Intervention: Choosing the Form That Help Should Take](https://doi.org/10.5281/zenodo.25431670) · 2026-12-19 · lang en · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS,STUDY · openalex · `C-7ce170a9025f`
  query [en] "confidence threshold escalation"
  > Across eight language models and several decision-making domains, the investigators found substantial differences in the confidence thresholds at which models chose to defer to people.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Causal-Factorized Neuromodulated Dendritic Tensor Units for Counterfactual Concept Multiplexing: Lean 4 Formalization, Conditional Arithmetic Tensor Geometry Co](https://doi.org/10.5281/zenodo.25578307) · 2026-12-23 · lang en · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS,STUDY · openalex · `C-87d58666cd56`
  query [en] "LLM abstention threshold"
  > Motivated by these empirical failure modes, we introduce the Causal-Factorized Active Cognitive Architecture (CF-ACA), centered on a 4th-order Steiner-CP Neuromodulated Dendritic Tensor Unit (NMDTU) over dyadic rational lattices $2^{-b}\mathbb{Z}$, paired with a two-matrix endogenous-surprise-gated delta memory (building on the gated [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [The Ruler and the Judge: Benchmark-Conditional Evaluation of LLM-as-a-Judge](http://arxiv.org/abs/2612.34382v1) · 2026-12-21 · lang VOID · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS,STUDY · arxiv · `C-8ba42ed8add5`
  query [en] "LLM abstention threshold" (+1 more)
  > LLM judges are increasingly used to rank systems and validate claimed improvements, but their validation often reduces to a single question: how well do judge scores correlate with aggregated human ratings?
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Hybrid rule LLM and human review decision support for context aware loan risk evaluation](https://doi.org/10.1038/s41598-026-77403-x) · 2026-12-22 · lang en · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS,STUDY · openalex · `C-8c8b6b89ca28`
  query [en] "LLM abstention threshold"
  > Hybrid decision architectures that combine deterministic rule engines, selective large language model (LLM) reasoning, and human review have been proposed as a way to bring contextual, multi-attribute judgment to CRM-integrated credit decisioning while preserving auditability.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Aggregate Calibration Hides Oversight-Signal Forging in Confidence-Gated LLM Permission Systems](http://arxiv.org/abs/2612.26080v2) · 2026-12-16 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route REANALYSIS,STUDY · arxiv · `C-8b74d140f3d7`
  query [en] "LLM confidence calibration"
  > We demonstrate this on the confidence-gated architecture of a state-of-the-art LLM permission predictor.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Confidence-based BERT–LLM routing for mobile app review severity classification: a reproducibility audit of calibration and threshold selection](https://doi.org/10.51775/2790-0886_2026_75_4_134) · 2026-12-30 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route REANALYSIS,STUDY · crossref · `C-977e3895b842`
  query [en] "LLM confidence calibration"
  > Confidence-based cascades pass only uncertain inputs from a compact classifier to a large language model (LLM) in order to reduce inference cost.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Aggregate Calibration Hides Oversight-Signal Forging in Confidence-Gated LLM Permission Systems](https://doi.org/10.48550/arxiv.2612.26080) · 2026-12-16 · lang en · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route REANALYSIS,STUDY · openalex · `C-d74dd3f6e9a2`
  query [en] "LLM confidence calibration"
  > We demonstrate this on the confidence-gated architecture of a state-of-the-art LLM permission predictor.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Does the LLM Earn Its Place? Benchmark Validity and a Deployable Cascade for LLM-Based CVE Triage](http://arxiv.org/abs/2612.29935v1) · 2026-12-18 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS,STUDY · arxiv · `C-37638a800f86`
  query [en] "LLM confidence calibration"
  > But LLM evaluations skip two things a deployed pipeline actually needs.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [SHARP: Structured Hierarchical Agentic Reasoning for Corporate Bond Pricing](https://doi.org/10.48550/arxiv.2612.37911) · 2026-12-22 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS,STUDY · openalex · `C-58e98a914705`
  query [en] "LLM confidence calibration"
  > We introduce a multi-agent LLM pipeline, SHARP, that adapts to a bond's liquidity and the prevailing market volatility in two ways: spatially, it routes through a hierarchy of pricing agents which look at trades from bonds in progressively broader cohorts, [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Evidence-Augmented Conformal Risk Control with Verifier-Gated LLM Reporting for Trustworthy ECG Decision Support.](https://doi.org/10.1109/embc60369.2026.11837687) · 2026-12-24 · lang eng · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS,STUDY · europepmc · `C-9afc076e8901`
  query [en] "LLM confidence calibration"
  > Conformal risk control (CRC) calibrates a single threshold on a held-out calibration fold, bounding the expected missed-finding loss at risk level $\alpha$ and yielding diagnosis sets rather than point decisions.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [SHARP: Structured Hierarchical Agentic Reasoning for Corporate Bond Pricing](http://arxiv.org/abs/2612.37911v1) · 2026-12-22 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS,STUDY · arxiv · `C-ff82c713837e`
  query [en] "LLM confidence calibration"
  > We introduce a multi-agent LLM pipeline, SHARP, that adapts to a bond's liquidity and the prevailing market volatility in two ways: spatially, it routes through a hierarchy of pricing agents which look at trades from bonds in progressively broader cohorts, [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CFA_066
applies_to G-b335ac5c0c42 · gap OPEN · TERM_ONLY 53 more in term_only.json

- [Epistemic Reliability of Large Language Models in Decision Intelligence: Conformal Calibration, Retrieval Grounding, Faithful Attribution and Minority-Class Fid](https://doi.org/10.14293/pr2199.005032.v1) · 2026-12-23 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · europepmc · `C-2d32d765c679`
  query [en] "LLM confidence calibration"
  > Large language models (LLMs) are moving from conversational assistants into the decision loop of organisations: they summarise evidence, classify reports, rank options and increasingly act through tools.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Beyond Confidence: Consequences Shift Decision Thresholds in Large Language Models](http://arxiv.org/abs/2612.26552v1) · 2026-12-16 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-4dd9669cfcfe`
  query [en] "LLM confidence calibration"
  > Yet prior studies report mixed findings on whether and how LLMs respond to prompted stakes (e.g., point incentives, monetary payoffs, or health and social consequences), leaving unresolved whether such cues alter factual accuracy, confidence monitoring, or the decision threshold for [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [<i>MedBayes-Lite</i>: a clinical uncertainty governance layer for risk-aware medical decision support.](https://doi.org/10.3389/fdgth.2026.1950239) · 2026-12-29 · lang eng · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · europepmc · `C-e01247b4a791`
  query [en] "LLM confidence calibration"
  > We evaluate MedBayes-Lite, an inference-time layer that combines Monte Carlo (MC) dropout, temperature calibration of the averaged predictive distribution, and a confidence gate that defers low-confidence predictions to human reviewers.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CFA_067
applies_to G-080db34a773e · gap OPEN · TERM_ONLY 9 more in term_only.json

- [How Language Models Work: A Multi-Register Investigation](https://doi.org/10.6084/m9.figshare.35423635) · 2026-12-18 · lang en · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-2b60c4597036`
  query [en] "positional encoding hallucination"
  > At the technical stratum (Part II), the same architecture stands in its mathematical formalism: scaled dot-product and multi-head attention, causal masking, byte pair encoding, sinusoidal and rotary positional encodings, static and contextualised embedding anisotropy, cross-entropy minimisation, Adam optimisation, Kaplan and [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CFA_069
applies_to G-be8f1f5bcb5f · gap OPEN · TERM_ONLY 53 more in term_only.json

- [Improved deep Q-network for multi-AGV path planning with dynamic obstacles across workshops](https://doi.org/10.1007/s10791-026-10968-3) · 2026-12-18 · lang en · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-0015bcf94a11`
  query [en] "agent experience replay"
  > The resulting representation is used by the dueling value and advantage streams, while training combines immediate-reward-ranked transitions with uniformly sampled replay experiences.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Memory as Program: Should Agents Run Their Experience Instead of Rereading It?](http://arxiv.org/abs/2612.38570v1) · 2026-12-23 · lang VOID · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-190c5fa3f6e5`
  query [en] "agent memory ablation"
  > Memory allows LLM agents to carry experience from past interactions into new situations, where earlier successes and failures can inform their decisions.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Beyond Intelligence: Persistent Associative Knowledge Continuity and the Development of Cumulative Collective Intelligence (Version 3.1 — Expanded Research Fram](https://doi.org/10.5281/zenodo.25513023) · 2026-12-22 · lang en · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-209eeef6b75c`
  query [en] "agent procedural memory transfer"
  > It considers coordinated specialized agents, successor-model knowledge transfer, temporal integration, controlled adaptation, and the potential role of offline memory consolidation in cumulative knowledge development.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [EVOTEST: Self-Evolving Agent for Test Suite Generation with Repository Context](https://doi.org/10.48550/arxiv.2612.42872) · 2026-12-26 · lang en · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-2a3477714c4f`
  query [en] "agent memory ablation"
  > To address these limitations, we propose EVOTEST, a self-evolving agent that formulates test generation as a continuous closed-loop exploratory process over repository contexts.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Threshold-Based Leader Selection in Heterogeneous LLM Agent Teams](https://doi.org/10.48550/arxiv.2612.37485) · 2026-12-22 · lang en · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-2b35eb224f9a`
  query [en] "agent memory ablation"
  > Recent studies suggest that leadership structures can improve coordination in teams of large language model (LLM) agents, but appointing the wrong leader can significantly degrade team performance.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Recursive Self-Improvement of Agentic Systems for Spacecraft Rendezvous Trajectory Design](http://arxiv.org/abs/2612.40340v1) · 2026-12-24 · lang VOID · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-49494e37f18c`
  query [en] "agent memory ablation"
  > Ablation studies examine the effects of model capability, rule acceptance and memory mechanisms, and training-request variation, alongside the computational cost of improvement.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Generative World Models and Continual Reinforcement Learning for Self-Evolving Autonomous Agents in Open-World Digital Twins](https://doi.org/10.21203/rs.3.rs-11935287/v1) · 2026-12-16 · lang en · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-4dfd48bcaeb0`
  query [en] "agent experience replay"
  > The proposed agent gets trained with a stochastic latent dynamics model, refines the selected policy by simulating future trajectories, identifies distributional shift by measuring the predictive uncertainty, and updates the learned knowledge by replay and regularization mechanisms that aim to [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Personalized Text Generation through Memory-Replay Agent Self-Improvement across Multi-Turn Interactions](https://doi.org/10.66238/ijrss.v6i2.142) · 2026-12-18 · lang VOID · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · crossref · `C-51ffc1266a06`
  query [en] "agent experience replay"
  > This paper introduces a novel framework for personalized text generation driven by a Memory-Replay Agent Self-Improvement mechanism.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [A Robotic Simulation Sandbox for Long-Horizon Manipulation: Gated Memory, Skill Evolution, and a Multiphysics Data Loop](https://doi.org/10.21203/rs.3.rs-12112703/v1) · 2026-12-16 · lang en · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-577ba7325786`
  query [en] "agent memory ablation"
  > This paper presents an evidence-centered simulation sandbox that connects real-to-simulation reconstruction, robot-use agents, gated memory, skill evolution, and policy distillation through coupled data and skill loops.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [AdaMem: Adaptive Memory Selection and Ordering for LLM Agents via Reinforcement Learning](https://doi.org/10.48550/arxiv.2612.38351) · 2026-12-23 · lang en · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-75f0d23eb2ec`
  query [en] "agent memory ablation"
  > Large language model (LLM) agents have limited space for past experience in their prompts.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [AstraBrain-Agent: Real-Time Agentic Robotics for Concurrent Human Interaction and Standing Roles](http://arxiv.org/abs/2612.30173v1) · 2026-12-18 · lang VOID · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-8dea38b08c01`
  query [en] "agent memory ablation"
  > Agentic robotics pairs foundation models with structured runtime harnesses to plan, invoke skills, and recover from failures without task-specific retraining.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Memory as Program: Should Agents Run Their Experience Instead of Rereading It?](https://doi.org/10.48550/arxiv.2612.38570) · 2026-12-23 · lang en · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-92cca48b33a2`
  query [en] "agent memory ablation"
  > Memory allows LLM agents to carry experience from past interactions into new situations, where earlier successes and failures can inform their decisions.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [TrustShield: temporal trust graph networks for predictive and explainable defense in large language model multi-agent systems](https://doi.org/10.1080/23742917.2026.2780656) · 2026-12-23 · lang en · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-935e88e1aa9c`
  query [en] "agent memory ablation"
  > However, communication between agents can create serious security risks, including prompt injection, memory poisoning, collusion, and the spread of malicious information.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Six Separable Tiers of Emergent AI Communication From Signal Discrimination to Meta-Linguistic Revision](https://doi.org/10.17613/9435m-qk404) · 2026-12-21 · lang en · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-95cdd9a11414`
  query [en] "agent experience replay"
  > At the empirical level, vectorized multi-agent neural referential experiments, temporal-code calibration benchmarks, generational iterated-learning trials, channel-noise and lexicon-drift repair evaluations, exception-inheritance community simulations, and four-arm co-experience ablations verify that systems engineered at each tier ceiling maintain uniformly high in-distribution accuracy [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [RoboWeave: A Probabilistic Neural Skill Graph for Continual Decoupled Manipulation](http://arxiv.org/abs/2612.38929v1) · 2026-12-23 · lang VOID · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-a09b3838c714`
  query [en] "agent memory ablation"
  > Across sequential RoboCasa365 splits, ablations, and zero-shot real-world bimanual rollouts, RoboWeave reaches 66.7% success at zero API tokens, keeps 100% archived retention with stable held-out performance, and runs $2.6\times$ to $10.0\times$ faster than cloud agents.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [VLMotion: Geometry-Grounded Foundation-Model Planning for Training-Free Robotic Manipulation](http://arxiv.org/abs/2612.44968v1) · 2026-12-28 · lang VOID · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-a1888feb02d4`
  query [en] "agent memory ablation"
  > Pretrained vision-language models (VLMs) are increasingly used as training-free, closed-loop agents for language-conditioned robotic manipulation, yet acting reactively step by step from global 2D views leaves them with weak 3D spatial grounding, limited detail near contact regions, and repeated trial-and-error [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [From Semblions to Language in the Motivated Emotional Mind Model](http://arxiv.org/abs/2612.37634v1) · 2026-12-22 · lang VOID · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-af1c882f4014`
  query [en] "agent memory ablation"
  > We extend the Motivated Emotional Mind (MEM) model to describe cognitive and communicative development in embodied agents.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Recursive Self-Improvement of Agentic Systems for Spacecraft Rendezvous Trajectory Design](https://doi.org/10.48550/arxiv.2612.40340) · 2026-12-24 · lang en · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-b38f4dec661e`
  query [en] "agent memory ablation"
  > Ablation studies examine the effects of model capability, rule acceptance and memory mechanisms, and training-request variation, alongside the computational cost of improvement.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Threshold-Based Leader Selection in Heterogeneous LLM Agent Teams](http://arxiv.org/abs/2612.37485v2) · 2026-12-22 · lang VOID · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-cc3b781d2ae5`
  query [en] "LLM agent episodic memory" (+1 more)
  > Recent studies suggest that leadership structures can improve coordination in teams of large language model (LLM) agents, but appointing the wrong leader can significantly degrade team performance.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [What goals are ahead? Kerl: Kernel Mean Embedding to scale RL](http://arxiv.org/abs/2612.31531v1) · 2026-12-18 · lang VOID · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-ce16ce70dc5c`
  query [en] "agent experience replay"
  > Goal-conditioned reinforcement learning commonly uses hindsight relabeling to connect state-action pairs in a replay buffer with goals reached later in the same trajectory.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [EVOTEST: Self-Evolving Agent for Test Suite Generation with Repository Context](http://arxiv.org/abs/2612.42872v1) · 2026-12-26 · lang VOID · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-d55c90481321`
  query [en] "agent memory ablation"
  > To address these limitations, we propose EVOTEST, a self-evolving agent that formulates test generation as a continuous closed-loop exploratory process over repository contexts.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [TrustPath: A Multi-Agent Evidence-Guided Framework for Explainable and Reliable Histopathological Cancer Diagnosis](https://doi.org/10.55385/kastamonujes.2033024) · 2026-12-25 · lang en · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-db2fab5b8b60`
  query [en] "agent memory ablation"
  > A Morphological Evidence Agent then converts selected regions into structured histomorphological evidence, while Evidence Memory integrates complementary evidence across regions.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Decoupling Physical Signal Calibration From Social Convention Learning in Adaptive Neural Agents](https://doi.org/10.17613/0h1hx-02t90) · 2026-12-21 · lang en · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-e8946de4b31c`
  query [en] "agent experience replay"
  > Machine-checked proofs establish exact delay-bank cancellation, confident misclassification under calibration bias, unilateral relabeling breakdown versus bilateral gauge invariance, the exact minimal referent-anchor threshold required to identify a bijective convention, single-trial crossover criteria separating physical drift from social rotation, tempo-doubling resolution [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [AdaMem: Adaptive Memory Selection and Ordering for LLM Agents via Reinforcement Learning](http://arxiv.org/abs/2612.38351v1) · 2026-12-23 · lang VOID · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-eca94360be96`
  query [en] "agent memory ablation"
  > Large language model (LLM) agents have limited space for past experience in their prompts.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [AstraBrain-Agent: Real-Time Agentic Robotics for Concurrent Human Interaction and Standing Roles](https://doi.org/10.48550/arxiv.2612.30173) · 2026-12-18 · lang en · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-f8d13e976103`
  query [en] "agent memory ablation"
  > Agentic robotics pairs foundation models with structured runtime harnesses to plan, invoke skills, and recover from failures without task-specific retraining.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [What goals are ahead? Kerl: Kernel Mean Embedding to scale RL](https://doi.org/10.48550/arxiv.2612.31531) · 2026-12-18 · lang en · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-fcad5db6fe8d`
  query [en] "agent experience replay"
  > Goal-conditioned reinforcement learning commonly uses hindsight relabeling to connect state-action pairs in a replay buffer with goals reached later in the same trajectory.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Contagion-Guided Replay: Modeling Emotional Dynamics for Disaster Sentiment Analysis](https://doi.org/10.35877/454ri.jinav4930) · 2026-12-20 · lang en · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-fd0b3dd51de5`
  query [en] "agent experience replay"
  > Experimental results demonstrate that CAT outperforms Static BERT Fine-Tuning, Temporal LSTM-BERT, GAT Sentiment, and Standard Experience Replay baselines.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [NormGenesis-Evo: Does Multi-Agent Social Simulation Teach Scope-Sensitive Dialogue Adaptation?](http://arxiv.org/abs/2612.44300v1) · 2026-12-28 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-10e14e00eba9`
  query [en] "LLM agent episodic memory"
  > We test a falsifiable proposition: numeric state convergence during multi-agent simulation is neither a sufficient proxy for interpersonal adaptation nor a guarantee that exported public transcripts improve a downstream learner over episodic memory alone.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Triage by Abstraction Level: Memory Granularity Alignment and Negative Experience Interference in Long-Horizon LLM Agents](https://openalex.org/W7253805215) · 2026-12-20 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-4b5f28276ca5`
  query [en] "LLM agent episodic memory"
  > The findings highlight the importance of memory granularity alignment and negative experience management in building robust and adaptive LLM agents.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [NormGenesis-Evo: Does Multi-Agent Social Simulation Teach Scope-Sensitive Dialogue Adaptation?](https://doi.org/10.48550/arxiv.2612.44300) · 2026-12-28 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-d9aefe2c1cce`
  query [en] "LLM agent episodic memory"
  > We test a falsifiable proposition: numeric state convergence during multi-agent simulation is neither a sufficient proxy for interpersonal adaptation nor a guarantee that exported public transcripts improve a downstream learner over episodic memory alone.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CFA_071
applies_to G-1f463b621ba8 · gap OPEN · TERM_ONLY 85 more in term_only.json

- [Biomechanics-informed PINN with calibrated trigger-state generation for sEMG fatigue monitoring in chronic low back pain rehabilitation.](https://doi.org/10.1186/s12938-026-01637-z) · 2026-12-23 · lang eng · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS,STUDY · europepmc · `C-70726d5c7a04`
  query [en] "soft label calibration confidence"
  > After preprocessing and dual criterion median frequency labeling, time-series samples were evaluated by leave-one-subject-out cross-validation against support vector machine, convolutional neural network, and transformer baselines.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Confidence-based BERT–LLM routing for mobile app review severity classification: a reproducibility audit of calibration and threshold selection](https://doi.org/10.51775/2790-0886_2026_75_4_134) · 2026-12-30 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route REANALYSIS,STUDY · crossref · `C-2ade3eb0984e`
  query [en] "LLM confidence calibration"
  > Confidence-based cascades pass only uncertain inputs from a compact classifier to a large language model (LLM) in order to reduce inference cost.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Alert on Token Probability, Route With a Distilled Student: Keeping a Large Language Model Web-Attack Detector Within Its False-Alarm Budget](https://doi.org/10.5281/zenodo.25429302) · 2026-12-19 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS,STUDY · openalex · `C-44fbad079bca`
  query [en] "LLM confidence calibration"
  > Attacks are rare, so a large language model (LLM) that screens web requests for attacks is useful only if it raises very few false alarms; it is also too slow to read every request on a busy site (2.00 requests/s [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [<i>MedBayes-Lite</i>: a clinical uncertainty governance layer for risk-aware medical decision support.](https://doi.org/10.3389/fdgth.2026.1950239) · 2026-12-29 · lang eng · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS,STUDY · europepmc · `C-efbe951e94b0`
  query [en] "LLM confidence calibration"
  > We evaluate MedBayes-Lite, an inference-time layer that combines Monte Carlo (MC) dropout, temperature calibration of the averaged predictive distribution, and a confidence gate that defers low-confidence predictions to human reviewers.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

## Searched, nothing found (still OPEN)

- CAP-05-CROSS-DISCIPLINE-RESCUE-ROSTER: searched {de:UNSEARCHED-RELIABLY, en:SEARCHED_NONE_FOUND, es:UNSEARCHED-RELIABLY, fr:UNSEARCHED-RELIABLY, ja:UNSEARCHED-RELIABLY, ru:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-16…2026-12-30 · TERM_ONLY 1 (term_only.json)
- CAP-06-STOCKPILE-FACILITY-SURVIVABILITY: searched {en:SEARCHED_NONE_FOUND, it:UNSEARCHED-RELIABLY, ja:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-16…2026-12-30
- CAP-07-GRID-COUPLING: searched {en:SEARCHED_NONE_FOUND, es:UNSEARCHED-RELIABLY, ja:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-16…2026-12-30 · TERM_ONLY 3 (term_only.json)
- CAP-08-DEBRIS-BURIAL-DENOMINATOR: searched {en:SEARCHED_NONE_FOUND, it:UNSEARCHED-RELIABLY, ja:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-16…2026-12-30
- STR-04-UNDERGROUND-FACILITY-DYNAMICS: searched {de:UNSEARCHED-RELIABLY, en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ru:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-16…2026-12-30 · TERM_ONLY 2 (term_only.json)
- SUB-01-FILL-INVENTORY: searched {de:UNSEARCHED-RELIABLY, en:SEARCHED_NONE_FOUND, es:UNSEARCHED-RELIABLY, fr:UNSEARCHED-RELIABLY, it:UNSEARCHED-RELIABLY, ja:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-16…2026-12-30 · TERM_ONLY 69 (term_only.json)
- SUB-05-AQUIFER-BREACH-COUPLING: searched {en:SEARCHED_NONE_FOUND, es:UNSEARCHED-RELIABLY, it:UNSEARCHED-RELIABLY, ja:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-16…2026-12-30 · TERM_ONLY 1 (term_only.json)
- SUB-06-VOID-LOCATION: searched {de:UNSEARCHED-RELIABLY, en:SEARCHED_NONE_FOUND, es:UNSEARCHED-RELIABLY, fr:UNSEARCHED-RELIABLY, it:UNSEARCHED-RELIABLY, ru:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-16…2026-12-30 · TERM_ONLY 1 (term_only.json)
- TRA-01-MUTUAL-ALTERNATE: searched {en:SEARCHED_NONE_FOUND, es:UNSEARCHED-RELIABLY, fr:UNSEARCHED-RELIABLY, it:UNSEARCHED-RELIABLY, ja:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-16…2026-12-30 · TERM_ONLY 3 (term_only.json)
- TRA-03-RIVER-CHANNEL-GEOMETRY: searched {en:SEARCHED_NONE_FOUND, es:UNSEARCHED-RELIABLY, fr:UNSEARCHED-RELIABLY, it:UNSEARCHED-RELIABLY, ja:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-16…2026-12-30 · TERM_ONLY 3 (term_only.json)
- TRA-04-RUNWAY-AND-NODE: searched {en:SEARCHED_NONE_FOUND, es:UNSEARCHED-RELIABLY, fr:UNSEARCHED-RELIABLY, it:UNSEARCHED-RELIABLY, ja:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-16…2026-12-30 · TERM_ONLY 3 (term_only.json)
- CFA_006: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-16…2026-12-30 · TERM_ONLY 47 (term_only.json)
- CFA_007: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-16…2026-12-30 · TERM_ONLY 47 (term_only.json)
- CFA_010: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-16…2026-12-30 · TERM_ONLY 47 (term_only.json)
- CFA_011: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-16…2026-12-30 · TERM_ONLY 47 (term_only.json)
- CFA_013: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-16…2026-12-30 · TERM_ONLY 47 (term_only.json)
- CFA_014: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-16…2026-12-30 · TERM_ONLY 47 (term_only.json)
- CFA_015: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-16…2026-12-30 · TERM_ONLY 47 (term_only.json)
- CFA_016: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-16…2026-12-30 · TERM_ONLY 47 (term_only.json)
- CFA_018: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-16…2026-12-30 · TERM_ONLY 47 (term_only.json)
- CFA_021: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-16…2026-12-30 · TERM_ONLY 47 (term_only.json)
- CFA_024: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-16…2026-12-30 · TERM_ONLY 51 (term_only.json)
- CFA_027: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-16…2026-12-30 · TERM_ONLY 47 (term_only.json)
- CFA_029: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-16…2026-12-30 · TERM_ONLY 47 (term_only.json)
- CFA_030: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-16…2026-12-30 · TERM_ONLY 47 (term_only.json)
- CFA_031: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-16…2026-12-30 · TERM_ONLY 47 (term_only.json)
- CFA_032: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-16…2026-12-30 · TERM_ONLY 47 (term_only.json)
- CFA_034: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-16…2026-12-30 · TERM_ONLY 47 (term_only.json)
- CFA_035: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-16…2026-12-30 · TERM_ONLY 47 (term_only.json)
- CFA_039: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-16…2026-12-30 · TERM_ONLY 47 (term_only.json)
- CFA_040: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-16…2026-12-30 · TERM_ONLY 47 (term_only.json)
- CFA_041: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-16…2026-12-30 · TERM_ONLY 47 (term_only.json)
- CFA_045: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-16…2026-12-30 · TERM_ONLY 47 (term_only.json)
- CFA_047: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-16…2026-12-30 · TERM_ONLY 47 (term_only.json)
- CFA_054: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-16…2026-12-30 · TERM_ONLY 47 (term_only.json)
- RVC_002: searched {de:UNSEARCHED-RELIABLY, en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ru:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-16…2026-12-30 · TERM_ONLY 22 (term_only.json)
- RVC_003: searched {de:UNSEARCHED-RELIABLY, en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ru:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-16…2026-12-30 · TERM_ONLY 22 (term_only.json)
- RVC_005: searched {de:UNSEARCHED-RELIABLY, en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ru:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-16…2026-12-30 · TERM_ONLY 22 (term_only.json)
- NF1: searched {en:SEARCHED_NONE_FOUND}, window 2026-12-16…2026-12-30 · TERM_ONLY 106 (term_only.json)
- NF3: searched {en:SEARCHED_NONE_FOUND}, window 2026-12-16…2026-12-30 · TERM_ONLY 104 (term_only.json)
- NF6: searched {en:SEARCHED_NONE_FOUND}, window 2026-12-16…2026-12-30
- NF7: searched {en:SEARCHED_NONE_FOUND}, window 2026-12-16…2026-12-30
- CFA_062: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-16…2026-12-30 · TERM_ONLY 18 (term_only.json)

## Venues not searched by the loop

Listed per record in search_log.json (`venues_not_searched_by_loop`). Totals:

- BAM / BBK / THW reports (venue has no keyless API): 35 records
- BASE (API needs IP registration): 139 records
- BDTD (venue has no keyless API): 14 records
- CNKI (venue has no keyless API): 96 records
- CORE (API needs a key): 104 records
- CQVIP (venue has no keyless API): 96 records
- Cabinet Office 内閣府防災 (venue has no keyless API): 94 records
- Cerema / BRGM reports (venue has no keyless API): 27 records
- CiNii Research (OpenSearch needs an appid): 94 records
- CyberLeninka (venue has no keyless API): 36 records
- DBpia (venue has no keyless API): 44 records
- DNB (venue has no keyless API): 35 records
- Dialnet (venue has no keyless API): 33 records
- Google Scholar with language filter (no API; terms of service): 104 records
- IRIS institutional repositories (venue has no keyless API): 18 records
- ISPRA / INGV reports (venue has no keyless API): 18 records
- KCI (API needs a key): 44 records
- La Referencia (venue has no keyless API): 33 records
- MChS МЧС documents (venue has no keyless API): 36 records
- MLIT 国土交通省 reports (venue has no keyless API): 94 records
- NARCIS (venue has no keyless API): 1 records
- Oasisbr (venue has no keyless API): 14 records
- Persée (venue has no keyless API): 27 records
- RISS (venue has no keyless API): 44 records
- Redalyc (venue has no keyless API): 33 records
- Rijkswaterstaat / Deltaprogramma documents (venue has no keyless API): 1 records
- SciELO (venue has no keyless API): 47 records
- Wanfang Data (venue has no keyless API): 96 records
- eLIBRARY.ru (venue has no keyless API): 36 records
- ministry pages (MEM 应急管理部, MWR 水利部, MOT 交通运输部) (venue has no keyless API): 96 records
- Érudit (venue has no keyless API): 27 records
