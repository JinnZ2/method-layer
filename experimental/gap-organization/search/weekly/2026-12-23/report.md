# Gap search 2026-12-09 … 2026-12-23 (PROPOSED, unreviewed)

Every row is a CANDIDATE: lexical match on title + abstract, read depth SNIPPET/ABSTRACT,
so CANDIDATE is the ceiling. Order within a gap (declared sort key, not relevance): basis
queries_en before term_set, then match strength PHRASE_IN_TITLE > ALL_IN_TITLE >
PHRASE_IN_ABSTRACT > ALL_IN_TITLE_PLUS_ABSTRACT. Audit decides FILLED / PARTIAL / reject (with reason) in
`search/audit.jsonl`; this file is never edited by the loop. A gap with nothing found is
still OPEN: "searched {langs, venues, date}", never "no evidence exists".

```
records 120 · jobs 1768 · saved 1768 · NOT_RUN 0 · returned 15756 · matched 1848 · candidates 437 on 55 records · TERM_ONLY 6096 (term_only.json)
removed {"NO_MATCH": 13724, "NO_TITLE": 172, "OUT_OF_WINDOW": 12, "SEEN_IN_EARLIER_RUN": 0}
language states {"CANDIDATES": 95, "SEARCHED_NONE_FOUND": 68, "UNSEARCHED-RELIABLY": 408}
OpenAlex RUN
```

## Candidates per gap

### CAP-01-STAGING-AS-PRODUCTION
applies_to G-f3813f56b2af · gap OPEN · TERM_ONLY 54 more in term_only.json

- [BOUNDARY OMEGA AMFPC-040 — Universal Priority Protection, Love and Financial Continuity, Living Brain Interoperability, Cross-Domain Recoverability and Conceptu](https://doi.org/10.5281/zenodo.25159032) · 2026-12-13 · lang en · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-6657ab773150`
  query [en] "emergency production capacity" (+1 more)
  > Its principal objective is to preserve human dignity, life, identity, autonomy, freedom, legitimate entitlement, authorship, peace, accessibility and recoverable future possibilities across institutional, technological, financial and societal transformations.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Políticas de ciencia, tecnología e innovación en salud durante la pandemia: los casos del Kit Serocovid-Federal y el test Ela-Chemstrip Covid-19](https://doi.org/10.5281/zenodo.25305231) · 2026-12-16 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-6a44c28f5c50`
  query [es] "capacidad productiva de emergencia"
  > La pandemia de COVID-19 puso a prueba la capacidad de gestionar recursos y generar soluciones frente a una emergencia sanitaria inédita.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Más allá de la eficiencia: la inteligencia artificial generativa como objeto para la renovación de la teoría económica y social](https://doi.org/10.24197/0x36fk82) · 2026-12-11 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-6a8a3e0d0995`
  query [es] "capacidad productiva de emergencia"
  > El presente trabajo examina el impacto de la Inteligencia Artificial Generativa (IAG) desde una perspectiva que trasciende su mera eficiencia técnica o productiva, proponiéndola como un objeto central para la renovación de la teoría económica y social contemporánea.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Ciencia pública al servicio de la salud: Laboratorio de Preparados Magistrales del Hospital de Junín de los Andes](https://openalex.org/W7252974386) · 2026-12-17 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-c1878f9632d2`
  query [es] "capacidad productiva de emergencia"
  > El artículo releva la capacidad científica y productiva del Laboratorio de Preparados Magistrales del Hospital de Junín de los Andes y su Anexo en San Martín de los Andes (Región de los Lagos).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [How Fast Websites, Local SEO & Custom CRM Drive Business Growth in Indore (2026 Guide)](https://doi.org/10.5281/zenodo.25372567) · 2026-12-18 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-e1beb3e8679b`
  query [en] "surge manufacturing"
  > Whether you run a manufacturing unit in Pithampur, a healthcare clinic, a real estate firm, or a coaching institute, over 60% of mobile and paid ad visitors leave a website if it takes more than 3 seconds to load.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [FROM EMERGENCY RELIEF TO STRATEGIC RECOVERY: SME POLICY AND NATIONAL SECURITY IN UKRAINE](https://openalex.org/W7250817670) · 2026-12-11 · lang uk · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-efc02e45c624`
  query [en] "emergency production capacity"
  > The proposed contribution is a differentiated transition architecture: emergency relief protects continuity, reconnection rebuilds economic relationships, and transformation develops future productive capacity.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CAP-02-CAPABILITY-ON-RAMP
applies_to G-c343a45ae60c · gap OPEN · TERM_ONLY 48 more in term_only.json

- [Paper: An Interdependence Model of Food, Currency, and Security in East Asia — De-escalation on the Korean Peninsula through Agricultural Labor Complementation ](https://doi.org/10.5281/zenodo.25469713) · 2026-12-21 · lang en · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route WATCH · openalex · `C-6ef84557e491`
  query [en] "emergency production capacity"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [FROM EMERGENCY RELIEF TO STRATEGIC RECOVERY: SME POLICY AND NATIONAL SECURITY IN UKRAINE](https://openalex.org/W7250817670) · 2026-12-11 · lang uk · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-0ef02e595cfe`
  query [en] "emergency production capacity"
  > The proposed contribution is a differentiated transition architecture: emergency relief protects continuity, reconnection rebuilds economic relationships, and transformation develops future productive capacity.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Fake Social Media Profile Detection Using Machine Learning](https://doi.org/10.48175/ijarsct-41741) · 2026-12-11 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-0f88349bf7b0`
  query [en] "surge manufacturing"
  > Online social networks have reshaped how individuals communicate, build communities, and promote businesses, yet this rapid expansion has also fueled a surge in deceptive and automated accounts.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [BOUNDARY OMEGA AMFPC-040 — Universal Priority Protection, Love and Financial Continuity, Living Brain Interoperability, Cross-Domain Recoverability and Conceptu](https://doi.org/10.5281/zenodo.25159032) · 2026-12-13 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-3f7290e59f9f`
  query [en] "emergency production capacity"
  > The architecture distinguishes affection from financial obligation, responsibility from financial capacity, entitlement from custody, and funding commitments from cleared and lawfully accessible resources.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Raising Awareness of Halal Labelling and BPOM Regulations for Contract-Manufactured Cosmetics in Indonesia: A Legal Education Approach for the Community at Binj](https://doi.org/10.64803/cessmuds.v2.208) · 2026-12-09 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-494cf3f2d0f4`
  query [en] "surge manufacturing"
  > The development of contract manufacturing-based cosmetics in the Binjai Estate area, Binjai Sub-district, has seen a rapid surge in line with growing public interest in self-employment within the beauty sector, particularly in the wake of the COVID-19 pandemic.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Solar Inverter Warranty, Burn-In Testing & Factory QC: What Wholesale Importers Must Audit Before Scaling to Containers](https://doi.org/10.5281/zenodo.25014710) · 2026-12-09 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-5fea9928cd52`
  query [en] "surge manufacturing"
  > Review how a disciplined export supply channel structures inspection across every production lot on the SolarGrid Manufacturing Partner & Quality Control Overview: 1.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Policy strategies for overseas grain asset acquisition and domestic supply integration in South Korea: a review.](https://doi.org/10.5187/jast.2600154) · 2026-12-11 · lang eng · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · europepmc · `C-654504b14319`
  query [en] "emergency production capacity"
  > Furthermore, the study emphasizes the importance of strengthening global value chains by expanding investment beyond production to include processing, distribution, and logistics.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Más allá de la eficiencia: la inteligencia artificial generativa como objeto para la renovación de la teoría económica y social](https://doi.org/10.24197/0x36fk82) · 2026-12-11 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · openalex · `C-784c40891436`
  query [es] "capacidad productiva de emergencia"
  > El presente trabajo examina el impacto de la Inteligencia Artificial Generativa (IAG) desde una perspectiva que trasciende su mera eficiencia técnica o productiva, proponiéndola como un objeto central para la renovación de la teoría económica y social contemporánea.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Ciencia pública al servicio de la salud: Laboratorio de Preparados Magistrales del Hospital de Junín de los Andes](https://openalex.org/W7252974386) · 2026-12-17 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · openalex · `C-9d0631c62a09`
  query [es] "capacidad productiva de emergencia"
  > El artículo releva la capacidad científica y productiva del Laboratorio de Preparados Magistrales del Hospital de Junín de los Andes y su Anexo en San Martín de los Andes (Región de los Lagos).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Seq 387_ Beyond Waiting for Ambient R = 0: Immediately Deployable Hybrid Low-Loss Infrastructure Unifying 300 K Spintronics, Silicon Photonics, and Room-Tempera](https://doi.org/10.5281/zenodo.25165849) · 2026-12-13 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-a49826999483`
  query [en] "disaster support agreements"
  > [English Abstract] Extending Seq 386_ (DOI: 10.5281/zenodo.25165408), which identified phase-stiffness-engineered cuprate/nickelate superlattices as the highest-viability long-term pathway toward practical ambient-pressure room-temperature superconductivity, this monograph formalizes the immediately deployable engineering counterpart: a functional-separation hybrid architecture that achieves near-superconducting energy efficiency, ultra-low [TRUNCATED]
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
applies_to G-890b01039c33 · gap OPEN · TERM_ONLY 46 more in term_only.json

- [Paper: An Interdependence Model of Food, Currency, and Security in East Asia — De-escalation on the Korean Peninsula through Agricultural Labor Complementation ](https://doi.org/10.5281/zenodo.25469713) · 2026-12-21 · lang en · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route ASSEMBLY · openalex · `C-885a1e9e6f30`
  query [en] "emergency production capacity"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Fuel Pump Surge Control: Minimizing Sloshing Effects in a Formula SAE Prototype through Fuel Tank Geometry Design and Data Evaluation](https://doi.org/10.4271/2026-36-0411) · 2026-12-18 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-087dd3143950`
  query [en] "surge manufacturing"
  > This paper presents a comprehensive analysis of the surge issues encountered by the Formula UFSM team during the 19th FSAEB competition, detailing the design process and validation of a new fuel tank developed to mitigate the adverse effects of fuel [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Más allá de la eficiencia: la inteligencia artificial generativa como objeto para la renovación de la teoría económica y social](https://doi.org/10.24197/0x36fk82) · 2026-12-11 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route ASSEMBLY · openalex · `C-1c96b7e94678`
  query [es] "capacidad productiva de emergencia"
  > El presente trabajo examina el impacto de la Inteligencia Artificial Generativa (IAG) desde una perspectiva que trasciende su mera eficiencia técnica o productiva, proponiéndola como un objeto central para la renovación de la teoría económica y social contemporánea.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [How Fast Websites, Local SEO & Custom CRM Drive Business Growth in Indore (2026 Guide)](https://doi.org/10.5281/zenodo.25372567) · 2026-12-18 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-2182387005a3`
  query [en] "surge manufacturing"
  > Whether you run a manufacturing unit in Pithampur, a healthcare clinic, a real estate firm, or a coaching institute, over 60% of mobile and paid ad visitors leave a website if it takes more than 3 seconds to load.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Experimental Investigation on the Performance of Masonry Walls Made of Concrete Units with Plastic Waste Aggregates](https://doi.org/10.3390/su0004650499) · 2026-12-22 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-24e98fe067d3`
  query [en] "emergency production capacity"
  > The growing and uncontrolled accumulation of plastic waste has emerged as an environmental emergency requiring effective strategies to mitigate the associated threats.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Policy strategies for overseas grain asset acquisition and domestic supply integration in South Korea: a review.](https://doi.org/10.5187/jast.2600154) · 2026-12-11 · lang eng · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · europepmc · `C-3612b468aa51`
  query [en] "emergency production capacity"
  > Furthermore, the study emphasizes the importance of strengthening global value chains by expanding investment beyond production to include processing, distribution, and logistics.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [BOUNDARY OMEGA AMFPC-040 — Universal Priority Protection, Love and Financial Continuity, Living Brain Interoperability, Cross-Domain Recoverability and Conceptu](https://doi.org/10.5281/zenodo.25159032) · 2026-12-13 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-481035301100`
  query [en] "emergency production capacity"
  > The architecture distinguishes affection from financial obligation, responsibility from financial capacity, entitlement from custody, and funding commitments from cleared and lawfully accessible resources.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Ciencia pública al servicio de la salud: Laboratorio de Preparados Magistrales del Hospital de Junín de los Andes](https://openalex.org/W7252974386) · 2026-12-17 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route ASSEMBLY · openalex · `C-4a4290bc1641`
  query [es] "capacidad productiva de emergencia"
  > El artículo releva la capacidad científica y productiva del Laboratorio de Preparados Magistrales del Hospital de Junín de los Andes y su Anexo en San Martín de los Andes (Región de los Lagos).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Fake Social Media Profile Detection Using Machine Learning](https://doi.org/10.48175/ijarsct-41741) · 2026-12-11 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-962a7f38f396`
  query [en] "surge manufacturing"
  > Online social networks have reshaped how individuals communicate, build communities, and promote businesses, yet this rapid expansion has also fueled a surge in deceptive and automated accounts.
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
- [FROM EMERGENCY RELIEF TO STRATEGIC RECOVERY: SME POLICY AND NATIONAL SECURITY IN UKRAINE](https://openalex.org/W7250817670) · 2026-12-11 · lang uk · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-c2a553f27977`
  query [en] "emergency production capacity"
  > The proposed contribution is a differentiated transition architecture: emergency relief protects continuity, reconnection rebuilds economic relationships, and transformation develops future productive capacity.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [The role of international organizations in the global food security system](https://doi.org/10.36887/2415-8453-2026-4-4) · 2026-12-18 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-d1bfb9c567f9`
  query [en] "emergency production capacity"
  > The paper proposes a functional-temporal approach to coordinating international support, combining early warning, emergency aid, and the restoration of productive capacity with a division of responsibilities among institutions.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CAP-04-RESPONDER-SCENARIO-MISMATCH
applies_to G-7b27f6d79b75 · gap OPEN · TERM_ONLY 24 more in term_only.json

- [ANÁLISE DOS REGISTROS DE DESASTRES NATURAIS NO NORDESTE BRASILEIRO (2021–2025) NO S2ID: CONTRIBUIÇÕES PARA A LOGÍSTICA HUMANITÁRIA](https://doi.org/10.29327/18097189-33.1663571) · 2026-12-15 · lang VOID · SNIPPET · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · crossref · `C-0710d556c16b`
  query [pt] "logística humanitária"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Métodos de Otimização na Logística Humanitária em Desastres: Uma Revisão Bibliométrica e Sistemática](https://doi.org/10.29327/18097189-33.1665161) · 2026-12-15 · lang VOID · SNIPPET · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · crossref · `C-45bbc06dccdf`
  query [pt] "logística humanitária"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [FROM EARTH TO OTHER WORLDS: LAJA OMNIVERSE A Unified Multi-Environment Mobility Framework and Planet-Specific Adaptation Pathway for Mars, Venus, Jupiter, and N](https://doi.org/10.5281/zenodo.25166063) · 2026-12-13 · lang en · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-53aa3b33bb26`
  query [en] "humanitarian logistics"
  > Beyond transportation, the research investigates potential applications in disaster response, humanitarian logistics, environmental monitoring, riverbank protection, carbon capture, air-pollution mitigation and sustainable mobility.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Exploring Critical Success Factors for Logistics Operations in Disaster Relief: A 5M Framework–Driven Case Study of Taman Sri Muda](https://doi.org/10.12688/f1000research.173581.2) · 2026-12-17 · lang VOID · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route REANALYSIS · europepmc · `C-7fa428851d5e`
  query [en] "humanitarian logistics"
  > This challenge has severe impact on the disaster response specifically humanitarian logistics operations.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Global Disaster Forecasting: A Long-Term Analysis of EM-DAT Records](https://doi.org/10.3390/logistics10120307) · 2026-12-14 · lang en · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-ef3415db2353`
  query [en] "humanitarian logistics"
  > Background: The increasing frequency and complexity of disasters have intensified the need for robust forecasting methods capable of supporting humanitarian logistics, disaster preparedness, and supply chain resilience.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Mission post-sismique AFPS au Venezuela. De la préparation de mission à l’acquisition de données terrains et numériques en équipe pluridisciplinaire et hybride](https://hal.science/hal-05913354v1) · 2026-12-17 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · hal · `C-00f43fa1f776`
  query [fr] "logistique de crise"
  > La diversité des spécialités représentées au sein de ces équipes couvre tout le spectre de la catastrophe : de la gestion de crise et des techniques de secours aux victimes à la gestion des déchets post-séismes, en passant par les [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [L'avenir de la cause des réfugiés à l'épreuve des fractures mondiales : analyse croisée du corpus onusien, de la géopolitique démographique, de la pensée comple](https://doi.org/10.5281/zenodo.25418447) · 2026-12-19 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-5a3c18597580`
  query [fr] "logistique de crise"
  > Dans un ordre mondial traversé par la crispation des souverainetés, la « bunkerisation » des frontières, les asymétries démographiques Nord-Sud, l'attrition des financements volontaires multilatéraux et la polarisation des régimes discursifs, la cause des réfugiés connaît une crise paradigmatique qui [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [A predict-then-optimize framework for commercial-humanitarian airlift assignments under operational uncertainty](https://doi.org/10.48550/arxiv.2612.18744) · 2026-12-11 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-5b5af5e479b7`
  query [en] "humanitarian logistics"
  > Humanitarian organizations face a high degree of uncertainty in delivering aid to disaster-affected regions, particularly when relying on commercial air carriers for the middle-mile transportation.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [IMPACT DE LA GUERRE AU SOUDAN SUR LES INTERVENTIONS DES ONG AU TCHAD : ADAPTATION ORGANISATIONNELLE, COORDINATION ET RÉSILIENCE HUMANITAIRE](https://doi.org/10.5281/zenodo.25281657) · 2026-12-16 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-67b5d9904a4c`
  query [fr] "logistique de crise"
  > Cette étude vise à analyser l’impact de cette crise sur l’intervention des organisations non gouvernementales (ONG) au Tchad et les transformations organisationnelles et managériales qu’elle entraîne.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Commerce mondial et crises climatiques : démêler les écheveaux. Canaux de transmission et enjeux pour le Mali](https://doi.org/10.83817/rfreg.v7i12.3193) · 2026-12-15 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-7c65ab58810b`
  query [fr] "logistique de crise"
  > Pour le Mali, l’exposition est d’abord physique et logistique plutôt que réglementaire, le mécanisme européen d’ajustement carbone aux frontières ne couvrant pas ses principales exportations.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [A predict-then-optimize framework for commercial-humanitarian airlift assignments under operational uncertainty](http://arxiv.org/abs/2612.18744v1) · 2026-12-11 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · arxiv · `C-c605930bb18d`
  query [en] "humanitarian logistics"
  > Humanitarian organizations face a high degree of uncertainty in delivering aid to disaster-affected regions, particularly when relying on commercial air carriers for the middle-mile transportation.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### SCR-01-TERRAIN-IMPOUNDMENT-SCREEN
applies_to G-8d6af07ac3a2 · gap OPEN · TERM_ONLY 42 more in term_only.json

- [Nonlinear Long-Wave Escape, False Three-Width Returns, Sine-Gordon Angle Refocusing, Free-Column Counterpropagating Encounters, One-Sided Scale Drift, Contact P](https://doi.org/10.5281/zenodo.25460985) · 2026-12-20 · lang en · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route STUDY,WATCH · openalex · `C-5491c1d639e6`
  query [en] "impulse wave"
  > Nonlinear long-wave escape, opposite-winding regular amplitude zeros, and compression rebounds (Package 502; Theorems 2.1–2.2; Tables 1–6): Enlarging the helical-meridional spatial period (k = 2, s = 4/5, H = 5/3, T = 6.03222498496, q = 0.863251604728, d = −1.91580174921, growth [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Surficial displacement time series data of Barry Arm landslide, Prince William Sound, Alaska, derived from ground-based synthetic aperture radar data for snow-f](https://doi.org/10.5066/p14rjuo8) · 2026-12-14 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY,WATCH · openalex · `C-2f3aff78ce86`
  query [en] "landslide-generated tsunami"
  > Catastrophic failure of the landslide has the potential to generate a tsunami with life-threatening waves in nearby fjords, including the port town of Whittier, 60 km from the landslide (Barnhart and others, 2021; Dai and others, 2020).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Quintic Phase Feedback, Finite-Width Polarization Shear, Mirror-Symmetry Mismatch Growth, Zero-Imbalance Transverse Pendulum, Swing-Amplitude Drift, Shape-Memor](https://doi.org/10.5281/zenodo.25445446) · 2026-12-20 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY,WATCH · openalex · `C-447fd79d6c84`
  query [en] "impulse wave"
  > Continuing Paper CX (10.5281/zenodo.25440064, Concept DOI 10.5281/zenodo.25440063), this lightweight Markdown-only monograph Paper CXI is the series' fifteenth eight-package consolidation, uniting eight consecutive PILOT_ACCEPTED sealed pure-PDE packages — Package 478 (3b436e9f7, prereg 7db34b44a, stages fdf39bc5a, a5f20ccb7, parent ebb75e0d5), Package 479 (4d4e7bc94, [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Petro-geochemical Characteristics of Jalovchat Gabbroid Intrusive (The Caucasus)](https://doi.org/10.52340/pajig.2010.125.22) · 2026-12-16 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY,WATCH · openalex · `C-6b2f35a471e9`
  query [en] "slope above reservoir"
  > The Jalovchat gabbroid intrusive is exposed on the northern and southern slopes of the axial part of the Greater Caucasus Main range, on about 25km2 area.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Dataset associated with the article: Enhancing flood susceptibility mapping with urban information: Evidence from four classifiers in São Paulo, Brazil](https://doi.org/10.5281/zenodo.25028459) · 2026-12-10 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY,WATCH · openalex · `C-78cc8694c6e6`
  query [en] "slope above reservoir"
  > The repository also includes vector data on political and administrative boundaries, training points, drainage networks, water bodies, reservoirs, flood susceptibility maps, and figures used in both the scientific article and its supplementary material.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Finite-Window Wave-Residence Obstructions, Rotational Transverse Inertia, Two-Quadrature Scattering Band Laws, and Charge-Isolating Angular Delay in the Determi](https://doi.org/10.5281/zenodo.25234704) · 2026-12-15 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY,WATCH · openalex · `C-90a249056a3e`
  query [en] "impulse wave"
  > Continuing Paper LXXXVI (10.5281/zenodo.25230482, Concept DOI 10.5281/zenodo.25230481), this lightweight Markdown-only monograph Paper LXXXVII consolidates four consecutive sealed preregistered primary packages — Package 326 (3c0d4da55, prereg d3d84488d, stages 6b62e7cc5, 8e4dbf061, 14f8624c4, 9abe441dd, 55a155434, 48e99616b, c90f603a1, 39b1b8afd, parent cf72bae47), Package 327 (1fcead718, [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Late Cenozoic Volcanism of Interfluve Mtkvari (Kura)-Araxi](https://doi.org/10.52340/pajig.2010.125.15) · 2026-12-16 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY,WATCH · openalex · `C-a50f65202db6`
  query [en] "slope above reservoir"
  > Characteristic feature of the region are numerous intermountain depressions and basin now represented by lakes and half-dried marshes (Cildir, Taparavani, Aktas, Khandjaly,, Ardahan etc.) The region is distinguished by very high topography – the greater part is more than 2000 [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [INVESTIGATION OF SUBMARINE LANDSLIDE TSUNAMI IN STRATIFIED SEDIMENTS ON GENTLE SLOPES](https://doi.org/10.9753/icce.v39.waves.11) · 2026-12-22 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY,WATCH · crossref · `C-ad973211f82e`
  query [en] "landslide-generated tsunami"
  > Landslide tsunamis, a type of non-seismic tsunami, have drawn increasing attention due to their potential for severe local damage.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Infinitely many speed extrema along the main branch of finite-depth solitary water waves](https://doi.org/10.5281/zenodo.24900252) · 2026-12-12 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY,WATCH · openalex · `C-d31f9915c1b9`
  query [en] "impulse wave"
  > Additional results (each labelled in the article with its review status): sharper effective enclosures, for example at least five strict speed maxima and at least five strict speed minima on (e^−58, π/6), and disjoint intervals each containing a maximum and [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Resonant and Open-Plane Work Repayment, Broadband Translation Rank Creation, Single-Overtake and Single-Front Optical Capture, Second-Contact Axial Impulse, Ori](https://doi.org/10.5281/zenodo.25295812) · 2026-12-16 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY,WATCH · openalex · `C-eb1f6f2efbfb`
  query [en] "impulse wave"
  > Globally, any excess work initially supported in t_i − z ≤ a obeys W_window(t) ≤ 2 D_- (t − t_i)/(t − Z − a) on z ≤ Z, t > Z + a, excluding late retention by pure co-propagating null [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### SCR-02-HAZARD-CLASS-CURRENCY
applies_to G-7d62d5686c51 · gap OPEN · TERM_ONLY 82 more in term_only.json

- [病险水库大坝安全隐患排查及除险加固技术探讨](https://doi.org/10.37155/2717-5251-0823-40) · 2026-12-10 · lang VOID · SNIPPET · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · crossref · `C-48bacc0176e5`
  query [zh] "大坝安全"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [尾矿库溃坝风险识别与综合风险评估方法研究](https://doi.org/10.37155/2717-557x-0714-16) · 2026-12-10 · lang VOID · SNIPPET · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · crossref · `C-bcee64c2f3cf`
  query [zh] "溃坝"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Актуальные проблемы и скрытые риски при разработке деклараций безопасности гидротехнических сооружений](https://doi.org/10.55326/2227-8400-2026-4-74-79) · 2026-12-16 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · crossref · `C-3b70458a419f`
  query [ru] "безопасность гидротехнических сооружений"
  > Рассматриваются системные проблемы подготовки деклараций безопасности гидротехнических сооружений: неполнота исходных данных, несогласованность обследований и расчетных моделей, недостаточный учет изменения условий эксплуатации, организационные и финансовые ограничения.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Cascade-Up Rupture Growth Model Controlled by Fault-Plane Instability](https://doi.org/10.22541/essoar.15013655/v1) · 2026-12-10 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · crossref · `C-4cadf4d6696d`
  query [fr] "rupture en cascade"
  > Recent studies suggest that earthquakes originate as very tiny ruptures, growing self-similarly and stochastically through random cascade-up processes (e.g., Ide & Aochi, 2005).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Operadores neuronales de Fourier informados por la física (PI-FNO) y modelización mediante el método de elementos finitos de contorno escalado (SBFEM) para la l](https://doi.org/10.13140/rg.2.2.29957.38887) · 2026-12-16 · lang es · SNIPPET · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · openalex · `C-cd078a9572df`
  query [es] "seguridad de presas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [CLASSIFICAÇÃO DE BARRAGENS: UMA ABORDAGEM BASEADA EM CATEGORIAS DE RISCO E DANOS POTENCIAIS ASSOCIADOS](https://doi.org/10.23900/2359-1552v15n13-25-2026) · 2026-12-10 · lang VOID · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · crossref · `C-36c8a980f069`
  query [pt] "segurança de barragens"
  > Também foram examinados dados do Sistema Nacional de Informações sobre Segurança de Barragens (SNISB), o Relatório de Segurança de Barragens da Agência Nacional de Águas e Saneamento Básico (ANA) e a sensibilidade da classificação a variações nos parâmetros.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [GESTÃO AMBIENTAL PÚBLICA APLICADA À BARRAGEM DE MILAGRES (EIXO NORTE DO PISF): GERENCAMENTO DOS RISCOS DE INUNDAÇÃO PARA A CIDADE DE SALGUEIRO-PE](https://doi.org/10.31692/ijmpdvg.v2i2.37) · 2026-12-17 · lang pt · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · openalex · `C-52d7876fe161`
  query [pt] "segurança de barragens"
  > Assim sendo, a legislação específica estabelece a Política Nacional de Segurança de Barragens, buscando garantir, a integridade estrutural e operacional das barragens, bem como a preservação da vida, da saúde, da propriedade e do meio ambiente.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Global Holistic Practicality & Aptitude Development System (GHPADS): A Simple 1:1 Plan to Fix Global Education](https://doi.org/10.5281/zenodo.25184944) · 2026-12-14 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route LOOKUP · openalex · `C-27d8daae14de`
  query [en] "emergency action plan"
  > Disaster and Emergency Survival: Fast, smart action during fires, earthquakes, drowning, and car accidents.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Un modelo inédito de acoplamiento entre micro-centrales de flujo continuo en túnel, almacenamiento gravitacional en galerías mineras inundadas y refrigeración d](https://doi.org/10.5281/zenodo.25165475) · 2026-12-13 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · openalex · `C-39d3ec85f7e2`
  query [es] "seguridad de presas"
  > Para garantizar una reserva estratégica de seguridad superior al 𝟐𝟎 % (𝟏𝟗.𝟐𝟑𝟐,𝟒 𝐆𝐖𝐡/𝐚ñ𝐨), el sistema requiere alcanzar una generación firme y gestionable de 𝟏𝟗.𝟐𝟓𝟎 𝐆𝐖𝐡/𝐚ñ𝐨.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Addendum au Tome I — Dynamique de Nucléation, Verrouillage Orthogonal à π/2 et Genèse des Deux Feuillets Bibranaires](https://doi.org/10.5281/zenodo.25132917) · 2026-12-12 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · openalex · `C-3d94b6a44e65`
  query [fr] "rupture en cascade"
  > À partir d'un espace-temps ambiant à cinq dimensions asymptotiquement plat (R^{1,4}) initialement silencieux (θ = 0) et peuplé de fluctuations de phase abéliennes U(1) « sans volume » topologique (V_top = 0), nous formalisons la cascade causale conduisant au dédoublement [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Ballena y obsesión / Whale and Obsession](https://doi.org/10.5281/zenodo.25340421) · 2026-12-17 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · openalex · `C-f39f5e65943b`
  query [es] "seguridad de presas"
  > El presente persigue cada día metas únicas en empresas, pantallas y causas, y difiere la pregunta por quién puede decir basta antes del naufragio.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### SCR-03-IMPOUNDMENT-STORAGE-LOSS
applies_to G-d20d753eddc2 · gap OPEN · TERM_ONLY 97 more in term_only.json

- [Monitoring and Modeling Sedimentation Dynamics in River-Tributary Confluences Using Bathymetric Surveying and High-Frequency Remote Sensing Data](https://doi.org/10.13023/etd.2026.501) · 2026-12-14 · lang en · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route LOOKUP,REANALYSIS · openalex · `C-0bff8449d4f9`
  query [en] "bathymetric survey"
  > Sedimentation dynamics within river-tributary confluences vary rapidly on an event timescale, but limitations in current bathymetric surveying practices prevent riverbed mapping at a frequency that can detect depositional changes in response to storm events.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Operational Screening of Water-Quality Deterioration Signals in Treated-Water Storage: A Barrier-Loss Approach](https://doi.org/10.3390/su182412650) · 2026-12-10 · lang en · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route LOOKUP,REANALYSIS · crossref+openalex · `C-effeb6eb5536`
  query [en] "storage loss" (+1 more)
  > This study develops a transparent barrier-loss method that converts routine online monitoring summaries into daily screening information for treated-water storage.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Using Satellite-Derived Waterline and Intertidal Bathymetry to Diagnose Error Sources in Coastal Hydrodynamics Modeling and Machine-Learning-Based Emulation](https://doi.org/10.22541/essoar.15014693/v1) · 2026-12-21 · lang en · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route LOOKUP,REANALYSIS · openalex · `C-034a5f26fb7d`
  query [en] "bathymetric survey"
  > Although SDIB has not been independently validated as ground truth, a separate simulation incorporating locally collected shallow-water bathymetric survey data and a refined mesh reduced the simulation-to-SDWL RMSD to 44.3 m.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Brief communication: Contrasting bathymetric evolution of supraglacial lakes on Himalayan debris-covered glaciers](https://doi.org/10.5194/egusphere-2026-7462) · 2026-12-16 · lang en · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route LOOKUP,REANALYSIS · crossref+openalex · `C-66c6149d5e1f`
  query [en] "bathymetric survey" (+1 more)
  > Here, repeat bathymetric surveys spanning more than a decade quantify morphological and volumetric changes in response to varying glacier processes and hydrology.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Dredging an eroding catchment: sediment sources, refill time and restoration priorities for Rasebala (Skanska) Dam, a drought-stressed town water supply in Leso](https://doi.org/10.21203/rs.3.rs-12015130/v1) · 2026-12-09 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route LOOKUP,REANALYSIS · europepmc · `C-cd44dbf9b687`
  query [en] "storage loss"
  > Abstract Small reservoirs that supply towns in southern Africa are losing storage to sediment while droughts become harder to bridge.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Sediment deposition and delta progression in Tarbela Reservoir: trends, forecasts, and management implications](https://doi.org/10.1038/s41598-026-68581-9) · 2026-12-19 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route LOOKUP,REANALYSIS · openalex · `C-e2d3c82c9aae`
  query [en] "reservoir sedimentation"
  > Sediment deposition and delta progression in large reservoirs diminish storage capacity while also negatively impacting water quality, hydropower generation, and dam stability.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### SCR-04-COMPOUND-DESIGN-CASE
applies_to G-d783804623a9 · gap OPEN · TERM_ONLY 143 more in term_only.json

- [From Historical Records to Future Flood Extremes: Revealing Uncertainties in Multivariate Compound Flood Design Events](https://doi.org/10.22541/essoar.15013937/v1) · 2026-12-14 · lang VOID · ABSTRACT · queries_en · ALL_IN_TITLE · gate PASS · route REANALYSIS · crossref+openalex · `C-450c8e0a3d3a`
  query [en] "compound event joint probability design" (+2 more)
  > Despite advances in multivariate compound flood modeling, whether historically derived design events can reliably represent future extremes remains uncertain.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Participatory action research for a comprehensive multi-level assessment of heat-related illness among Florida's farmworkers.](https://doi.org/10.3389/fpubh.2026.2002896) · 2026-12-11 · lang eng · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · europepmc · `C-7a23e5e4ef2f`
  query [en] "multi-hazard design standard"
  > Introduction Heat-related illness (HRI) is a recurring occupational hazard for farmworkers performing demanding outdoor labor.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Preventing Long-Context Entropic Collapse via Orthogonal Domain Rotation (ODR) and Sparse Register Conditioning: Technical Report, Redacted AODR-RS Control-Plan](https://doi.org/10.5281/zenodo.25537857) · 2026-12-22 · lang en · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-fce9752afedc`
  query [en] "multi-hazard design standard"
  > Most frontier AI benchmarks terminate between Turn 1 and Turn 25 (MT-Bench: 2; MultiChallenge: ~9; EC-CNECT/2025/OP/0032: 1–15; SPINE: 25).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [A Framework for Non-Tropical Coastal Compound Events Modeling for Flood Hazard Quantification](https://doi.org/10.22541/essoar.15014243/v1) · 2026-12-17 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route REANALYSIS · crossref+openalex · `C-3a1a627adb43`
  query [en] "compound events" (+1 more)
  > Quantification of probabilistic compound flood hazards due to interacting rainfall, tidal, streamflow, and wind forcing during tropical (TC) and non-tropical (non-TC) coastal events is critical for community resilience.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Psychosocial Risk Factors and Multi-Hazard Resilience: Computational Model, Simulation Data and Reproducibility Materials](https://doi.org/10.17632/bj6rd5v9bf) · 2026-12-09 · lang en · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route REANALYSIS · openalex · `C-471632049fdc`
  query [en] "multi-hazard"
  > This repository contains the computational models, synthetic datasets, simulation scripts, and reproducibility materials supporting the study entitled “Integrating Psychosocial Risk Factors into Multi-Hazard Resilience Assessment: A Bayesian Framework for Human Reliability in Complex Sociotechnical Systems.” The study proposes a dynamic [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [A Public Health Assessment of Wildfire‐Related Compound Events: A Scoping Review of Epidemiological Studies](https://doi.org/10.1029/2025gh001603) · 2026-12-17 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route REANALYSIS · crossref+europepmc · `C-5e2a95958ce7`
  query [en] "compound events" (+1 more)
  > Less is known of compounding hazards that occur in spatial or temporal relation to wildfires, known as wildfire‐related compound events, with prominent knowledge gaps on non‐smoke hazards such as extreme heat, flood, and adverse conditions experienced due to population displacement [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Assessing School Vulnerability to Climate Extremes and Atmospheric Pollution: A Multi-hazard Geospatial Framework](http://arxiv.org/abs/2612.35588v1) · 2026-12-21 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route REANALYSIS · arxiv · `C-741fd29fa53c`
  query [en] "multi-hazard"
  > This study develops a multi-hazard geospatial framework for assessing environmental expo- sure and institutional vulnerability at individual school locations.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [MULTIVARIATE MULTI-HAZARD TROPICAL CYCLONE MODEL CONSIDERING INTENSITY PEAK OCCURRENCES](https://doi.org/10.9753/icce.v39.management.37) · 2026-12-22 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route REANALYSIS · crossref+openalex · `C-bf43ee361c2a`
  query [en] "multi-hazard" (+2 more)
  > Tropical cyclones (TCs) are multi-hazard events characterized by extreme winds, surges and waves.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Assessing School Vulnerability to Climate Extremes and Atmospheric Pollution: A Multi-hazard Geospatial Framework](https://openalex.org/W7254015728) · 2026-12-21 · lang en · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route REANALYSIS · openalex · `C-fdbf5107f67b`
  query [en] "multi-hazard"
  > This study develops a multi-hazard geospatial framework for assessing environmental exposure and institutional vulnerability at individual school locations.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [A non-stationary statistical framework for compound event attribution: the case of the August 2026 European hot and dry event](https://openalex.org/W7252779524) · 2026-12-11 · lang en · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route REANALYSIS · openalex · `C-41180efb6244`
  query [en] "compound events"
  > Such events are categorized as compound events (CE), which arise from multiple hazards jointly contributing to societal risks.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Code for: Heat, not soil drought, drives fire danger on both shores of the western Mediterranean: compound hot-dry events, wildfire and post-fire greening in fi](https://doi.org/10.5281/zenodo.25210804) · 2026-12-14 · lang en · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route REANALYSIS · openalex · `C-53b0bd9abd5a`
  query [en] "compound events"
  > Code accompanying the article "Heat, not soil drought, drives fire danger on both shores of the western Mediterranean: compound hot-dry events, wildfire and post-fire greening in five regions, 1981-2024" (Gana and Touaba, submitted to Natural Hazards and Earth System Sciences).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Long-Term Vegetation Recovery Debt and Multidimensional Asynchrony After Recurrent Compound Dry–Hot Events in Northwest China](https://doi.org/10.3390/rs18244389) · 2026-12-18 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route REANALYSIS · crossref+openalex · `C-5e1abaf921f2`
  query [en] "compound events" (+1 more)
  > Compound dry–hot events are climatic extremes in which high temperatures and soil moisture deficits overlap in time and jointly affect vegetation.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Editorial: Prevention, mitigation, and relief of compound and chained natural hazards, volume III](https://doi.org/10.3389/feart.2026.2091431) · 2026-12-17 · lang en · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route REANALYSIS · openalex · `C-65e74ef23992`
  query [en] "cascading hazards" (+1 more)
  > The scientific understanding of compound and chained natural hazards requires moving beyond the identification of individual hazard sources toward the characterization of their propagation, transformation, and consequences.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Data for: Multiscale Dependence and Joint Risk of Compound Drought–Heat wave Events in Chongqing](https://doi.org/10.17632/69f2zxft4j) · 2026-12-10 · lang en · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route REANALYSIS · openalex · `C-8477421ac649`
  query [en] "compound events"
  > This dataset contains the station-level drought index series, copula parameters and joint return periods underlying the study "Multiscale Dependence and Joint Risk of Compound Drought-Heat wave Events in Chongqing", covering 35 stations (32 in Chongqing plus 3 reference stations at [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Data for: Heat, not soil drought, drives fire danger on both shores of the western Mediterranean: compound hot-dry events, wildfire and post-fire greening in fi](https://doi.org/10.5281/zenodo.25210916) · 2026-12-14 · lang en · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route REANALYSIS · openalex · `C-ae33338fd227`
  query [en] "compound events"
  > Derived results and analysis-ready inputs for the article "Heat, not soil drought, drives fire danger on both shores of the western Mediterranean: compound hot-dry events, wildfire and post-fire greening in five regions, 1981-2024" (Gana and Touaba, submitted to Natural Hazards [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Listeria monocytogenes Contamination Along the Artisanal‐to‐Market Supply Chain and Concurrent Aflatoxin Hazard in Sahelian Peanut Paste: A Comprehensive Physic](https://doi.org/10.1002/fsn3.72704) · 2026-12-15 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route REANALYSIS · crossref · `C-cde10afd169a`
  query [en] "hazard chain"
  > ABSTRACT Peanut paste is a staple food in Sahelian West Africa, yet its food safety hazards remain incompletely characterized, particularly the co‐occurrence of bacterial pathogens and mycotoxins in low water activity (a w ) matrices.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Impacts climatiques sur les systèmes maraîchers du sud de la France - Synthèse de l'enquête 2026 et proposition d'indicateurs (projet STARVEGS)](https://hal.inrae.fr/hal-05909548v1) · 2026-12-17 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · hal · `C-1600b0eadd09`
  query [fr] "risques en cascade"
  > Les résultats illustrent que les impacts sont de nature variée, affectant parfois en cascade les différentes composantes des systèmes de production.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Étude multi-proxy du système de failles actives décrochantes d'Al Idrissi, mer d'Alboran / Multi-proxy approach of the Al Idrissi active strike-slip faults syst](https://theses.hal.science/tel-05911353v1) · 2026-12-16 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · hal · `C-293162496678`
  query [fr] "multi-aléas"
  > Dans ce contexte, cette thèse s'inscrit dans le cadre du projet ANR ALBANEO qui vise à comprendre l'activité temporelle et spatiale de ces failles actives, à caractériser les mécanismes d'accumulation et de libération d'énergie élastique dans un contexte de déformation [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Adapter le littoral autrement : enjeux et leviers de gouvernance à Luzéronde (île de Noirmoutier)](https://hal.science/hal-05910041v1) · 2026-12-15 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · hal · `C-37b5f241c30b`
  query [fr] "multi-aléas"
  > Le site de Luzéronde, sur l'île de Noirmoutier (Vendée), constitue l'un des 15 sites d'étude du projet et un cas emblématique en raison de son exposition aux aléas météo-marins, de la présence d'activités agricoles et salicoles en arrière-dune, et d'usages [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Participatory Analysis of Innovative Production Strategies for Climate-Change Resilience in the Dairy Milk Value Chain in Makueni County, Kenya](https://doi.org/10.9734/ajaees/2026/v44i123065) · 2026-12-16 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-455745d6b3fc`
  query [en] "hazard chain"
  > Aim: This study assessed climate-related challenges affecting dairy production and identified adaptation strategies, technological innovations and institutional collaborations perceived to strengthen climate resilience within the dairy milk value chain in Makueni County, Kenya.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [CliSO: An Ontology for Climate Services, from Climate Data to Hazards, Impacts and Risk](http://arxiv.org/abs/2612.34453v1) · 2026-12-21 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · arxiv · `C-5e467885f5e4`
  query [en] "hazard chain"
  > This requires connecting kinds of knowledge that data portals, metadata standards and domain vocabularies keep apart: the datasets produced by chains of simulations, downscalings and statistical transformations; the variables and indices they provide; the climate phenomena and hazards that these [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Small lakes, long reaches: glacial lake change, outburst cascades and flood exposure in basins draining to Nepal, 2016–2025](https://doi.org/10.5281/zenodo.25107850) · 2026-12-11 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-5fc94165786d`
  query [en] "cascading hazards"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Next-Generation Artificial Intelligence for Global Drought from Hazard to Impact: A Systematic Review and Taxonomy of Foundation, Physics-Aware, Causal and Lang](https://doi.org/10.17605/osf.io/fuz4r) · 2026-12-16 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-714c8f22df2f`
  query [en] "hazard chain"
  > It maps these method families against ten links of the drought hazard-to-impact chain: monitoring, forecasting, propagation, flash drought, compound drought, agricultural/food, vegetation/fire and water/energy impacts, vulnerability/risk and early warning.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [From Continuous and Quantum Dynamics to Discrete Events: A Unified Mathematical Theory of Spike Generation and Social Event Cascades](https://doi.org/10.17613/5g9de-nrp79) · 2026-12-17 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-7fc6ba263f77`
  query [en] "cascading hazards"
  > Neuronal action potentials cross membrane voltage guards, mutually exciting point processes trigger cascading arrivals, monitored open quantum systems emit discrete photon or spin-flip clicks, formal cellular rewrite grammars fire guarded transitions across pending message queues, and institutional systems register discrete [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Toxicological Effects of Microplastics and Plastic-Derived Contaminants in Livestock: Feed-Chain Exposure, Biological Fate, Reproductive Toxicity, and Risk Asse](https://doi.org/10.1017/s1466252326100218) · 2026-12-14 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-953a084c8000`
  query [en] "hazard chain"
  > Microplastics (MPs) and nanoplastics (NPs), are emerging environmental hazards that pose critical yet underexplored threat to terrestrial ecosystems and livestock health.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Community-led strategies and humanitarian supply chain resilience in Ghana: a cross-sectional study](https://doi.org/10.3389/frsus.2026.2044020) · 2026-12-17 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-ef4dc0fcb5dd`
  query [en] "hazard chain"
  > Humanitarian supply chains in developing economies operate under recurrent climate-related hazards and displacement pressures, and their resilience is increasingly linked to what local communities can do before and during a crisis.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [CliSO: An Ontology for Climate Services, from Climate Data to Hazards, Impacts and Risk](https://doi.org/10.48550/arxiv.2612.34453) · 2026-12-21 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-f134950a84b8`
  query [en] "hazard chain"
  > This requires connecting kinds of knowledge that data portals, metadata standards and domain vocabularies keep apart: the datasets produced by chains of simulations, downscalings and statistical transformations; the variables and indices they provide; the climate phenomena and hazards that these [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Les travailleurs «invisibles» et la sécurité industrielle](https://doi.org/10.57071/tri404) · 2026-12-15 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-f770e32df03b`
  query [fr] "risques en cascade"
  > Elle peut se traduire par une exposition accrue aux risques, une faible capacité à signaler les dangers et une représentation insuffisante dans les statistiques d'accidents et les dispositifs institutionnels de prévention.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Subseasonal Regimes and ENSO-Related Moisture-Convergence Contrasts in Drought–Flood Abrupt Alternation over the Huang–Huai–Hai Region of China](https://doi.org/10.21203/rs.3.rs-12045684/v1) · 2026-12-22 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · europepmc · `C-fb5cd8d8c1a1`
  query [en] "compound events"
  > Using daily precipitation during 1979–2024, we identify 15 DFAA events and classify them by flood-onset month as early-summer (May-June; n = 8) or midsummer (July-August; n = 7) types.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### SCR-05-CASCADING-PROCESS-CHAIN-CLASSIFICATION
applies_to G-676a4f9f45fd · gap OPEN · TERM_ONLY 136 more in term_only.json

- [Cascading hazards, contested futures: media analysis of the 2025 Blatten disaster in the Swiss Alps](https://doi.org/10.6084/m9.figshare.c.8912824) · 2026-12-15 · lang en · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route ASSEMBLY · openalex · `C-2bddc59cbbb9`
  query [en] "cascading hazards"
  > Background The 2025 ice-rock avalanche that destroyed the Swiss Alpine village of Blatten in May 2025 represents an important example of high-altitude cascading event.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Hazcade: a curated catalogue of open data for hydroclimatic extremes and multi-hazard risk](https://doi.org/10.5281/zenodo.25413017) · 2026-12-19 · lang en · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route ASSEMBLY · openalex · `C-90d684666668`
  query [en] "cascading hazards" (+1 more)
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [A Framework for Non-Tropical Coastal Compound Events Modeling for Flood Hazard Quantification](https://doi.org/10.22541/essoar.15014243/v1) · 2026-12-17 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route ASSEMBLY · crossref+openalex · `C-bc9c1397919a`
  query [en] "compound events" (+1 more)
  > Quantification of probabilistic compound flood hazards due to interacting rainfall, tidal, streamflow, and wind forcing during tropical (TC) and non-tropical (non-TC) coastal events is critical for community resilience.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [A Public Health Assessment of Wildfire‐Related Compound Events: A Scoping Review of Epidemiological Studies](https://doi.org/10.1029/2025gh001603) · 2026-12-17 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route ASSEMBLY · crossref+europepmc · `C-c12e890337c2`
  query [en] "compound events" (+1 more)
  > Less is known of compounding hazards that occur in spatial or temporal relation to wildfires, known as wildfire‐related compound events, with prominent knowledge gaps on non‐smoke hazards such as extreme heat, flood, and adverse conditions experienced due to population displacement [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Cascading hazards, contested futures: media analysis of the 2025 Blatten disaster in the Swiss Alps](https://doi.org/10.1186/s40677-026-00426-z) · 2026-12-15 · lang en · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route ASSEMBLY · crossref+openalex · `C-d25b306c2dc8`
  query [en] "cascading hazards" (+1 more)
  > Background The 2025 ice-rock avalanche that destroyed the Swiss Alpine village of Blatten in May 2025 represents an important example of high-altitude cascading event.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Living with Uncertainty: Multi-Hazard Risk, Vulnerability, and Resilience in the Indus River Basin](https://doi.org/10.53055/icimod.1158) · 2026-12-09 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route ASSEMBLY · crossref · `C-fec8732f7423`
  query [en] "multi-hazard"
  > This chapter examines the evolving multi-hazard risk landscape of the Indus River Basin, where floods, droughts, glacial lake outburst floods, landslides, heatwaves, and coastal hazards increasingly interact and cascade across interconnected mountain, plain, and delta environments.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Data for: Heat, not soil drought, drives fire danger on both shores of the western Mediterranean: compound hot-dry events, wildfire and post-fire greening in fi](https://doi.org/10.5281/zenodo.25210916) · 2026-12-14 · lang en · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route ASSEMBLY · openalex · `C-601c83c15032`
  query [en] "compound events"
  > Derived results and analysis-ready inputs for the article "Heat, not soil drought, drives fire danger on both shores of the western Mediterranean: compound hot-dry events, wildfire and post-fire greening in five regions, 1981-2024" (Gana and Touaba, submitted to Natural Hazards [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [From Historical Records to Future Flood Extremes: Revealing Uncertainties in Multivariate Compound Flood Design Events](https://doi.org/10.22541/essoar.15013937/v1) · 2026-12-14 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route ASSEMBLY · crossref+openalex · `C-630aa75da16d`
  query [en] "compound events" (+1 more)
  > Despite advances in multivariate compound flood modeling, whether historically derived design events can reliably represent future extremes remains uncertain.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Editorial: Prevention, mitigation, and relief of compound and chained natural hazards, volume III](https://doi.org/10.3389/feart.2026.2091431) · 2026-12-17 · lang en · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route ASSEMBLY · openalex · `C-7ec6300c3207`
  query [en] "cascading hazards" (+1 more)
  > The scientific understanding of compound and chained natural hazards requires moving beyond the identification of individual hazard sources toward the characterization of their propagation, transformation, and consequences.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Assessment of post-wildfire cascading geomorphic hazards using integrated optical and SAR interferometry](https://doi.org/10.1007/s12665-026-13223-6) · 2026-12-15 · lang en · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route ASSEMBLY · crossref+openalex · `C-9c6731384677`
  query [en] "cascading hazards" (+1 more)
  > These cascading hazards are expected to be exacerbated under climate change as wildfire frequency and extreme rainfall events continue to increase.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Data for: Multiscale Dependence and Joint Risk of Compound Drought–Heat wave Events in Chongqing](https://doi.org/10.17632/69f2zxft4j) · 2026-12-10 · lang en · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route ASSEMBLY · openalex · `C-bbba339b3111`
  query [en] "compound events"
  > This dataset contains the station-level drought index series, copula parameters and joint return periods underlying the study "Multiscale Dependence and Joint Risk of Compound Drought-Heat wave Events in Chongqing", covering 35 stations (32 in Chongqing plus 3 reference stations at [TRUNCATED]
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
- [Evolution of Emergency Preparedness for Nuclear and Radiological Emergencies: Lessons For Health Physics Practice.](https://doi.org/10.1097/hp.0000000000002272) · 2026-12-10 · lang eng · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route ASSEMBLY · europepmc · `C-11970a3cfbd9`
  query [en] "compound events"
  > More recent guidance on all-hazards preparedness, mental health and psychosocial support, and armed conflict further indicates that emergency preparedness must account for compound events, psychosocial consequences, and infrastructure disruption.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Knowledge element modeling for railway safety event chains and risk transfer probability calculation based on protection layers.](https://doi.org/10.1371/journal.pone.0364254) · 2026-12-10 · lang eng · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · europepmc+openalex · `C-243e5b4b1f8d`
  query [en] "cascading hazards" (+3 more)
  > A single initiating event can bypass multiple protective barriers and generate sequentially evolved safety event chains.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Impacts climatiques sur les systèmes maraîchers du sud de la France - Synthèse de l'enquête 2026 et proposition d'indicateurs (projet STARVEGS)](https://hal.inrae.fr/hal-05909548v1) · 2026-12-17 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route ASSEMBLY · hal · `C-2f8603d57c6c`
  query [fr] "risques en cascade"
  > Les résultats illustrent que les impacts sont de nature variée, affectant parfois en cascade les différentes composantes des systèmes de production.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [The 2026 Ice–Rock Avalanche and Cascading Flood Disaster in the Bhote Koshi–Trishuli Corridor, Nepal](https://doi.org/10.64123/mijce.v3.i1.1) · 2026-12-10 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-375988a9d6d9`
  query [en] "cascading hazards"
  > On 26 August 2026, a massive ice–rock avalanche in the upper Lhende Khola watershed, central Nepal, generated a destructive cascading flood along the Bhote Koshi–Trishuli–Narayani river system.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Small lakes, long reaches: glacial lake change, outburst cascades and flood exposure in basins draining to Nepal, 2016–2025](https://doi.org/10.5281/zenodo.25107850) · 2026-12-11 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-4a85aba8769c`
  query [en] "cascading hazards"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Seaweed-Based Food Systems in the Circular Economy: Advances in Sustainable, Bioprocessing, Waste Valorization, and Digital Optimization Approaches.](https://doi.org/10.3390/foods15234350) · 2026-12-13 · lang eng · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · europepmc · `C-4cf61dde543f`
  query [en] "cascading hazards"
  > This paper takes a different approach, integrating and unifying research on sustainable seaweed cultivation, cascading biorefining, protein, and hydrocolloid food formulation, waste valorization, and the use of artificial intelligence.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Adapter le littoral autrement : enjeux et leviers de gouvernance à Luzéronde (île de Noirmoutier)](https://hal.science/hal-05910041v1) · 2026-12-15 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route ASSEMBLY · hal · `C-86ebc7addeb8`
  query [fr] "multi-aléas"
  > Le site de Luzéronde, sur l'île de Noirmoutier (Vendée), constitue l'un des 15 sites d'étude du projet et un cas emblématique en raison de son exposition aux aléas météo-marins, de la présence d'activités agricoles et salicoles en arrière-dune, et d'usages [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Random Forest Based Classification of Phase, Neutral, and Ground Faults in Multi-Grounded Four-Wire Distribution Feeders](http://arxiv.org/abs/2612.24666v1) · 2026-12-15 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · arxiv · `C-8d9dd13a274a`
  query [en] "multi-hazard"
  > This paper presents a return-path-sensitive artificial intelligence (AI) framework for fault classification in multi-grounded, three-phase four-wire medium-voltage distribution feeders.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Étude multi-proxy du système de failles actives décrochantes d'Al Idrissi, mer d'Alboran / Multi-proxy approach of the Al Idrissi active strike-slip faults syst](https://theses.hal.science/tel-05911353v1) · 2026-12-16 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route ASSEMBLY · hal · `C-9a6c94979472`
  query [fr] "multi-aléas"
  > Dans ce contexte, cette thèse s'inscrit dans le cadre du projet ANR ALBANEO qui vise à comprendre l'activité temporelle et spatiale de ces failles actives, à caractériser les mécanismes d'accumulation et de libération d'énergie élastique dans un contexte de déformation [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Les travailleurs «invisibles» et la sécurité industrielle](https://doi.org/10.57071/tri404) · 2026-12-15 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route ASSEMBLY · openalex · `C-9fc759ef5791`
  query [fr] "risques en cascade"
  > Elle peut se traduire par une exposition accrue aux risques, une faible capacité à signaler les dangers et une représentation insuffisante dans les statistiques d'accidents et les dispositifs institutionnels de prévention.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Subseasonal Regimes and ENSO-Related Moisture-Convergence Contrasts in Drought–Flood Abrupt Alternation over the Huang–Huai–Hai Region of China](https://doi.org/10.21203/rs.3.rs-12045684/v1) · 2026-12-22 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · europepmc · `C-ca3e11154de5`
  query [en] "compound events"
  > Using daily precipitation during 1979–2024, we identify 15 DFAA events and classify them by flood-onset month as early-summer (May-June; n = 8) or midsummer (July-August; n = 7) types.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Occurrence and source signatures of PFAS at a municipal wastewater treatment Plant in Sharjah, UAE: implications for environmental fate and potential exposure.](https://doi.org/10.3389/fpubh.2026.2001017) · 2026-12-18 · lang eng · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · europepmc · `C-f830055b74a5`
  query [en] "compound events"
  > Paired grab samples of influent and effluent were collected approximately weekly from September 2024 to June 2025, with four further events in August and September 2025 (41 sampling events), and 28 PFAS analytes were quantified by solid-phase extraction and ultra-performance [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### STR-01-SEQUENCE-VS-EVENT
applies_to G-0123e8edea19 · gap OPEN · TERM_ONLY 174 more in term_only.json

- [尾矿库溃坝风险识别与综合风险评估方法研究](https://doi.org/10.37155/2717-557x-0714-16) · 2026-12-10 · lang VOID · SNIPPET · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · crossref · `C-a0fbbddf30c4`
  query [zh] "溃坝"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [DAMAGE ASSESSMENT OF RC FRAME STRUCTURES UNDER MAINSHOCK-AFTERSHOCK SEISMIC SEQUENCES](https://doi.org/10.71846/15-wcee-0691) · 2026-12-11 · lang en · SNIPPET · term_set · PHRASE_IN_TITLE · gate PASS · route REANALYSIS · openalex · `C-d55c3c931681`
  query [en] "mainshock-aftershock"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [病险水库大坝安全隐患排查及除险加固技术探讨](https://doi.org/10.37155/2717-5251-0823-40) · 2026-12-10 · lang VOID · SNIPPET · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · crossref · `C-ed1b221b8715`
  query [zh] "大坝安全"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [AFTERSHOCK FRAGILITY CURVES AND TAGGING ASSESSMENTS FOR A MAINSHOCK-DAMAGED BUILDING](https://doi.org/10.71846/15-wcee-0076) · 2026-12-11 · lang en · SNIPPET · term_set · PHRASE_IN_TITLE · gate PASS · route REANALYSIS · openalex · `C-efba9e8a7754`
  query [en] "aftershock fragility" (+1 more)
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Réplicas que construyen: Administración e Ingeniería frente al riesgo sísmico en Colombia](https://doi.org/10.37572/edart_161226512) · 2026-12-16 · lang es · SNIPPET · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · crossref+openalex · `C-fd44bb8907bf`
  query [es] "réplicas" (+1 more)
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Paquete de réplica: costos de ejecución en GitHub Agentic Workflows](https://doi.org/10.5281/zenodo.25370020) · 2026-12-18 · lang es · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-0898c6b5ef11`
  query [es] "réplicas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Dynamic Response and Stability Evolution of Weak-Interlayered Slopes under Mainshock–Aftershock Sequences](https://doi.org/10.5220/0015269800005372) · 2026-12-14 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route REANALYSIS · crossref · `C-2daa4c8b4915`
  query [en] "mainshock-aftershock"
  > This study investigates the dynamic response and stability evolution of slopes containing weak interlayers under mainshock–aftershock sequences (MAS).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Réplica sobre el alcance metodológico en el estudio de dislipidemias y diabetes mellitus tipo 2 en mujeres con hipotiroidismo subclínico de Oruro, Bolivia](https://doi.org/10.37711/rpcs.2026.8.4.3) · 2026-12-18 · lang es · SNIPPET · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-328595c89489`
  query [es] "réplicas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Globalización, industrialización y mercados laborales en México, 1985–2010: Una réplica del enfoque de Zhang y Rasiah](https://doi.org/10.52906/ind..v1i10.93) · 2026-12-16 · lang es · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-46b5e74c64d3`
  query [es] "réplicas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Addenda de réplica: mostrar, no demostrar, y el zoom sobre el punto.](https://doi.org/10.5281/zenodo.25028929) · 2026-12-10 · lang es · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-4efa1cf6f5e8`
  query [es] "réplicas"
  > Se articulan aquí la convención geométricofilosófica sobre π, los decimales como radios que emergen del centro en un campode expansión sin fin, el antecedente asintótico de Arquímedes, la distinción entre ladivisibilidad infinita del nombre y la indivisibilidad del punto nombrado [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Réplica para revisión ciega: seguimiento territorial de convenios marco en Chile](https://doi.org/10.5281/zenodo.25310574) · 2026-12-17 · lang es · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-55900819b464`
  query [es] "réplicas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Cascade-Up Rupture Growth Model Controlled by Fault-Plane Instability](https://doi.org/10.22541/essoar.15013655/v1) · 2026-12-10 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · crossref · `C-62207a640a80`
  query [fr] "rupture en cascade"
  > Recent studies suggest that earthquakes originate as very tiny ruptures, growing self-similarly and stochastically through random cascade-up processes (e.g., Ide & Aochi, 2005).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Актуальные проблемы и скрытые риски при разработке деклараций безопасности гидротехнических сооружений](https://doi.org/10.55326/2227-8400-2026-4-74-79) · 2026-12-16 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · crossref · `C-675a7cf4af5e`
  query [ru] "безопасность гидротехнических сооружений"
  > Рассматриваются системные проблемы подготовки деклараций безопасности гидротехнических сооружений: неполнота исходных данных, несогласованность обследований и расчетных моделей, недостаточный учет изменения условий эксплуатации, организационные и финансовые ограничения.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [DOS VIDEOS DE 173: Derecho de réplica al artículo «Discurso y redes sociales: ¿chamanismo o pseudochamanismo?» (RECIHYS, 2024)](https://doi.org/10.5281/zenodo.25401996) · 2026-12-18 · lang es · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-7421c5fd8023`
  query [es] "réplicas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Material complementario S1: piloto FME con dígitos manuscritos (MNIST y QMNIST). Código, listas de dígitos, índices del RPF y resultados por réplica](https://doi.org/10.5281/zenodo.25040718) · 2026-12-10 · lang es · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-84e98dd7ef54`
  query [es] "réplicas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Operadores neuronales de Fourier informados por la física (PI-FNO) y modelización mediante el método de elementos finitos de contorno escalado (SBFEM) para la l](https://doi.org/10.13140/rg.2.2.29957.38887) · 2026-12-16 · lang es · SNIPPET · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-a8f3ec2b27b8`
  query [es] "seguridad de presas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Paquete de réplica de «Distribución del consumo de tokens por actividad en agentes de programación»](https://doi.org/10.5281/zenodo.25370862) · 2026-12-18 · lang es · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-c77f9037b3b7`
  query [es] "réplicas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Fragility Assessment of LRB-isolated RC Frames under Mainshock–aftershock Sequences](https://doi.org/10.3311/ppci.46204) · 2026-12-21 · lang en · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route REANALYSIS · crossref+openalex · `C-da7d4b98c6e1`
  query [en] "aftershock fragility" (+3 more)
  > This study develops a damage-state-dependent fragility framework for reinforced concrete intermediate and special moment-resisting frames equipped with lead-rubber bearings (LRBs).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Respuesta temprana de plántulas de Raphanus sativus L. a un bioestimulante: establecimiento, crecimiento vegetativo y evaluación complementaria radicular y micr](https://doi.org/10.65415/ypzbgm21) · 2026-12-13 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-061c2a83168f`
  query [es] "réplicas"
  > Se comparó un control con agua (T1) con un tratamiento a 19 mL de producto por litro de agua (T2), con tres réplicas de cuatro semillas por tratamiento.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Los orígenes de la ciencia moderna](https://doi.org/10.5281/zenodo.25160897) · 2026-12-13 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-263aa8267150`
  query [es] "réplicas"
  > Y la réplica cobró su precio: de 100 estudios psicológicos replicados con diseños de alta potencia, el 97 % original era significativo y solo el 36 % de las réplicas lo fue, con efectos de la mitad de magnitud, según [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [El derecho en la era de los humanos digitales](https://doi.org/10.70577/fj0w1w95) · 2026-12-18 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-357a1eb07ab6`
  query [es] "réplicas"
  > Esta obra analiza los fundamentos constitucionales, civiles, penales, patrimoniales y regulatorios relacionados con la identidad humana digital, considerando las implicaciones derivadas del desarrollo de avatares, réplicas digitales y sistemas de inteligencia artificial.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Evaluación exploratoria de ibuprofeno y 17α-etinilestradiol en aguas residuales de Encarnación, Paraguay](https://doi.org/10.70833/impacto6num1art916) · 2026-12-15 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-4a642c620068`
  query [es] "réplicas"
  > Se requieren métodos más sensibles y campañas temporales con réplicas.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Adopción de tecnologías digitales en el comercio al por menor en México: conectividad y uso de inteligencia artificial](https://doi.org/10.5281/zenodo.25513477) · 2026-12-21 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-4c0bbece646c`
  query [es] "réplicas"
  > Material_suplementario_S2.py reproduce de manera independiente los mismos resultados en Python (pandas, numpy, scipy, matplotlib, openpyxl), incluidas las permutaciones con semilla 2026 y veinte mil réplicas, leyendo el tabulado desde el libro; se ejecuta con ambos archivos en la misma carpeta.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Impacto potencial de un videojuego desarrollado en Unity para el aprendizaje de química en una institución educativa de Sullana, 2026](https://doi.org/10.5281/zenodo.25272086) · 2026-12-16 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-6c51d723ab91`
  query [es] "réplicas"
  > Se compararon las ganancias medias en 15 ítems sobre oxígeno, carbono y helio mediante 10 000 réplicas de Monte Carlo por escenario.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Preservación de estadísticas laborales por sexo tras imputar horas trabajadas: comparación de MICE-polr y missForest en la ENEMDU 2025](https://doi.org/10.5281/zenodo.25157802) · 2026-12-13 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-7046a804195d`
  query [es] "réplicas"
  > El estudio evalúa el error de clasificación individual y la preservación de las estadísticas laborales ponderadas por sexo en nueve condiciones de ausencia, con 267 réplicas pareadas por condición.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [CLASSIFICAÇÃO DE BARRAGENS: UMA ABORDAGEM BASEADA EM CATEGORIAS DE RISCO E DANOS POTENCIAIS ASSOCIADOS](https://doi.org/10.23900/2359-1552v15n13-25-2026) · 2026-12-10 · lang VOID · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · crossref · `C-84d480a2e094`
  query [pt] "segurança de barragens"
  > Também foram examinados dados do Sistema Nacional de Informações sobre Segurança de Barragens (SNISB), o Relatório de Segurança de Barragens da Agência Nacional de Águas e Saneamento Básico (ANA) e a sensibilidade da classificação a variações nos parâmetros.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Diseño de siRNA anti-KRAS G12D y membrana de Zingiber officinale](https://doi.org/10.29057/icbi.v14iespecial4.18452) · 2026-12-11 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-86df0c1e86d9`
  query [es] "réplicas"
  > Tres réplicas (273.0 ns) describieron una bicapa fluida estacionaria: 61.4 ± 0.5 Å² por lípido y 40.6 ± 0.8 Å de espesor.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [CONFIANZA ALGORÍTMICA Y AUTONOMÍA INDIVIDUAL: TRANSFORMACIONES DEL COMPORTAMIENTO SOCIAL ANTE LA INTELIGENCIA ARTIFICIAL GENERATIVA](https://doi.org/10.5281/zenodo.25152220) · 2026-12-13 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-afacddd38a22`
  query [es] "réplicas"
  > La información comprendió seis escenarios de interacción, tres réplicas independientes y 200 agentes por réplica, evaluados durante 81 pasos temporales.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [INGENIERÍA CIBERFÍSICA DE PLANTAS INDUSTRIALES COMPACTAS DE ULTRA-ALTA DENSIDAD (PROYECTO NEXUS-CORE Ω)](https://doi.org/10.5281/zenodo.25133981) · 2026-12-12 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-b6b7e056851d`
  query [es] "daño acumulado"
  > Parámetros críticos y umbrales de estabilidad: número de Damköhler local (𝐃𝐚ᵢᵢ), eficiencia de recuperación térmica (𝛈ᵣₑ𝒸ᵤₚ), reserva capacitiva y daño acumulado por fatiga (𝐃𝒻ₐₜ).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Inteligencia Artificial FIABLE: factor clave para la ingeniería (primera parte). Un ciclo de vida para educar IA autónoma con casos certificados, un Fichero de ](https://doi.org/10.5281/zenodo.25097222) · 2026-12-11 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-b729217de844`
  query [es] "réplicas"
  > Un estudio piloto con dígitos manuscritos (MNIST, perceptrón multicapa de partida virgen, cuatro réplicas, prueba de MNIST y 50.000 dígitos nuevos de QMNIST) muestra que el criterio propuesto certifica entre el 66 % y el 74 % de los resultados [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [GESTÃO AMBIENTAL PÚBLICA APLICADA À BARRAGEM DE MILAGRES (EIXO NORTE DO PISF): GERENCAMENTO DOS RISCOS DE INUNDAÇÃO PARA A CIDADE DE SALGUEIRO-PE](https://doi.org/10.31692/ijmpdvg.v2i2.37) · 2026-12-17 · lang pt · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-c095594f7788`
  query [pt] "segurança de barragens"
  > Assim sendo, a legislação específica estabelece a Política Nacional de Segurança de Barragens, buscando garantir, a integridade estrutural e operacional das barragens, bem como a preservação da vida, da saúde, da propriedade e do meio ambiente.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Evaluación de métodos estadísticos para la detección del efecto Uncanny Valley mediante simulación computacional](https://doi.org/10.65835/remulci.4.1.2111) · 2026-12-17 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-c0f29e5307f8`
  query [es] "réplicas"
  > Se evaluaron 480 condiciones mediante 500 réplicas por condición, con diez perfiles, tres tamaños muestrales, dos correlaciones, dos desviaciones estándar, dos estructuras de covarianza y dos escalas de respuesta.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [El universo interior](https://doi.org/10.5281/zenodo.25153762) · 2026-12-13 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-df123bf49441`
  query [es] "réplicas"
  > De 100 estudios replicados con diseños de alta potencia, el 97 % original era significativo y solo el 36 % de las réplicas lo fue, con efectos de la mitad de magnitud, según la Open Science Collaboration en Science el [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Script de análisis: competencia motriz y conductas de movimiento en preescolares de Copiapó, Chile (v1.0)](https://doi.org/10.5281/zenodo.25501156) · 2026-12-21 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-03a0a0d66e4b`
  query [es] "réplicas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [ОБ ИЕРАРХИИ ФОРШОКОВ ЗЕМЛЕТРЯСЕНИЙ](https://doi.org/10.26006/29490995_2026_18_3_13) · 2026-12-11 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · crossref · `C-120f77d1e594`
  query [ru] "последовательность землетрясений"
  > Более чем 160 землетрясений с магнитудами Mwi от 3.9 до 9.1 в разных регионах мира рассмотрены на наличие предваряющих их форшоковых последовательностей.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Riqueza y vida / Wealth and Life](https://doi.org/10.5281/zenodo.25364167) · 2026-12-17 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-1260a74550e8`
  query [es] "daño acumulado"
  > Cuando ese costo se cuenta entero —salud, tiempo, aprendizaje, descanso, vejez—, la riqueza cambia de signo en muchos lugares donde parecía crecer, y aparece su contrario acumulado: el daño producido y no registrado.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Un modelo inédito de acoplamiento entre micro-centrales de flujo continuo en túnel, almacenamiento gravitacional en galerías mineras inundadas y refrigeración d](https://doi.org/10.5281/zenodo.25165475) · 2026-12-13 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-51410023f3a1`
  query [es] "seguridad de presas"
  > Para garantizar una reserva estratégica de seguridad superior al 𝟐𝟎 % (𝟏𝟗.𝟐𝟑𝟐,𝟒 𝐆𝐖𝐡/𝐚ñ𝐨), el sistema requiere alcanzar una generación firme y gestionable de 𝟏𝟗.𝟐𝟓𝟎 𝐆𝐖𝐡/𝐚ñ𝐨.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Diseño de un programa de confiabilidad impulsada por operaciones: un enfoque de gestión de activos para la flota de carguío y transporte en minería de cobre a c](https://doi.org/10.71959/q4e5-nn68) · 2026-12-10 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-5ded1a8e769a`
  query [es] "daño acumulado"
  > El diagnóstico de la operación estudiada identificó, entre enero y julio de 2023, un gasto acumulado de US$ 2,05 millones asociado a daños de origen operacional, una línea base de 133,3 alarmas mensuales por abuso de componentes y una carga [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Diagnóstico consensuado de patologías en mampostería mediante el método Delphi modificado: causas, severidad y medidas de intervención](https://openalex.org/W7252658010) · 2026-12-10 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-7240574b9723`
  query [es] "daño acumulado"
  > Conclusiones: El panel convergió en un diagnóstico técnicamente coherente multidimensional: la grieta resulta de cuatro causas interconectadas (interacción con concreto + ausencia de juntas de dilatación + efecto sísmico acumulado + refuerzo insuficiente), constituye daño estructural local, requiere demolición parcial [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Addendum au Tome I — Dynamique de Nucléation, Verrouillage Orthogonal à π/2 et Genèse des Deux Feuillets Bibranaires](https://doi.org/10.5281/zenodo.25132917) · 2026-12-12 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-9870303bb056`
  query [fr] "rupture en cascade"
  > À partir d'un espace-temps ambiant à cinq dimensions asymptotiquement plat (R^{1,4}) initialement silencieux (θ = 0) et peuplé de fluctuations de phase abéliennes U(1) « sans volume » topologique (V_top = 0), nous formalisons la cascade causale conduisant au dédoublement [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [proto_cuneiforme: auditoría computacional de la contabilidad proto-cuneiforme](https://doi.org/10.5281/zenodo.25510442) · 2026-12-22 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-99de93a19acb`
  query [es] "réplicas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Ballena y obsesión / Whale and Obsession](https://doi.org/10.5281/zenodo.25340421) · 2026-12-17 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-c26953638daa`
  query [es] "seguridad de presas"
  > El presente persigue cada día metas únicas en empresas, pantallas y causas, y difiere la pregunta por quién puede decir basta antes del naufragio.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [When aftershock history changes the case for a single decay curve](https://doi.org/10.5281/zenodo.25307347) · 2026-12-16 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-de9428697b16`
  query [en] "mainshock-aftershock"
  > Models were fitted on the first week and scored from day 7 to day 30 within 50 km of the mainshock.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### STR-02-BASIN-CASCADE-AGGREGATION
applies_to G-d8454b450e03 · gap OPEN · TERM_ONLY 222 more in term_only.json

- [WAVE-STRUCTURE-SOIL INTERACTION DURING EARTHQUAKE TSUNAMI MULTI-HAZARDS](https://doi.org/10.9753/icce.v39.structures.71) · 2026-12-21 · lang en · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route WATCH · openalex · `C-29f35afbca95`
  query [en] "multi-hazard"
  > Soil model computes the soil horizontal displacements as well as the soil mean effective stresses during multi-hazards as the inputs for the structure model through the PyLiq1 materials.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [尾矿库溃坝风险识别与综合风险评估方法研究](https://doi.org/10.37155/2717-557x-0714-16) · 2026-12-10 · lang VOID · SNIPPET · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · crossref · `C-351c5f88b105`
  query [zh] "溃坝"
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
- [病险水库大坝安全隐患排查及除险加固技术探讨](https://doi.org/10.37155/2717-5251-0823-40) · 2026-12-10 · lang VOID · SNIPPET · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · crossref · `C-b046db10dac4`
  query [zh] "大坝安全"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Psychosocial Risk Factors and Multi-Hazard Resilience: Computational Model, Simulation Data and Reproducibility Materials](https://doi.org/10.17632/bj6rd5v9bf) · 2026-12-09 · lang en · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route WATCH · openalex · `C-fd0184894961`
  query [en] "multi-hazard"
  > This repository contains the computational models, synthetic datasets, simulation scripts, and reproducibility materials supporting the study entitled “Integrating Psychosocial Risk Factors into Multi-Hazard Resilience Assessment: A Bayesian Framework for Human Reliability in Complex Sociotechnical Systems.” The study proposes a dynamic [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Актуальные проблемы и скрытые риски при разработке деклараций безопасности гидротехнических сооружений](https://doi.org/10.55326/2227-8400-2026-4-74-79) · 2026-12-16 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · crossref · `C-08b48c98a180`
  query [ru] "безопасность гидротехнических сооружений"
  > Рассматриваются системные проблемы подготовки деклараций безопасности гидротехнических сооружений: неполнота исходных данных, несогласованность обследований и расчетных моделей, недостаточный учет изменения условий эксплуатации, организационные и финансовые ограничения.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Cascade-Up Rupture Growth Model Controlled by Fault-Plane Instability](https://doi.org/10.22541/essoar.15013655/v1) · 2026-12-10 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · crossref · `C-7b24db1c3f8b`
  query [fr] "rupture en cascade"
  > Recent studies suggest that earthquakes originate as very tiny ruptures, growing self-similarly and stochastically through random cascade-up processes (e.g., Ide & Aochi, 2005).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Operadores neuronales de Fourier informados por la física (PI-FNO) y modelización mediante el método de elementos finitos de contorno escalado (SBFEM) para la l](https://doi.org/10.13140/rg.2.2.29957.38887) · 2026-12-16 · lang es · SNIPPET · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · openalex · `C-8af5caf051cc`
  query [es] "seguridad de presas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Listeria monocytogenes Contamination Along the Artisanal‐to‐Market Supply Chain and Concurrent Aflatoxin Hazard in Sahelian Peanut Paste: A Comprehensive Physic](https://doi.org/10.1002/fsn3.72704) · 2026-12-15 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route WATCH · crossref · `C-b9a9a27c8314`
  query [en] "hazard chain"
  > ABSTRACT Peanut paste is a staple food in Sahelian West Africa, yet its food safety hazards remain incompletely characterized, particularly the co‐occurrence of bacterial pathogens and mycotoxins in low water activity (a w ) matrices.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [GESTÃO AMBIENTAL PÚBLICA APLICADA À BARRAGEM DE MILAGRES (EIXO NORTE DO PISF): GERENCAMENTO DOS RISCOS DE INUNDAÇÃO PARA A CIDADE DE SALGUEIRO-PE](https://doi.org/10.31692/ijmpdvg.v2i2.37) · 2026-12-17 · lang pt · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · openalex · `C-727a37f64c6c`
  query [pt] "segurança de barragens"
  > Assim sendo, a legislação específica estabelece a Política Nacional de Segurança de Barragens, buscando garantir, a integridade estrutural e operacional das barragens, bem como a preservação da vida, da saúde, da propriedade e do meio ambiente.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [CLASSIFICAÇÃO DE BARRAGENS: UMA ABORDAGEM BASEADA EM CATEGORIAS DE RISCO E DANOS POTENCIAIS ASSOCIADOS](https://doi.org/10.23900/2359-1552v15n13-25-2026) · 2026-12-10 · lang VOID · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · crossref · `C-740cd2263e74`
  query [pt] "segurança de barragens"
  > Também foram examinados dados do Sistema Nacional de Informações sobre Segurança de Barragens (SNISB), o Relatório de Segurança de Barragens da Agência Nacional de Águas e Saneamento Básico (ANA) e a sensibilidade da classificação a variações nos parâmetros.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Adapter le littoral autrement : enjeux et leviers de gouvernance à Luzéronde (île de Noirmoutier)](https://hal.science/hal-05910041v1) · 2026-12-15 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · hal · `C-0c35cd336341`
  query [fr] "multi-aléas"
  > Le site de Luzéronde, sur l'île de Noirmoutier (Vendée), constitue l'un des 15 sites d'étude du projet et un cas emblématique en raison de son exposition aux aléas météo-marins, de la présence d'activités agricoles et salicoles en arrière-dune, et d'usages [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Breathing someone else's war: armed conflict as a transboundary cardiovascular exposure.](https://doi.org/10.1016/j.cpcardiol.2026.103531) · 2026-12-12 · lang eng · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · europepmc · `C-2626498168f5`
  query [en] "compound events"
  > Armed conflicts release complex mixtures of pollutants, including fine particulate matter (PM2.5), nitrogen oxides, sulfur dioxide, carbon monoxide, volatile organic compounds, heavy metals, asbestos, and micro- and nanoplastics.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Étude multi-proxy du système de failles actives décrochantes d'Al Idrissi, mer d'Alboran / Multi-proxy approach of the Al Idrissi active strike-slip faults syst](https://theses.hal.science/tel-05911353v1) · 2026-12-16 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · hal · `C-26538322aff0`
  query [fr] "multi-aléas"
  > Dans ce contexte, cette thèse s'inscrit dans le cadre du projet ANR ALBANEO qui vise à comprendre l'activité temporelle et spatiale de ces failles actives, à caractériser les mécanismes d'accumulation et de libération d'énergie élastique dans un contexte de déformation [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Ballena y obsesión / Whale and Obsession](https://doi.org/10.5281/zenodo.25340421) · 2026-12-17 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · openalex · `C-2c9cc4c2657a`
  query [es] "seguridad de presas"
  > El presente persigue cada día metas únicas en empresas, pantallas y causas, y difiere la pregunta por quién puede decir basta antes del naufragio.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Les travailleurs «invisibles» et la sécurité industrielle](https://doi.org/10.57071/tri404) · 2026-12-15 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · openalex · `C-498aaa12903d`
  query [fr] "risques en cascade"
  > Elle peut se traduire par une exposition accrue aux risques, une faible capacité à signaler les dangers et une représentation insuffisante dans les statistiques d'accidents et les dispositifs institutionnels de prévention.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [From Continuous and Quantum Dynamics to Discrete Events: A Unified Mathematical Theory of Spike Generation and Social Event Cascades](https://doi.org/10.17613/5g9de-nrp79) · 2026-12-17 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-7a9cfdd1cf86`
  query [en] "cascading hazards"
  > Neuronal action potentials cross membrane voltage guards, mutually exciting point processes trigger cascading arrivals, monitored open quantum systems emit discrete photon or spin-flip clicks, formal cellular rewrite grammars fire guarded transitions across pending message queues, and institutional systems register discrete [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Un modelo inédito de acoplamiento entre micro-centrales de flujo continuo en túnel, almacenamiento gravitacional en galerías mineras inundadas y refrigeración d](https://doi.org/10.5281/zenodo.25165475) · 2026-12-13 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · openalex · `C-b251eeaee50f`
  query [es] "seguridad de presas"
  > Para garantizar una reserva estratégica de seguridad superior al 𝟐𝟎 % (𝟏𝟗.𝟐𝟑𝟐,𝟒 𝐆𝐖𝐡/𝐚ñ𝐨), el sistema requiere alcanzar una generación firme y gestionable de 𝟏𝟗.𝟐𝟓𝟎 𝐆𝐖𝐡/𝐚ñ𝐨.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Sound Follows Contact: Streaming Audio-Visual Generation with Contact-Aware State Grounding](http://arxiv.org/abs/2612.36346v1) · 2026-12-22 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · arxiv · `C-b74e964886d6`
  query [en] "compound events"
  > Streaming audio-visual generation requires sound events to align with their corresponding visual causes.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Impacts climatiques sur les systèmes maraîchers du sud de la France - Synthèse de l'enquête 2026 et proposition d'indicateurs (projet STARVEGS)](https://hal.inrae.fr/hal-05909548v1) · 2026-12-17 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · hal · `C-da5c6ebb4487`
  query [fr] "risques en cascade"
  > Les résultats illustrent que les impacts sont de nature variée, affectant parfois en cascade les différentes composantes des systèmes de production.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [DriveVerse: Agentic Driving World Modeling for Generation, Simulation and Evaluation](http://arxiv.org/abs/2612.17071v2) · 2026-12-10 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · arxiv · `C-e1114dd2771d`
  query [en] "compound events"
  > However, traffic events and participant behavior remain encoded in externally supplied layouts and trajectories rather than generated autonomously as the world evolves.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Knowledge element modeling for railway safety event chains and risk transfer probability calculation based on protection layers.](https://doi.org/10.1371/journal.pone.0364254) · 2026-12-10 · lang eng · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · europepmc+openalex · `C-ee8125dd3955`
  query [en] "cascading hazards" (+3 more)
  > A single initiating event can bypass multiple protective barriers and generate sequentially evolved safety event chains.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Post-Conflict Technology Residues (PCTR): A Neutral, EO-Detectable Multi-Hazard Class for GeoAI and Post-SDG Governance (Geo-Resilience Compass & Map of Persist](https://doi.org/10.5281/zenodo.25180306) · 2026-12-10 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-f204bac80da0`
  query [en] "cascading hazards" (+1 more)
  > Keynote presentation delivered at the 11th International Conference on Geoinformation Technologies for Natural Hazards & Disaster Management (GiT4NHDM 2026, ISPRS) in Shaoxing, China (December 10–11, 2026).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Addendum au Tome I — Dynamique de Nucléation, Verrouillage Orthogonal à π/2 et Genèse des Deux Feuillets Bibranaires](https://doi.org/10.5281/zenodo.25132917) · 2026-12-12 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · openalex · `C-f7913316e8c2`
  query [fr] "rupture en cascade"
  > À partir d'un espace-temps ambiant à cinq dimensions asymptotiquement plat (R^{1,4}) initialement silencieux (θ = 0) et peuplé de fluctuations de phase abéliennes U(1) « sans volume » topologique (V_top = 0), nous formalisons la cascade causale conduisant au dédoublement [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### STR-03-DUAL-FUNCTION-STRUCTURES
applies_to G-24b76f98f703 · gap OPEN · TERM_ONLY 32 more in term_only.json

- [A Dual-loop Agentic Framework for Automated Generation of Industrial FBD Programs](http://arxiv.org/abs/2612.34216v1) · 2026-12-21 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY,REANALYSIS · arxiv · `C-01dc627568a3`
  query [en] "dual-use structures"
  > Large language models (LLMs) are increasingly applied to programmable logic controller (PLC) programming, yet existing work focuses almost exclusively on textual Structured Text (ST).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [DAM Soliton Mass Scaling, the J(42, 2) Five-Orbit Manifold, and Borromean Baryon Architecture](https://doi.org/10.5281/zenodo.25202430) · 2026-12-14 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY,REANALYSIS · openalex · `C-19f8b33320a1`
  query [en] "bridge-dam"
  > On the baryon architecture side, the manuscript verifies the exact threefold Borromean divisibility of the composite proton node count constructed from forty-three toroidal units plus six nineteen-node hexagonal crossing bridges, along with the symmetry-breaking shift introduced by a single nineteen-node [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Numerical Analysis of Local Scouring at Bridge Piers Induced by Surge Waves](https://doi.org/10.1061/jwped5.wweng-2450) · 2026-12-17 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY,REANALYSIS · openalex · `C-3bc4e840a693`
  query [en] "bridge-dam"
  > Local scouring around bridge piers poses a serious risk to foundation integrity and can increase the overturning hydrodynamic loads acting on the bridge.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [A Theory of Value II: The Dual-Reference, Dual-Layer Structure of Value](https://doi.org/10.5281/zenodo.25050206) · 2026-12-10 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY,REANALYSIS · openalex · `C-59236d13a236`
  query [en] "dual-use structures"
  > The water-retrieval case provides demonstration values for the four cells and uses record activation to show how an active response disposition can alter the combined response disposition on a passive basis, thereby changing the actual target values for both C [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Haldane Lifeforms 2.0: An Integrated Offline Desktop Workstation for Reproducible Codon-Aware Phylogenetics, Molecular Construct Design, and Capillary Trace Ver](https://doi.org/10.64898/2026.12.10.772940) · 2026-12-16 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY,REANALYSIS · europepmc+openalex · `C-8ef5d651c71f`
  query [en] "bridge-dam" (+1 more)
  > Executing these consecutive stages across disconnected command-line binaries and standalone plasmid viewers discards intermediate provenance metadata and frequently introduces genetic-code mismatches, origin-spanning coordinate shifts, unflagged Dam/Dcm methylation blocks, inflated 5’-tailed primer melting temperatures, or cross-reactive Type IIS overhangs.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Comparative Assessment of Habitat Characteristics and Suitability for the White-bellied Heron (Ardea insignis) at Two Sites along the Punatsangchhu River, Bhuta](https://doi.org/10.17102/bjrd.rub.15.2.005) · 2026-12-14 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY,REANALYSIS · openalex · `C-d54d638dfd58`
  query [en] "bridge-dam"
  > Fish counts were lowest near dams, roads and bridges.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Support Vector Machine Screening for Dual Adenosine A2A Receptor Antagonists and Monoamine Oxidase B Inhibitors.](https://doi.org/10.7759/cureus.119910) · 2026-12-22 · lang eng · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY,REANALYSIS · europepmc · `C-f1f538931923`
  query [en] "dual-use structures"
  > These findings describe a historical screening approach but do not establish prospective accuracy or useful dual pharmacology.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### STR-05-RETROFIT-BASELINE
applies_to G-1bf5856f0cfe · gap OPEN · TERM_ONLY 9 more in term_only.json

- [Adaptive Reuse of Existing Office Buildings into Vertical Performing Arts Clusters Under Spatial Inertia: Spatial Typology, Topological Analysis, and a Multi-Ca](https://doi.org/10.3390/buildings16244982) · 2026-12-14 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route LOOKUP · openalex · `C-2d26906f5b00`
  query [en] "retrofit compliance"
  > 1 Department Store Hall C, 11 venues) and Model III (a proposed retrofit scenario for the same Asia Mansion floor plate).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [FireApproved.com — US Wildfire Law Registry (51 States + 135 Local Jurisdictions)](https://doi.org/10.5281/zenodo.25397711) · 2026-12-18 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route LOOKUP · openalex · `C-475976e20841`
  query [en] "retrofit compliance"
  > construction-applications.{csv,jsonl} (101 rows, +8): adopted WUI building codes and typed local remodel/reroof/sale retrofit triggers.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Okul binalarının güçlendirme öncesi ve sonrasında bazı dinamik parametrelerinin çevresel titreşim kayıtları ile hesaplanması](https://doi.org/10.67975/iste.lee.2022.y311535) · 2026-12-09 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · crossref · `C-d5c88423ae35`
  query [tr] "deprem güçlendirme oranı"
  > Yapıların dinamik yükler (deprem, rüzgâr, trafik yükü vb.) etkisindeki davranışları ve dinamik özelliklerinin belirlenmesi için Yapı Sağlığı İzleme (YSİ) sistemleri son yıllarda yaygın olarak kullanılmaya başlanmıştır.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Seismic risk assessment of typical Sicilian highway overpasses](https://doi.org/10.1016/j.soildyn.2026.110856) · 2026-12-11 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route LOOKUP · openalex · `C-ee165778e194`
  query [en] "seismic retrofit rate"
  > Hence, a retrofit strategy was assessed comprising: transverse seismic restrainers at abutments, shock transmitter devices at the free half-joint and strengthening of abutment columns and transverse beams using fiber reinforced polymer strips.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### SUB-02-DEPOSITION-DEPTH
applies_to G-051390b91902 · gap OPEN · TERM_ONLY 66 more in term_only.json

- [Barton to New Holland Flood Alleviation Scheme; Geoarchaeological and Archaeological Monitoring of Phase II Ground Investigation Works Report](https://doi.org/10.5284/1147831) · 2026-12-09 · lang en · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-601b4fcec406`
  query [en] "made ground"
  > The sequences were capped by modern made ground and/or topsoil.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Evaluation at Land West of Ripon Road, Killinghall](https://doi.org/10.5284/1147901) · 2026-12-10 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-31d48b08878c`
  query [en] "historic fill"
  > All work was undertaken in accordance with accepted professional standards and guidelines (Historic England 2008; CIfA 2023), in accordance with the ASWYAS site recording manual (ASWYAS 2020) and in compliance with the WSI (Appendix 1).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Trial Trench at RAF Croughton Main Gate](https://doi.org/10.5284/1147900) · 2026-12-10 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-bf92d81eea17`
  query [en] "historic fill"
  > All work was undertaken in accordance with accepted professional standards and guidelines (Historic England 2008; CIfA 2023), in accordance with the ASWYAS Site recording manual (ASWYAS 2020) and in compliance with the WSI (Appendix 1).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Open Area Excavation at Land South of Hacking Lane, South Elmsall, Wakefield](https://doi.org/10.5284/1147833) · 2026-12-09 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-c3ef1f340fed`
  query [en] "historic fill"
  > All work was undertaken in accordance with accepted professional standards and guidelines (Historic England 2008; CIfA 2023), in accordance with the ASWYAS site recording manual (ASWYAS 2020) and in compliance with the WSI.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Evaluation at Plot E4, South of Field Lane, South Elmsall, Wakefield](https://doi.org/10.5284/1147832) · 2026-12-09 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-e86e7b64fd9a`
  query [en] "historic fill"
  > All work was undertaken in accordance with accepted professional standards and guidelines (Historic England 2008; CIfA 2023), in accordance with the ASWYAS site recording manual (ASWYAS 2020) and in compliance with the WSI.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### SUB-03-PAVEMENT-AS-CRUST
applies_to G-b3eb0e121a41 · gap OPEN · TERM_ONLY 80 more in term_only.json

- [Variación del coeficiente de permeabilidad en consolidación unidimensional con medición de presión de poros Variation of the permeability coefficient in a one-d](https://doi.org/10.15381/iigeo.v29i57.31266) · 2026-12-21 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route ASSEMBLY · crossref · `C-28f1d318b21c`
  query [es] "presión de poros"
  > Posteriormente, se realizaron ensayos de consolidación unidimensional conforme a normativa ASTM, incorporando mediciones de presión de poros y aplicando un procedimiento de corrección de la curva de campo mediante el método de sobrecarga cero.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [液状化被災地域における路上リスクの可視化](https://www.jstage.jst.go.jp/article/udrr/13/0/13_7/_article/-char/ja/) · 2026-12-12 · lang ja · SNIPPET · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route ASSEMBLY · jstage · `C-51e901952588`
  query [ja] "液状化"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Cyclic Response and Liquefaction Behavior of Koel River Sand](https://doi.org/10.21203/rs.3.rs-11731015/v1) · 2026-12-11 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route ASSEMBLY · crossref+europepmc · `C-68f0db1ba449`
  query [en] "liquefaction" (+2 more)
  > The cycle strength, excess pore water pressure development and other dynamic features were inspected and liquefaction potential of Koel River sand and Koel River sand mixed with Biochar were investigated.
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
- [Obras Portuárias: Aspectos Geotécnicos no Projeto, na Construção e na Reabilitação de Estruturas de Acostagem](https://doi.org/10.37885/260922869) · 2026-12-15 · lang pt · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route ASSEMBLY · openalex · `C-2b030ca16a1b`
  query [pt] "liquefação do solo"
  > Constatou-se, ainda, a relevância do melhoramento de solos moles e de aterros de dragagem para a estabilidade das obras, bem como a vulnerabilidade de estruturas portuárias a fenômenos sísmicos, como a liquefação de solos e aterros calcários, além dos desafios [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Nonlinear Seismic Soil–Pile Interaction in Liquefiable Ground: An Effective-Stress and Curvature-Based Framework](https://doi.org/10.5281/zenodo.25448160) · 2026-12-20 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-57437ce8b3b9`
  query [en] "excess pore pressure"
  > The seismic response of pile foundations in saturated, potentially liquefiable ground is governed by interacting mechanisms: nonlinear deformation of the soilskeleton, generation and redistribution of excess pore-water pressure, earthquake induced inertial demand, and permanent ground displacement.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Arquitectura Multimetamaterial Autopoiética Transatlántica (AMAT): Síntesis Hidrodinámica, Secuestro Mineral Estructural y Nodos Geoestratégicos Multifunción en](https://doi.org/10.5281/zenodo.25166687) · 2026-12-13 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route ASSEMBLY · openalex · `C-8d5c224984ca`
  query [es] "presión de poros"
  > Bloqueo Mecánico por Presión Hidrodinámica: Cuando el oleaje o el peso de un convoy incide sobre la superficie, la geometría auxética contrae transversalmente sus poros internos, expulsando agua a través de microválvulas piezoeléctricas.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Suelo y clima / Soil and Climate](https://doi.org/10.5281/zenodo.25417587) · 2026-12-19 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route ASSEMBLY · openalex · `C-9b9054108adc`
  query [es] "presión de poros"
  > La arcilla viaja suspendida y se deposita donde el flujo pierde fuerza, sellando poros y reteniendo nutrientes.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Comparación de Metodología para Caracterización de Porosidad en un Acople Al-Si de Suspensión Automotriz mediante Redes Neuronales y Micro-Tomografía de Rayos X](https://doi.org/10.70567/mc.v43.ocsid8958) · 2026-12-20 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route ASSEMBLY · openalex · `C-ad89afe6ed16`
  query [es] "presión de poros"
  > La porosidad en piezas de aluminio-silicio (Al-Si) fundidas por inyección a presión constituye una causa determinante de falla de estanqueidad en componentes críticos del sistema de suspensión de vehículos pesados.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### SUB-04-CAPPING-PRESSURE-REDIRECT
applies_to G-ec4486dc84b7 · gap OPEN · TERM_ONLY 180 more in term_only.json

- [液状化被災地域における路上リスクの可視化](https://www.jstage.jst.go.jp/article/udrr/13/0/13_7/_article/-char/ja/) · 2026-12-12 · lang ja · SNIPPET · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · jstage · `C-2c0e23da6040`
  query [ja] "液状化"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Réplicas que construyen: Administración e Ingeniería frente al riesgo sísmico en Colombia](https://doi.org/10.37572/edart_161226512) · 2026-12-16 · lang es · SNIPPET · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · crossref+openalex · `C-984f4df1130f`
  query [es] "réplicas" (+1 more)
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Variación del coeficiente de permeabilidad en consolidación unidimensional con medición de presión de poros Variation of the permeability coefficient in a one-d](https://doi.org/10.15381/iigeo.v29i57.31266) · 2026-12-21 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · crossref · `C-a6d854d72b65`
  query [es] "presión de poros"
  > Posteriormente, se realizaron ensayos de consolidación unidimensional conforme a normativa ASTM, incorporando mediciones de presión de poros y aplicando un procedimiento de corrección de la curva de campo mediante el método de sobrecarga cero.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Material complementario S1: piloto FME con dígitos manuscritos (MNIST y QMNIST). Código, listas de dígitos, índices del RPF y resultados por réplica](https://doi.org/10.5281/zenodo.25040718) · 2026-12-10 · lang es · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-1bf5102cd0e9`
  query [es] "réplicas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Réplica sobre el alcance metodológico en el estudio de dislipidemias y diabetes mellitus tipo 2 en mujeres con hipotiroidismo subclínico de Oruro, Bolivia](https://doi.org/10.37711/rpcs.2026.8.4.3) · 2026-12-18 · lang es · SNIPPET · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-50b7fb6943f6`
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
- [Addenda de réplica: mostrar, no demostrar, y el zoom sobre el punto.](https://doi.org/10.5281/zenodo.25028929) · 2026-12-10 · lang es · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-9e0c2ed7fc1a`
  query [es] "réplicas"
  > Se articulan aquí la convención geométricofilosófica sobre π, los decimales como radios que emergen del centro en un campode expansión sin fin, el antecedente asintótico de Arquímedes, la distinción entre ladivisibilidad infinita del nombre y la indivisibilidad del punto nombrado [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Paquete de réplica de «Distribución del consumo de tokens por actividad en agentes de programación»](https://doi.org/10.5281/zenodo.25370862) · 2026-12-18 · lang es · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-b2557c4d643a`
  query [es] "réplicas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Evaluación exploratoria de ibuprofeno y 17α-etinilestradiol en aguas residuales de Encarnación, Paraguay](https://doi.org/10.70833/impacto6num1art916) · 2026-12-15 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-1103d438aee3`
  query [es] "réplicas"
  > Se requieren métodos más sensibles y campañas temporales con réplicas.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [El derecho en la era de los humanos digitales](https://doi.org/10.70577/fj0w1w95) · 2026-12-18 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-14088446c30a`
  query [es] "réplicas"
  > Esta obra analiza los fundamentos constitucionales, civiles, penales, patrimoniales y regulatorios relacionados con la identidad humana digital, considerando las implicaciones derivadas del desarrollo de avatares, réplicas digitales y sistemas de inteligencia artificial.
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
- [CONFIANZA ALGORÍTMICA Y AUTONOMÍA INDIVIDUAL: TRANSFORMACIONES DEL COMPORTAMIENTO SOCIAL ANTE LA INTELIGENCIA ARTIFICIAL GENERATIVA](https://doi.org/10.5281/zenodo.25152220) · 2026-12-13 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-57314fea99c2`
  query [es] "réplicas"
  > La información comprendió seis escenarios de interacción, tres réplicas independientes y 200 agentes por réplica, evaluados durante 81 pasos temporales.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [INGENIERÍA CIBERFÍSICA DE PLANTAS INDUSTRIALES COMPACTAS DE ULTRA-ALTA DENSIDAD (PROYECTO NEXUS-CORE Ω)](https://doi.org/10.5281/zenodo.25133981) · 2026-12-12 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-673dabb3cb58`
  query [es] "daño acumulado"
  > Parámetros críticos y umbrales de estabilidad: número de Damköhler local (𝐃𝐚ᵢᵢ), eficiencia de recuperación térmica (𝛈ᵣₑ𝒸ᵤₚ), reserva capacitiva y daño acumulado por fatiga (𝐃𝒻ₐₜ).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Los orígenes de la ciencia moderna](https://doi.org/10.5281/zenodo.25160897) · 2026-12-13 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-6f77edcd84df`
  query [es] "réplicas"
  > Y la réplica cobró su precio: de 100 estudios psicológicos replicados con diseños de alta potencia, el 97 % original era significativo y solo el 36 % de las réplicas lo fue, con efectos de la mitad de magnitud, según [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Inteligencia Artificial FIABLE: factor clave para la ingeniería (primera parte). Un ciclo de vida para educar IA autónoma con casos certificados, un Fichero de ](https://doi.org/10.5281/zenodo.25097222) · 2026-12-11 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-701b4fe2db9a`
  query [es] "réplicas"
  > Un estudio piloto con dígitos manuscritos (MNIST, perceptrón multicapa de partida virgen, cuatro réplicas, prueba de MNIST y 50.000 dígitos nuevos de QMNIST) muestra que el criterio propuesto certifica entre el 66 % y el 74 % de los resultados [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Preservación de estadísticas laborales por sexo tras imputar horas trabajadas: comparación de MICE-polr y missForest en la ENEMDU 2025](https://doi.org/10.5281/zenodo.25157802) · 2026-12-13 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-a5e2606c89e8`
  query [es] "réplicas"
  > El estudio evalúa el error de clasificación individual y la preservación de las estadísticas laborales ponderadas por sexo en nueve condiciones de ausencia, con 267 réplicas pareadas por condición.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Diseño de siRNA anti-KRAS G12D y membrana de Zingiber officinale](https://doi.org/10.29057/icbi.v14iespecial4.18452) · 2026-12-11 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-bcc27966f786`
  query [es] "réplicas"
  > Tres réplicas (273.0 ns) describieron una bicapa fluida estacionaria: 61.4 ± 0.5 Å² por lípido y 40.6 ± 0.8 Å de espesor.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Respuesta temprana de plántulas de Raphanus sativus L. a un bioestimulante: establecimiento, crecimiento vegetativo y evaluación complementaria radicular y micr](https://doi.org/10.65415/ypzbgm21) · 2026-12-13 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-d779c8153f76`
  query [es] "réplicas"
  > Se comparó un control con agua (T1) con un tratamiento a 19 mL de producto por litro de agua (T2), con tres réplicas de cuatro semillas por tratamiento.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Impacto potencial de un videojuego desarrollado en Unity para el aprendizaje de química en una institución educativa de Sullana, 2026](https://doi.org/10.5281/zenodo.25272086) · 2026-12-16 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-e0ad49e27489`
  query [es] "réplicas"
  > Se compararon las ganancias medias en 15 ítems sobre oxígeno, carbono y helio mediante 10 000 réplicas de Monte Carlo por escenario.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [El universo interior](https://doi.org/10.5281/zenodo.25153762) · 2026-12-13 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-fa8a3cf794e5`
  query [es] "réplicas"
  > De 100 estudios replicados con diseños de alta potencia, el 97 % original era significativo y solo el 36 % de las réplicas lo fue, con efectos de la mitad de magnitud, según la Open Science Collaboration en Science el [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Diagnóstico consensuado de patologías en mampostería mediante el método Delphi modificado: causas, severidad y medidas de intervención](https://openalex.org/W7252658010) · 2026-12-10 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-257c44422ef1`
  query [es] "daño acumulado"
  > Conclusiones: El panel convergió en un diagnóstico técnicamente coherente multidimensional: la grieta resulta de cuatro causas interconectadas (interacción con concreto + ausencia de juntas de dilatación + efecto sísmico acumulado + refuerzo insuficiente), constituye daño estructural local, requiere demolición parcial [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [proto_cuneiforme: auditoría computacional de la contabilidad proto-cuneiforme](https://doi.org/10.5281/zenodo.25510442) · 2026-12-22 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-2b91de60ff19`
  query [es] "réplicas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Diseño de un programa de confiabilidad impulsada por operaciones: un enfoque de gestión de activos para la flota de carguío y transporte en minería de cobre a c](https://doi.org/10.71959/q4e5-nn68) · 2026-12-10 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-309590d2ab8d`
  query [es] "daño acumulado"
  > El diagnóstico de la operación estudiada identificó, entre enero y julio de 2023, un gasto acumulado de US$ 2,05 millones asociado a daños de origen operacional, una línea base de 133,3 alarmas mensuales por abuso de componentes y una carga [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Comparación de Metodología para Caracterización de Porosidad en un Acople Al-Si de Suspensión Automotriz mediante Redes Neuronales y Micro-Tomografía de Rayos X](https://doi.org/10.70567/mc.v43.ocsid8958) · 2026-12-20 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-5635ba8d7771`
  query [es] "presión de poros"
  > La porosidad en piezas de aluminio-silicio (Al-Si) fundidas por inyección a presión constituye una causa determinante de falla de estanqueidad en componentes críticos del sistema de suspensión de vehículos pesados.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Riqueza y vida / Wealth and Life](https://doi.org/10.5281/zenodo.25364167) · 2026-12-17 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-68370a20a22b`
  query [es] "daño acumulado"
  > Cuando ese costo se cuenta entero —salud, tiempo, aprendizaje, descanso, vejez—, la riqueza cambia de signo en muchos lugares donde parecía crecer, y aparece su contrario acumulado: el daño producido y no registrado.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Obras Portuárias: Aspectos Geotécnicos no Projeto, na Construção e na Reabilitação de Estruturas de Acostagem](https://doi.org/10.37885/260922869) · 2026-12-15 · lang pt · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-8a36dca95e11`
  query [pt] "liquefação do solo"
  > Constatou-se, ainda, a relevância do melhoramento de solos moles e de aterros de dragagem para a estabilidade das obras, bem como a vulnerabilidade de estruturas portuárias a fenômenos sísmicos, como a liquefação de solos e aterros calcários, além dos desafios [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [ОБ ИЕРАРХИИ ФОРШОКОВ ЗЕМЛЕТРЯСЕНИЙ](https://doi.org/10.26006/29490995_2026_18_3_13) · 2026-12-11 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · crossref · `C-9bbcdf99d2f7`
  query [ru] "последовательность землетрясений"
  > Более чем 160 землетрясений с магнитудами Mwi от 3.9 до 9.1 в разных регионах мира рассмотрены на наличие предваряющих их форшоковых последовательностей.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Suelo y clima / Soil and Climate](https://doi.org/10.5281/zenodo.25417587) · 2026-12-19 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-ad4bb330be4e`
  query [es] "presión de poros"
  > La arcilla viaja suspendida y se deposita donde el flujo pierde fuerza, sellando poros y reteniendo nutrientes.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Arquitectura Multimetamaterial Autopoiética Transatlántica (AMAT): Síntesis Hidrodinámica, Secuestro Mineral Estructural y Nodos Geoestratégicos Multifunción en](https://doi.org/10.5281/zenodo.25166687) · 2026-12-13 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-b854c2c450d4`
  query [es] "presión de poros"
  > Bloqueo Mecánico por Presión Hidrodinámica: Cuando el oleaje o el peso de un convoy incide sobre la superficie, la geometría auxética contrae transversalmente sus poros internos, expulsando agua a través de microválvulas piezoeléctricas.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Script de análisis: competencia motriz y conductas de movimiento en preescolares de Copiapó, Chile (v1.0)](https://doi.org/10.5281/zenodo.25501156) · 2026-12-21 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-bcfc67cd0a92`
  query [es] "réplicas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### SUB-05-AQUIFER-BREACH-COUPLING
applies_to G-018fda746a74 · gap OPEN · TERM_ONLY 1 more in term_only.json

- [Cross-Layer BTEX Migration Through a Decommissioned Well: Scenario-Based Health Risk Assessment and a Tiered Management Framework for Groundwater Protection in ](https://doi.org/10.3390/toxics14121104) · 2026-12-11 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-e9adcf86b381`
  query [en] "aquitard breach"
  > In this study, an axisymmetric (r–z) finite-volume model comprising four aquifers and three aquitards was developed, in which a quasi-steady Darcy flow was coupled with implicit advection–dispersion–sorption–biodegradation transport.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### THW-01
applies_to G-52f22a6c5c04, G-7d4aba8dbaa3, G-19b777db53ef, G-63399a8badfb, G-0ddc36630ad0, G-5331338c0fe0 · gap OPEN · TERM_ONLY 23 more in term_only.json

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
- [Benthic Habitat Map of Limfjorden (2023) — Introducing the Microbial Photosynthesis Index (MPI)](https://doi.org/10.5281/zenodo.25085283) · 2026-12-11 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-94d621275ed9`
  query [en] "coastal design standard"
  > Unlike standard vegetation indices that saturate quickly in shallow water, MPI exploits differential absorption across the visible spectrum to penetrate >12 m in turbid coastal waters (and up to ~50 m in clear waters).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [ASCE 24-24 ELEVATION REQUIREMENTS: TRANSITIONING FROM FREEBOARD TO RISK-BASED ELEVATION](https://doi.org/10.9753/icce.v39.management.129) · 2026-12-21 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-a5b99b789e78`
  query [en] "coastal design standard"
  > Traditional flood-resistant design under NFIP and prior ASCE standards relied on Base Flood Elevation plus a uniform 1-2 ft freeboard.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [EXPERIMENTAL STUDIES OF TSUNAMI DEBRIS DAMMING LOADS: COMPARISON TO ASCE7-22 DESIGN LOADS](https://doi.org/10.9753/icce.v39.structures.38) · 2026-12-21 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-a9f627377d88`
  query [en] "coastal design standard"
  > The design of tsunami-resistant critical infrastructure is fundamental to enhancing the resilience of coastal communities, particularly along the Pacific coastline where tsunami hazards are most pronounced.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Developing spatial capacity for nature-based solutions in climate adaptation: a comparative analysis of urban waterfronts in the Baltic and Mediterranean region](https://doi.org/10.3389/frsus.2026.1998474) · 2026-12-14 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-cb8c84381740`
  query [en] "committed sea-level rise" (+1 more)
  > Urban waterfronts are among the settings most exposed to this pressure, combining rising flood risk and sea level rise, with a land-water interface that is already hardened, densely built and committed to competing uses.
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
applies_to G-1217aa4445bd, G-9f6cccdb4839, G-56bc4e1dc239, G-7972b069d88c, G-0fe44cfb219c, G-0bc3d55857e1 · gap OPEN · TERM_ONLY 81 more in term_only.json

- [Surface icequakes and basal stick-slip events reveal tidally driven grounding line migration at a marine-terminating glacier in East Antarctica](https://doi.org/10.5194/tc-20-7703-2026) · 2026-12-17 · lang en · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route ASSEMBLY · openalex · `C-070dc7e1a699`
  query [en] "icequake"
  > Here, we use a dense seismic node array to study the spatial and temporal dynamics of surface, crevasse-induced icequake activity and basal, sliding-induced seismicity at the grounding zone of the Astrolabe Glacier, a fast-moving outlet glacier in East Antarctica.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Random forest parameterization of Antarctic subglacial hydrology for coupled ice-flow modelling](https://doi.org/10.5194/tc-20-7581-2026) · 2026-12-16 · lang en · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route ASSEMBLY · crossref+openalex · `C-5df7eedd3d18`
  query [en] "subglacial hydrology" (+1 more)
  > These results suggest that the random forest parameterization for effective pressure can be used to add active subglacial hydrology to ice-sheet modelling with higher fidelity than other effective-pressure parameterizations while reducing computation time from 16 d to 0.5 s.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Threshold sampling of the auroral electric field: coherent radar echo detection as a Cox process](http://arxiv.org/abs/2612.21145v1) · 2026-12-13 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route ASSEMBLY · arxiv · `C-5402697c1ab9`
  query [en] "detection threshold"
  > 50 MHz coherent radar echoes from auroral electrojets occur only where the electric field exceeds the Farley-Buneman instability threshold; a point-target imaging radar aimed at the E-region ionosphere therefore records a threshold sample of the ionospheric electric field, by way [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Threshold sampling of the auroral electric field: coherent radar echo detection as a Cox process](https://doi.org/10.48550/arxiv.2612.21145) · 2026-12-13 · lang en · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route ASSEMBLY · openalex · `C-864f821a28d2`
  query [en] "detection threshold"
  > 50 MHz coherent radar echoes from auroral electrojets occur only where the electric field exceeds the Farley-Buneman instability threshold; a point-target imaging radar aimed at the E-region ionosphere therefore records a threshold sample of the ionospheric electric field, by way [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Evolving supraglacial hydrology during the 2021-22 surge of Nàłùdäy (Lowell Glacier), Yukon, Canada.](https://doi.org/10.1017/jog.2026.10244) · 2026-12-22 · lang en · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-1cabcc3648a0`
  query [en] "subglacial hydrology"
  > Subglacial hydrology has been the focus of many enhanced basal sliding regimes needed to explain surge velocities, but little is known of how this connects to changes in supraglacial hydrology.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [GlaDS-2: modeling subglacial drainage including ice uplift and free-surface flow in two dimensions](https://doi.org/10.5194/tc-20-7531-2026) · 2026-12-15 · lang en · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route ASSEMBLY · crossref+openalex · `C-2e14a0cbf7db`
  query [en] "subglacial hydrology" (+1 more)
  > Numerical models of subglacial drainage that combine both distributed and channelized flow in 2D have enabled many studies of subglacial hydrology and its link to ice flow.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Radiometric characterization of Antarctic subglacial lake floor reflections](https://doi.org/10.1017/jog.2026.10212) · 2026-12-11 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · crossref · `C-c1a274bd4285`
  query [en] "subglacial hydrology"
  > Abstract Subglacial lakes are a key component of the Antarctic subglacial hydrological system, influencing overlying ice flow.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Liquid biopsy analysis of advanced breast cancer patients: a real-life perspective of actionable variants.](https://doi.org/10.1186/s13058-026-02433-2) · 2026-12-12 · lang eng · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · europepmc · `C-c2640dc72774`
  query [en] "detection threshold"
  > Conclusions Highly sensitive cfDNA sequencing, including duplex sequencing, with low reporting thresholds and broader genomic coverage may increase actionable variant detection in routine breast cancer ctDNA testing.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### THW-03
applies_to G-1abc63b6e2e7, G-4ca523b7b3a8, G-7b46011264a6, G-87e5f073b209, G-2e82732dacd0, G-83302b9cbd95 · gap OPEN · TERM_ONLY 83 more in term_only.json

- [Surface icequakes and basal stick-slip events reveal tidally driven grounding line migration at a marine-terminating glacier in East Antarctica](https://doi.org/10.5194/tc-20-7703-2026) · 2026-12-17 · lang en · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route REANALYSIS · openalex · `C-52f72c588c3d`
  query [en] "icequake"
  > Here, we use a dense seismic node array to study the spatial and temporal dynamics of surface, crevasse-induced icequake activity and basal, sliding-induced seismicity at the grounding zone of the Astrolabe Glacier, a fast-moving outlet glacier in East Antarctica.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Random forest parameterization of Antarctic subglacial hydrology for coupled ice-flow modelling](https://doi.org/10.5194/tc-20-7581-2026) · 2026-12-16 · lang en · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route REANALYSIS · crossref+openalex · `C-65be11866748`
  query [en] "subglacial hydrology" (+1 more)
  > These results suggest that the random forest parameterization for effective pressure can be used to add active subglacial hydrology to ice-sheet modelling with higher fidelity than other effective-pressure parameterizations while reducing computation time from 16 d to 0.5 s.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Metagenome-informed design parameters for colorectal cancer nanosensor arrays: thresholds, limits of detection, and target co-occurrence](https://doi.org/10.3389/fbioe.2026.2046435) · 2026-12-11 · lang en · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route REANALYSIS · openalex · `C-473865992cd3`
  query [en] "detection threshold"
  > However, metagenomic relative abundance and sensor limits of detection are expressed on different scales.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Shortcuts, Thresholds and Monotonicity: A Problem-Space Robustness Audit and Certified Defence for Machine-Learning Network Intrusion Detection](https://doi.org/10.3390/electronics15245828) · 2026-12-11 · lang en · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route REANALYSIS · openalex · `C-6e051b4d58dc`
  query [en] "detection threshold"
  > Without them, at a threshold calibrated for a 1% validation false-positive rate (FPR), padding, injection and delay, each bounded by the flow’s own size and duration, evade 32.1% of LightGBM and 79.4% of random forest detections; evasion rates shift by [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Legacy landscapes and intra-annual growth plasticity shape resilience of Mediterranean pine forests](https://doi.org/10.22541/authorea.15013781/v1) · 2026-12-12 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · europepmc · `C-0860e5c6efec`
  query [en] "basal water pressure"
  > Climate change is intensifying drought and heat stress in Mediterranean forests, where water availability strongly constrains tree growth and survival.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Embedded Microlensing Detection Rates in the Einstein Telescope from Binary Black Hole Mergers](http://arxiv.org/abs/2612.21853v2) · 2026-12-14 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · arxiv · `C-8e9e788b53b6`
  query [en] "detection threshold"
  > We show that in the Einstein Telescope era detection of embedded microlensing will be possible, with a detectable rate of 0.03 (0.97) single-image (two-image) microlensing events per year assuming a stellar only embedded population, and a rate of 0.13 (2.61) [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### THW-04
applies_to G-a9f232df1636, G-1d22970a8045, G-7d162eea7485, G-bbeb37c32854, G-d3d3d26ee833, G-3e02dfec7f98 · gap OPEN · TERM_ONLY 111 more in term_only.json

- [Risk-Adjusted Flow Centrality for Proactive Multimodal Freight Network Design: Evidence of Risk-Blind Deconcentration](https://doi.org/10.65955/febe-12-2026-01483) · 2026-12-15 · lang en · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route WATCH · openalex · `C-749ebaaedde5`
  query [en] "network design"
  > Design/methodology/approach – A capacitated multi-commodity linear program incorporates risk-adjusted flow centrality (RAFC), using dataset-provided arc-associated risk scores and a dimensionless cost–exposure objective.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Object Precision Informed TLS Network Design](https://doi.org/10.5194/isprs-archives-l-2-w1-2026-163-2026) · 2026-12-14 · lang en · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route WATCH · openalex · `C-c19cdce329e5`
  query [en] "network design"
  > Application to a representative indoor environment demonstrates the feasibility of incorporating object precision directly into TLS viewpoint planning and provide a foundation for future development of precision-aware scanning network design methodologies.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Variance-aware Wasserstein calibration and exact graph-based certification for transportation network design: reproducibility code](https://doi.org/10.5281/zenodo.25442495) · 2026-12-20 · lang en · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route WATCH · openalex · `C-c79a8bc8d86d`
  query [en] "network design"
  > This is the first public release of the code and computational artifacts accompanying the manuscript: "Decision-Aware Contextual Wasserstein Distributionally Robust Transportation Network Design under Compound Disruptions: Variance-Aware Calibration and Exact Graph-Based Decomposition" Release Contents Variance-aware calibration module.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Concise by Design: Right-Sizing Agent Communication Networks](http://arxiv.org/abs/2612.28309v1) · 2026-12-17 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route WATCH · arxiv · `C-8a34ae164b54`
  query [en] "network design"
  > Agents based on large language models (LLMs) are increasingly employed in network operations to translate operator intents into actions, diagnose faults, and coordinate across technological domains.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Lattice Defense: A Defensive Doctrine Against Multi-Agent AI Attackers](https://doi.org/10.5281/zenodo.25098054) · 2026-12-12 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-034fcd271f68`
  query [en] "single point of failure observations"
  > We argue that the defender's lever is elsewhere: not the cost of verifying a fact, but the absence of a point at which the attacker can stop.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Open-Ended Biological Evolution, Coinductive Constraint Closure, and Limited Anticipation](https://doi.org/10.17613/mrps1-mx727) · 2026-12-15 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-256af8d508e3`
  query [en] "single point of failure observations"
  > Theories of open-ended biological evolution frequently merge three formally separate problems: characterizing how living organizations sustain reciprocal enabling constraints, deciding whether novel biological affordances exceed a fixed representational vocabulary, and quantifying the exact predictive and archival costs of functional exaptation [TRUNCATED]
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
- [IRF-Net: Implicit restoration-embedded low-light infrared and visible image fusion network.](https://doi.org/10.1016/j.neunet.2026.110000) · 2026-12-15 · lang eng · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · europepmc · `C-3e59a55b7981`
  query [en] "network design"
  > Although this pipeline improves visibility, its decoupled design introduces structural redundancy and optimization inconsistency, leading to repeated feature extraction and noticeable artifacts at the fusion boundary.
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
- [Closed Native Verification Systems (CNVS): An Integrated Theoretical and Architectural Synthesis](https://doi.org/10.5281/zenodo.25086773) · 2026-12-11 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-7f200f09bab3`
  query [en] "observing system redundancy"
  > Title:Closed Native Verification Systems (CNVS): An Integrated Theoretical and Architectural Synthesis Author:Massimo Comitato (ORCID: 0009-0002-8301-3589) Description:This paper presents an integrated theoretical, architectural, and experimental synthesis of Closed Native Verification Systems (CNVS), a distributed verification architecture in which candidate global states [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [On the Geometry of Finite Observations: Identifiability, Compatible Fibres, and Certification of Geometric Properties](https://doi.org/10.5281/zenodo.25188888) · 2026-12-14 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-7f70cfdc932d`
  query [en] "single point of failure observations"
  > In the second, squared geodesic distances between points on geodesic rays of a surface give access to the curvature jet; twelve distances yield a certificate of positive semidefiniteness, or of its failure, for the Hessian of the Gaussian curvature at [TRUNCATED]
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
- [Obstructions and a Multiplier-Two Reduction for a Real-Multiplication Hodge Class on K3 Squares](https://doi.org/10.5281/zenodo.24988218) · 2026-12-09 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-bf9a54660cb9`
  query [en] "single point of failure observations"
  > If a proposed geometric construction fails, can the precise reason for its failure reveal how a successful construction might be found?
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [NeuroCRISPR: A Weight-Space Programming System via Generalized Schur-Complement Absorption](http://arxiv.org/abs/2612.29914v2) · 2026-12-18 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · arxiv · `C-c2115faf287b`
  query [en] "observing system redundancy"
  > We propose NeuroCRISPR, a mathematical framework for weight-space programming that uses the Schur complement to uncover and exploit functional redundancy in pretrained neural networks.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Optimizing snowball referrals in expert surveys.](https://doi.org/10.1371/journal.pone.0344430) · 2026-12-23 · lang eng · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · europepmc · `C-cd52c982d95f`
  query [en] "network design"
  > A research design challenge, however, is that the structure of the nomination network is a priori unknown.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Specifying Supervisory Control and Data Acquisition for Hybrid PV–Battery Plants: Architecture, Plant Control Functions, and Quantitative Design Checks](https://doi.org/10.20944/preprints202612.1528.v1) · 2026-12-16 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · europepmc · `C-e5ef1e59155b`
  query [en] "network design"
  > Such documents list hardware, functions, and tests, but seldom give the numbers needed to check a design against them.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Resin Print Economics: Bottle, FEP and IPA](https://doi.org/10.6084/m9.figshare.35463946) · 2026-12-22 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-f2411589b3a3`
  query [en] "single point of failure observations"
  > This record explains how PrintQuoteLab approaches that wider accounting, why a resin cost calculator should separate consumables from overhead, and how small workshops can quote repeatable prices without hiding uncertainty inside a single optimistic number.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Closed-Loop Ensemble Inverse Design of Quasi-BIC Metasurfaces for Terahertz Sensing.](https://doi.org/10.3390/ma19235216) · 2026-12-12 · lang eng · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · europepmc · `C-fa6ca826d287`
  query [en] "network design"
  > A closed-loop ensemble inverse design framework, the Geometry from Ensemble Metasurface Spectra Network (GEMS-Net), is constructed to search this strongly coupled parameter space efficiently.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### TRA-02-RAIL-APPROACH-EMBANKMENT
applies_to G-bd6db5a5520f · gap OPEN · TERM_ONLY 85 more in term_only.json

- [液状化被災地域における路上リスクの可視化](https://www.jstage.jst.go.jp/article/udrr/13/0/13_7/_article/-char/ja/) · 2026-12-12 · lang ja · SNIPPET · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route STUDY · jstage · `C-53daa240d5c4`
  query [ja] "液状化"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Variación del coeficiente de permeabilidad en consolidación unidimensional con medición de presión de poros Variation of the permeability coefficient in a one-d](https://doi.org/10.15381/iigeo.v29i57.31266) · 2026-12-21 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route STUDY · crossref · `C-ba947cd51d19`
  query [es] "presión de poros"
  > Posteriormente, se realizaron ensayos de consolidación unidimensional conforme a normativa ASTM, incorporando mediciones de presión de poros y aplicando un procedimiento de corrección de la curva de campo mediante el método de sobrecarga cero.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [BOLITA: Base, Operación, Licuefacción: Inestabilidad y Tasa de Apilamiento (v1.2.1)](https://doi.org/10.5281/zenodo.25437233) · 2026-12-20 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route STUDY · openalex · `C-3cf8dd53c0bc`
  query [es] "presión de poros"
  > El modelo tiene dos estados, la altura y el exceso de presión de poros en la base, con el término de carga de Gibson (1958) y un umbral derivado de la línea de inestabilidad.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Comparación de Metodología para Caracterización de Porosidad en un Acople Al-Si de Suspensión Automotriz mediante Redes Neuronales y Micro-Tomografía de Rayos X](https://doi.org/10.70567/mc.v43.ocsid8958) · 2026-12-20 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route STUDY · openalex · `C-83ce7e58593b`
  query [es] "presión de poros"
  > La porosidad en piezas de aluminio-silicio (Al-Si) fundidas por inyección a presión constituye una causa determinante de falla de estanqueidad en componentes críticos del sistema de suspensión de vehículos pesados.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Obras Portuárias: Aspectos Geotécnicos no Projeto, na Construção e na Reabilitação de Estruturas de Acostagem](https://doi.org/10.37885/260922869) · 2026-12-15 · lang pt · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route STUDY · openalex · `C-9cec2aeba9a7`
  query [pt] "liquefação do solo"
  > Constatou-se, ainda, a relevância do melhoramento de solos moles e de aterros de dragagem para a estabilidade das obras, bem como a vulnerabilidade de estruturas portuárias a fenômenos sísmicos, como a liquefação de solos e aterros calcários, além dos desafios [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Suelo y clima / Soil and Climate](https://doi.org/10.5281/zenodo.25417587) · 2026-12-19 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route STUDY · openalex · `C-acaa25b5a99f`
  query [es] "presión de poros"
  > La arcilla viaja suspendida y se deposita donde el flujo pierde fuerza, sellando poros y reteniendo nutrientes.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Arquitectura Multimetamaterial Autopoiética Transatlántica (AMAT): Síntesis Hidrodinámica, Secuestro Mineral Estructural y Nodos Geoestratégicos Multifunción en](https://doi.org/10.5281/zenodo.25166687) · 2026-12-13 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route STUDY · openalex · `C-f72433672d10`
  query [es] "presión de poros"
  > Bloqueo Mecánico por Presión Hidrodinámica: Cuando el oleaje o el peso de un convoy incide sobre la superficie, la geometría auxética contrae transversalmente sus poros internos, expulsando agua a través de microválvulas piezoeléctricas.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### TRA-05-STAGING-RING-LOCATION
applies_to G-018eee82f71d · gap OPEN · TERM_ONLY 27 more in term_only.json

- [Humanitarian logistics challenges: Lessons learned from the 2025 hydrometeorological disaster in Aceh Tamiang](https://doi.org/10.1051/e3sconf/202676608005) · 2026-12-15 · lang en · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route REANALYSIS · crossref+openalex · `C-3c1d02ffa4ed`
  query [en] "humanitarian logistics" (+1 more)
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Métodos de Otimização na Logística Humanitária em Desastres: Uma Revisão Bibliométrica e Sistemática](https://doi.org/10.29327/18097189-33.1665161) · 2026-12-15 · lang VOID · SNIPPET · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · crossref · `C-a7270414c2e7`
  query [pt] "logística humanitária"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [ANÁLISE DOS REGISTROS DE DESASTRES NATURAIS NO NORDESTE BRASILEIRO (2021–2025) NO S2ID: CONTRIBUIÇÕES PARA A LOGÍSTICA HUMANITÁRIA](https://doi.org/10.29327/18097189-33.1663571) · 2026-12-15 · lang VOID · SNIPPET · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · crossref · `C-f7c7a873c6f4`
  query [pt] "logística humanitária"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Mission post-sismique AFPS au Venezuela. De la préparation de mission à l’acquisition de données terrains et numériques en équipe pluridisciplinaire et hybride](https://hal.science/hal-05913354v1) · 2026-12-17 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · hal · `C-34103b6c67ec`
  query [fr] "logistique de crise"
  > La diversité des spécialités représentées au sein de ces équipes couvre tout le spectre de la catastrophe : de la gestion de crise et des techniques de secours aux victimes à la gestion des déchets post-séismes, en passant par les [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Commerce mondial et crises climatiques : démêler les écheveaux. Canaux de transmission et enjeux pour le Mali](https://doi.org/10.83817/rfreg.v7i12.3193) · 2026-12-15 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-3a769bc9f61c`
  query [fr] "logistique de crise"
  > Pour le Mali, l’exposition est d’abord physique et logistique plutôt que réglementaire, le mécanisme européen d’ajustement carbone aux frontières ne couvrant pas ses principales exportations.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [L'avenir de la cause des réfugiés à l'épreuve des fractures mondiales : analyse croisée du corpus onusien, de la géopolitique démographique, de la pensée comple](https://doi.org/10.5281/zenodo.25418447) · 2026-12-19 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-71a786eeb993`
  query [fr] "logistique de crise"
  > Dans un ordre mondial traversé par la crispation des souverainetés, la « bunkerisation » des frontières, les asymétries démographiques Nord-Sud, l'attrition des financements volontaires multilatéraux et la polarisation des régimes discursifs, la cause des réfugiés connaît une crise paradigmatique qui [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [PUBLIC-PRIVATE PARTNERSHIP AS A MECHANISM FOR TRANSFORMING CIVIL-MILITARY LOGISTICS UNDER GEOPOLITICAL INSTABILITY](https://doi.org/10.30525/978-9934-26-723-9-25) · 2026-12-21 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-777b5d19b58b`
  query [en] "humanitarian logistics"
  > An urgent need has arisen to establish a new conceptual model of Civil-Military Logistics anchored in dual-use infrastructure, preventive buffering based on the Just-in-Case principle, and the active engagement of private capital and 3PL/4PL operators through public-private partnership mechanisms.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [IMPACT DE LA GUERRE AU SOUDAN SUR LES INTERVENTIONS DES ONG AU TCHAD : ADAPTATION ORGANISATIONNELLE, COORDINATION ET RÉSILIENCE HUMANITAIRE](https://doi.org/10.5281/zenodo.25281657) · 2026-12-16 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-e520f60b9255`
  query [fr] "logistique de crise"
  > Cette étude vise à analyser l’impact de cette crise sur l’intervention des organisations non gouvernementales (ONG) au Tchad et les transformations organisationnelles et managériales qu’elle entraîne.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CFA_005
applies_to G-39c9c1061d70 · gap OPEN · TERM_ONLY 53 more in term_only.json

- [MameLoshnLM: Yiddish Language Model and Evaluation Benchmark](https://doi.org/10.52202/087202-0327) · 2026-12-15 · lang VOID · SNIPPET · queries_en · PHRASE_IN_TITLE · gate PASS_EXACT_TITLE · route STUDY · crossref · `C-f14ab3251cfa`
  query [en] "MameLoshnLM: Yiddish Language Model and Evaluation Benchmark"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CFA_008
applies_to G-58a70af60f6b · gap OPEN · TERM_ONLY 51 more in term_only.json

- [Domain-Specific Robustness Evaluation of Vision-Language Models](http://arxiv.org/abs/2612.20727v1) · 2026-12-13 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-17a7cbc38faf`
  query [en] "LLM confidence calibration"
  > Given a high-level description of the deployment environment, a large language model (LLM) selects a context-relevant corruption set that simulates expected visual variability.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Disagreement-Routed Multi-Critic LLM Arbitration: Calibration, Adversarial Robustness, and Cost-Accuracy Trade-offs](https://doi.org/10.5281/zenodo.25420225) · 2026-12-19 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-5419e99c269e`
  query [en] "LLM confidence calibration"
  > Automated evaluation pipelines increasingly rely on single Large Language Models (LLMs) as judges, exposing downstream systems to self-preference bias, position bias, verbosity bias, poor probability calibration, and prompt-injection attacks.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CFA_009
applies_to G-e850fd1b7667 · gap OPEN · TERM_ONLY 46 more in term_only.json

- [Betting on Truth: Shaping LLM Metacognitive Confidence through Game-Theoretic Incentives and Batch Contrast](https://doi.org/10.48550/arxiv.2612.23649) · 2026-12-15 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-01622ccf5d27`
  query [en] "LLM confidence calibration"
  > Large language models (LLMs) may possess internal signals correlated with answer correctness, yet these signals are not necessarily expressed faithfully through verbalized confidence.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [When Is Context Reuse Worthwhile in Collaborative LLM Workflows?](http://arxiv.org/abs/2612.28039v1) · 2026-12-17 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-53f5750ec788`
  query [en] "LLM confidence calibration"
  > Collaborative large language model (LLM) workflows often involve multiple roles processing the same document.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Beyond Confidence: Consequences Shift Decision Thresholds in Large Language Models](http://arxiv.org/abs/2612.26552v1) · 2026-12-16 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-b914c98934bc`
  query [en] "LLM confidence calibration"
  > Yet prior studies report mixed findings on whether and how LLMs respond to prompted stakes (e.g., point incentives, monetary payoffs, or health and social consequences), leaving unresolved whether such cues alter factual accuracy, confidence monitoring, or the decision threshold for [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [When Is Context Reuse Worthwhile in Collaborative LLM Workflows?](https://doi.org/10.48550/arxiv.2612.28039) · 2026-12-17 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-c2443425794f`
  query [en] "LLM confidence calibration"
  > Collaborative large language model (LLM) workflows often involve multiple roles processing the same document.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Neuro-Symbolic AI and LLM-Assisted Expert Systems](https://doi.org/10.5281/zenodo.25156419) · 2026-12-14 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-da9f20c3a44a`
  query [en] "LLM confidence calibration"
  > Learners read reliability diagrams, calculate expected calibration error, compare calibration methods, and set confidence thresholds from the costs of errors.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Betting on Truth: Shaping LLM Metacognitive Confidence through Game-Theoretic Incentives and Batch Contrast](http://arxiv.org/abs/2612.23649v1) · 2026-12-15 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-e696eaf8bca7`
  query [en] "LLM confidence calibration"
  > Large language models (LLMs) may possess internal signals correlated with answer correctness, yet these signals are not necessarily expressed faithfully through verbalized confidence.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [NanoQA: a literature-grounded question answering benchmark for evaluating large language models in nanomaterials science](https://doi.org/10.1039/d6nr00888g) · 2026-12-15 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-f381fc50d9f1`
  query [en] "LLM confidence calibration"
  > Furthermore, confidence estimation analysis identifies the Expected Calibration Error (ECE) as a key indicator of reliability, revealing distinct calibration profiles across models.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CFA_012
applies_to G-7b6f067ce414 · gap OPEN · TERM_ONLY 46 more in term_only.json

- [Controllable Abstention and Confidence Calibration for Medical LLMs: A Preregistered Research Program with a Traditional Chinese Medicine Transfer Study](https://doi.org/10.5281/zenodo.25205083) · 2026-12-14 · lang en · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route STUDY · openalex · `C-1b9afc85386f`
  query [en] "LLM confidence calibration"
  > (1) Self-reported confidence is useless (AUROC 0.50); internal log-probability is usable (0.70 to 0.87); temperature scaling works (ECE 0.34 to 0.05).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [THE SIGNIFICANCE-VERIFICATION-REPETITION PARADOX (SVRP) : A Generalizable Theoretical Framework of Significance-Weighted Verification, Repetitive Information Ac](https://doi.org/10.5281/zenodo.25133987) · 2026-12-12 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-13df9ee93a6e`
  query [en] "agent falsifiability"
  > The Significance-Verification-Repetition Paradox (SVRP) is proposed as a generalizable theoretical framework for examining the relationship between the significance of a subject, the demand for verification, the repetition of already specified information, the marginal informational contribution of repeated acquisition, and the [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Epistemic Reliability of Large Language Models in Decision Intelligence: Conformal Calibration, Retrieval Grounding, Faithful Attribution and Minority-Class Fid](https://doi.org/10.14293/pr2199.005032.v1) · 2026-12-23 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · europepmc+openalex · `C-441346ecd412`
  query [en] "LLM confidence calibration" (+1 more)
  > Large language models (LLMs) are moving from conversational assistants into the decision loop of organisations: they summarise evidence, classify reports, rank options and increasingly act through tools.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Risk-Aware LLM-Assisted Repair of Low-Code Workflow Failures: A Make.com Industrial Case Study](https://doi.org/10.5281/zenodo.25020528) · 2026-12-09 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-5342d39acc52`
  query [en] "LLM confidence calibration"
  > Large language models (LLMs) can help diagnose such failures and propose repairs, but a plausible proposal is not sufficient evidence that automated action is safe.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [NanoQA: a literature-grounded question answering benchmark for evaluating large language models in nanomaterials science](https://doi.org/10.1039/d6nr00888g) · 2026-12-15 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-a1507b1f496e`
  query [en] "LLM confidence calibration"
  > Furthermore, confidence estimation analysis identifies the Expected Calibration Error (ECE) as a key indicator of reliability, revealing distinct calibration profiles across models.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Validate the Evaluator Before You Optimize: Scenario-Aware Diagnosis and Intervention for RAG-Based Software Systems](http://arxiv.org/abs/2612.19492v1) · 2026-12-11 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-faf8161f79de`
  query [en] "LLM confidence calibration"
  > In a controlled meta-evaluation on 300 QA pairs adjudicated by a human-calibrated LLM judge (kappa = 0.88), the RAGLynx evaluator achieves 90.7% correctness compared to 66.3% for RAGChecker and 46.0% for RAGAS, with the largest gains on multiple-choice and unanswerable [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Replication Package: CPU package energy and runtime of functionally correct LLM-generated Python code: a RAPL-based empirical study](https://doi.org/10.5281/zenodo.25177015) · 2026-12-14 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-fec6c0556f19`
  query [en] "LLM confidence calibration"
  > Contents:- rapl_profiler.py: Linux powercap RAPL profiling harness with guest-level CPU core pinning, 2.0 s dynamic idle baseline calibration, garbage collection control, and 10,000-iteration microbenchmark execution.- statistical_analysis.py: Paired statistical analysis pipeline implementing two-sided Wilcoxon signed-rank tests, Holm-Bonferroni correction, rank-biserial effect sizes, [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CFA_013
applies_to G-ff756d2fde89 · gap OPEN · TERM_ONLY 52 more in term_only.json

- [Controllable Abstention and Confidence Calibration for Medical LLMs: A Preregistered Research Program with a Traditional Chinese Medicine Transfer Study](https://doi.org/10.5281/zenodo.25205083) · 2026-12-14 · lang en · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route STUDY · openalex · `C-a49a5c125bfe`
  query [en] "LLM confidence calibration"
  > (1) Self-reported confidence is useless (AUROC 0.50); internal log-probability is usable (0.70 to 0.87); temperature scaling works (ECE 0.34 to 0.05).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CFA_020
applies_to G-5cacf775656f · gap OPEN · TERM_ONLY 50 more in term_only.json

- [Epistemic Reliability of Large Language Models in Decision Intelligence: Conformal Calibration, Retrieval Grounding, Faithful Attribution and Minority-Class Fid](https://doi.org/10.14293/pr2199.005032.v1) · 2026-12-23 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · europepmc+openalex · `C-3c15f43eb8af`
  query [en] "LLM confidence calibration" (+1 more)
  > Large language models (LLMs) are moving from conversational assistants into the decision loop of organisations: they summarise evidence, classify reports, rank options and increasingly act through tools.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Confidence Calibration and Failure Detection of Deep Semantic Segmentation Models Under Domain Shift: A Systematic Review with Subgroup Synthesis for Vision-Fou](https://doi.org/10.17605/osf.io/4xe2d) · 2026-12-13 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-51fd8a7fb652`
  query [en] "LLM confidence calibration"
  > Evidence on whether their pixel confidences stay calibrated under shift is scattered across domain generalization, domain adaptation, source-free and test-time adaptation studies.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Comparing Prompting Strategies for User-Defined Multi-Issue Classification of Legal Documents with Large Language Models](http://arxiv.org/abs/2612.35133v1) · 2026-12-21 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-d60d3fef785b`
  query [en] "LLM confidence calibration"
  > S1 achieves the best overall classification performance and confidence calibration but is least effective at recovering all applicable issues in multi-label documents.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CFA_023
applies_to G-f91a1254f2a1 · gap OPEN · TERM_ONLY 51 more in term_only.json

- [Aggregate Calibration Hides Oversight-Signal Forging in Confidence-Gated LLM Permission Systems](http://arxiv.org/abs/2612.26080v2) · 2026-12-16 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route STUDY · arxiv · `C-aff95ae61621`
  query [en] "LLM confidence calibration"
  > We demonstrate this on the confidence-gated architecture of a state-of-the-art LLM permission predictor.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Aggregate Calibration Hides Oversight-Signal Forging in Confidence-Gated LLM Permission Systems](https://doi.org/10.48550/arxiv.2612.26080) · 2026-12-16 · lang en · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route STUDY · openalex · `C-cc16df0e5d96`
  query [en] "LLM confidence calibration"
  > We demonstrate this on the confidence-gated architecture of a state-of-the-art LLM permission predictor.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CFA_025
applies_to G-01359f9efafe · gap OPEN · TERM_ONLY 51 more in term_only.json

- [Confidence Calibration of Large Language Models in Kazakh: code, spelling variants and model predictions](https://doi.org/10.5281/zenodo.25181025) · 2026-12-14 · lang kk · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-b16a8b86c2ec`
  query [en] "LLM confidence calibration"
  > Code, data and item-level predictions for the paper "Confidence Calibration of Large Language Models in Kazakh: Language Gap, Robustness to Everyday Spelling and Post Hoc Recalibration" (submitted to Big Data and Cognitive Computing, MDPI).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Multi-Candidate Verbalization as a Reactive Measurement Instrument: Taxonomy, Reconciliation, and Bounds under Homogenization and Knowledge Collapse](http://arxiv.org/abs/2612.18153v1) · 2026-12-11 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-dbe21f77edde`
  query [en] "LLM confidence calibration"
  > Multi-Candidate Verbalization (MCV)--including Verbalized Sampling (VS) and weighted multi-estimate prompts--is widely used both as an inference-time anti-collapse intervention and as a measurement instrument for cognitive biases, social stereotypes, and calibration.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CFA_027
applies_to G-39c9c1061d70 · gap OPEN · TERM_ONLY 53 more in term_only.json

- [MameLoshnLM: Yiddish Language Model and Evaluation Benchmark](https://doi.org/10.52202/087202-0327) · 2026-12-15 · lang VOID · SNIPPET · queries_en · PHRASE_IN_TITLE · gate PASS_EXACT_TITLE · route STUDY · crossref · `C-f5ed5b699fcf`
  query [en] "MameLoshnLM: Yiddish Language Model and Evaluation Benchmark"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CFA_031
applies_to G-07c6ff9acd73 · gap OPEN · TERM_ONLY 52 more in term_only.json

- [Small First, Large on Demand: Real-Time Formula Recognition with a Multimodal LLM Cascade](http://arxiv.org/abs/2612.32425v1) · 2026-12-14 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-2f76c26b9eb7`
  query [en] "LLM confidence calibration"
  > On desktops with a local GPU, a calibrated confidence estimator selectively escalates uncertain predictions to an on-device multimodal LLM (MLLM) teacher under a fixed latency deadline.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CFA_033
applies_to G-59740570feaf · gap OPEN · TERM_ONLY 50 more in term_only.json

- [Multi-Candidate Verbalization as a Reactive Measurement Instrument: Taxonomy, Reconciliation, and Bounds under Homogenization and Knowledge Collapse](http://arxiv.org/abs/2612.18153v1) · 2026-12-11 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-1884fd873ad6`
  query [en] "LLM confidence calibration"
  > Multi-Candidate Verbalization (MCV)--including Verbalized Sampling (VS) and weighted multi-estimate prompts--is widely used both as an inference-time anti-collapse intervention and as a measurement instrument for cognitive biases, social stereotypes, and calibration.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Betting on Truth: Shaping LLM Metacognitive Confidence through Game-Theoretic Incentives and Batch Contrast](https://doi.org/10.48550/arxiv.2612.23649) · 2026-12-15 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-1ff7561ceb97`
  query [en] "LLM confidence calibration"
  > Large language models (LLMs) may possess internal signals correlated with answer correctness, yet these signals are not necessarily expressed faithfully through verbalized confidence.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Betting on Truth: Shaping LLM Metacognitive Confidence through Game-Theoretic Incentives and Batch Contrast](http://arxiv.org/abs/2612.23649v1) · 2026-12-15 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-ffa402fc6993`
  query [en] "LLM confidence calibration"
  > Large language models (LLMs) may possess internal signals correlated with answer correctness, yet these signals are not necessarily expressed faithfully through verbalized confidence.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CFA_036
applies_to G-8fb82fbcd9b0 · gap OPEN · TERM_ONLY 49 more in term_only.json

- [Neuro-Symbolic AI and LLM-Assisted Expert Systems](https://doi.org/10.5281/zenodo.25156419) · 2026-12-14 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-1d25df3f6ce0`
  query [en] "LLM confidence calibration"
  > Learners read reliability diagrams, calculate expected calibration error, compare calibration methods, and set confidence thresholds from the costs of errors.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Does the LLM Earn Its Place? Benchmark Validity and a Deployable Cascade for LLM-Based CVE Triage](http://arxiv.org/abs/2612.29935v1) · 2026-12-18 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-9066e4dc1780`
  query [en] "LLM confidence calibration"
  > But LLM evaluations skip two things a deployed pipeline actually needs.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Disagreement-Routed Multi-Critic LLM Arbitration: Calibration, Adversarial Robustness, and Cost-Accuracy Trade-offs](https://doi.org/10.5281/zenodo.25420225) · 2026-12-19 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-c3ee21f280cf`
  query [en] "LLM confidence calibration"
  > Automated evaluation pipelines increasingly rely on single Large Language Models (LLMs) as judges, exposing downstream systems to self-preference bias, position bias, verbosity bias, poor probability calibration, and prompt-injection attacks.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Same Meaning, Same Action? Assessing Semantic Decision Invariance in LLM Governance](https://doi.org/10.5281/zenodo.25180459) · 2026-12-14 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-ebae825522dc`
  query [en] "LLM confidence calibration"
  > We report a study of action consistency and selective routing for LLM governance.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CFA_045
applies_to G-39c9c1061d70 · gap OPEN · TERM_ONLY 53 more in term_only.json

- [MameLoshnLM: Yiddish Language Model and Evaluation Benchmark](https://doi.org/10.52202/087202-0327) · 2026-12-15 · lang VOID · SNIPPET · queries_en · PHRASE_IN_TITLE · gate PASS_EXACT_TITLE · route STUDY · crossref · `C-a505d4e117a2`
  query [en] "MameLoshnLM: Yiddish Language Model and Evaluation Benchmark"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CFA_046
applies_to G-8fb82fbcd9b0 · gap OPEN · TERM_ONLY 49 more in term_only.json

- [Does the LLM Earn Its Place? Benchmark Validity and a Deployable Cascade for LLM-Based CVE Triage](http://arxiv.org/abs/2612.29935v1) · 2026-12-18 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-3ef460d232a3`
  query [en] "LLM confidence calibration"
  > But LLM evaluations skip two things a deployed pipeline actually needs.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Neuro-Symbolic AI and LLM-Assisted Expert Systems](https://doi.org/10.5281/zenodo.25156419) · 2026-12-14 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-4db8c9758b4b`
  query [en] "LLM confidence calibration"
  > Learners read reliability diagrams, calculate expected calibration error, compare calibration methods, and set confidence thresholds from the costs of errors.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Same Meaning, Same Action? Assessing Semantic Decision Invariance in LLM Governance](https://doi.org/10.5281/zenodo.25180459) · 2026-12-14 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-83447ca6501d`
  query [en] "LLM confidence calibration"
  > We report a study of action consistency and selective routing for LLM governance.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Disagreement-Routed Multi-Critic LLM Arbitration: Calibration, Adversarial Robustness, and Cost-Accuracy Trade-offs](https://doi.org/10.5281/zenodo.25420225) · 2026-12-19 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-ebe885849c06`
  query [en] "LLM confidence calibration"
  > Automated evaluation pipelines increasingly rely on single Large Language Models (LLMs) as judges, exposing downstream systems to self-preference bias, position bias, verbosity bias, poor probability calibration, and prompt-injection attacks.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CFA_047
applies_to G-01359f9efafe · gap OPEN · TERM_ONLY 51 more in term_only.json

- [Confidence Calibration of Large Language Models in Kazakh: code, spelling variants and model predictions](https://doi.org/10.5281/zenodo.25181025) · 2026-12-14 · lang kk · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-9af11411a917`
  query [en] "LLM confidence calibration"
  > Code, data and item-level predictions for the paper "Confidence Calibration of Large Language Models in Kazakh: Language Gap, Robustness to Everyday Spelling and Post Hoc Recalibration" (submitted to Big Data and Cognitive Computing, MDPI).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Multi-Candidate Verbalization as a Reactive Measurement Instrument: Taxonomy, Reconciliation, and Bounds under Homogenization and Knowledge Collapse](http://arxiv.org/abs/2612.18153v1) · 2026-12-11 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-e1ee0d82f91c`
  query [en] "LLM confidence calibration"
  > Multi-Candidate Verbalization (MCV)--including Verbalized Sampling (VS) and weighted multi-estimate prompts--is widely used both as an inference-time anti-collapse intervention and as a measurement instrument for cognitive biases, social stereotypes, and calibration.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CFA_050
applies_to G-5f49f760af94 · gap OPEN · TERM_ONLY 51 more in term_only.json

- [Controllable Abstention and Confidence Calibration for Medical LLMs: A Preregistered Research Program with a Traditional Chinese Medicine Transfer Study](https://doi.org/10.5281/zenodo.25205083) · 2026-12-14 · lang en · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route STUDY · openalex · `C-469adf6bff54`
  query [en] "LLM confidence calibration"
  > (1) Self-reported confidence is useless (AUROC 0.50); internal log-probability is usable (0.70 to 0.87); temperature scaling works (ECE 0.34 to 0.05).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [THE STATE-POTENTIAL REFERENCE DIVERGENCE THEORY : A Generalized Framework for Evaluating Systems Through Their Actual Present States or Conditional Potential St](https://doi.org/10.5281/zenodo.25100721) · 2026-12-11 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-c32608cd8e79`
  query [en] "agent falsifiability"
  > This separation is necessary because a potential state is not equivalent to an actual state, and a possible transition is not automatically a probable or inevitable transition.SPRDT also introduces an N-agent evaluation architecture in which multiple individuals, institutions, or groups [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CSS_001
applies_to G-50c5d26172bc · gap OPEN · TERM_ONLY 136 more in term_only.json

- [Refined Tensor Inertia, Gluing Additivity at Scale, Realizability Witnesses, and the k-Free Grand Invariance for the Stable Hermitian Ak-Congruence Modulo Four:](https://doi.org/10.5281/zenodo.25426668) · 2026-12-19 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-246fc83036bd`
  query [en] "epsilon-machine"
  > This work presents a comprehensive computational and theoretical resolution to the structural stability of the Hermitian Ak-congruence modulo four.︂ By executing eight distinct machine verification protocols (N31–N38) over a cumulative census of 11,︇830,576 charged objects and 13,‎376 $k$-evaluations, we establish [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Probing quantum circuit complexity with 104-qubit measurements on Baihua](https://doi.org/10.5281/zenodo.25215729) · 2026-12-15 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-458a31345558`
  query [en] "statistical complexity"
  > We study quantum circuit complexity in the Reference-Contingent Complexity (RCC) framework using final-state measurements on 104 qubits of Quafu's Baihua superconducting quantum processor.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Euler Packets, the Descalibrated Charge, and the Resolution of the Calibration Contradiction for the Stable Hermitian Ak-Congruence Modulo Four: Eight New Machi](https://doi.org/10.5281/zenodo.25429253) · 2026-12-19 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-5e8d81620eb8`
  query [en] "epsilon-machine"
  > Each point $x \in K$ carries a nondegenerate Hermitian form $B_x$ of rank $n_x$, negative index $q_x = \text{ind}_- B_x$, and a charge sign $\epsilon_x \in \{\pm 1\}$.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Recognizers of Minimal State Complexity, the Cayley–Hamilton Recurrence, Two-Adic Depth, Frobenius Attainability, Tropical Windows, Entropic Stabilization, Mirr](https://doi.org/10.5281/zenodo.25514770) · 2026-12-22 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-5eff432421c4`
  query [en] "epsilon-machine"
  > Script N87: Minimal Moore Recognizer and Syntactic Monoid N87 builds, for each modulus $q\in\{4,8\}$ and each rank cut $\mathrm{cut}\in\{1,2,3,6,12\}$, the pool\[T=\{(n,t,\epsilon,w,\epsilon t\bmod 8,\;w\text{ if }\epsilon=-1\text{ else }0): 1\le n\le \mathrm{cut},\;0\le t<4,\;\binom{n}{t}\equiv 1\pmod 2\},\]collapses it to the letter multiset $c[(s_8\bmod q,\eta\bmod [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [The Dual Character, the Fourier Spectrum of the Charge, and Higher Coherence for the Stable Hermitian Ak-Congruence Modulo Four: Eight New Machine Verifications](https://doi.org/10.5281/zenodo.25452523) · 2026-12-20 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-805229b6da05`
  query [en] "epsilon-machine"
  > Through eight new machine verifications (N55–N62) encompassing 203,194,747 evaluated charged objects, we demonstrate that the congruence condition is equivalent to the equation $\chi(K)=1$ on the calibrated stratum, and we prove that the corrected congruence holds universally across all Hermitian portals, [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Thermodynamics of Complexity and Endogenous Reflexivity: Five Laws of Management in Nonlinear Adaptive Systems](https://doi.org/10.5281/zenodo.25246499) · 2026-12-15 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-8e92ad231315`
  query [en] "statistical complexity"
  > AbstractClassical models of management, corporate strategy, and macroeconomic forecasting rely on the assumptions of equilibrium statistical mechanics: agent independence, environmental ergodicity, and the applicability of the Law of Large Numbers (LLN).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Refinement Laws, Tensor Inertia, Gluing Additivity, and Exhaustive Censuses for the Stable Hermitian Ak-Congruence Modulo Four: Six New Machine Verifications N2](https://doi.org/10.5281/zenodo.25403313) · 2026-12-19 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-907ec2dbb0d3`
  query [en] "epsilon-machine"
  > Introduction and Theoretical Framework** This work presents a decisive advancement in the Hermitian $A_k$-congruence programme, resolving the conditional nature of the modulo-four congruence through six new machine-verified computations (N25–N30) covering a total of 1,︃873,320 charged objects.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Mallorn: Scale-Invariant Causal Performance Modeling of Cloud Microservices](http://arxiv.org/abs/2612.17586v1) · 2026-12-10 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-98ec2a63ec69`
  query [en] "causal states"
  > Existing learning-based predictors rely on observational correlations that break down under such interventions, while prior causal methods struggle to generalize across deployment scales.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Mechanistic Interpretability for Recurrent Computation: Time-Resolved Circuit Discovery in RNNs](https://doi.org/10.64898/2026.12.11.773303) · 2026-12-20 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · europepmc · `C-adc5825a1569`
  query [en] "causal states"
  > This shortcoming reflects the fact that recurrent computations are distributed across neurons, timesteps, and internal states, as a consequence of which, static summaries of weights or average activity often fail to reveal the transient causal interactions through which behavior may [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Payoff Correlation and the Typical Number of Nash Equilibria](https://doi.org/10.5281/zenodo.25363143) · 2026-12-17 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-ae330abec99f`
  query [en] "epsilon-machine"
  > For |r| 0, whose value the proof does not give, such that for each fixed 0 < epsilon < epsilon_0 the log count per action converges in probability and almost surely to a limit s, with s = epsilon/2 - [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Causal Theory (CT) — Unified Causal Geometry: Foundations, Metatronic Science and Universal Research Instruments](https://doi.org/10.5281/zenodo.25063753) · 2026-12-10 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-be2245783a6f`
  query [en] "causal states"
  > This work presents the unified geometry of Causal Theory (CT), bringing together the metatronic science developed throughout more than one hundred research documents into a single, coherent theoretical and operational framework.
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
- [Layered Distribution Theory, the Mod-8 Bridge, Conditional Quarter-Measures, and Fibre Geometry of the Fingerprint Map for the Stable Hermitian Ak-Congruence Mo](https://doi.org/10.5281/zenodo.25501901) · 2026-12-21 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-e2b43a310210`
  query [en] "epsilon-machine"
  > By freezing the base laws (L1–L10) into a reproducible certificate via Script N79,︍ we establish a foundational truth from which we build genuinely new structural layers: mod-8 refinements, joint distributions, asymptotic convergence laws,︊ sharpness measures, and fiber geometry.︋ The core [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### HVD_006
applies_to G-9e32c3ae9f20 · gap OPEN · TERM_ONLY 7 more in term_only.json

- [Causal Discovery Of Alzheimer’s Disease Biomarkers Using The Fast Causal Inference Algorithm](https://doi.org/10.1002/alz71971_013546) · 2026-12-21 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · crossref · `C-c31117a80519`
  query [en] "causal discovery latent confounders"
  > Causal discovery algorithms infer directional relationships from observational data while accounting for latent confounding.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### RVC_001
applies_to G-1154ec2f88c4 · gap OPEN · TERM_ONLY 21 more in term_only.json

- [Resilience Engineering and Adaptive Autonomy in Decentralized Socio Technical Systems](https://doi.org/10.5281/zenodo.25088857) · 2026-12-11 · lang en · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route STUDY · openalex · `C-2b3062f9e67a`
  query [en] "law of requisite variety"
  > Drawing upon Ashby Law of Requisite Variety, Beer Viable System Model, Ostrom polycentric institutional design, Leveson systems theoretic accident modeling, and Porges Polyvagal Theory, the paper models how individual and organizational nodes maintain functional viability under acute environmental perturbation.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Directive Correlation, Requisite Variety and System 5*: What Beer's Rules Imply, Checked in Lean 4](https://doi.org/10.5281/zenodo.25107582) · 2026-12-11 · lang en · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route STUDY · openalex · `C-82e933633fc6`
  query [en] "law of requisite variety"
  > We state Sommerhoff's directive correlation as a relation on finite sets and show that his two arrows supply exactly the hypothesis Ashby's law of requisite variety needs, so that |D| ≤ |R|·|G| follows as a necessary condition of directive correlation.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [The Ontology of Money, Part I: The Stone at the Bottom of the Sea](https://doi.org/10.5281/zenodo.25434219) · 2026-12-20 · lang en · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route STUDY · openalex · `C-ac0c912c4e72`
  query [en] "law of requisite variety"
  > The mechanics of contemporary credit money operate as a regulated cybernetic system: deposits are created out of nothing by commercial bank lending and extinguished by principal repayment, interest circulates through bank expenditure into deposits, a central bank steers by a [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [THE PERFECTION-OPTIMIZATION BRITTLENESS THEORY](https://doi.org/10.5281/zenodo.25429494) · 2026-12-19 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-146247ac4050`
  query [en] "cybernetic regulation" (+1 more)
  > The proposed architecture draws on established work in cybernetics, requisite variety, highly optimized tolerance, robustness, resilience, performance trade-offs, critical transitions, and psychological perfectionism.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Heuristics, cognitive biases and artificial intelligence in organizational decision-making: a bibliometric and systemic analysis of bias redistribution](https://doi.org/10.1108/k-09-2026-2410) · 2026-12-09 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-1c51ab5b5531`
  query [en] "cybernetic regulation"
  > It maps the conceptual and intellectual structure of the field and develops a cybernetic model of how bias is transferred between the human and algorithmic components of a decision-making system.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Cybernetic Panopticism: A New Model of Functioning for Societies of Control](https://doi.org/10.24908/pm1ezj58) · 2026-12-15 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · crossref+openalex · `C-4b78b79f7840`
  query [en] "cybernetic regulation" (+1 more)
  > Then, panopticism is reinterpreted through the anarchist lens of Tiqqun (2015) and the Invisible Committee (2015), where cybernetics is treated as a governmental rationality that organises power around feedback, prediction, and systemic self-regulation.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [MENGOPTIMALKAN PENGOLAHAN INFORMASI KEAGAMAAN SISWA MELALUI PENDEKATAN SIBERNETIK DALAM PEMBELAJARAN PAI](https://doi.org/10.23969/jp.v11i4.78423) · 2026-12-17 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-913791b8bec1`
  query [en] "cybernetic regulation"
  > This study aims to reconstruct PAI learning based on cybernetic learning theory to optimize religious information processing and students' emotional intelligence.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### RVC_004
applies_to G-4de4f1b8f688 · gap OPEN · TERM_ONLY 26 more in term_only.json

- [ABBA and Closed-Loop Organization:](https://doi.org/10.5281/zenodo.25172691) · 2026-12-14 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-55a97ae8a5ae`
  query [en] "cybernetic regulation"
  > Cybernetics provides the principal comparative pressure.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [THE CYBER-DIVERGENT RECURSION PARADOX (CDRP)](https://doi.org/10.5281/zenodo.25303767) · 2026-12-16 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-d1c91cd6151b`
  query [en] "cybernetic regulation"
  > Cyber-Divergent Recursion Paradox; repetitive input; adaptive attenuation; recursive feedback; cybernetics; neural habituation; sensorimotor processing; autism; vocal stimming; self-regulation; phenomenology; dynamical systems.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### RVC_006
applies_to G-704aee5778af · gap OPEN · TERM_ONLY 22 more in term_only.json

- [Viability-Constrained Alignment and Shared Autonomy: Lexicographic Control Barrier Functions, Bioenergetic Bounds, and Empowerment](https://doi.org/10.5281/zenodo.25472929) · 2026-12-21 · lang en · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route STUDY · openalex · `C-011ad17a65a9`
  query [en] "law of requisite variety"
  > Building on companion work unifying problem-solving and invention under Active Inference (Lola, 2026a) and machine-checked discrete invariants of Ashby's Law of Requisite Variety and metabolic reserve conservation in Lean 4 (Lola, 2026b), we formulate two independently specified continuous and discrete-time [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Requisite Variety, Co-Regulation, and the Future of Social–Emotional Learning and School-Based Mental Health](https://doi.org/10.3390/educsci16122155) · 2026-12-15 · lang VOID · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route STUDY · crossref+openalex · `C-752b42ac73da`
  query [en] "law of requisite variety" (+2 more)
  > The law of requisite variety suggests that schools have historically managed complexity mainly by attenuating it through standardization, sorting, and compliance.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Does business model innovation lead to organizational resilience? Mediating effects of Industry 4.0](https://doi.org/10.1016/j.technovation.2026.103807) · 2026-12-14 · lang en · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route STUDY · openalex · `C-9a7b22a4c7f7`
  query [en] "law of requisite variety"
  > Grounded in complexity theory and Ashby's Law of Requisite Variety, this study examines the direct relationship between BMI and organizational resilience and the mediating roles of hard and soft Industry 4.0 technologies.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [THE GOAL-DIRECTED OVER-APPLICATION-FUNCTIONAL IMBALANCE THEORY (GOAFIT)](https://doi.org/10.5281/zenodo.25207463) · 2026-12-14 · lang en · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route STUDY · openalex · `C-9ae01ed8ed94`
  query [en] "cybernetic regulation"
  > Relevant published research on arousal and performance, resource allocation, opportunity costs, cybernetic regulation, feedback systems, organizational controls, and unintended control consequences is examined as a preliminary theoretical foundation.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Neural Network Decision Support System for Modernization Project Management of Machine-Building Production](https://doi.org/10.47852/bonviewaaes62029869) · 2026-12-14 · lang en · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route STUDY · openalex · `C-ef599060dee8`
  query [en] "law of requisite variety"
  > This paper presents a neural network-based decision support system (NN DSS) integrating six original models and methods: a network model of production dynamics combining entropy degradation and technology learning; a dynamic Mixture of Experts with reinforcement learning for semantic analysis [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [THE PERFECTION-OPTIMIZATION BRITTLENESS THEORY](https://doi.org/10.5281/zenodo.25429494) · 2026-12-19 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-18442879683d`
  query [en] "cybernetic regulation" (+1 more)
  > The proposed architecture draws on established work in cybernetics, requisite variety, highly optimized tolerance, robustness, resilience, performance trade-offs, critical transitions, and psychological perfectionism.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### GR-0001
applies_to G-6aad2a9b89cd, G-371f3d752d04 · gap OPEN · TERM_ONLY 75 more in term_only.json

- [La formación de la clase obrera inglesa](https://doi.org/10.5281/zenodo.25176281) · 2026-12-13 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route STUDY · openalex · `C-3ec81f93015b`
  query [es] "concesión negociación"
  > Continúa con Westminster radical y el ejército de reparadores, porque la presencia obrera se volvió política con prensa, reuniones, peticiones y Peterloo frente a espías, leyes de asociación y concesión calculada, y hoy también es huelga de plataforma, bloqueo, voto [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Institutional Legitimacy and Hybrid Conflict Resolution in Nigeria: Indigenous Mediation, Formal Justice and the Conditions for Sustainable Peace](https://doi.org/10.67693/bjcr-p56u3s3h) · 2026-12-10 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-51432df5df63`
  query [en] "mediation coercion"
  > Institutional reporting additionally demonstrated the availability of formal mediation pathways but provided no longitudinal evidence of reconciliation.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [BOUNDARY OMEGA v249 — Offline Meta-Superintelligence Research Engine and Generator of Generators: Zero Silent Null Void](https://doi.org/10.5281/zenodo.25216015) · 2026-12-15 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-a385eda58b7e`
  query [en] "mediation coercion"
  > Ethical and legal boundaries The framework preserves personal autonomy, mutual consent, non-coercion, civilian protection and the distinction between private commitments and public authority.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### GR-0002
applies_to G-36510434df25, G-915455c2574e · gap OPEN · TERM_ONLY 8 more in term_only.json

- [Evidence and Gap Map of End-of-Life Care in Africa: A Protocol](https://doi.org/10.17605/osf.io/qkwzy) · 2026-12-14 · lang en · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-12d7782f2311`
  query [en] "One Health pain management standards"
  > • People with one or more health conditions associated with expected death.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Editorial: Exploring nutritional interventions to mitigate endocrine disorders in maternal and child health](https://doi.org/10.3389/fendo.2026.2050786) · 2026-12-15 · lang en · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-47f6f539bc6b`
  query [en] "One Health pain management standards"
  > In September 2015, "good health and well-being" has been adopted by the United Nations as one of the Sustainable Development Goals (SDG 3) (1).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Towards Timely Diagnosis of Clinically Significant Soft Tissue Knee Injuries: Patients’ and Physiotherapists’ Experiences and Perspectives on System, Patient an](https://doi.org/10.17605/osf.io/h6jgu) · 2026-12-14 · lang en · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-b4197b21b55a`
  query [en] "One Health pain management standards"
  > 3 Initial assessment and management of clinically significant soft tissue injuries may occur across primary, secondary and independent healthcare settings, with physiotherapists working in first contact, direct access and specialist services playing an important role in assessment, triage, diagnosis and [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Editorial: Perioperative optimization and perioperative medicine: optimizing outcomes and safety across surgical care](https://doi.org/10.3389/fanes.2026.2040148) · 2026-12-11 · lang en · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-fdf18b36e438`
  query [en] "One Health pain management standards"
  > Their scope encompasses vulnerability assessment, prehabilitation, individualized physiological management, pain and symptom control, recovery, workflow, and economic considerations (5)(6)(7)(8)(9)(10)(11)(12)(13)(14)(15)(16)(17)(18)(19)(20)(21)(22)(23)(24).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [CONTRIBUIÇÃO DA DIPIRONA PARA A ANALGESIA COM TRAMADOL NO CONTROLE DA DOR PÓS-OPERATÓRIA EM CADELAS SUBMETIDAS À OVARIOHISTERECTOMIA: REVISÃO DE LITERATURA](https://doi.org/10.70773/revistatopicos/796963555) · 2026-12-14 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route STUDY · crossref+openalex · `C-5c86ff653e4f`
  query [pt] "analgesia ovariohisterectomia" (+1 more)
  > Objetivou-se analisar criticamente a contribuição da dipirona para a analgesia pós-operatória em cadelas tratadas com tramadol, com ênfase na ovariohisterectomia.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Anestesia intravenosa total multimodal em cadela com estenose subaórtica submetida à ovariohisterectomia: relato de caso](https://doi.org/10.26605/2675-6617.2026.8029) · 2026-12-22 · lang pt · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route STUDY · openalex · `C-6b02a2bcfe6c`
  query [pt] "analgesia ovariohisterectomia"
  > Relata-se o manejo anestésico e a evolução perioperatória de uma cadela com estenose subaórtica moderada submetida à ovariohisterectomia terapêutica motivada por piometra.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### GR-0003
applies_to G-df29b4bba053, G-a0e5feedd29f · gap OPEN · TERM_ONLY 76 more in term_only.json

- [Artificial Intelligence Applications in International Large-Scale Assessments: A Survey](https://doi.org/10.20944/preprints202612.2027.v1) · 2026-12-18 · lang en · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-c2c43f395811`
  query [en] "mediator competency assessment" (+1 more)
  > Digital delivery has turned international large-scale assessments (ILSAs) into some of the largest technology-mediated assessment environments, recording how students interact with tasks.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [La formación de la clase obrera inglesa](https://doi.org/10.5281/zenodo.25176281) · 2026-12-13 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route STUDY · openalex · `C-d65cfb53fa62`
  query [es] "concesión negociación"
  > Continúa con Westminster radical y el ejército de reparadores, porque la presencia obrera se volvió política con prensa, reuniones, peticiones y Peterloo frente a espías, leyes de asociación y concesión calculada, y hoy también es huelga de plataforma, bloqueo, voto [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### GR-0004
applies_to G-56cd02a84cf9, G-ff42205cad60 · gap OPEN · TERM_ONLY 3 more in term_only.json

- [CONTRIBUIÇÃO DA DIPIRONA PARA A ANALGESIA COM TRAMADOL NO CONTROLE DA DOR PÓS-OPERATÓRIA EM CADELAS SUBMETIDAS À OVARIOHISTERECTOMIA: REVISÃO DE LITERATURA](https://doi.org/10.70773/revistatopicos/796963555) · 2026-12-14 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route STUDY · crossref+openalex · `C-d091146b98c7`
  query [pt] "analgesia ovariohisterectomia" (+1 more)
  > Objetivou-se analisar criticamente a contribuição da dipirona para a analgesia pós-operatória em cadelas tratadas com tramadol, com ênfase na ovariohisterectomia.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Anestesia intravenosa total multimodal em cadela com estenose subaórtica submetida à ovariohisterectomia: relato de caso](https://doi.org/10.26605/2675-6617.2026.8029) · 2026-12-22 · lang pt · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route STUDY · openalex · `C-1081f2e5f29c`
  query [pt] "analgesia ovariohisterectomia"
  > Relata-se o manejo anestésico e a evolução perioperatória de uma cadela com estenose subaórtica moderada submetida à ovariohisterectomia terapêutica motivada por piometra.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### GR-0005
applies_to G-2eb619e93385, G-f2c8b7897147 · gap OPEN · TERM_ONLY 53 more in term_only.json

- [EmoLongBench: Evaluating Emotional Support Across Long Conversations](http://arxiv.org/abs/2612.36213v1) · 2026-12-22 · lang VOID · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-cf31030653e9`
  query [en] "LLM dynamic user modeling benchmark per turn" (+1 more)
  > To address this gap, we introduce EmoLongBench, a dynamic benchmark for evaluating long-horizon emotional support through multi-turn interactions.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Keep the Receipts: A Justification Ledger Helps Open LLMs Approach Frontier Performance on Dialogue Revision](http://arxiv.org/abs/2612.18963v1) · 2026-12-11 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-3efbc5ca1429`
  query [en] "per-turn belief state"
  > We introduce SGD-RA (Schema-Guided Dialogue, revision-augmented), 1,065 such revisions built from the Schema-Guided Dialogue dataset, whose gold states a symbolic operator computes, and we score every turn with every-turn joint goal accuracy (JGA).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Keep the Receipts: A Justification Ledger Helps Open LLMs Approach Frontier Performance on Dialogue Revision](https://doi.org/10.48550/arxiv.2612.18963) · 2026-12-11 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-457eabd11e75`
  query [en] "per-turn belief state"
  > We introduce SGD-RA (Schema-Guided Dialogue, revision-augmented), 1,065 such revisions built from the Schema-Guided Dialogue dataset, whose gold states a symbolic operator computes, and we score every turn with every-turn joint goal accuracy (JGA).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### GR-0006
applies_to G-bb84b07b082e, G-f325af65766f · gap OPEN · TERM_ONLY 69 more in term_only.json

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
- [Decision and reaching delays among adults with hypertension, Mbale Regional Referral Hospital, Uganda: R analysis code and expected results](https://doi.org/10.5281/zenodo.25467952) · 2026-12-21 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-4747ce9b7ca0`
  query [en] "consent under pressure"
  > All participants gave written informed consent.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [La formación de la clase obrera inglesa](https://doi.org/10.5281/zenodo.25176281) · 2026-12-13 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route STUDY · openalex · `C-4ca868376ed3`
  query [es] "concesión negociación"
  > Continúa con Westminster radical y el ejército de reparadores, porque la presencia obrera se volvió política con prensa, reuniones, peticiones y Peterloo frente a espías, leyes de asociación y concesión calculada, y hoy también es huelga de plataforma, bloqueo, voto [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [One step-switch to cuffless cannula also in patients without decannulation potential: a participation oriented tracheostomy framework](https://doi.org/10.3389/fresc.2026.1975676) · 2026-12-17 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-8e68312cdd10`
  query [en] "consent under pressure"
  > By redirecting expiratory airflow through the larynx, it also enables physiological glottic pressure build-up and thereby supports a higher peak cough flow.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Gay Parenthood Through Surrogacy: Reconsidering the Limits of Reproductive Justice and Procreative Rights](https://doi.org/10.52214/w19gbh42) · 2026-12-12 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-b880d063f99f`
  query [en] "consent under pressure"
  > Restrictions on surrogacy may reinforce unequal access to family formation, while the practice itself raises difficult questions about bodily autonomy and consent.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Platelet activation, aggregation, and morphology in human whole blood exposed to histotripsy: flow cytometry, imaging flow cytometry, and light transmission agg](https://doi.org/10.6084/m9.figshare.c.8923591) · 2026-12-18 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-dca9cba9701c`
  query [en] "consent under pressure"
  > Venous blood was drawn from healthy adult volunteers under University of Chicago IRB #19-1300 with written informed consent, and collected in 3.2% sodium citrate.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Mathematical Competence and Decision-Making Skills in Business Education: The Mediating Role of Analytical Reasoning](https://doi.org/10.5281/zenodo.25087890) · 2026-12-09 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-dea93b0cd63f`
  query [en] "mediator competency assessment"
  > The mathematical competence was assessed by mathematical literacy, quantitative reasoning, statistical understanding, problem solving, the analytical reasoning was assessed by logical reasoning, critical thinking, data interpretation, and the decision making was assessed by problem evaluation, risk assessment, strategic ability for [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### GR-0007
applies_to G-27671be11f1e, G-eb84305e61d0 · gap OPEN · TERM_ONLY 59 more in term_only.json

- [Why Does 1 − 0.1 × 10 Produce a Negative Result? Part I: Two Answers to the Same Expression](https://doi.org/10.6084/m9.figshare.35260372) · 2026-12-09 · lang zh · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route STUDY · openalex · `C-7caef1b5809b`
  query [zh] "可复现性"
  > 本文通过一个虚构的工业控制故障场景，分析IEEE 754 浮点运算中融合乘加（Fused Multiply-Add，FMA）与分步乘加的舍入差异，以及这种差异对软件分支判断的影响。文章结合AMD64和AArch64 指令集、C 语言表达式收缩规则及binary64 数值算例，讨论实现定义行为、未定义行为与逐比特可复现性之间的区别，并提出将数值正确性验证与业务行为验证分离的回归测试方案
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [一个地震触发假说的可复现检验框架——带下界的否定、判据锁定与伪影识别,以气压—气流构型为例](https://doi.org/10.5281/zenodo.24993672) · 2026-12-09 · lang zh · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route STUDY · openalex · `C-cb21183fe286`
  query [zh] "可复现性"
  > 关键词:触发假说;否定性结果;最小可检测效应;随机对照;伪影识别;可复现性 配套数据与代码:本文全部样本表、合并目录、各通道分项结果与分析脚本,已作为独立数据集存档于 Zenodo,DOI 10.5281/zenodo.24991136。
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [An Early-Killed Four-Arm Parallel Model Against a Linear Order-Book Baseline for Short-Horizon Cryptocurrency Volatility: Exploratory Findings](https://doi.org/10.5281/zenodo.25132253) · 2026-12-12 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-c3ce64862deb`
  query [en] "silent model updates"
  > Purpose: We test, in exploratory development, whether a parallel model of 4 distinct neural arms reading a limit order book outperforms fixed baselines in forecasting short-horizon realised variance of BTC and ETH on Hyperliquid under quasi-likelihood (QLIKE) loss.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### NF2
applies_to G-1f03e19503db · gap OPEN · TERM_ONLY 104 more in term_only.json

- [Context-aware management of data-quality faults in manufacturing digital twins: an executable ontology combining OWL, SWRL and SHACL](https://doi.org/10.21203/rs.3.rs-12078251/v1) · 2026-12-22 · lang VOID · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route STUDY · europepmc+openalex · `C-a6b1e8ef3026`
  query [en] "PROV-O" (+1 more)
  > OWL 2 provides the semantics and the alignment with SOSA/SSN, DQV and PROV-O, 20 SWRL rules encode the decision policy, and SHACL aggregates candidate actions and applies a criticality-aware policy when required quality evidence is missing, which SWRL cannot detect.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### NF4
applies_to G-4a594d6c20ff · gap OPEN · TERM_ONLY 103 more in term_only.json

- [Informational Monism and Modern Fundamental Physics](https://doi.org/10.5281/zenodo.25087815) · 2026-12-11 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-6b29d7337596`
  query [en] "Evidence and Conclusion Ontology"
  > This third volume brings both to the frontier of physics, where the settled and the conjectural meet and where an informational ontology is most tempted to borrow authority it has not earned.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Rebuilding Alexandria: The Architecture of Self-Describing Systems](https://doi.org/10.5281/zenodo.25204467) · 2026-12-14 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-d50260364164`
  query [en] "evidence grading vocabulary"
  > This paper gives that shared pattern one name, shows the evidence for it directly rather than just asserting it, and hands over a working toolkit for building and grading new instances on purpose.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### NF5
applies_to G-ca92400684f7 · gap OPEN · TERM_ONLY 101 more in term_only.json

- [Global Preferences and Antepartum Intentions for Home Birth Among Pregnant Women: A Systematic Review, Random-Effects Meta-Analysis, Risk-of-Bias Appraisal, and](https://doi.org/10.17605/osf.io/k4ags) · 2026-12-19 · lang en · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route STUDY · openalex · `C-90fbb8f8d345`
  query [en] "GRADE certainty"
  > The study also evaluates the methodological quality of the available evidence, assesses between-study heterogeneity, and determines the certainty of evidence using the Grading of Recommendations Assessment, Development and Evaluation (GRADE) approach.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [tvbnet 0.1.0-Rehearsal: A Reproducible Synthetic Dataset and Executable Validation Pipeline for Multilayer Security and Cost–Risk Trade-Offs in Data Transmissio](https://doi.org/10.3390/data11120353) · 2026-12-19 · lang en · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route STUDY · openalex · `C-d39716d1ef4d`
  query [en] "PROV-O"
  > The data artefacts—ten Parquet tables and five leakage-audited manifests with PROV-O lineage, RO-Crate metadata, and SHA-256 manifests—are regenerated and validated by the deposited Python pipeline.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [The Order of Existence and the System Map](https://doi.org/10.5281/zenodo.25084836) · 2026-12-11 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-6bee6a22aef4`
  query [en] "Evidence and Conclusion Ontology"
  > Present integration, historical succession and numerical identity yield different conclusions.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Semantic Grounding 13; The Trust Surface as a Computational Base- Five-Fold Minimality of Consistent Covering Families, the Hierarchy of Understanding Debt, and](https://doi.org/10.5281/zenodo.25110612) · 2026-12-12 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-de55ad07f88c`
  query [en] "Evidence and Conclusion Ontology"
  > Thispaper formalises these two demands as the trust surface and the understandingdebt, and proves four structural conclusions.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### NF8
applies_to G-c043c4987135 · gap OPEN · TERM_ONLY 100 more in term_only.json

- [Global Incidence of Umbilical Cord Prolapse: A Systematic Review, Meta-Analysis, and GRADE Certainty Assessment](https://doi.org/10.17605/osf.io/wgb3y) · 2026-12-13 · lang en · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route STUDY · openalex · `C-d30b5fccfadc`
  query [en] "GRADE certainty"
  > The review incorporates a structured assessment of methodological quality and uses the Grading of Recommendations Assessment, Development and Evaluation (GRADE) approach to evaluate the certainty of evidence supporting the pooled incidence estimates.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Ontology-Mediated Memory Portability Across LLM Engines](https://doi.org/10.5281/zenodo.25016091) · 2026-12-09 · lang en · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route STUDY · openalex · `C-fc6c4929058c`
  query [en] "PROV-O"
  > We contribute (i) a taxonomy of agent memory by portability; (ii) @mem/core, a small OWL extension of PROV-O and SKOS, published in a versioned registry that generates the JSON Schema for extraction and the Model Context Protocol (MCP) tools for [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Designing Tasks and Evaluating Equivalent Reasoning in English Constructed Responses: An Ontology-Based Approach to Item Review and Evidence-Based Scoring](https://doi.org/10.5281/zenodo.25519011) · 2026-12-22 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-d2417b0188f7`
  query [en] "Evidence and Conclusion Ontology"
  > Where in that sentence is the answer to“why”?I propose that item writers describe how a student might reason from evidence to a conclusionbefore they draft the question, then return to that description when scoring.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Multi-Agent AI Framework for Threat Mitigation and Resilience in Machine Learning Systems](https://doi.org/10.1145/3780095) · 2026-12-16 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-e1f1085f11a1`
  query [en] "Evidence and Conclusion Ontology"
  > A multi-agent reasoning system with enhanced RAG—powered by ChatGPT-4o (temperature 0.4)—automatically extracts TTPs, vulnerabilities, and lifecycle stages from over 300 scientific articles using evidence-grounded reasoning.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Grading the Fork Decision: The Exact Pair, the Three Times, and the Indicators That Are Records, Not Targets](https://doi.org/10.5281/zenodo.25116192) · 2026-12-12 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-ecd0b6dd6bce`
  query [en] "GRADE certainty"
  > First reported findings: A fork decision is graded by an exact pair, never a fused score — an efficiency pair (the two presented totals and their difference) and an uncertainty pair (the split stops, the dissent ratio, and summed MSR).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

## Searched, nothing found (still OPEN)

- CAP-05-CROSS-DISCIPLINE-RESCUE-ROSTER: searched {de:UNSEARCHED-RELIABLY, en:SEARCHED_NONE_FOUND, es:UNSEARCHED-RELIABLY, fr:UNSEARCHED-RELIABLY, ja:UNSEARCHED-RELIABLY, ru:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-09…2026-12-23 · TERM_ONLY 3 (term_only.json)
- CAP-06-STOCKPILE-FACILITY-SURVIVABILITY: searched {en:SEARCHED_NONE_FOUND, it:UNSEARCHED-RELIABLY, ja:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-09…2026-12-23
- CAP-07-GRID-COUPLING: searched {en:SEARCHED_NONE_FOUND, es:UNSEARCHED-RELIABLY, ja:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-09…2026-12-23 · TERM_ONLY 3 (term_only.json)
- CAP-08-DEBRIS-BURIAL-DENOMINATOR: searched {en:SEARCHED_NONE_FOUND, it:UNSEARCHED-RELIABLY, ja:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-09…2026-12-23
- STR-04-UNDERGROUND-FACILITY-DYNAMICS: searched {de:UNSEARCHED-RELIABLY, en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ru:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-09…2026-12-23 · TERM_ONLY 2 (term_only.json)
- SUB-01-FILL-INVENTORY: searched {de:UNSEARCHED-RELIABLY, en:SEARCHED_NONE_FOUND, es:UNSEARCHED-RELIABLY, fr:UNSEARCHED-RELIABLY, it:UNSEARCHED-RELIABLY, ja:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-09…2026-12-23 · TERM_ONLY 71 (term_only.json)
- SUB-06-VOID-LOCATION: searched {de:UNSEARCHED-RELIABLY, en:SEARCHED_NONE_FOUND, es:UNSEARCHED-RELIABLY, fr:UNSEARCHED-RELIABLY, it:UNSEARCHED-RELIABLY, ru:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-09…2026-12-23 · TERM_ONLY 1 (term_only.json)
- TRA-01-MUTUAL-ALTERNATE: searched {en:SEARCHED_NONE_FOUND, es:UNSEARCHED-RELIABLY, fr:UNSEARCHED-RELIABLY, it:UNSEARCHED-RELIABLY, ja:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-09…2026-12-23 · TERM_ONLY 1 (term_only.json)
- TRA-03-RIVER-CHANNEL-GEOMETRY: searched {en:SEARCHED_NONE_FOUND, es:UNSEARCHED-RELIABLY, fr:UNSEARCHED-RELIABLY, it:UNSEARCHED-RELIABLY, ja:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-09…2026-12-23 · TERM_ONLY 1 (term_only.json)
- TRA-04-RUNWAY-AND-NODE: searched {en:SEARCHED_NONE_FOUND, es:UNSEARCHED-RELIABLY, fr:UNSEARCHED-RELIABLY, it:UNSEARCHED-RELIABLY, ja:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-09…2026-12-23 · TERM_ONLY 1 (term_only.json)
- CFA_001: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-09…2026-12-23 · TERM_ONLY 56 (term_only.json)
- CFA_002: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-09…2026-12-23 · TERM_ONLY 53 (term_only.json)
- CFA_003: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-09…2026-12-23 · TERM_ONLY 53 (term_only.json)
- CFA_004: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-09…2026-12-23 · TERM_ONLY 53 (term_only.json)
- CFA_006: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-09…2026-12-23 · TERM_ONLY 53 (term_only.json)
- CFA_007: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-09…2026-12-23 · TERM_ONLY 53 (term_only.json)
- CFA_010: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-09…2026-12-23 · TERM_ONLY 53 (term_only.json)
- CFA_011: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-09…2026-12-23 · TERM_ONLY 53 (term_only.json)
- CFA_014: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-09…2026-12-23 · TERM_ONLY 53 (term_only.json)
- CFA_015: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-09…2026-12-23 · TERM_ONLY 53 (term_only.json)
- CFA_016: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-09…2026-12-23 · TERM_ONLY 53 (term_only.json)
- CFA_017: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-09…2026-12-23 · TERM_ONLY 53 (term_only.json)
- CFA_018: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-09…2026-12-23 · TERM_ONLY 53 (term_only.json)
- CFA_019: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-09…2026-12-23 · TERM_ONLY 53 (term_only.json)
- CFA_021: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-09…2026-12-23 · TERM_ONLY 53 (term_only.json)
- CFA_022: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-09…2026-12-23 · TERM_ONLY 53 (term_only.json)
- CFA_024: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-09…2026-12-23 · TERM_ONLY 54 (term_only.json)
- CFA_026: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-09…2026-12-23 · TERM_ONLY 53 (term_only.json)
- CFA_028: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-09…2026-12-23 · TERM_ONLY 53 (term_only.json)
- CFA_029: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-09…2026-12-23 · TERM_ONLY 53 (term_only.json)
- CFA_030: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-09…2026-12-23 · TERM_ONLY 53 (term_only.json)
- CFA_032: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-09…2026-12-23 · TERM_ONLY 53 (term_only.json)
- CFA_034: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-09…2026-12-23 · TERM_ONLY 53 (term_only.json)
- CFA_035: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-09…2026-12-23 · TERM_ONLY 53 (term_only.json)
- CFA_037: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-09…2026-12-23 · TERM_ONLY 53 (term_only.json)
- CFA_038: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-09…2026-12-23 · TERM_ONLY 53 (term_only.json)
- CFA_039: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-09…2026-12-23 · TERM_ONLY 53 (term_only.json)
- CFA_040: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-09…2026-12-23 · TERM_ONLY 53 (term_only.json)
- CFA_041: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-09…2026-12-23 · TERM_ONLY 53 (term_only.json)
- CFA_042: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-09…2026-12-23 · TERM_ONLY 53 (term_only.json)
- CFA_043: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-09…2026-12-23 · TERM_ONLY 56 (term_only.json)
- CFA_044: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-09…2026-12-23 · TERM_ONLY 53 (term_only.json)
- CFA_048: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-09…2026-12-23 · TERM_ONLY 53 (term_only.json)
- CFA_049: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-09…2026-12-23 · TERM_ONLY 53 (term_only.json)
- CFA_051: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-09…2026-12-23 · TERM_ONLY 53 (term_only.json)
- CFA_052: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-09…2026-12-23 · TERM_ONLY 53 (term_only.json)
- CFA_053: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-09…2026-12-23 · TERM_ONLY 53 (term_only.json)
- CFA_054: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-09…2026-12-23 · TERM_ONLY 53 (term_only.json)
- HVD_001: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ru:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-09…2026-12-23 · TERM_ONLY 8 (term_only.json)
- HVD_002: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ru:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-09…2026-12-23 · TERM_ONLY 8 (term_only.json)
- HVD_003: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ru:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-09…2026-12-23 · TERM_ONLY 8 (term_only.json)
- HVD_004: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ru:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-09…2026-12-23 · TERM_ONLY 8 (term_only.json)
- HVD_005: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ru:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-09…2026-12-23 · TERM_ONLY 8 (term_only.json)
- HVD_007: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ru:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-09…2026-12-23 · TERM_ONLY 8 (term_only.json)
- HVD_008: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ru:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-09…2026-12-23 · TERM_ONLY 8 (term_only.json)
- HVD_009: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ru:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-09…2026-12-23 · TERM_ONLY 8 (term_only.json)
- HVD_010: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ru:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-09…2026-12-23 · TERM_ONLY 8 (term_only.json)
- HVD_011: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ru:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-09…2026-12-23 · TERM_ONLY 8 (term_only.json)
- RVC_002: searched {de:UNSEARCHED-RELIABLY, en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ru:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-09…2026-12-23 · TERM_ONLY 28 (term_only.json)
- RVC_003: searched {de:UNSEARCHED-RELIABLY, en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ru:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-09…2026-12-23 · TERM_ONLY 28 (term_only.json)
- RVC_005: searched {de:UNSEARCHED-RELIABLY, en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ru:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-09…2026-12-23 · TERM_ONLY 28 (term_only.json)
- NF1: searched {en:SEARCHED_NONE_FOUND}, window 2026-12-09…2026-12-23 · TERM_ONLY 106 (term_only.json)
- NF3: searched {en:SEARCHED_NONE_FOUND}, window 2026-12-09…2026-12-23 · TERM_ONLY 105 (term_only.json)
- NF6: searched {en:SEARCHED_NONE_FOUND}, window 2026-12-09…2026-12-23
- NF7: searched {en:SEARCHED_NONE_FOUND}, window 2026-12-09…2026-12-23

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
