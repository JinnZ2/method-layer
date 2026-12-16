# Gap search 2026-12-02 … 2026-12-16 (PROPOSED, unreviewed)

Every row is a CANDIDATE: lexical match on title + abstract, read depth SNIPPET/ABSTRACT,
so CANDIDATE is the ceiling. Order within a gap (declared sort key, not relevance): basis
queries_en before term_set, then match strength PHRASE_IN_TITLE > ALL_IN_TITLE >
PHRASE_IN_ABSTRACT > ALL_IN_TITLE_PLUS_ABSTRACT. Audit decides FILLED / PARTIAL / reject (with reason) in
`search/audit.jsonl`; this file is never edited by the loop. A gap with nothing found is
still OPEN: "searched {langs, venues, date}", never "no evidence exists".

```
records 120 · jobs 1768 · saved 1768 · NOT_RUN 0 · returned 15945 · matched 1868 · candidates 466 on 68 records · TERM_ONLY 6140 (term_only.json)
removed {"NO_MATCH": 13883, "NO_TITLE": 182, "OUT_OF_WINDOW": 12, "SEEN_IN_EARLIER_RUN": 0}
language states {"CANDIDATES": 109, "SEARCHED_NONE_FOUND": 65, "UNSEARCHED-RELIABLY": 397}
OpenAlex RUN
```

## Candidates per gap

### CAP-01-STAGING-AS-PRODUCTION
applies_to G-f3813f56b2af · gap OPEN · TERM_ONLY 50 more in term_only.json

- [BOUNDARY OMEGA AMFPC-040 — Universal Priority Protection, Love and Financial Continuity, Living Brain Interoperability, Cross-Domain Recoverability and Conceptu](https://doi.org/10.5281/zenodo.25159032) · 2026-12-13 · lang en · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-6657ab773150`
  query [en] "emergency production capacity" (+1 more)
  > Its principal objective is to preserve human dignity, life, identity, autonomy, freedom, legitimate entitlement, authorship, peace, accessibility and recoverable future possibilities across institutional, technological, financial and societal transformations.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Más allá de la eficiencia: la inteligencia artificial generativa como objeto para la renovación de la teoría económica y social](https://doi.org/10.24197/0x36fk82) · 2026-12-11 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-6a8a3e0d0995`
  query [es] "capacidad productiva de emergencia"
  > El presente trabajo examina el impacto de la Inteligencia Artificial Generativa (IAG) desde una perspectiva que trasciende su mera eficiencia técnica o productiva, proponiéndola como un objeto central para la renovación de la teoría económica y social contemporánea.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [FROM EMERGENCY RELIEF TO STRATEGIC RECOVERY: SME POLICY AND NATIONAL SECURITY IN UKRAINE](https://openalex.org/W7250817670) · 2026-12-11 · lang uk · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-efc02e45c624`
  query [en] "emergency production capacity"
  > The proposed contribution is a differentiated transition architecture: emergency relief protects continuity, reconnection rebuilds economic relationships, and transformation develops future productive capacity.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CAP-02-CAPABILITY-ON-RAMP
applies_to G-c343a45ae60c · gap OPEN · TERM_ONLY 41 more in term_only.json

- [Managing loss-averse supplier defaults in production capacity reserves for emergency supplies via government penalty](https://doi.org/10.1051/ro/2026127) · 2026-12-03 · lang en · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route WATCH · crossref+openalex · `C-532ef1e13188`
  query [en] "emergency production capacity" (+1 more)
  > Production capacity reserves for emergency supplies under public-private framework agreements (PPFAs) are critical to enhancing emergency response capacity.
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
- [Civil Liability for Climate-Induced Damage in Pakistan: Legal Barriers and Reform Pathways for Protecting Marginalised Communities](https://doi.org/10.63544/ijss.v5i6.351) · 2026-12-04 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-976065330f20`
  query [en] "disaster support agreements"
  > Supporting women’s land rights and strengthening their economic role to improve recovery, rebuilding, and long-term development after disasters in Pakistan.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Seq 387_ Beyond Waiting for Ambient R = 0: Immediately Deployable Hybrid Low-Loss Infrastructure Unifying 300 K Spintronics, Silicon Photonics, and Room-Tempera](https://doi.org/10.5281/zenodo.25165849) · 2026-12-13 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-a49826999483`
  query [en] "disaster support agreements"
  > [English Abstract] Extending Seq 386_ (DOI: 10.5281/zenodo.25165408), which identified phase-stiffness-engineered cuprate/nickelate superlattices as the highest-viability long-term pathway toward practical ambient-pressure room-temperature superconductivity, this monograph formalizes the immediately deployable engineering counterpart: a functional-separation hybrid architecture that achieves near-superconducting energy efficiency, ultra-low [TRUNCATED]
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
applies_to G-890b01039c33 · gap OPEN · TERM_ONLY 46 more in term_only.json

- [Más allá de la eficiencia: la inteligencia artificial generativa como objeto para la renovación de la teoría económica y social](https://doi.org/10.24197/0x36fk82) · 2026-12-11 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route ASSEMBLY · openalex · `C-1c96b7e94678`
  query [es] "capacidad productiva de emergencia"
  > El presente trabajo examina el impacto de la Inteligencia Artificial Generativa (IAG) desde una perspectiva que trasciende su mera eficiencia técnica o productiva, proponiéndola como un objeto central para la renovación de la teoría económica y social contemporánea.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Policy strategies for overseas grain asset acquisition and domestic supply integration in South Korea: a review.](https://doi.org/10.5187/jast.2600154) · 2026-12-11 · lang eng · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · europepmc · `C-3612b468aa51`
  query [en] "emergency production capacity"
  > Furthermore, the study emphasizes the importance of strengthening global value chains by expanding investment beyond production to include processing, distribution, and logistics.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [BOUNDARY OMEGA AMFPC-040 — Universal Priority Protection, Love and Financial Continuity, Living Brain Interoperability, Cross-Domain Recoverability and Conceptu](https://doi.org/10.5281/zenodo.25159032) · 2026-12-13 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-481035301100`
  query [en] "emergency production capacity"
  > The architecture distinguishes affection from financial obligation, responsibility from financial capacity, entitlement from custody, and funding commitments from cleared and lawfully accessible resources.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Civil Liability for Climate-Induced Damage in Pakistan: Legal Barriers and Reform Pathways for Protecting Marginalised Communities](https://doi.org/10.63544/ijss.v5i6.351) · 2026-12-04 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-6c30dd701e5b`
  query [en] "disaster support agreements"
  > Supporting women’s land rights and strengthening their economic role to improve recovery, rebuilding, and long-term development after disasters in Pakistan.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Fake Social Media Profile Detection Using Machine Learning](https://doi.org/10.48175/ijarsct-41741) · 2026-12-11 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-962a7f38f396`
  query [en] "surge manufacturing"
  > Online social networks have reshaped how individuals communicate, build communities, and promote businesses, yet this rapid expansion has also fueled a surge in deceptive and automated accounts.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Crowd Dynamics and Individual Criminal Attribution: Causation, Foreseeability, and the Limits of Liability in Mass-casualty Events](https://doi.org/10.6084/m9.figshare.35221375) · 2026-12-04 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-a3842026620e`
  query [en] "emergency production capacity"
  > Fatal outcomes may emerge from the interaction of pedestrian density, constrained space, counterflows, organizational decisions, inadequate emergency responses, and failures of communication.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [FROM EMERGENCY RELIEF TO STRATEGIC RECOVERY: SME POLICY AND NATIONAL SECURITY IN UKRAINE](https://openalex.org/W7250817670) · 2026-12-11 · lang uk · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-c2a553f27977`
  query [en] "emergency production capacity"
  > The proposed contribution is a differentiated transition architecture: emergency relief protects continuity, reconnection rebuilds economic relationships, and transformation develops future productive capacity.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CAP-04-RESPONDER-SCENARIO-MISMATCH
applies_to G-7b27f6d79b75 · gap OPEN · TERM_ONLY 23 more in term_only.json

- [Prioritizing Satellite Technology Investment for Low-Carbon and Resource-Efficient Humanitarian Logistics Using Fuzzy Multi-Criteria Decision Analysis](https://doi.org/10.56578/jgelcd050205) · 2026-12-04 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route REANALYSIS · crossref · `C-03b82c300e10`
  query [en] "humanitarian logistics"
  > Satellite services keep relief logistics running in these conditions, but budgets rarely allow remote sensing, navigation, communication and tracking to be expanded together.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [ANÁLISE DOS REGISTROS DE DESASTRES NATURAIS NO NORDESTE BRASILEIRO (2021–2025) NO S2ID: CONTRIBUIÇÕES PARA A LOGÍSTICA HUMANITÁRIA](https://doi.org/10.29327/18097189-33.1663571) · 2026-12-15 · lang VOID · SNIPPET · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · crossref · `C-0710d556c16b`
  query [pt] "logística humanitária"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [T-BIRRD: Transforming the Future of Military and Humanitarian Logistics](https://doi.org/10.1353/jfq.2025.a1003045) · 2026-12-07 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route REANALYSIS · crossref · `C-2e75cce3ff71`
  query [en] "humanitarian logistics"
  > Abstract: Terrestrial Based Inserted Rocket Resource Delivery (T-BIRRD), Also Known as “Rocket Cargo” or “Point to Point Delivery”, represents a significant leap in the field of logistics, leveraging the capabilities of large commercial rockets to enhance the responsiveness and effectiveness [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Métodos de Otimização na Logística Humanitária em Desastres: Uma Revisão Bibliométrica e Sistemática](https://doi.org/10.29327/18097189-33.1665161) · 2026-12-15 · lang VOID · SNIPPET · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · crossref · `C-45bbc06dccdf`
  query [pt] "logística humanitária"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [CUSTOMS AND LOGISTICS SUPPORT FOR THE DELIVERY OF HUMANITARIAN AID AND EXPORT CARGO WITHIN THE EAEU](https://doi.org/10.36871/ek.up.p.r.2026.09.12.018) · 2026-12-05 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route REANALYSIS · crossref · `C-b55f2b2456c9`
  query [en] "humanitarian logistics"
  > The article examines the features of customs and logistics support for two different flows within the Eurasian Economic Union: humanitarian aid and commercial exports.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [FROM EARTH TO OTHER WORLDS: LAJA OMNIVERSE A Unified Multi-Environment Mobility Framework and Planet-Specific Adaptation Pathway for Mars, Venus, Jupiter, and N](https://doi.org/10.5281/zenodo.25166063) · 2026-12-13 · lang en · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-53aa3b33bb26`
  query [en] "humanitarian logistics"
  > Beyond transportation, the research investigates potential applications in disaster response, humanitarian logistics, environmental monitoring, riverbank protection, carbon capture, air-pollution mitigation and sustainable mobility.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Introducing LAJA OMNIVERSE — From the Depths of Water to the Dreams of Distant Worlds. Reimagining the Future of Transportation Across Land, Water, Air and Beyo](https://doi.org/10.5281/zenodo.25119386) · 2026-12-12 · lang en · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-874e87db69cc`
  query [en] "humanitarian logistics"
  > Beyond Transportation — Technology for Humanity and Nature The proposed environmental modules explore: • 50–80% reduction in local river-wave energy.• Above 99.95% particulate filtration efficiency.• Atmospheric CO₂ capture.• Thermal regulation and noise reduction.• Disaster rescue, humanitarian logistics and environmental monitoring.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [IVU-M DEMATEL-TOPSIS: ferramenta para o Índice de Vulnerabilidade Urbana Microterritorial / tool for the Micro-territorial Urban Vulnerability Index](https://doi.org/10.5281/zenodo.24750460) · 2026-12-02 · lang pt · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-8e1d132b14dd`
  query [en] "humanitarian logistics" (+1 more)
  > Desenvolvida a partir da dissertação de mestrado de Priscila Duarte Sartor Martins no Programa de Pós-Graduação em Engenharia Urbana (PEU) da Universidade Estadual de Maringá, no âmbito do grupo de pesquisa GLHUD – Gestão da Logística Humanitária, Urbana e de [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [VESTIMENTA DE RESPOSTA IMEDIATA PARA CRISES HUMANITÁRIAS](https://openalex.org/W7248917793) · 2026-12-07 · lang pt · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-9e1cceac8497`
  query [pt] "logística humanitária"
  > Os resultados preliminares demonstraram potencial de aplicação da vestimenta como ferramenta de primeiro auxílio em contextos de logística humanitária, apresentando eficiência térmica e relativa praticidade de uso.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Global Disaster Forecasting: A Long-Term Analysis of EM-DAT Records](https://doi.org/10.3390/logistics10120307) · 2026-12-14 · lang en · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-ef3415db2353`
  query [en] "humanitarian logistics"
  > Background: The increasing frequency and complexity of disasters have intensified the need for robust forecasting methods capable of supporting humanitarian logistics, disaster preparedness, and supply chain resilience.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [The Strait of Hormuz as a global health equity issue](https://doi.org/10.3389/ijph.2026.1610537) · 2026-12-11 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-3b0216678668`
  query [en] "humanitarian logistics"
  > and the logistics of medical devices and essential medicines all depend on stable energy supplies and transport networks.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [A predict-then-optimize framework for commercial-humanitarian airlift assignments under operational uncertainty](https://doi.org/10.48550/arxiv.2612.18744) · 2026-12-11 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-5b5af5e479b7`
  query [en] "humanitarian logistics"
  > Humanitarian organizations face a high degree of uncertainty in delivering aid to disaster-affected regions, particularly when relying on commercial air carriers for the middle-mile transportation.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Commerce mondial et crises climatiques : démêler les écheveaux. Canaux de transmission et enjeux pour le Mali](https://doi.org/10.83817/rfreg.v7i12.3193) · 2026-12-15 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-7c65ab58810b`
  query [fr] "logistique de crise"
  > Pour le Mali, l’exposition est d’abord physique et logistique plutôt que réglementaire, le mécanisme européen d’ajustement carbone aux frontières ne couvrant pas ses principales exportations.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Una media potenza pragmatica? La diplomazia economica italiana nel Mediterraneo allargato (1990–2025).](https://openalex.org/W7247491490) · 2026-12-10 · lang it · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-9a5a75d22cf7`
  query [en] "humanitarian logistics"
  > The main sources include the Italian Ministry of Foreign Affairs and International Cooperation’s ATRIO database of international agreements, ISTAT and UN Comtrade trade statistics, Bank of Italy data on foreign direct investment, OpenAID data on development cooperation, Eurostat logistics indicators, [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [A predict-then-optimize framework for commercial-humanitarian airlift assignments under operational uncertainty](http://arxiv.org/abs/2612.18744v1) · 2026-12-11 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · arxiv · `C-c605930bb18d`
  query [en] "humanitarian logistics"
  > Humanitarian organizations face a high degree of uncertainty in delivering aid to disaster-affected regions, particularly when relying on commercial air carriers for the middle-mile transportation.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [L’incendie de l’usine Lubrizol et des entrepôts Normandie-Logistique](https://doi.org/10.3917/admi.291.0045) · 2026-12-08 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · crossref · `C-f591bc56df87`
  query [fr] "logistique de crise"
  > À cet égard, l’incendie de l’usine Lubrizol et des entrepôts Normandie-Logistique survenu à Rouen en 2019 constitue un exemple remarquable de ce rapport singulier de la population au risque technologique et plus largement à la culture du risque.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### SCR-01-TERRAIN-IMPOUNDMENT-SCREEN
applies_to G-8d6af07ac3a2 · gap OPEN · TERM_ONLY 41 more in term_only.json

- [Surficial displacement time series data of Barry Arm landslide, Prince William Sound, Alaska, derived from ground-based synthetic aperture radar data for snow-f](https://doi.org/10.5066/p14rjuo8) · 2026-12-14 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY,WATCH · openalex · `C-2f3aff78ce86`
  query [en] "landslide-generated tsunami"
  > Catastrophic failure of the landslide has the potential to generate a tsunami with life-threatening waves in nearby fjords, including the port town of Whittier, 60 km from the landslide (Barnhart and others, 2021; Dai and others, 2020).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Dataset associated with the article: Enhancing flood susceptibility mapping with urban information: Evidence from four classifiers in São Paulo, Brazil](https://doi.org/10.5281/zenodo.25028459) · 2026-12-10 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY,WATCH · openalex · `C-78cc8694c6e6`
  query [en] "slope above reservoir"
  > The repository also includes vector data on political and administrative boundaries, training points, drainage networks, water bodies, reservoirs, flood susceptibility maps, and figures used in both the scientific article and its supplementary material.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Finite-Window Wave-Residence Obstructions, Rotational Transverse Inertia, Two-Quadrature Scattering Band Laws, and Charge-Isolating Angular Delay in the Determi](https://doi.org/10.5281/zenodo.25234704) · 2026-12-15 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY,WATCH · openalex · `C-90a249056a3e`
  query [en] "impulse wave"
  > Continuing Paper LXXXVI (10.5281/zenodo.25230482, Concept DOI 10.5281/zenodo.25230481), this lightweight Markdown-only monograph Paper LXXXVII consolidates four consecutive sealed preregistered primary packages — Package 326 (3c0d4da55, prereg d3d84488d, stages 6b62e7cc5, 8e4dbf061, 14f8624c4, 9abe441dd, 55a155434, 48e99616b, c90f603a1, 39b1b8afd, parent cf72bae47), Package 327 (1fcead718, [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Infinitely many speed extrema along the main branch of finite-depth solitary water waves](https://doi.org/10.5281/zenodo.24900252) · 2026-12-12 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY,WATCH · openalex · `C-d31f9915c1b9`
  query [en] "impulse wave"
  > Additional results (each labelled in the article with its review status): sharper effective enclosures, for example at least five strict speed maxima and at least five strict speed minima on (e^−58, π/6), and disjoint intervals each containing a maximum and [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### SCR-02-HAZARD-CLASS-CURRENCY
applies_to G-7d62d5686c51 · gap OPEN · TERM_ONLY 81 more in term_only.json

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
- [FUNDAÇÕES EM BARRAGENS: ASPECTOS GEOTÉCNICOS, ESTABILIDADE E SEGURANÇA ESTRUTURAL](https://doi.org/10.56579/7cs10b12) · 2026-12-02 · lang pt · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · crossref+openalex · `C-3fd0d029c057`
  query [pt] "segurança de barragens" (+1 more)
  > As fundações de barragens constituem elemento crítico para a segurança e o desempenho de estruturas hidráulicas, uma vez que transferem cargas elevadas e devem resistir à percolação, à erosão interna e a esforços sísmicos.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Cascade-Up Rupture Growth Model Controlled by Fault-Plane Instability](https://doi.org/10.22541/essoar.15013655/v1) · 2026-12-10 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · crossref · `C-4cadf4d6696d`
  query [fr] "rupture en cascade"
  > Recent studies suggest that earthquakes originate as very tiny ruptures, growing self-similarly and stochastically through random cascade-up processes (e.g., Ide & Aochi, 2005).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Seysmik xavfsizlik va gidrotexnika inshootlarining barqarorligi Seismic safety and stability of hydraulic engineering structures Сейсмическая безопасность и уст](https://doi.org/10.65322/ce.4m32025.02) · 2026-12-03 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · crossref · `C-8ad704782907`
  query [ru] "безопасность гидротехнических сооружений"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [INTEGRATED HYDROLOGICAL – HYDRAULIC MODELING FOR DAM BREAK FLOOD HAZARD ASSESSMENT USING SATELLITE RAINFALL DATA: A CASE STUDY OF MENINTING DAM](https://doi.org/10.21163/gt_2027.221.18) · 2026-12-03 · lang en · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route LOOKUP · openalex · `C-367b8d575f74`
  query [en] "emergency action plan"
  > An Emergency Action Plan (EAP) for dam failure is an essential component of reservoir safety management, providing clear operational procedures for responding to emergency conditions.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [CLASSIFICAÇÃO DE BARRAGENS: UMA ABORDAGEM BASEADA EM CATEGORIAS DE RISCO E DANOS POTENCIAIS ASSOCIADOS](https://doi.org/10.23900/2359-1552v15n13-25-2026) · 2026-12-07 · lang pt · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · crossref+openalex · `C-36c8a980f069`
  query [pt] "segurança de barragens" (+1 more)
  > Também foram examinados dados do Sistema Nacional de Informações sobre Segurança de Barragens (SNISB), o Relatório de Segurança de Barragens da Agência Nacional de Águas e Saneamento Básico (ANA) e a sensibilidade da classificação a variações nos parâmetros.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [PROHÍDRICO: APOIO DA FADEX À SECRETARIA DE ESTADO DO MEIO AMBIENTE E RECURSOS HÍDRICOS DO PIAUÍ NO TERCEIRO CICLO DO PROGESTÃO (2024-2025)](https://doi.org/10.70773/revistatopicos/796072314) · 2026-12-03 · lang pt · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · openalex · `C-5a3429cb51fb`
  query [pt] "segurança de barragens"
  > No estudo de caso único, qualitativo e descritivo, a análise documental abrangeu os dados oficiais do projeto, a legislação federal de recursos hídricos e de segurança de barragens e documentos da Agência Nacional de Águas e Saneamento Básico, e a [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Déterminants de l’Adoption de l’Autodépistage du VIH et de l’Orientation Vers les Soins Chez les Populations Clés à Yaoundé](https://doi.org/10.67260/achs.v1i4.8235) · 2026-12-07 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · openalex · `C-0784b8f264df`
  query [fr] "rupture en cascade"
  > L’auto-dépistage du VIH (ADVIH) élargit l’accès au dépistage des populations clés, mais les déterminants de sa non-adoption et des ruptures de la cascade de soins restent peu documentés au Cameroun.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [The Kagbeni flood event (August 13, 2023), Mustang District (Nepal): Triggers, sediment cascades, aggravating infrastructures and disaster risk management](https://hal.science/hal-05897773v1) · 2026-12-07 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · hal · `C-1e5d37b07b1a`
  query [fr] "rupture en cascade"
  > Vu le contexte géomorphologique, nous avons considéré que cette inondation fut déclenchée par la rupture d’un lac de barrage formé par un glissement, dont l'existence et le site furent confirmés en amont par l'analyse des séries temporelles de cohérence d’images [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Global Holistic Practicality & Aptitude Development System (GHPADS): A Simple 1:1 Plan to Fix Global Education](https://doi.org/10.5281/zenodo.25184944) · 2026-12-14 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route LOOKUP · openalex · `C-27d8daae14de`
  query [en] "emergency action plan"
  > Disaster and Emergency Survival: Fast, smart action during fires, earthquakes, drowning, and car accidents.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [DESCOMISSIONAMENTO E DESCARACTERIZAÇÃO DE BARRAGENS ALTEADAS A MONTANTE: DESAFIOS GEOTÉCNICOS E MECANISMOS DE INSTABILIDADE DURANTE AS INTERVENÇÕES](https://doi.org/10.66104/ty3qtf11) · 2026-12-08 · lang pt · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · openalex · `C-2840484fa788`
  query [pt] "segurança de barragens"
  > A descaracterização de barragens de rejeitos alteadas a montante tornou-se uma exigência normativa no Brasil após os rompimentos de Fundão, em 2015, e de B1, em 2019, e envolve intervenções que podem alterar tensões, fluxo de água e estabilidade das [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [MONITORAMENTO DA RECUPERAÇÃO AMBIENTAL DO RIO PARAOPEBA PÓS-DESASTRE DA BARRAGEM DE REJEITOS B-I NA MINA DO CÓRREGO DO FEIJÃO](https://doi.org/10.70773/revistatopicos/796272019) · 2026-12-03 · lang pt · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · openalex · `C-38a14a01b2ca`
  query [pt] "segurança de barragens"
  > Diante do cenário analisado, a concretização das metas de sustentabilidade propostas no Plano Nacional de Mineração 2030 mostra-se desafiadora, e os desastres ambientais ressaltam a necessidade de maior atenção à segurança e ao licenciamento ambiental das barragens.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Un modelo inédito de acoplamiento entre micro-centrales de flujo continuo en túnel, almacenamiento gravitacional en galerías mineras inundadas y refrigeración d](https://doi.org/10.5281/zenodo.25165475) · 2026-12-13 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · openalex · `C-39d3ec85f7e2`
  query [es] "seguridad de presas"
  > Para garantizar una reserva estratégica de seguridad superior al 𝟐𝟎 % (𝟏𝟗.𝟐𝟑𝟐,𝟒 𝐆𝐖𝐡/𝐚ñ𝐨), el sistema requiere alcanzar una generación firme y gestionable de 𝟏𝟗.𝟐𝟓𝟎 𝐆𝐖𝐡/𝐚ñ𝐨.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Addendum au Tome I — Dynamique de Nucléation, Verrouillage Orthogonal à π/2 et Genèse des Deux Feuillets Bibranaires](https://doi.org/10.5281/zenodo.25132917) · 2026-12-12 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · openalex · `C-3d94b6a44e65`
  query [fr] "rupture en cascade"
  > À partir d'un espace-temps ambiant à cinq dimensions asymptotiquement plat (R^{1,4}) initialement silencieux (θ = 0) et peuplé de fluctuations de phase abéliennes U(1) « sans volume » topologique (V_top = 0), nous formalisons la cascade causale conduisant au dédoublement [TRUNCATED]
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
- [Safer Hydropower Development in High mountain Asia (Integrating Hazard and Exposure Assessment)](https://doi.org/10.60566/5q9r9-2wj72) · 2026-12-02 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route LOOKUP · openalex · `C-eedd4bcf2822`
  query [en] "hazard classification"
  > The central aim of this work is to establish a practical, multi-hazard and exposure-integrated risk assessment framework that bridges Earth observation data, geotechnical and numerical modeling, and stakeholder decision-making, enabling safer site selection, resilient engineering design, and proactive operational management [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### SCR-03-IMPOUNDMENT-STORAGE-LOSS
applies_to G-d20d753eddc2 · gap OPEN · TERM_ONLY 107 more in term_only.json

- [Monitoring and Modeling Sedimentation Dynamics in River-Tributary Confluences Using Bathymetric Surveying and High-Frequency Remote Sensing Data](https://doi.org/10.13023/etd.2026.501) · 2026-12-14 · lang en · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route LOOKUP,REANALYSIS · openalex · `C-0bff8449d4f9`
  query [en] "bathymetric survey"
  > Sedimentation dynamics within river-tributary confluences vary rapidly on an event timescale, but limitations in current bathymetric surveying practices prevent riverbed mapping at a frequency that can detect depositional changes in response to storm events.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Operational Screening of Water-Quality Deterioration Signals in Treated-Water Storage: A Barrier-Loss Approach](https://doi.org/10.3390/su182412650) · 2026-12-10 · lang en · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route LOOKUP,REANALYSIS · crossref+openalex · `C-effeb6eb5536`
  query [en] "storage loss" (+1 more)
  > This study develops a transparent barrier-loss method that converts routine online monitoring summaries into daily screening information for treated-water storage.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Brief communication: Contrasting bathymetric evolution of supraglacial lakes on Himalayan debris-covered glaciers](https://doi.org/10.5194/egusphere-2026-7462) · 2026-12-16 · lang VOID · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route LOOKUP,REANALYSIS · crossref · `C-66c6149d5e1f`
  query [en] "bathymetric survey"
  > Here, repeat bathymetric surveys spanning more than a decade quantify morphological and volumetric changes in response to varying glacier processes and hydrology.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Dredging an eroding catchment: sediment sources, refill time and restoration priorities for Rasebala (Skanska) Dam, a drought-stressed town water supply in Leso](https://doi.org/10.5281/zenodo.24930013) · 2026-12-07 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route LOOKUP,REANALYSIS · openalex · `C-034024a4cce9`
  query [en] "reservoir sedimentation"
  > This package contains the scripts, gully sample and derived tables for a study of sedimentation in Rasebala (Skanska) Dam.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Greenhouse gas emissions and carbon burial from irrigation canals and reservoirs](https://doi.org/10.1088/2515-7620/aecca5) · 2026-12-09 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route LOOKUP,REANALYSIS · openalex · `C-03a81a0a8ecf`
  query [en] "reservoir sedimentation"
  > Irrigation reservoirs and canals also accumulate carbon (C) through sedimentation of eroded soil and organic matter generated internally from primary production.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Carbon Balance and Sink Capacity of the Zeya Boreal Reservoir as a Natural-Technogenic Ecosystem](https://doi.org/10.23947/2541-9129-2026-10-4-363-371) · 2026-12-04 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route LOOKUP,REANALYSIS · openalex · `C-cbea12716de0`
  query [en] "reservoir sedimentation"
  > Hydropower reservoirs alter the regional greenhouse gas balance.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Dredging an eroding catchment: sediment sources, refill time and restoration priorities for Rasebala (Skanska) Dam, a drought-stressed town water supply in Leso](https://doi.org/10.21203/rs.3.rs-12015130/v1) · 2026-12-09 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route LOOKUP,REANALYSIS · europepmc · `C-cd44dbf9b687`
  query [en] "storage loss"
  > Abstract Small reservoirs that supply towns in southern Africa are losing storage to sediment while droughts become harder to bridge.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Reference Porosity and Permeability Parameters of Paleogene Sandstones Under Sedimentary Facies–Diagenetic Coupling for Preliminary CCUS Screening: A Case Study](https://doi.org/10.3390/pr14233899) · 2026-12-02 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route LOOKUP,REANALYSIS · openalex · `C-cea694e861d5`
  query [en] "reservoir sedimentation"
  > To date, basin-scale assessments of CO2 storage potential commonly apply uniform reservoir petrophysical parameters across the entire stratigraphic interval, thereby overlooking the pronounced reservoir heterogeneity arising from the coupling between sedimentary microfacies and multi-stage burial diagenesis; this practice introduces systematic [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [High temporal resolution in-situ quantification of rainfall-driven sediment deposition in a small semi-arid reservoir using SediMeter SM3A: Evidence from a smal](https://doi.org/10.1016/j.clwat.2026.100358) · 2026-12-04 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route LOOKUP,REANALYSIS · openalex · `C-f771c42f9160`
  query [en] "reservoir sedimentation"
  > Sedimentation progressively reduces reservoir storage, yet the temporal structure of deposition is often obscured when assessment relies mainly on coring and long-term average computations, bathymetric differencing or other techniques that integrate change over comparatively long periods.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### SCR-04-COMPOUND-DESIGN-CASE
applies_to G-d783804623a9 · gap OPEN · TERM_ONLY 167 more in term_only.json

- [Designing a National Multi-Hazard Early Warning System for Weather Hazards in Palestine: A Multi-Stakeholder Adaptive Framework.](https://doi.org/10.21608/ijesr.2026.542966) · 2026-12-03 · lang VOID · ABSTRACT · queries_en · PHRASE_IN_TITLE · gate PASS · route REANALYSIS · crossref · `C-a4c02059d4ca`
  query [en] "multi-hazard" (+1 more)
  > The research problem is that Palestine lacks a centralized and integrated multi-hazard early warning system, despite the growing exposure to droughts, heat waves, and flash floods.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [From Historical Records to Future Flood Extremes: Revealing Uncertainties in Multivariate Compound Flood Design Events](https://doi.org/10.22541/essoar.15013937/v1) · 2026-12-14 · lang VOID · ABSTRACT · queries_en · ALL_IN_TITLE · gate PASS · route REANALYSIS · crossref+openalex · `C-450c8e0a3d3a`
  query [en] "compound event joint probability design" (+2 more)
  > Despite advances in multivariate compound flood modeling, whether historically derived design events can reliably represent future extremes remains uncertain.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Algorithmic management in food delivery work: a modifiable digital determinant of health](https://doi.org/10.3389/fpubh.2026.2007706) · 2026-12-02 · lang en · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-22dfcd8f29e2`
  query [en] "multi-hazard design standard"
  > The five steps are: (1) screen the system, affected groups and hazards; (2) appraise risks with workers using confidential surveys, interviews, operational records and environmental data; (3) assess exposures and outcomes by gender, location, work pattern and multi-apping; (4) recommend [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Participatory action research for a comprehensive multi-level assessment of heat-related illness among Florida's farmworkers.](https://doi.org/10.3389/fpubh.2026.2002896) · 2026-12-11 · lang eng · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · europepmc · `C-7a23e5e4ef2f`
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
- [Psychosocial Risk Factors and Multi-Hazard Resilience: Computational Model, Simulation Data and Reproducibility Materials](https://doi.org/10.17632/bj6rd5v9bf) · 2026-12-09 · lang en · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route REANALYSIS · openalex · `C-471632049fdc`
  query [en] "multi-hazard"
  > This repository contains the computational models, synthetic datasets, simulation scripts, and reproducibility materials supporting the study entitled “Integrating Psychosocial Risk Factors into Multi-Hazard Resilience Assessment: A Bayesian Framework for Human Reliability in Complex Sociotechnical Systems.” The study proposes a dynamic [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Code for: Heat, not soil drought, drives fire danger on both shores of the western Mediterranean: compound hot-dry events, wildfire and post-fire greening in fi](https://doi.org/10.5281/zenodo.25210804) · 2026-12-14 · lang en · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route REANALYSIS · openalex · `C-53b0bd9abd5a`
  query [en] "compound events"
  > Code accompanying the article "Heat, not soil drought, drives fire danger on both shores of the western Mediterranean: compound hot-dry events, wildfire and post-fire greening in five regions, 1981-2024" (Gana and Touaba, submitted to Natural Hazards and Earth System Sciences).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Rossby Waves, Anticyclones, and Tropical Moisture Deficits Drive Compound Heat and Wildfire‐Smoke Events in Southeast Australia](https://doi.org/10.1029/2026ef008612) · 2026-12-03 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route REANALYSIS · crossref · `C-6d296fb1fe7f`
  query [en] "compound events"
  > Abstract Compound heat and wildfire‐smoke events, arising from the concurrence of heatwaves and wildfires, rank among the most damaging climate hazards due to their super‐additive impacts, yet their causal drivers remain poorly understood, particularly in densely populated fire‐prone regions such [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Data for: Multiscale Dependence and Joint Risk of Compound Drought–Heat wave Events in Chongqing](https://doi.org/10.17632/69f2zxft4j) · 2026-12-10 · lang en · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route REANALYSIS · openalex · `C-8477421ac649`
  query [en] "compound events"
  > This dataset contains the station-level drought index series, copula parameters and joint return periods underlying the study "Multiscale Dependence and Joint Risk of Compound Drought-Heat wave Events in Chongqing", covering 35 stations (32 in Chongqing plus 3 reference stations at [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Data for: Heat, not soil drought, drives fire danger on both shores of the western Mediterranean: compound hot-dry events, wildfire and post-fire greening in fi](https://doi.org/10.5281/zenodo.25210916) · 2026-12-14 · lang en · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route REANALYSIS · openalex · `C-ae33338fd227`
  query [en] "compound events"
  > Derived results and analysis-ready inputs for the article "Heat, not soil drought, drives fire danger on both shores of the western Mediterranean: compound hot-dry events, wildfire and post-fire greening in five regions, 1981-2024" (Gana and Touaba, submitted to Natural Hazards [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Divergent Regional Trends in Rapid Temperature Drop Events and Related Compound Climate Hazards and Exposure in a Warming Climate](https://doi.org/10.1029/2026ef009577) · 2026-12-08 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route REANALYSIS · crossref · `C-c8b263ad666c`
  query [en] "compound events"
  > Compound rainfall‐RTD events have risen worldwide, driving a marked increase in population exposure especially in Global South regions including South Asia and Southeast Africa, where record‐breaking events have become more frequent since 2000.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Listeria monocytogenes Contamination Along the Artisanal‐to‐Market Supply Chain and Concurrent Aflatoxin Hazard in Sahelian Peanut Paste: A Comprehensive Physic](https://doi.org/10.1002/fsn3.72704) · 2026-12-15 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route REANALYSIS · crossref · `C-cde10afd169a`
  query [en] "hazard chain"
  > ABSTRACT Peanut paste is a staple food in Sahelian West Africa, yet its food safety hazards remain incompletely characterized, particularly the co‐occurrence of bacterial pathogens and mycotoxins in low water activity (a w ) matrices.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Impacts climatiques sur les systèmes maraîchers du sud de la France - Synthèse de l'enquête 2026 et proposition d'indicateurs (projet STARVEGS)](https://hal.inrae.fr/hal-05909548v1) · 2026-12-15 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · hal · `C-1600b0eadd09`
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
- [Small lakes, long reaches: glacial lake change, outburst cascades and flood exposure in basins draining to Nepal, 2016–2025](https://doi.org/10.5281/zenodo.25107850) · 2026-12-11 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-5fc94165786d`
  query [en] "cascading hazards"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Cascades de prescriptions inappropriées : identifier et prévenir en fonction de la complexité des situations cliniques: Atelier](https://openalex.org/W7242727684) · 2026-12-02 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-62d476efa242`
  query [fr] "risques en cascade"
  > Introduction Une cascade de prescriptions survient lorsqu’un médicament est prescrit pour traiter un effet indésirable causé par un médicament déjà prescrit (Rochon et Gurwitz 1995).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [A generic computational framework to identify chemical-protein interactions in the gastrointestinal receptome: Applications in next generation risk assessment.](https://doi.org/10.1016/j.yrtph.2026.106312) · 2026-12-08 · lang eng · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · europepmc · `C-90ae20785b47`
  query [en] "compound events"
  > New Approach Methodologies (NAMs) offer promising means to identify molecular initiating events and key events within biological networks.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Toxicological Effects of Microplastics and Plastic-Derived Contaminants in Livestock: Feed-Chain Exposure, Biological Fate, Reproductive Toxicity, and Risk Asse](https://doi.org/10.1017/s1466252326100218) · 2026-12-14 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-953a084c8000`
  query [en] "hazard chain"
  > Microplastics (MPs) and nanoplastics (NPs), are emerging environmental hazards that pose critical yet underexplored threat to terrestrial ecosystems and livestock health.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Multi-State Modeling of Kidney Replacement Therapy Transitions Among Canadian Adults With Advanced Chronic Kidney Disease: A Longitudinal Population-Based Cohor](https://doi.org/10.1177/20543581261489244) · 2026-12-06 · lang eng · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · europepmc · `C-e9ac1d718c15`
  query [en] "multi-hazard"
  > Multi-state models enable estimation of time-dependent state prevalence that underpins cost-effectiveness models.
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
- [Les travailleurs «invisibles» et la sécurité industrielle](https://doi.org/10.57071/tri404) · 2026-12-15 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-f770e32df03b`
  query [fr] "risques en cascade"
  > Elle peut se traduire par une exposition accrue aux risques, une faible capacité à signaler les dangers et une représentation insuffisante dans les statistiques d'accidents et les dispositifs institutionnels de prévention.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### SCR-05-CASCADING-PROCESS-CHAIN-CLASSIFICATION
applies_to G-676a4f9f45fd · gap OPEN · TERM_ONLY 156 more in term_only.json

- [Safer Hydropower Development in High mountain Asia (Integrating Hazard and Exposure Assessment)](https://doi.org/10.60566/5q9r9-2wj72) · 2026-12-02 · lang en · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-00cede81cedb`
  query [en] "cascading hazards" (+2 more)
  > Crucially, the third stage evaluates hazard interactions, distinguishing between single hazards acting alone, cumulative hazards acting independently and adding up, and cascading chains in which one trigger initiates a sequence of downstream disasters, such as a rock-ice avalanche causing lake [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Development of a Probabilistic Risk Assessment Method for Combined External Hazards: Modeling Frameworks and Application Examples for Multi-Hazard Events](https://doi.org/10.3390/jne7040071) · 2026-12-02 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route ASSEMBLY · crossref+openalex · `C-38fa139c865d`
  query [en] "multi-hazard" (+2 more)
  > The Fukushima Daiichi Nuclear Power Plant accident highlighted the importance of developing safety assessment methods that explicitly consider multi-hazard events, such as simultaneous earthquake shaking and tsunami submersion.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Integrated flood and tsunami multi-hazard mapping using analytical hierarchy process: a case study of Yogyakarta International Airport, Indonesia](https://doi.org/10.1016/j.rineng.2026.114520) · 2026-12-04 · lang en · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route ASSEMBLY · openalex · `C-919ad09e48d4`
  query [en] "multi-hazard"
  > Yogyakarta International Airport (YIA), located in a coastal region of southern Java, Indonesia, is exposed to multiple natural hazards, particularly floods and tsunamis.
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
- [Assessment of post-wildfire cascading geomorphic hazards using integrated optical and SAR interferometry](https://doi.org/10.1007/s12665-026-13223-6) · 2026-12-15 · lang en · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route ASSEMBLY · crossref+openalex · `C-9c6731384677`
  query [en] "cascading hazards" (+1 more)
  > These cascading hazards are expected to be exacerbated under climate change as wildfire frequency and extreme rainfall events continue to increase.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Data for: Multiscale Dependence and Joint Risk of Compound Drought–Heat wave Events in Chongqing](https://doi.org/10.17632/69f2zxft4j) · 2026-12-10 · lang en · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route ASSEMBLY · openalex · `C-bbba339b3111`
  query [en] "compound events"
  > This dataset contains the station-level drought index series, copula parameters and joint return periods underlying the study "Multiscale Dependence and Joint Risk of Compound Drought-Heat wave Events in Chongqing", covering 35 stations (32 in Chongqing plus 3 reference stations at [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Evolution of Emergency Preparedness for Nuclear and Radiological Emergencies: Lessons For Health Physics Practice.](https://doi.org/10.1097/hp.0000000000002272) · 2026-12-10 · lang eng · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route ASSEMBLY · europepmc · `C-11970a3cfbd9`
  query [en] "compound events"
  > More recent guidance on all-hazards preparedness, mental health and psychosocial support, and armed conflict further indicates that emergency preparedness must account for compound events, psychosocial consequences, and infrastructure disruption.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Knowledge element modeling for railway safety event chains and risk transfer probability calculation based on protection layers.](https://doi.org/10.1371/journal.pone.0364254) · 2026-12-10 · lang eng · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · europepmc+openalex · `C-243e5b4b1f8d`
  query [en] "cascading hazards" (+3 more)
  > A single initiating event can bypass multiple protective barriers and generate sequentially evolved safety event chains.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Impacts climatiques sur les systèmes maraîchers du sud de la France - Synthèse de l'enquête 2026 et proposition d'indicateurs (projet STARVEGS)](https://hal.inrae.fr/hal-05909548v1) · 2026-12-15 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route ASSEMBLY · hal · `C-2f8603d57c6c`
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
- [The Kagbeni flood event (August 13, 2023), Mustang District (Nepal): Triggers, sediment cascades, aggravating infrastructures and disaster risk management](https://hal.science/hal-05897773v1) · 2026-12-07 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route ASSEMBLY · hal · `C-579a188410ea`
  query [fr] "risques en cascade"
  > (iii) Une réglementation sur la prévention des risques naturels devrait aussi être développée à l’échelle du Népal.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Les systèmes maraîchers méridionaux face aux aléas climatiques récents : impacts observés et projections](https://openalex.org/W7249145279) · 2026-12-03 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route ASSEMBLY · openalex · `C-7d49dae8df79`
  query [fr] "risques en cascade"
  > Les résultats illustrent que les impacts sont de nature variée, affectant parfois en cascade les différentes composantes des systèmes de production.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Adapter le littoral autrement : enjeux et leviers de gouvernance à Luzéronde (île de Noirmoutier)](https://hal.science/hal-05910041v1) · 2026-12-15 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route ASSEMBLY · hal · `C-86ebc7addeb8`
  query [fr] "multi-aléas"
  > Le site de Luzéronde, sur l'île de Noirmoutier (Vendée), constitue l'un des 15 sites d'étude du projet et un cas emblématique en raison de son exposition aux aléas météo-marins, de la présence d'activités agricoles et salicoles en arrière-dune, et d'usages [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Cascade decay and invariant measures can separate in variable-length memory chains](https://doi.org/10.5281/zenodo.24913058) · 2026-12-07 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-8b4ab0d4f969`
  query [en] "cascading hazards" (+1 more)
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
- [Compound DAO Proposal Cancellation Evidence Ledger](https://doi.org/10.5281/zenodo.25018536) · 2026-12-09 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-beb731b1e4de`
  query [en] "compound events"
  > All ProposalCanceled events from Governor Bravo and CompoundGovernor, from the first deployment through 31 October 2026 (67 events).2.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Laal: An Architecture for Causally-Grounded Generative Agent Simulation](http://arxiv.org/abs/2612.06607v1) · 2026-12-03 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · arxiv · `C-c2464eeadb74`
  query [en] "cascading hazards" (+1 more)
  > The architecture addresses the critical 'system-blindness' gap in agent evaluation: assessing generative models on static datasets rather than in dynamic environments where decisions produce cascading downstream consequences.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Hazard evidence and road-network accessibility for post-disaster prioritization in Nepal](https://doi.org/10.1038/s44304-026-00307-3) · 2026-12-06 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-d758419e6488`
  query [en] "cascading hazards"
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
applies_to G-0123e8edea19 · gap OPEN · TERM_ONLY 174 more in term_only.json

- [Safer Hydropower Development in High mountain Asia (Integrating Hazard and Exposure Assessment)](https://doi.org/10.60566/5q9r9-2wj72) · 2026-12-02 · lang en · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-c110cd925091`
  query [en] "dam seismic evaluation earthquake sequence cumulative damage" (+1 more)
  > Furthermore, this vulnerability is global rather than uniquely Asian, as demonstrated by the May 2014 rock-ice avalanche on the Kazbegi Massif in Georgia's Greater Caucasus that severely damaged the Dariali Powerplant, and by the Beauregard Dam in the Italian Alps, [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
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
- [Réplicas que construyen: Administración e Ingeniería frente al riesgo sísmico en Colombia](https://doi.org/10.37572/edart_161226512) · 2026-12-16 · lang VOID · SNIPPET · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · crossref · `C-fd44bb8907bf`
  query [es] "réplicas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Dynamic Response and Stability Evolution of Weak-Interlayered Slopes under Mainshock–Aftershock Sequences](https://doi.org/10.5220/0015269800005372) · 2026-12-14 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route REANALYSIS · crossref · `C-2daa4c8b4915`
  query [en] "mainshock-aftershock"
  > This study investigates the dynamic response and stability evolution of slopes containing weak interlayers under mainshock–aftershock sequences (MAS).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Addenda de réplica: mostrar, no demostrar, y el zoom sobre el punto.](https://doi.org/10.5281/zenodo.25028929) · 2026-12-10 · lang es · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-4efa1cf6f5e8`
  query [es] "réplicas"
  > Se articulan aquí la convención geométricofilosófica sobre π, los decimales como radios que emergen del centro en un campode expansión sin fin, el antecedente asintótico de Arquímedes, la distinción entre ladivisibilidad infinita del nombre y la indivisibilidad del punto nombrado [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Cascade-Up Rupture Growth Model Controlled by Fault-Plane Instability](https://doi.org/10.22541/essoar.15013655/v1) · 2026-12-10 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · crossref · `C-62207a640a80`
  query [fr] "rupture en cascade"
  > Recent studies suggest that earthquakes originate as very tiny ruptures, growing self-similarly and stochastically through random cascade-up processes (e.g., Ide & Aochi, 2005).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Seysmik xavfsizlik va gidrotexnika inshootlarining barqarorligi Seismic safety and stability of hydraulic engineering structures Сейсмическая безопасность и уст](https://doi.org/10.65322/ce.4m32025.02) · 2026-12-03 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · crossref · `C-643390abc056`
  query [ru] "безопасность гидротехнических сооружений"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Актуальные проблемы и скрытые риски при разработке деклараций безопасности гидротехнических сооружений](https://doi.org/10.55326/2227-8400-2026-4-74-79) · 2026-12-16 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · crossref · `C-675a7cf4af5e`
  query [ru] "безопасность гидротехнических сооружений"
  > Рассматриваются системные проблемы подготовки деклараций безопасности гидротехнических сооружений: неполнота исходных данных, несогласованность обследований и расчетных моделей, недостаточный учет изменения условий эксплуатации, организационные и финансовые ограничения.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Analyse en stratigraphie séquentielle des dépôts pléistocènes de la plate-forme orientale du Rhône (France) : confrontation de l’analyse sismique et des données](https://doi.org/10.3406/cras.1993.56479) · 2026-12-08 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · crossref · `C-7f6e33a26847`
  query [fr] "séquence sismique"
  > L’analyse, en termes de stratigraphie séquentielle, de données sismique haute résolution et de carottages (faciès et chronologie) montrent que d’une façon générale les unités prismatiques progradantes constituant la plate-forme rhodanienne se sont mises en place durant les périodes de bas-niveau [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Material complementario S1: piloto FME con dígitos manuscritos (MNIST y QMNIST). Código, listas de dígitos, índices del RPF y resultados por réplica](https://doi.org/10.5281/zenodo.25040718) · 2026-12-10 · lang es · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-84e98dd7ef54`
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
- [Respuesta temprana de plántulas de Raphanus sativus L. a un bioestimulante: establecimiento, crecimiento vegetativo y evaluación complementaria radicular y micr](https://doi.org/10.65415/ypzbgm21) · 2026-12-13 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-061c2a83168f`
  query [es] "réplicas"
  > Se comparó un control con agua (T1) con un tratamiento a 19 mL de producto por litro de agua (T2), con tres réplicas de cuatro semillas por tratamiento.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Identificación genotípica de accesiones de limón mediante Microsatélites Amplificados al Azar (RAMs)](https://doi.org/10.34188/bjaerv9n4-374) · 2026-12-08 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-0d49050c3554`
  query [es] "réplicas"
  > Se colectaron seis accesiones (dos réplicas establecidas en condiciones de invernadero y otra en condiciones de campo para cada accesión).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Enmiendas orgánicas mejoran propiedades del suelo, crecimiento y rendimiento de la acelga china en organoponía](https://doi.org/10.21897/rta.4421) · 2026-12-09 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-12c4e2066831`
  query [es] "réplicas"
  > El experimento se condujo en Mayabeque, Cuba, bajo un diseño en bloques completos al azar con cinco réplicas.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Criterio bayesiano de suficiencia de datos para estimación de amortiguamiento estructural: calibración sintética reproducible y caso operacional externo](https://doi.org/10.36561/ing.31.11) · 2026-12-02 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-22ba480063ae`
  query [es] "réplicas"
  > La calibración sintética usa un modelo de un grado de libertad (SDOF) completamente especificado y 100 réplicas por combinación de ventanas y prior, con los mismos registros compartidos entre priors.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Alternativas de rehabilitación frente a la erosión en muros en tierra apisonada (tapia pisada): caso de estudio de la Casona de San José de Guanentá en San Gil,](https://openalex.org/W7250577810) · 2026-12-10 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-23b79a879f4c`
  query [es] "réplicas"
  > Se prepararon tres réplicas por material y por prueba para cinta, cigarro y retracción; la sedimentación se examinó descriptivamente con un frasco por material.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Los orígenes de la ciencia moderna](https://doi.org/10.5281/zenodo.25160897) · 2026-12-13 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-263aa8267150`
  query [es] "réplicas"
  > Y la réplica cobró su precio: de 100 estudios psicológicos replicados con diseños de alta potencia, el 97 % original era significativo y solo el 36 % de las réplicas lo fue, con efectos de la mitad de magnitud, según [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Línea de investigación escolar en Química: proyectos del Énfasis en Química de grado 10.°, Colegio Cafam Av. 68 (2026)](https://doi.org/10.5281/zenodo.24982106) · 2026-12-08 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-492ecd741ae8`
  query [es] "réplicas"
  > Comparten un enfoque STEM/STEAM común: diseño unifactorial, réplicas, indicadores cuantificables, matriz de decisión ponderada, ciclos de mejora y criterios de química verde y bioseguridad.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Biomateriales como motores de innovación en la arquitectura y la construcción](https://doi.org/10.70577/asce.v5i4.1167) · 2026-12-04 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-54b561ff7525`
  query [es] "réplicas"
  > Sin embargo, las discrepancias entre masas, dimensiones, densidades y cargas, junto con la ausencia de información sobre réplicas y condiciones completas de ensayo, limitaron su interpretación.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Preservación de estadísticas laborales por sexo tras imputar horas trabajadas: comparación de MICE-polr y missForest en la ENEMDU 2025](https://doi.org/10.5281/zenodo.25157802) · 2026-12-13 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-7046a804195d`
  query [es] "réplicas"
  > El estudio evalúa el error de clasificación individual y la preservación de las estadísticas laborales ponderadas por sexo en nueve condiciones de ausencia, con 267 réplicas pareadas por condición.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [CLASSIFICAÇÃO DE BARRAGENS: UMA ABORDAGEM BASEADA EM CATEGORIAS DE RISCO E DANOS POTENCIAIS ASSOCIADOS](https://doi.org/10.23900/2359-1552v15n13-25-2026) · 2026-12-07 · lang pt · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · crossref+openalex · `C-84d480a2e094`
  query [pt] "segurança de barragens" (+1 more)
  > Também foram examinados dados do Sistema Nacional de Informações sobre Segurança de Barragens (SNISB), o Relatório de Segurança de Barragens da Agência Nacional de Águas e Saneamento Básico (ANA) e a sensibilidade da classificação a variações nos parâmetros.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Diseño de siRNA anti-KRAS G12D y membrana de Zingiber officinale](https://doi.org/10.29057/icbi.v14iespecial4.18452) · 2026-12-11 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-86df0c1e86d9`
  query [es] "réplicas"
  > Tres réplicas (273.0 ns) describieron una bicapa fluida estacionaria: 61.4 ± 0.5 Å² por lípido y 40.6 ± 0.8 Å de espesor.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [PROHÍDRICO: APOIO DA FADEX À SECRETARIA DE ESTADO DO MEIO AMBIENTE E RECURSOS HÍDRICOS DO PIAUÍ NO TERCEIRO CICLO DO PROGESTÃO (2024-2025)](https://doi.org/10.70773/revistatopicos/796072314) · 2026-12-03 · lang pt · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-893e601cf3dd`
  query [pt] "segurança de barragens"
  > No estudo de caso único, qualitativo e descritivo, a análise documental abrangeu os dados oficiais do projeto, a legislação federal de recursos hídricos e de segurança de barragens e documentos da Agência Nacional de Águas e Saneamento Básico, e a [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Código y datos de «Azarografía: cuánto de las citas de la economía de México se anticipa al publicar»](https://doi.org/10.5281/zenodo.24880515) · 2026-12-05 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-9c81b2401f64`
  query [es] "réplicas"
  > Cifras de referencia, con n, intervalo de confianza del 95 % (bootstrap, 1,000 réplicas) y fuente OpenAlex: razón p90/p10 de citas entre gemelos, mediana 9.8 [9.6, 10.3] (n = 10,635); R² de lo visible al publicar 0.35 [0.34, 0.37] en [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [El modelo Bukele: Cómo el estado de excepcíon permanente y los pactos y los pactos con el crimen fabrican inseguridad y autoritarismo en América Latina](https://doi.org/10.26792/rbed.v13i1.75504) · 2026-12-07 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-aa9c4538c6a9`
  query [es] "réplicas"
  > Con informes de organizaciones de derechos humanos, periodismo investigativo y datos de homicidios, comparamos el caso salvadoreño con sus réplicas en Ecuador y Honduras.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Biomateriales como motores de innovación en la arquitectura y la construcción](https://doi.org/10.70577/cieninter.v4i4.186) · 2026-12-04 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-af69851a7894`
  query [es] "réplicas"
  > Sin embargo, las discrepancias entre masas, dimensiones, densidades y cargas, junto con la ausencia de información sobre réplicas y condiciones completas de ensayo, limitaron su interpretación.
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
- [COGNITIVA-IA: simulaciones computacionales del modelo de medición de la capacidad de desempeño independiente bajo asistencia generativa](https://doi.org/10.5281/zenodo.24751909) · 2026-12-02 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-bac89d1d14f5`
  query [es] "réplicas"
  > Incluye código, réplicas, resúmenes, registro de desviaciones y el manuscrito en inglés.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Efecto de un pipeline de preprocesamiento de imágenes intraorales sobre la segmentación de caries dentales condicionada por prompt mediante SAM 2](https://doi.org/10.61616/rvdc.v7i3.1991) · 2026-12-02 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-bcb737b699f7`
  query [es] "réplicas"
  > En Dice, la diferencia fue negativa en las tres réplicas, y el signo coincidió entre réplicas en diez de las once métricas.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [El universo interior](https://doi.org/10.5281/zenodo.25153762) · 2026-12-13 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-df123bf49441`
  query [es] "réplicas"
  > De 100 estudios replicados con diseños de alta potencia, el 97 % original era significativo y solo el 36 % de las réplicas lo fue, con efectos de la mitad de magnitud, según la Open Science Collaboration en Science el [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Plan de negocio para el fortalecimiento de la empresa bling bling store ubicada en Sahagún, Córdoba](https://openalex.org/W7242658499) · 2026-12-03 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-efd202133c84`
  query [es] "réplicas"
  > Ante una demanda local insatisfecha de prendas de vestir y accesorios originales de marcas reconocidas —actualmente desatendida por la informalidad comercial y la proliferación de réplicas—, el proyecto propone un modelo de negocio híbrido que articula un punto de venta [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [ОБ ИЕРАРХИИ ФОРШОКОВ ЗЕМЛЕТРЯСЕНИЙ](https://doi.org/10.26006/29490995_2026_18_3_13) · 2026-12-11 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · crossref · `C-120f77d1e594`
  query [ru] "последовательность землетрясений"
  > Более чем 160 землетрясений с магнитудами Mwi от 3.9 до 9.1 в разных регионах мира рассмотрены на наличие предваряющих их форшоковых последовательностей.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [The ‘yes’ votes on pensions](https://openalex.org/W7250312173) · 2026-12-06 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-38753af0d1a6`
  query [es] "daño acumulado"
  > El proyecto parte de una idea central del artículo: la edad cronológica no refleja por sí sola el desgaste acumulado, del mismo modo que la antigüedad de un automóvil no revela su estado sin mirar el cuentakilómetros, una realidad especialmente [TRUNCATED]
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
- [The Kagbeni flood event (August 13, 2023), Mustang District (Nepal): Triggers, sediment cascades, aggravating infrastructures and disaster risk management](https://hal.science/hal-05897773v1) · 2026-12-07 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · hal · `C-49456627c19d`
  query [fr] "rupture en cascade"
  > Vu le contexte géomorphologique, nous avons considéré que cette inondation fut déclenchée par la rupture d’un lac de barrage formé par un glissement, dont l'existence et le site furent confirmés en amont par l'analyse des séries temporelles de cohérence d’images [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Un modelo inédito de acoplamiento entre micro-centrales de flujo continuo en túnel, almacenamiento gravitacional en galerías mineras inundadas y refrigeración d](https://doi.org/10.5281/zenodo.25165475) · 2026-12-13 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-51410023f3a1`
  query [es] "seguridad de presas"
  > Para garantizar una reserva estratégica de seguridad superior al 𝟐𝟎 % (𝟏𝟗.𝟐𝟑𝟐,𝟒 𝐆𝐖𝐡/𝐚ñ𝐨), el sistema requiere alcanzar una generación firme y gestionable de 𝟏𝟗.𝟐𝟓𝟎 𝐆𝐖𝐡/𝐚ñ𝐨.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Diseño de un programa de confiabilidad impulsada por operaciones: un enfoque de gestión de activos para la flota de carguío y transporte en minería de cobre a c](https://doi.org/10.71959/q4e5-nn68) · 2026-12-10 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-5ded1a8e769a`
  query [es] "daño acumulado"
  > El diagnóstico de la operación estudiada identificó, entre enero y julio de 2023, un gasto acumulado de US$ 2,05 millones asociado a daños de origen operacional, una línea base de 133,3 alarmas mensuales por abuso de componentes y una carga [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Calidad de la información financiera y gestión municipal de ayudas sociales: un análisis cuantitativo desde la perspectiva de auditoría](https://doi.org/10.29057/esti.v12iespecial.18876) · 2026-12-07 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-658e9eb6f410`
  query [es] "daño acumulado"
  > Para efectos de esta investigación, la unidad de análisis estuvo integrada por 63 registros publicados de ayudas sociales correspondientes al periodo del 1 de enero al 30 de septiembre de 2025, con un monto acumulado de $395,426.98, complementados con la [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Caracterización de tipologías estructurales para edificaciones de media altura de Quito parte II: análisis de edificaciones tipo III](https://openalex.org/W7242550516) · 2026-12-02 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-6eb86891ee19`
  query [es] "secuencia sísmica"
  > Este trabajo caracteriza las tipologías estructurales predominantes de edificaciones de mediana altura correspondiente a 8 pisos en la Administración Zonal Eugenio Espejo del Distrito Metropolitano de Quito, y evalúa su desempeño sísmico bajo la demanda sísmica local.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Addendum au Tome I — Dynamique de Nucléation, Verrouillage Orthogonal à π/2 et Genèse des Deux Feuillets Bibranaires](https://doi.org/10.5281/zenodo.25132917) · 2026-12-12 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-9870303bb056`
  query [fr] "rupture en cascade"
  > À partir d'un espace-temps ambiant à cinq dimensions asymptotiquement plat (R^{1,4}) initialement silencieux (θ = 0) et peuplé de fluctuations de phase abéliennes U(1) « sans volume » topologique (V_top = 0), nous formalisons la cascade causale conduisant au dédoublement [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Forensic parametric assessment of an earthquake-damaged RC building: combined effects of foundation flexibility, plasticity modeling, vertical excitation, and s](https://doi.org/10.1016/j.jestch.2026.102602) · 2026-12-12 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-a894cba37494`
  query [en] "mainshock-aftershock"
  > Sixteen nonlinear time-history analyses in a 2 4 full-factorial design varied the frame-member modeling package (lumped versus distributed plasticity), foundation condition (fixed base versus Winkler soil–structure interaction, SSI), ground-motion components (horizontal versus horizontal-plus-vertical), and loading protocol (mainshock versus mainshock–aftershock).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Modelo de simulación de eventos discretos del acceso terrestre del Terminal Puerto Coquimbo con agendamiento dinámico de camiones y desacople documental](https://doi.org/10.5281/zenodo.24892210) · 2026-12-06 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-af0db3e6c944`
  query [es] "réplicas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [DESCOMISSIONAMENTO E DESCARACTERIZAÇÃO DE BARRAGENS ALTEADAS A MONTANTE: DESAFIOS GEOTÉCNICOS E MECANISMOS DE INSTABILIDADE DURANTE AS INTERVENÇÕES](https://doi.org/10.66104/ty3qtf11) · 2026-12-08 · lang pt · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-b903836a7ed6`
  query [pt] "segurança de barragens"
  > A descaracterização de barragens de rejeitos alteadas a montante tornou-se uma exigência normativa no Brasil após os rompimentos de Fundão, em 2015, e de B1, em 2019, e envolve intervenções que podem alterar tensões, fluxo de água e estabilidade das [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Réhumaniser l'adolescent antisocial placé : une clinique de la musicothérapie entre destructivité et affect, du chaos à l'écho](https://hal.science/hal-05895272v1) · 2026-12-04 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · hal · `C-e165103dc3fe`
  query [fr] "rupture en cascade"
  > Cet article s'enracine dans une pratique clinique auprès d'adolescents placés au sein d'un dispositif à la croisée de la protection de l'enfance et des troubles psychiatriques graves : ces jeunes, que les institutions qualifient de « cas complexes », et [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [MONITORAMENTO DA RECUPERAÇÃO AMBIENTAL DO RIO PARAOPEBA PÓS-DESASTRE DA BARRAGEM DE REJEITOS B-I NA MINA DO CÓRREGO DO FEIJÃO](https://doi.org/10.70773/revistatopicos/796272019) · 2026-12-03 · lang pt · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-ef8b6c62071a`
  query [pt] "segurança de barragens"
  > Diante do cenário analisado, a concretização das metas de sustentabilidade propostas no Plano Nacional de Mineração 2030 mostra-se desafiadora, e os desastres ambientais ressaltam a necessidade de maior atenção à segurança e ao licenciamento ambiental das barragens.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### STR-02-BASIN-CASCADE-AGGREGATION
applies_to G-d8454b450e03 · gap OPEN · TERM_ONLY 239 more in term_only.json

- [Safer Hydropower Development in High mountain Asia (Integrating Hazard and Exposure Assessment)](https://doi.org/10.60566/5q9r9-2wj72) · 2026-12-02 · lang en · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-822f554a5e46`
  query [en] "cascading hazards" (+3 more)
  > Crucially, the third stage evaluates hazard interactions, distinguishing between single hazards acting alone, cumulative hazards acting independently and adding up, and cascading chains in which one trigger initiates a sequence of downstream disasters, such as a rock-ice avalanche causing lake [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Integrated flood and tsunami multi-hazard mapping using analytical hierarchy process: a case study of Yogyakarta International Airport, Indonesia](https://doi.org/10.1016/j.rineng.2026.114520) · 2026-12-04 · lang en · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route WATCH · openalex · `C-240b17e767df`
  query [en] "multi-hazard"
  > Yogyakarta International Airport (YIA), located in a coastal region of southern Java, Indonesia, is exposed to multiple natural hazards, particularly floods and tsunamis.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [尾矿库溃坝风险识别与综合风险评估方法研究](https://doi.org/10.37155/2717-557x-0714-16) · 2026-12-10 · lang VOID · SNIPPET · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · crossref · `C-351c5f88b105`
  query [zh] "溃坝"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [病险水库大坝安全隐患排查及除险加固技术探讨](https://doi.org/10.37155/2717-5251-0823-40) · 2026-12-10 · lang VOID · SNIPPET · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · crossref · `C-b046db10dac4`
  query [zh] "大坝安全"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Development of a Probabilistic Risk Assessment Method for Combined External Hazards: Modeling Frameworks and Application Examples for Multi-Hazard Events](https://doi.org/10.3390/jne7040071) · 2026-12-02 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route WATCH · crossref+openalex · `C-f615a46e05e8`
  query [en] "multi-hazard" (+3 more)
  > The Fukushima Daiichi Nuclear Power Plant accident highlighted the importance of developing safety assessment methods that explicitly consider multi-hazard events, such as simultaneous earthquake shaking and tsunami submersion.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Psychosocial Risk Factors and Multi-Hazard Resilience: Computational Model, Simulation Data and Reproducibility Materials](https://doi.org/10.17632/bj6rd5v9bf) · 2026-12-09 · lang en · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route WATCH · openalex · `C-fd0184894961`
  query [en] "multi-hazard"
  > This repository contains the computational models, synthetic datasets, simulation scripts, and reproducibility materials supporting the study entitled “Integrating Psychosocial Risk Factors into Multi-Hazard Resilience Assessment: A Bayesian Framework for Human Reliability in Complex Sociotechnical Systems.” The study proposes a dynamic [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Актуальные проблемы и скрытые риски при разработке деклараций безопасности гидротехнических сооружений](https://doi.org/10.55326/2227-8400-2026-4-74-79) · 2026-12-16 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · crossref · `C-08b48c98a180`
  query [ru] "безопасность гидротехнических сооружений"
  > Рассматриваются системные проблемы подготовки деклараций безопасности гидротехнических сооружений: неполнота исходных данных, несогласованность обследований и расчетных моделей, недостаточный учет изменения условий эксплуатации, организационные и финансовые ограничения.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Seysmik xavfsizlik va gidrotexnika inshootlarining barqarorligi Seismic safety and stability of hydraulic engineering structures Сейсмическая безопасность и уст](https://doi.org/10.65322/ce.4m32025.02) · 2026-12-03 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · crossref · `C-0987cded97bf`
  query [ru] "безопасность гидротехнических сооружений"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Cascade-Up Rupture Growth Model Controlled by Fault-Plane Instability](https://doi.org/10.22541/essoar.15013655/v1) · 2026-12-10 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · crossref · `C-7b24db1c3f8b`
  query [fr] "rupture en cascade"
  > Recent studies suggest that earthquakes originate as very tiny ruptures, growing self-similarly and stochastically through random cascade-up processes (e.g., Ide & Aochi, 2005).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Listeria monocytogenes Contamination Along the Artisanal‐to‐Market Supply Chain and Concurrent Aflatoxin Hazard in Sahelian Peanut Paste: A Comprehensive Physic](https://doi.org/10.1002/fsn3.72704) · 2026-12-15 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route WATCH · crossref · `C-b9a9a27c8314`
  query [en] "hazard chain"
  > ABSTRACT Peanut paste is a staple food in Sahelian West Africa, yet its food safety hazards remain incompletely characterized, particularly the co‐occurrence of bacterial pathogens and mycotoxins in low water activity (a w ) matrices.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [FUNDAÇÕES EM BARRAGENS: ASPECTOS GEOTÉCNICOS, ESTABILIDADE E SEGURANÇA ESTRUTURAL](https://doi.org/10.56579/7cs10b12) · 2026-12-02 · lang pt · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · crossref+openalex · `C-cb944b5acbba`
  query [pt] "segurança de barragens" (+1 more)
  > As fundações de barragens constituem elemento crítico para a segurança e o desempenho de estruturas hidráulicas, uma vez que transferem cargas elevadas e devem resistir à percolação, à erosão interna e a esforços sísmicos.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [CLASSIFICAÇÃO DE BARRAGENS: UMA ABORDAGEM BASEADA EM CATEGORIAS DE RISCO E DANOS POTENCIAIS ASSOCIADOS](https://doi.org/10.23900/2359-1552v15n13-25-2026) · 2026-12-07 · lang pt · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · crossref+openalex · `C-740cd2263e74`
  query [pt] "segurança de barragens" (+1 more)
  > Também foram examinados dados do Sistema Nacional de Informações sobre Segurança de Barragens (SNISB), o Relatório de Segurança de Barragens da Agência Nacional de Águas e Saneamento Básico (ANA) e a sensibilidade da classificação a variações nos parâmetros.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [INTEGRATED HYDROLOGICAL – HYDRAULIC MODELING FOR DAM BREAK FLOOD HAZARD ASSESSMENT USING SATELLITE RAINFALL DATA: A CASE STUDY OF MENINTING DAM](https://doi.org/10.21163/gt_2027.221.18) · 2026-12-03 · lang en · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route WATCH · openalex · `C-9876c4ef51a2`
  query [en] "emergency action plan"
  > An Emergency Action Plan (EAP) for dam failure is an essential component of reservoir safety management, providing clear operational procedures for responding to emergency conditions.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [PROHÍDRICO: APOIO DA FADEX À SECRETARIA DE ESTADO DO MEIO AMBIENTE E RECURSOS HÍDRICOS DO PIAUÍ NO TERCEIRO CICLO DO PROGESTÃO (2024-2025)](https://doi.org/10.70773/revistatopicos/796072314) · 2026-12-03 · lang pt · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · openalex · `C-bbec6b28f0f2`
  query [pt] "segurança de barragens"
  > No estudo de caso único, qualitativo e descritivo, a análise documental abrangeu os dados oficiais do projeto, a legislação federal de recursos hídricos e de segurança de barragens e documentos da Agência Nacional de Águas e Saneamento Básico, e a [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Adapter le littoral autrement : enjeux et leviers de gouvernance à Luzéronde (île de Noirmoutier)](https://hal.science/hal-05910041v1) · 2026-12-15 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · hal · `C-0c35cd336341`
  query [fr] "multi-aléas"
  > Le site de Luzéronde, sur l'île de Noirmoutier (Vendée), constitue l'un des 15 sites d'étude du projet et un cas emblématique en raison de son exposition aux aléas météo-marins, de la présence d'activités agricoles et salicoles en arrière-dune, et d'usages [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Étude multi-proxy du système de failles actives décrochantes d'Al Idrissi, mer d'Alboran / Multi-proxy approach of the Al Idrissi active strike-slip faults syst](https://theses.hal.science/tel-05911353v1) · 2026-12-16 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · hal · `C-26538322aff0`
  query [fr] "multi-aléas"
  > Dans ce contexte, cette thèse s'inscrit dans le cadre du projet ANR ALBANEO qui vise à comprendre l'activité temporelle et spatiale de ces failles actives, à caractériser les mécanismes d'accumulation et de libération d'énergie élastique dans un contexte de déformation [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Réhumaniser l'adolescent antisocial placé : une clinique de la musicothérapie entre destructivité et affect, du chaos à l'écho](https://hal.science/hal-05895272v1) · 2026-12-04 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · hal · `C-296a82ad61b9`
  query [fr] "rupture en cascade"
  > Cet article s'enracine dans une pratique clinique auprès d'adolescents placés au sein d'un dispositif à la croisée de la protection de l'enfance et des troubles psychiatriques graves : ces jeunes, que les institutions qualifient de « cas complexes », et [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Les systèmes maraîchers méridionaux face aux aléas climatiques récents : impacts observés et projections](https://openalex.org/W7249145279) · 2026-12-03 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · openalex · `C-483532fa1499`
  query [fr] "risques en cascade"
  > Les résultats illustrent que les impacts sont de nature variée, affectant parfois en cascade les différentes composantes des systèmes de production.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Les travailleurs «invisibles» et la sécurité industrielle](https://doi.org/10.57071/tri404) · 2026-12-15 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · openalex · `C-498aaa12903d`
  query [fr] "risques en cascade"
  > Elle peut se traduire par une exposition accrue aux risques, une faible capacité à signaler les dangers et une représentation insuffisante dans les statistiques d'accidents et les dispositifs institutionnels de prévention.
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
- [Un modelo inédito de acoplamiento entre micro-centrales de flujo continuo en túnel, almacenamiento gravitacional en galerías mineras inundadas y refrigeración d](https://doi.org/10.5281/zenodo.25165475) · 2026-12-13 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · openalex · `C-b251eeaee50f`
  query [es] "seguridad de presas"
  > Para garantizar una reserva estratégica de seguridad superior al 𝟐𝟎 % (𝟏𝟗.𝟐𝟑𝟐,𝟒 𝐆𝐖𝐡/𝐚ñ𝐨), el sistema requiere alcanzar una generación firme y gestionable de 𝟏𝟗.𝟐𝟓𝟎 𝐆𝐖𝐡/𝐚ñ𝐨.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [NeuroSafeNav: Scene-Adaptive Neuro-Symbolic Navigation with Cascade Caching and Spatial Memory](http://arxiv.org/abs/2612.10030v1) · 2026-12-06 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · arxiv · `C-b54301683ef4`
  query [en] "cascading hazards" (+1 more)
  > Safe navigation is essential for robots to perform real-world tasks while mitigating risks posed by environmental hazards.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [DESCOMISSIONAMENTO E DESCARACTERIZAÇÃO DE BARRAGENS ALTEADAS A MONTANTE: DESAFIOS GEOTÉCNICOS E MECANISMOS DE INSTABILIDADE DURANTE AS INTERVENÇÕES](https://doi.org/10.66104/ty3qtf11) · 2026-12-08 · lang pt · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · openalex · `C-d6762f8363dc`
  query [pt] "segurança de barragens"
  > A descaracterização de barragens de rejeitos alteadas a montante tornou-se uma exigência normativa no Brasil após os rompimentos de Fundão, em 2015, e de B1, em 2019, e envolve intervenções que podem alterar tensões, fluxo de água e estabilidade das [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Impacts climatiques sur les systèmes maraîchers du sud de la France - Synthèse de l'enquête 2026 et proposition d'indicateurs (projet STARVEGS)](https://hal.inrae.fr/hal-05909548v1) · 2026-12-15 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · hal · `C-da5c6ebb4487`
  query [fr] "risques en cascade"
  > Les résultats illustrent que les impacts sont de nature variée, affectant parfois en cascade les différentes composantes des systèmes de production.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Déterminants de l’Adoption de l’Autodépistage du VIH et de l’Orientation Vers les Soins Chez les Populations Clés à Yaoundé](https://doi.org/10.67260/achs.v1i4.8235) · 2026-12-07 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · openalex · `C-dc750c75cc99`
  query [fr] "rupture en cascade"
  > L’auto-dépistage du VIH (ADVIH) élargit l’accès au dépistage des populations clés, mais les déterminants de sa non-adoption et des ruptures de la cascade de soins restent peu documentés au Cameroun.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [DriveVerse: Agentic Driving World Modeling for Generation, Simulation and Evaluation](http://arxiv.org/abs/2612.17071v2) · 2026-12-10 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · arxiv · `C-e1114dd2771d`
  query [en] "compound events"
  > However, traffic events and participant behavior remain encoded in externally supplied layouts and trajectories rather than generated autonomously as the world evolves.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Quadrilátero Ferrífero - Aquífero de Minas Gerais: mineração e (in)segurança hídrica](https://doi.org/10.5281/zenodo.24959222) · 2026-12-07 · lang pt · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · openalex · `C-ed578407c42f`
  query [pt] "segurança de barragens"
  > O livro apresenta uma abordagem didático-científica sobre as singularidades geológicas, hidrogeológicas, ecológicas e territoriais do Quadrilátero Ferrífero-Aquífero de Minas Gerais (QFA-MG), destacando sua importância estratégica para a segurança hídrica e os riscos, impactos e danos associados à mineração.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Knowledge element modeling for railway safety event chains and risk transfer probability calculation based on protection layers.](https://doi.org/10.1371/journal.pone.0364254) · 2026-12-10 · lang eng · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · europepmc+openalex · `C-ee8125dd3955`
  query [en] "cascading hazards" (+3 more)
  > A single initiating event can bypass multiple protective barriers and generate sequentially evolved safety event chains.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Addendum au Tome I — Dynamique de Nucléation, Verrouillage Orthogonal à π/2 et Genèse des Deux Feuillets Bibranaires](https://doi.org/10.5281/zenodo.25132917) · 2026-12-12 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · openalex · `C-f7913316e8c2`
  query [fr] "rupture en cascade"
  > À partir d'un espace-temps ambiant à cinq dimensions asymptotiquement plat (R^{1,4}) initialement silencieux (θ = 0) et peuplé de fluctuations de phase abéliennes U(1) « sans volume » topologique (V_top = 0), nous formalisons la cascade causale conduisant au dédoublement [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### STR-03-DUAL-FUNCTION-STRUCTURES
applies_to G-24b76f98f703 · gap OPEN · TERM_ONLY 32 more in term_only.json

- [Safer Hydropower Development in High mountain Asia (Integrating Hazard and Exposure Assessment)](https://doi.org/10.60566/5q9r9-2wj72) · 2026-12-02 · lang en · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY,REANALYSIS · openalex · `C-01606812d9cf`
  query [en] "bridge on dam inventory" (+1 more)
  > To anchor the framework in an active multi-hazard setting, the project examines Nepal's Dudh Koshi Basin, mapping proposed dam sites alongside regional landslide risk zoning (with susceptibility values spanning from roughly 0.03 to 0.94) and a dense inventory of glacial [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [DAM Soliton Mass Scaling, the J(42, 2) Five-Orbit Manifold, and Borromean Baryon Architecture](https://doi.org/10.5281/zenodo.25202430) · 2026-12-14 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY,REANALYSIS · openalex · `C-19f8b33320a1`
  query [en] "bridge-dam"
  > On the baryon architecture side, the manuscript verifies the exact threefold Borromean divisibility of the composite proton node count constructed from forty-three toroidal units plus six nineteen-node hexagonal crossing bridges, along with the symmetry-breaking shift introduced by a single nineteen-node [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [BiHITS: Bidirectional Hierarchical Interaction Transformer with Self-Adaptation for multivariate time series forecasting](https://doi.org/10.1080/09540091.2026.2770288) · 2026-12-04 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY,REANALYSIS · openalex · `C-4a6305f4d90c`
  query [en] "bridge-dam"
  > Multivariate time series (MTS) forecasting is fundamentally challenged by complex inter-variable dependencies, multi-scale temporal dynamics, and real-world data imperfections such as missing values and concept drift.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [A Theory of Value II: The Dual-Reference, Dual-Layer Structure of Value](https://doi.org/10.5281/zenodo.25050206) · 2026-12-10 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY,REANALYSIS · openalex · `C-59236d13a236`
  query [en] "dual-use structures"
  > The water-retrieval case provides demonstration values for the four cells and uses record activation to show how an active response disposition can alter the combined response disposition on a passive basis, thereby changing the actual target values for both C [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Structure and finite dual certificates for shortest directed networks](https://doi.org/10.5281/zenodo.24802937) · 2026-12-04 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY,REANALYSIS · openalex · `C-bf63c75d3d11`
  query [en] "dual-use structures"
  > Structure and finite dual certificates for shortest directed networks In a directed \((A,B)\)-network every source \(a\in A\) can reach every sink \(b\in B\).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Comparative Assessment of Habitat Characteristics and Suitability for the White-bellied Heron (Ardea insignis) at Two Sites along the Punatsangchhu River, Bhuta](https://doi.org/10.17102/bjrd.rub.15.2.005) · 2026-12-14 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY,REANALYSIS · openalex · `C-d54d638dfd58`
  query [en] "bridge-dam"
  > Fish counts were lowest near dams, roads and bridges.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### STR-05-RETROFIT-BASELINE
applies_to G-1bf5856f0cfe · gap OPEN · TERM_ONLY 7 more in term_only.json

- [Adaptive Reuse of Existing Office Buildings into Vertical Performing Arts Clusters Under Spatial Inertia: Spatial Typology, Topological Analysis, and a Multi-Ca](https://doi.org/10.3390/buildings16244982) · 2026-12-14 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route LOOKUP · openalex · `C-2d26906f5b00`
  query [en] "retrofit compliance"
  > 1 Department Store Hall C, 11 venues) and Model III (a proposed retrofit scenario for the same Asia Mansion floor plate).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Okul binalarının güçlendirme öncesi ve sonrasında bazı dinamik parametrelerinin çevresel titreşim kayıtları ile hesaplanması](https://doi.org/10.67975/iste.lee.2022.y311535) · 2026-12-09 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · crossref · `C-d5c88423ae35`
  query [tr] "deprem güçlendirme oranı"
  > Yapıların dinamik yükler (deprem, rüzgâr, trafik yükü vb.) etkisindeki davranışları ve dinamik özelliklerinin belirlenmesi için Yapı Sağlığı İzleme (YSİ) sistemleri son yıllarda yaygın olarak kullanılmaya başlanmıştır.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [The 2008 Architectural Ceiling: Why Legacy Proof-of-Work Ledgers (Bitcoin) Cannot Interface with Exascale Supercomputers and Deterministic AI Infrastructure — A](https://doi.org/10.5281/zenodo.24965281) · 2026-12-08 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route LOOKUP · openalex · `C-d5ef7d0e7cc7`
  query [en] "retrofit compliance"
  > Confidential Compute: A globally transparent public ledger directly contradicts air-gapped sovereign infrastructure and local-first privacy mandates; and (4) The Retrofit Fallacy: Patching legacy PoW chains into AI/HPC workflows via custodial bridges or Layer-2 wrappers multiplies single points of failure (SPOFs), [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Seismic risk assessment of typical Sicilian highway overpasses](https://doi.org/10.1016/j.soildyn.2026.110856) · 2026-12-11 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route LOOKUP · openalex · `C-ee165778e194`
  query [en] "seismic retrofit rate"
  > Hence, a retrofit strategy was assessed comprising: transverse seismic restrainers at abutments, shock transmitter devices at the free half-joint and strengthening of abutment columns and transverse beams using fiber reinforced polymer strips.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### SUB-02-DEPOSITION-DEPTH
applies_to G-051390b91902 · gap OPEN · TERM_ONLY 61 more in term_only.json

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

- [液状化被災地域における路上リスクの可視化](https://www.jstage.jst.go.jp/article/udrr/13/0/13_7/_article/-char/ja/) · 2026-12-12 · lang ja · SNIPPET · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route ASSEMBLY · jstage · `C-51e901952588`
  query [ja] "液状化"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Cyclic Response and Liquefaction Behavior of Koel River Sand](https://doi.org/10.21203/rs.3.rs-11731015/v1) · 2026-12-11 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route ASSEMBLY · crossref+europepmc · `C-68f0db1ba449`
  query [en] "liquefaction" (+2 more)
  > The cycle strength, excess pore water pressure development and other dynamic features were inspected and liquefaction potential of Koel River sand and Koel River sand mixed with Biochar were investigated.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Regional Variations in Earthquake-Induced Liquefaction Characteristics of Saturated Loess](https://doi.org/10.3390/app162311962) · 2026-12-02 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route ASSEMBLY · crossref · `C-e50a7487b756`
  query [en] "liquefaction"
  > Earthquake-induced liquefaction of saturated loess is among the most destructive geological hazards in loess regions and frequently results in large-scale slope instability and long-runout flowslides.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [DESCOMISSIONAMENTO E DESCARACTERIZAÇÃO DE BARRAGENS ALTEADAS A MONTANTE: DESAFIOS GEOTÉCNICOS E MECANISMOS DE INSTABILIDADE DURANTE AS INTERVENÇÕES](https://doi.org/10.66104/ty3qtf11) · 2026-12-08 · lang pt · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route ASSEMBLY · openalex · `C-0ca8f1fdabfc`
  query [pt] "poropressão"
  > Os resultados indicam que desativação, descomissionamento e descaracterização são conceitos distintos, de modo que a interrupção da operação não retira, por si só, a condição de barragem; que a elevação do nível freático, o aumento da poropressão, a erosão interna, [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [State-Dependent Seismic Fragility and Resilience of Three-Segment Asymmetric Block-Type Gravity Quay Walls under Multiple Mainshock–Aftershock Sequences in Liqu](https://doi.org/10.5281/zenodo.24794112) · 2026-12-03 · lang en · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-38109bd688c7`
  query [en] "excess pore pressure"
  > The seismic performance of gravity quay walls subjected to successive mainshock–aftershock sequences is strongly influenced by the progressive accumulation of permanent deformation, excess pore-water pressure, and changes in soil–structure contact conditions.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Effect of Inter-Lift Rest Periods (7, 14, and 21 Days) on Post-Construction Consolidation Settlement of a Staged Road Embankment on Soft Clay: A PLAXIS 2D Numer](https://doi.org/10.64780/jeims.v2i2.22) · 2026-12-16 · lang en · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-435e44972e78`
  query [en] "excess pore pressure"
  > Residual settlement during the first 90 days after construction decreased from 14.5–15.4 mm (7 days) to 7.8–8.2 mm (14 days) and 4.9–5.1 mm (21 days), reductions of 46–47% and 66–67%, and was approximately proportional to the excess pore pressure remaining [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Arquitectura Multimetamaterial Autopoiética Transatlántica (AMAT): Síntesis Hidrodinámica, Secuestro Mineral Estructural y Nodos Geoestratégicos Multifunción en](https://doi.org/10.5281/zenodo.25166687) · 2026-12-13 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route ASSEMBLY · openalex · `C-8d5c224984ca`
  query [es] "presión de poros"
  > Bloqueo Mecánico por Presión Hidrodinámica: Cuando el oleaje o el peso de un convoy incide sobre la superficie, la geometría auxética contrae transversalmente sus poros internos, expulsando agua a través de microválvulas piezoeléctricas.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### SUB-04-CAPPING-PRESSURE-REDIRECT
applies_to G-ec4486dc84b7 · gap OPEN · TERM_ONLY 178 more in term_only.json

- [液状化被災地域における路上リスクの可視化](https://www.jstage.jst.go.jp/article/udrr/13/0/13_7/_article/-char/ja/) · 2026-12-12 · lang ja · SNIPPET · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · jstage · `C-2c0e23da6040`
  query [ja] "液状化"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Réplicas que construyen: Administración e Ingeniería frente al riesgo sísmico en Colombia](https://doi.org/10.37572/edart_161226512) · 2026-12-16 · lang VOID · SNIPPET · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · crossref · `C-984f4df1130f`
  query [es] "réplicas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Material complementario S1: piloto FME con dígitos manuscritos (MNIST y QMNIST). Código, listas de dígitos, índices del RPF y resultados por réplica](https://doi.org/10.5281/zenodo.25040718) · 2026-12-10 · lang es · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-1bf5102cd0e9`
  query [es] "réplicas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [State-Dependent Seismic Fragility and Resilience of Three-Segment Asymmetric Block-Type Gravity Quay Walls under Multiple Mainshock–Aftershock Sequences in Liqu](https://doi.org/10.5281/zenodo.24794112) · 2026-12-03 · lang en · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route REANALYSIS · openalex · `C-24968c11eff1`
  query [en] "aftershock fragility" (+2 more)
  > The seismic performance of gravity quay walls subjected to successive mainshock–aftershock sequences is strongly influenced by the progressive accumulation of permanent deformation, excess pore-water pressure, and changes in soil–structure contact conditions.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Addenda de réplica: mostrar, no demostrar, y el zoom sobre el punto.](https://doi.org/10.5281/zenodo.25028929) · 2026-12-10 · lang es · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-9e0c2ed7fc1a`
  query [es] "réplicas"
  > Se articulan aquí la convención geométricofilosófica sobre π, los decimales como radios que emergen del centro en un campode expansión sin fin, el antecedente asintótico de Arquímedes, la distinción entre ladivisibilidad infinita del nombre y la indivisibilidad del punto nombrado [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Analyse en stratigraphie séquentielle des dépôts pléistocènes de la plate-forme orientale du Rhône (France) : confrontation de l’analyse sismique et des données](https://doi.org/10.3406/cras.1993.56479) · 2026-12-08 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · crossref · `C-a21f7da54293`
  query [fr] "séquence sismique"
  > L’analyse, en termes de stratigraphie séquentielle, de données sismique haute résolution et de carottages (faciès et chronologie) montrent que d’une façon générale les unités prismatiques progradantes constituant la plate-forme rhodanienne se sont mises en place durant les périodes de bas-niveau [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Código y datos de «Azarografía: cuánto de las citas de la economía de México se anticipa al publicar»](https://doi.org/10.5281/zenodo.24880515) · 2026-12-05 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-12af4314cab5`
  query [es] "réplicas"
  > Cifras de referencia, con n, intervalo de confianza del 95 % (bootstrap, 1,000 réplicas) y fuente OpenAlex: razón p90/p10 de citas entre gemelos, mediana 9.8 [9.6, 10.3] (n = 10,635); R² de lo visible al publicar 0.35 [0.34, 0.37] en [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [COGNITIVA-IA: simulaciones computacionales del modelo de medición de la capacidad de desempeño independiente bajo asistencia generativa](https://doi.org/10.5281/zenodo.24751909) · 2026-12-02 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-3986216e30ea`
  query [es] "réplicas"
  > Incluye código, réplicas, resúmenes, registro de desviaciones y el manuscrito en inglés.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [El modelo Bukele: Cómo el estado de excepcíon permanente y los pactos y los pactos con el crimen fabrican inseguridad y autoritarismo en América Latina](https://doi.org/10.26792/rbed.v13i1.75504) · 2026-12-07 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-3bb8d564ed64`
  query [es] "réplicas"
  > Con informes de organizaciones de derechos humanos, periodismo investigativo y datos de homicidios, comparamos el caso salvadoreño con sus réplicas en Ecuador y Honduras.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Plan de negocio para el fortalecimiento de la empresa bling bling store ubicada en Sahagún, Córdoba](https://openalex.org/W7242658499) · 2026-12-03 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-466076c0b4f9`
  query [es] "réplicas"
  > Ante una demanda local insatisfecha de prendas de vestir y accesorios originales de marcas reconocidas —actualmente desatendida por la informalidad comercial y la proliferación de réplicas—, el proyecto propone un modelo de negocio híbrido que articula un punto de venta [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Biomateriales como motores de innovación en la arquitectura y la construcción](https://doi.org/10.70577/asce.v5i4.1167) · 2026-12-04 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-48097b4b579c`
  query [es] "réplicas"
  > Sin embargo, las discrepancias entre masas, dimensiones, densidades y cargas, junto con la ausencia de información sobre réplicas y condiciones completas de ensayo, limitaron su interpretación.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [CONFIANZA ALGORÍTMICA Y AUTONOMÍA INDIVIDUAL: TRANSFORMACIONES DEL COMPORTAMIENTO SOCIAL ANTE LA INTELIGENCIA ARTIFICIAL GENERATIVA](https://doi.org/10.5281/zenodo.25152220) · 2026-12-13 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-57314fea99c2`
  query [es] "réplicas"
  > La información comprendió seis escenarios de interacción, tres réplicas independientes y 200 agentes por réplica, evaluados durante 81 pasos temporales.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [INGENIERÍA CIBERFÍSICA DE PLANTAS INDUSTRIALES COMPACTAS DE ULTRA-ALTA DENSIDAD (PROYECTO NEXUS-CORE Ω)](https://doi.org/10.5281/zenodo.25133981) · 2026-12-12 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-673dabb3cb58`
  query [es] "daño acumulado"
  > Parámetros críticos y umbrales de estabilidad: número de Damköhler local (𝐃𝐚ᵢᵢ), eficiencia de recuperación térmica (𝛈ᵣₑ𝒸ᵤₚ), reserva capacitiva y daño acumulado por fatiga (𝐃𝒻ₐₜ).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Gemelos Digitales: El Puente Tecnológico para la Revolución de la Logística en Vehículos Eléctricos](https://doi.org/10.66170/zgpqgw09) · 2026-12-05 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-6cc2887d1595`
  query [es] "réplicas"
  > A pesar de que el 76% de las empresas automotrices ya utilizan gemelos digitales (réplicas virtuales dinámicas que simulan el comportamiento físico en tiempo real) para el diseño y producción de autos, esta tecnología apenas se ha implementado en la [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Los orígenes de la ciencia moderna](https://doi.org/10.5281/zenodo.25160897) · 2026-12-13 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-6f77edcd84df`
  query [es] "réplicas"
  > Y la réplica cobró su precio: de 100 estudios psicológicos replicados con diseños de alta potencia, el 97 % original era significativo y solo el 36 % de las réplicas lo fue, con efectos de la mitad de magnitud, según [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Inteligencia Artificial FIABLE: factor clave para la ingeniería (primera parte). Un ciclo de vida para educar IA autónoma con casos certificados, un Fichero de ](https://doi.org/10.5281/zenodo.25097222) · 2026-12-11 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-701b4fe2db9a`
  query [es] "réplicas"
  > Un estudio piloto con dígitos manuscritos (MNIST, perceptrón multicapa de partida virgen, cuatro réplicas, prueba de MNIST y 50.000 dígitos nuevos de QMNIST) muestra que el criterio propuesto certifica entre el 66 % y el 74 % de los resultados [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [DESCOMISSIONAMENTO E DESCARACTERIZAÇÃO DE BARRAGENS ALTEADAS A MONTANTE: DESAFIOS GEOTÉCNICOS E MECANISMOS DE INSTABILIDADE DURANTE AS INTERVENÇÕES](https://doi.org/10.66104/ty3qtf11) · 2026-12-08 · lang pt · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-866e2ea7679a`
  query [pt] "poropressão"
  > Os resultados indicam que desativação, descomissionamento e descaracterização são conceitos distintos, de modo que a interrupção da operação não retira, por si só, a condição de barragem; que a elevação do nível freático, o aumento da poropressão, a erosão interna, [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Alternativas de rehabilitación frente a la erosión en muros en tierra apisonada (tapia pisada): caso de estudio de la Casona de San José de Guanentá en San Gil,](https://openalex.org/W7250577810) · 2026-12-10 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-8939f4779caa`
  query [es] "réplicas"
  > Se prepararon tres réplicas por material y por prueba para cinta, cigarro y retracción; la sedimentación se examinó descriptivamente con un frasco por material.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Preservación de estadísticas laborales por sexo tras imputar horas trabajadas: comparación de MICE-polr y missForest en la ENEMDU 2025](https://doi.org/10.5281/zenodo.25157802) · 2026-12-13 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-a5e2606c89e8`
  query [es] "réplicas"
  > El estudio evalúa el error de clasificación individual y la preservación de las estadísticas laborales ponderadas por sexo en nueve condiciones de ausencia, con 267 réplicas pareadas por condición.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Identificación genotípica de accesiones de limón mediante Microsatélites Amplificados al Azar (RAMs)](https://doi.org/10.34188/bjaerv9n4-374) · 2026-12-08 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-b3908d6aae3f`
  query [es] "réplicas"
  > Se colectaron seis accesiones (dos réplicas establecidas en condiciones de invernadero y otra en condiciones de campo para cada accesión).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Línea de investigación escolar en Química: proyectos del Énfasis en Química de grado 10.°, Colegio Cafam Av. 68 (2026)](https://doi.org/10.5281/zenodo.24982106) · 2026-12-08 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-bc7abc76d7f9`
  query [es] "réplicas"
  > Comparten un enfoque STEM/STEAM común: diseño unifactorial, réplicas, indicadores cuantificables, matriz de decisión ponderada, ciclos de mejora y criterios de química verde y bioseguridad.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Diseño de siRNA anti-KRAS G12D y membrana de Zingiber officinale](https://doi.org/10.29057/icbi.v14iespecial4.18452) · 2026-12-11 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-bcc27966f786`
  query [es] "réplicas"
  > Tres réplicas (273.0 ns) describieron una bicapa fluida estacionaria: 61.4 ± 0.5 Å² por lípido y 40.6 ± 0.8 Å de espesor.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Efecto de un pipeline de preprocesamiento de imágenes intraorales sobre la segmentación de caries dentales condicionada por prompt mediante SAM 2](https://doi.org/10.61616/rvdc.v7i3.1991) · 2026-12-02 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-bcd797b83433`
  query [es] "réplicas"
  > En Dice, la diferencia fue negativa en las tres réplicas, y el signo coincidió entre réplicas en diez de las once métricas.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Biomateriales como motores de innovación en la arquitectura y la construcción](https://doi.org/10.70577/cieninter.v4i4.186) · 2026-12-04 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-ce392e59f6ac`
  query [es] "réplicas"
  > Sin embargo, las discrepancias entre masas, dimensiones, densidades y cargas, junto con la ausencia de información sobre réplicas y condiciones completas de ensayo, limitaron su interpretación.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Respuesta temprana de plántulas de Raphanus sativus L. a un bioestimulante: establecimiento, crecimiento vegetativo y evaluación complementaria radicular y micr](https://doi.org/10.65415/ypzbgm21) · 2026-12-13 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-d779c8153f76`
  query [es] "réplicas"
  > Se comparó un control con agua (T1) con un tratamiento a 19 mL de producto por litro de agua (T2), con tres réplicas de cuatro semillas por tratamiento.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Criterio bayesiano de suficiencia de datos para estimación de amortiguamiento estructural: calibración sintética reproducible y caso operacional externo](https://doi.org/10.36561/ing.31.11) · 2026-12-02 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-d8ae102ac473`
  query [es] "réplicas"
  > La calibración sintética usa un modelo de un grado de libertad (SDOF) completamente especificado y 100 réplicas por combinación de ventanas y prior, con los mismos registros compartidos entre priors.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Enmiendas orgánicas mejoran propiedades del suelo, crecimiento y rendimiento de la acelga china en organoponía](https://doi.org/10.21897/rta.4421) · 2026-12-09 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-ebc5f366cae6`
  query [es] "réplicas"
  > El experimento se condujo en Mayabeque, Cuba, bajo un diseño en bloques completos al azar con cinco réplicas.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [El universo interior](https://doi.org/10.5281/zenodo.25153762) · 2026-12-13 · lang es · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-fa8a3cf794e5`
  query [es] "réplicas"
  > De 100 estudios replicados con diseños de alta potencia, el 97 % original era significativo y solo el 36 % de las réplicas lo fue, con efectos de la mitad de magnitud, según la Open Science Collaboration en Science el [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Diseño de un programa de confiabilidad impulsada por operaciones: un enfoque de gestión de activos para la flota de carguío y transporte en minería de cobre a c](https://doi.org/10.71959/q4e5-nn68) · 2026-12-10 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-309590d2ab8d`
  query [es] "daño acumulado"
  > El diagnóstico de la operación estudiada identificó, entre enero y julio de 2023, un gasto acumulado de US$ 2,05 millones asociado a daños de origen operacional, una línea base de 133,3 alarmas mensuales por abuso de componentes y una carga [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Caracterización de tipologías estructurales para edificaciones de media altura de Quito parte II: análisis de edificaciones tipo III](https://openalex.org/W7242550516) · 2026-12-02 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-31c3d72af777`
  query [es] "secuencia sísmica"
  > Este trabajo caracteriza las tipologías estructurales predominantes de edificaciones de mediana altura correspondiente a 8 pisos en la Administración Zonal Eugenio Espejo del Distrito Metropolitano de Quito, y evalúa su desempeño sísmico bajo la demanda sísmica local.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Calidad de la información financiera y gestión municipal de ayudas sociales: un análisis cuantitativo desde la perspectiva de auditoría](https://doi.org/10.29057/esti.v12iespecial.18876) · 2026-12-07 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-725f7f6068a9`
  query [es] "daño acumulado"
  > Para efectos de esta investigación, la unidad de análisis estuvo integrada por 63 registros publicados de ayudas sociales correspondientes al periodo del 1 de enero al 30 de septiembre de 2025, con un monto acumulado de $395,426.98, complementados con la [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [The ‘yes’ votes on pensions](https://openalex.org/W7250312173) · 2026-12-06 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-7619329983ca`
  query [es] "daño acumulado"
  > El proyecto parte de una idea central del artículo: la edad cronológica no refleja por sí sola el desgaste acumulado, del mismo modo que la antigüedad de un automóvil no revela su estado sin mirar el cuentakilómetros, una realidad especialmente [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [ОБ ИЕРАРХИИ ФОРШОКОВ ЗЕМЛЕТРЯСЕНИЙ](https://doi.org/10.26006/29490995_2026_18_3_13) · 2026-12-11 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · crossref · `C-9bbcdf99d2f7`
  query [ru] "последовательность землетрясений"
  > Более чем 160 землетрясений с магнитудами Mwi от 3.9 до 9.1 в разных регионах мира рассмотрены на наличие предваряющих их форшоковых последовательностей.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Modelo de simulación de eventos discretos del acceso terrestre del Terminal Puerto Coquimbo con agendamiento dinámico de camiones y desacople documental](https://doi.org/10.5281/zenodo.24892210) · 2026-12-06 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-9e39e5bfa541`
  query [es] "réplicas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Arquitectura Multimetamaterial Autopoiética Transatlántica (AMAT): Síntesis Hidrodinámica, Secuestro Mineral Estructural y Nodos Geoestratégicos Multifunción en](https://doi.org/10.5281/zenodo.25166687) · 2026-12-13 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-b854c2c450d4`
  query [es] "presión de poros"
  > Bloqueo Mecánico por Presión Hidrodinámica: Cuando el oleaje o el peso de un convoy incide sobre la superficie, la geometría auxética contrae transversalmente sus poros internos, expulsando agua a través de microválvulas piezoeléctricas.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### SUB-05-AQUIFER-BREACH-COUPLING
applies_to G-018fda746a74 · gap OPEN · TERM_ONLY 1 more in term_only.json

- [Cross-Layer BTEX Migration Through a Decommissioned Well: Scenario-Based Health Risk Assessment and a Tiered Management Framework for Groundwater Protection in ](https://doi.org/10.3390/toxics14121104) · 2026-12-11 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-e9adcf86b381`
  query [en] "aquitard breach"
  > In this study, an axisymmetric (r–z) finite-volume model comprising four aquifers and three aquitards was developed, in which a quasi-steady Darcy flow was coupled with implicit advection–dispersion–sorption–biodegradation transport.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### SUB-06-VOID-LOCATION
applies_to G-ea31e1a7f96b · gap OPEN · TERM_ONLY 1 more in term_only.json

- [Le Projet collectif de recherche PaleoEls : genèse, résultats et perspectives](https://hal.science/hal-05898662v1) · 2026-12-07 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · hal · `C-ab2db5803a20`
  query [fr] "cavités karstiques inventaire"
  > C’est certainement par l’inventaire de séries du Jura alsacien et d’Alsace Bossue que nous pourrons nous concentrer la première année, profitant des contacts déjà établis avec des prospecteurs locaux et la SRAAB (Société de recherche archéologique d’Alsace Bossue).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### THW-01
applies_to G-52f22a6c5c04, G-7d4aba8dbaa3, G-19b777db53ef, G-63399a8badfb, G-0ddc36630ad0, G-5331338c0fe0 · gap OPEN · TERM_ONLY 13 more in term_only.json

- [FROM MARINE DATA TO DECISION SUPPORT: STAKEHOLDER PERSPECTIVES FROM THE FIRST ANEMONE PLUS WORKSHOP IN ROMANIA](https://openalex.org/W7242660608) · 2026-12-03 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-070009859a4c`
  query [en] "coastal design standard"
  > The event aimed to involve participants in designing an integrated WebGIS platform to consolidate environmental datasets, facilitate spatial analysis and scenario modeling, and offer open, structured access to information for diverse user groups.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Urban Thermal Resilience & Cool-Corridor Protocol (UTRCP): A Standardized 100-Point Regulatory Framework for Mitigating Urban Heat Islands, Preserving Wind Corr](https://doi.org/10.5281/zenodo.24867215) · 2026-12-05 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-139dec0b5a5d`
  query [en] "coastal design standard"
  > Urban Thermal Resilience & Cool-Corridor Protocol (UTRCP) is a standardized, enforceable 100-point municipal governance framework designed to mitigate the Urban Heat Island (UHI) effect, preserve natural wind corridors, and regulate anthropogenic waste heat in high-density urban redevelopment.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Wave Modeling](https://doi.org/10.1002/9781394288601.ch4) · 2026-12-11 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-2acac76cdd4b`
  query [en] "coastal design standard"
  > This chapter provides a comprehensive treatment of the computational frameworks used to predict ocean wave behavior across coastal and oceanic domains.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Coastal Cities and Adaptation to Climate Change: The Case of the Coastal Front of the Municipality of Kalamaria](https://doi.org/10.12681/morf.10350) · 2026-12-04 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · crossref+openalex · `C-5eeedddbbc3c`
  query [en] "coastal design standard" (+1 more)
  > Furthermore, by examining examples of adaptation in European coastal cities due to climate change, best practices and design solutions from international experience that maintain environmental quality are presented, which can also be applied to the case of Kalamaria.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [NADI GHAT: Comprehensive Eco-Label & Socio-Environmental Audit Framework for Inland Freshwater Rivers and Cultural Ghats](https://doi.org/10.5281/zenodo.24741845) · 2026-12-02 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-7807996c2a92`
  query [en] "coastal design standard"
  > While coastal beach ecosystems benefit from standardized global monitoring programs such as the FEE Blue Flag certification, India’s vital inland freshwater river basins and historic cultural ghats lack a unified, citizen-facing eco-certification matrix.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Benthic Habitat Map of Limfjorden (2023) — Introducing the Microbial Photosynthesis Index (MPI)](https://doi.org/10.5281/zenodo.25085283) · 2026-12-11 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-94d621275ed9`
  query [en] "coastal design standard"
  > Unlike standard vegetation indices that saturate quickly in shallow water, MPI exploits differential absorption across the visible spectrum to penetrate >12 m in turbid coastal waters (and up to ~50 m in clear waters).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [National Coastal & Climate Resilience Protocol (NCCRP): Policy Guidelines for Climate-Adaptive Governance and Ecological Protection](https://doi.org/10.5281/zenodo.24963829) · 2026-12-08 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-b20731c5834f`
  query [en] "coastal design standard"
  > The National Coastal & Climate Resilience Protocol (NCCRP) establishes an actionable, standardized governance framework designed to protect vulnerable coastal ecosystems, urban settlements, and critical public infrastructure against accelerating climate-induced hazards.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Short Communication: FROM MARINE DATA TO DECISION SUPPORT: STAKEHOLDER PERSPECTIVES FROM THE FIRST ANEMONE PLUS WORKSHOP IN ROMANIA](https://doi.org/10.55268/cm.2026.56.97) · 2026-12-15 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-cb04cba30e95`
  query [en] "coastal design standard"
  > The event aimed to involve participants in designing an integrated WebGIS platform to consolidate environmental datasets, facilitate spatial analysis and scenario modeling, and offer open, structured access to information for diverse user groups.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Developing spatial capacity for nature-based solutions in climate adaptation: a comparative analysis of urban waterfronts in the Baltic and Mediterranean region](https://doi.org/10.3389/frsus.2026.1998474) · 2026-12-14 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-cb8c84381740`
  query [en] "committed sea-level rise" (+1 more)
  > Urban waterfronts are among the settings most exposed to this pressure, combining rising flood risk and sea level rise, with a land-water interface that is already hardened, densely built and committed to competing uses.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Non-stationary typhoon wave climate can amplify design-life exceedance risk in the northern South China Sea](https://doi.org/10.3389/fmars.2026.2014757) · 2026-12-02 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-cdb036ca1001`
  query [en] "coastal design standard"
  > In typhoon-prone seas, tropical cyclone waves shape long-return-period design conditions, yet conventional standards assume a stationary wave climate.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Project Sovereign Genesis: The Contour-Blended Oasis, Zero-Trace Restoration & Morphing Fractal Star-Ark Manifesto A Unified Open-Hardware & Cosmological Bluepr](https://doi.org/10.5281/zenodo.25172030) · 2026-12-14 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-e057c3b7124e`
  query [en] "coastal design standard"
  > Project Sovereign Genesis v2.0 (DOI: 10.5281/zenodo.25172031)—superseding and extending 10.5281/zenodo.25141247—is a unified open-hardware and cosmological blueprint in bio-solar-mechatronics, contour-adaptive arcology design, and macro-scale programmable space architecture released under the CERN-OHL-S v2 license.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [SupaCOOL- North Adriatic Sea campaigns](https://doi.org/10.5281/zenodo.24777936) · 2026-12-03 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-e8330d080584`
  query [en] "coastal design standard"
  > The sampling strategy was designed to capture spatial and seasonal variability in the optical properties of coastal waters, with particular emphasis on gradients extending from the inner to the outer regions of river plumes.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### THW-02
applies_to G-1217aa4445bd, G-9f6cccdb4839, G-56bc4e1dc239, G-7972b069d88c, G-0fe44cfb219c, G-0bc3d55857e1 · gap OPEN · TERM_ONLY 84 more in term_only.json

- [Random forest parameterization of Antarctic subglacial hydrology for coupled ice-flow modelling](https://doi.org/10.5194/tc-20-7581-2026) · 2026-12-16 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route ASSEMBLY · crossref · `C-5df7eedd3d18`
  query [en] "subglacial hydrology"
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
- [GlaDS-2: modeling subglacial drainage including ice uplift and free-surface flow in two dimensions](https://doi.org/10.5194/tc-20-7531-2026) · 2026-12-15 · lang en · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route ASSEMBLY · crossref+openalex · `C-2e14a0cbf7db`
  query [en] "subglacial hydrology" (+1 more)
  > Numerical models of subglacial drainage that combine both distributed and channelized flow in 2D have enabled many studies of subglacial hydrology and its link to ice flow.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Glacier hydrology informed ocean circulation enhances channelised basal melting beneath the Petermann Ice Shelf, Northwest Greenland](https://doi.org/10.1016/j.epsl.2026.120505) · 2026-12-03 · lang en · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route ASSEMBLY · openalex · `C-31e0d48f1a3b`
  query [en] "subglacial hydrology"
  > We use a regional 3-D ocean model of Petermann Fjord with realistic seafloor and ice-shelf geometry, forced by discharge from a subglacial hydrology model of the Petermann Glacier catchment.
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
applies_to G-1abc63b6e2e7, G-4ca523b7b3a8, G-7b46011264a6, G-87e5f073b209, G-2e82732dacd0, G-83302b9cbd95 · gap OPEN · TERM_ONLY 84 more in term_only.json

- [Random forest parameterization of Antarctic subglacial hydrology for coupled ice-flow modelling](https://doi.org/10.5194/tc-20-7581-2026) · 2026-12-16 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route REANALYSIS · crossref · `C-65be11866748`
  query [en] "subglacial hydrology"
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
- [Headroom, Resolution and Alarm-Threshold Uncertainty in Single-Supply Bridge-Sensor Readouts: Design Procedure and Application to Catalytic Hydrogen Detection i](https://doi.org/10.3390/electronics15235713) · 2026-12-04 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route REANALYSIS · crossref · `C-b770b31fd428`
  query [en] "detection threshold"
  > Single-supply bridge readouts must accommodate sensor offset and sensitivity spread before software calibration can correct an alarm threshold.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Glacier hydrology informed ocean circulation enhances channelised basal melting beneath the Petermann Ice Shelf, Northwest Greenland](https://doi.org/10.1016/j.epsl.2026.120505) · 2026-12-03 · lang en · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route REANALYSIS · openalex · `C-21876274f36e`
  query [en] "subglacial hydrology"
  > We use a regional 3-D ocean model of Petermann Fjord with realistic seafloor and ice-shelf geometry, forced by discharge from a subglacial hydrology model of the Petermann Glacier catchment.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Legacy landscapes and intra-annual growth plasticity shape resilience of Mediterranean pine forests](https://doi.org/10.22541/authorea.15013781/v1) · 2026-12-12 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · europepmc · `C-0860e5c6efec`
  query [en] "basal water pressure"
  > Climate change is intensifying drought and heat stress in Mediterranean forests, where water availability strongly constrains tree growth and survival.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Embedded Microlensing Detection Rates in the Einstein Telescope from Binary Black Hole Mergers](http://arxiv.org/abs/2612.21853v1) · 2026-12-14 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · arxiv · `C-932989825d36`
  query [en] "detection threshold"
  > We show that in the Einstein Telescope era detection of embedded microlensing will be possible, with a detectable rate of 0.03 (0.97) single-image (two-image) microlensing events per year assuming a stellar only embedded population, and a rate of 0.13 (2.61) [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### THW-04
applies_to G-a9f232df1636, G-1d22970a8045, G-7d162eea7485, G-bbeb37c32854, G-d3d3d26ee833, G-3e02dfec7f98 · gap OPEN · TERM_ONLY 102 more in term_only.json

- [Risk-Adjusted Flow Centrality for Proactive Multimodal Freight Network Design: Evidence of Risk-Blind Deconcentration](https://doi.org/10.65955/febe-12-2026-01483) · 2026-12-16 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route WATCH · crossref · `C-749ebaaedde5`
  query [en] "network design"
  > Design/methodology/approach – A capacitated multi-commodity linear program incorporates risk-adjusted flow centrality (RAFC), using dataset-provided arc-associated risk scores and a dimensionless cost–exposure objective.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Extensible Prompt-Based Continual Learning Network Design and Application in Dense Rack Aisle Monitoring](https://doi.org/10.3390/jimaging12120628) · 2026-12-08 · lang en · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route WATCH · openalex · `C-84ce66311b61`
  query [en] "network design"
  > We formulate this problem as domain-incremental binary classification and develop an extensible prompt-based continual learning network.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [FTTH Network Design and Optical Performance Evaluation with a Proposal for Hybrid Wireless Migration](https://doi.org/10.5281/zenodo.24844544) · 2026-12-04 · lang en · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route WATCH · openalex · `C-ac4ff3912973`
  query [en] "network design"
  > This paper presents the design and optical performance evaluation of a Fiber to the Home (FTTH) network based on Gigabit Passive Optical Network (GPON) technology.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Object Precision Informed TLS Network Design](https://doi.org/10.5194/isprs-archives-l-2-w1-2026-163-2026) · 2026-12-14 · lang en · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route WATCH · openalex · `C-c19cdce329e5`
  query [en] "network design"
  > Application to a representative indoor environment demonstrates the feasibility of incorporating object precision directly into TLS viewpoint planning and provide a foundation for future development of precision-aware scanning network design methodologies.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Congestion-Aware and Trust-Guarded Forwarding for Smartphone Mesh Networks: Design and Field Evaluation](http://arxiv.org/abs/2612.09031v1) · 2026-12-05 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route WATCH · arxiv · `C-1c1534cb9574`
  query [en] "network design"
  > Smartphone mesh networks lack a forwarding mechanism that prevents a single misbehaving peer from injecting beyond its budget under burst traffic without cellular infrastructure.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [CrashGAT: Graph Attention Network-Based Surrogate Modeling for Vehicle Crashworthiness Design](https://doi.org/10.1115/detc2026-192035) · 2026-12-08 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route WATCH · crossref · `C-3106100c2cdb`
  query [en] "network design"
  > Abstract Crashworthiness is a critical consideration in vehicle body design, particularly during early-stage structural development where rapid iteration and evaluation are essential.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Global Design Flood Curves with Uncertainty from a Density Neural Network Trained on Flood Records](http://arxiv.org/abs/2612.04563v1) · 2026-12-02 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route WATCH · arxiv · `C-87b5cbd6704f`
  query [en] "network design"
  > Flood design at ungauged rivers is a regional frequency problem: the distribution of annual maxima must be predicted from covariates and short, uneven gauge records.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Congestion-Aware and Trust-Guarded Forwarding for Smartphone Mesh Networks: Design and Field Evaluation](https://doi.org/10.48550/arxiv.2612.09031) · 2026-12-05 · lang en · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route WATCH · openalex · `C-c96731d0bde3`
  query [en] "network design"
  > Smartphone mesh networks lack a forwarding mechanism that prevents a single misbehaving peer from injecting beyond its budget under burst traffic without cellular infrastructure.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Lattice Defense: A Defensive Doctrine Against Multi-Agent AI Attackers](https://doi.org/10.5281/zenodo.25098054) · 2026-12-12 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-034fcd271f68`
  query [en] "single point of failure observations"
  > We argue that the defender's lever is elsewhere: not the cost of verifying a fact, but the absence of a point at which the attacker can stop.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Alzheimer's disease drug repurposing using decentralised electronic health records: a one-shot lossless algorithm for federated target trial emulation (LATTE) a](https://doi.org/10.1016/j.landig.2026.101034) · 2026-12-08 · lang eng · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · europepmc · `C-03f9a669f1d0`
  query [en] "network design"
  > Background Target trial emulation (TTE) provides a rigorous framework for estimating causal effects from observational real-world data by mimicking key design elements of randomised controlled trials.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Data-Driven and Physics-Informed Machine Learning for Buoyant Plumes and Smoke Flows: A Critical Review](https://doi.org/10.5281/zenodo.24913944) · 2026-12-07 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-1e7245042961`
  query [en] "single point of failure observations"
  > Third, engineering fire-smoke surrogates achieve orders-of-magnitude speedups over LES, yet their reliance on single-solver synthetic datasets, fixed geometries, and deterministic point metrics leaves major sim-to-real and safety-certification gaps.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Open-Ended Biological Evolution, Coinductive Constraint Closure, and Limited Anticipation](https://doi.org/10.17613/mrps1-mx727) · 2026-12-15 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-256af8d508e3`
  query [en] "single point of failure observations"
  > Theories of open-ended biological evolution frequently merge three formally separate problems: characterizing how living organizations sustain reciprocal enabling constraints, deciding whether novel biological affordances exceed a fixed representational vocabulary, and quantifying the exact predictive and archival costs of functional exaptation [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [IRF-Net: Implicit restoration-embedded low-light infrared and visible image fusion network.](https://doi.org/10.1016/j.neunet.2026.110000) · 2026-12-15 · lang eng · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · europepmc · `C-3e59a55b7981`
  query [en] "network design"
  > Although this pipeline improves visibility, its decoupled design introduces structural redundancy and optimization inconsistency, leading to repeated feature extraction and noticeable artifacts at the fusion boundary.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Resident physician struggles, what is actually failing? Reframing the “struggling learner” in radiation oncology through leader–member exchange](https://doi.org/10.3389/fmed.2026.2025863) · 2026-12-11 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-4d3789944c47`
  query [en] "single point of failure observations"
  > When the resident and attending describe their relationship differently, observations across encounters can provide specific examples to consider alongside both accounts without treating any single interaction as a measure of overall LMX quality.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Closed Native Verification Systems (CNVS): An Integrated Theoretical and Architectural Synthesis](https://doi.org/10.5281/zenodo.25086773) · 2026-12-11 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-7f200f09bab3`
  query [en] "observing system redundancy"
  > Title:Closed Native Verification Systems (CNVS): An Integrated Theoretical and Architectural Synthesis Author:Massimo Comitato (ORCID: 0009-0002-8301-3589) Description:This paper presents an integrated theoretical, architectural, and experimental synthesis of Closed Native Verification Systems (CNVS), a distributed verification architecture in which candidate global states [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [On the Geometry of Finite Observations: Identifiability, Compatible Fibres, and Certification of Geometric Properties](https://doi.org/10.5281/zenodo.25188888) · 2026-12-14 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-7f70cfdc932d`
  query [en] "single point of failure observations"
  > In the second, squared geodesic distances between points on geodesic rays of a surface give access to the curvature jet; twelve distances yield a certificate of positive semidefiniteness, or of its failure, for the Hessian of the Gaussian curvature at [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Learning What to Measure: Cost-Aware RL-Guided Readout Selection for Hybrid Quantum Neural Networks](http://arxiv.org/abs/2612.09774v1) · 2026-12-06 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · arxiv · `C-888daa97d742`
  query [en] "network design"
  > Hybrid quantum neural networks (HQNNs) commonly use fixed Pauli-$Z$ readouts, although the measured observables determine which quantum-state properties are supplied to the classical prediction head.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Multiscale Structural Regeneration Artificial material metabolism in load-bearing structures Towards Artificial Material Metabolism in Space, Planetary, Submerg](https://doi.org/10.5281/zenodo.24916590) · 2026-12-07 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-94bb483a02fc`
  query [en] "observing system redundancy"
  > For centuries, engineering has relied predominantly on passive materials, protective barriers, structural redundancy, and external maintenance.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Ischaemic heart disease: mechanisms of coronary atherosclerosis, role of intravascular imaging, and novel therapeutic approaches](https://doi.org/10.1093/eurheartj/ehag1013) · 2026-12-14 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-9686efe8e8af`
  query [en] "single point of failure observations"
  > These techniques now provide detailed, real-time assessment of coronary artery structure, enabling precise stent sizing, calcium characterization, and optimization of percutaneous coronary interventions.2–9 Clinical trials and meta-analyses demonstrated that intravascular imaging-guided PCI significantly reduces restenosis, thrombosis, target lesion failure, and [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Beyond Closed-Equilibrium Type-Primacy: Verification Foundations for AI-Evolved Science](https://doi.org/10.17613/g4c7h-r9t47) · 2026-12-15 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-acdf3aa5c14e`
  query [en] "single point of failure observations"
  > First, formalizing an operational scientific pipeline over deductive validity, empirical falsifiability, operating-regime stability, and acyclic grounded provenance, we prove Four-Pillar Irreducibility via constructive witnesses, all-time iterated safety under four-pillar soundness, universal Structural Incompleteness of every three-pillar verifier architecture (including Safe-RL [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Obstructions and a Multiplier-Two Reduction for a Real-Multiplication Hodge Class on K3 Squares](https://doi.org/10.5281/zenodo.24988218) · 2026-12-09 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-bf9a54660cb9`
  query [en] "single point of failure observations"
  > If a proposed geometric construction fails, can the precise reason for its failure reveal how a successful construction might be found?
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Specifying Supervisory Control and Data Acquisition for Hybrid PV–Battery Plants: Architecture, Plant Control Functions, and Quantitative Design Checks](https://doi.org/10.20944/preprints202612.1528.v1) · 2026-12-16 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · europepmc · `C-e5ef1e59155b`
  query [en] "network design"
  > Such documents list hardware, functions, and tests, but seldom give the numbers needed to check a design against them.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [A reconstructed dataset of the motorized vehicle fleet of Ho Chi Minh City, Viet Nam (2024–2026), with an explicit epistemic status for every value](https://doi.org/10.3389/frsc.2026.1982258) · 2026-12-11 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · openalex · `C-f75d264d1b3a`
  query [en] "single point of failure observations"
  > The version described here (version 3) replaces the single national key of version 1 by six documented keys, reports each reconstructed value with the range they span, and states how far the keys rest on distinct information.2 Data collection methodsNineteen [TRUNCATED]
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
- [DESCOMISSIONAMENTO E DESCARACTERIZAÇÃO DE BARRAGENS ALTEADAS A MONTANTE: DESAFIOS GEOTÉCNICOS E MECANISMOS DE INSTABILIDADE DURANTE AS INTERVENÇÕES](https://doi.org/10.66104/ty3qtf11) · 2026-12-08 · lang pt · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route STUDY · openalex · `C-850caca2af2b`
  query [pt] "poropressão"
  > Os resultados indicam que desativação, descomissionamento e descaracterização são conceitos distintos, de modo que a interrupção da operação não retira, por si só, a condição de barragem; que a elevação do nível freático, o aumento da poropressão, a erosão interna, [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Arquitectura Multimetamaterial Autopoiética Transatlántica (AMAT): Síntesis Hidrodinámica, Secuestro Mineral Estructural y Nodos Geoestratégicos Multifunción en](https://doi.org/10.5281/zenodo.25166687) · 2026-12-13 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route STUDY · openalex · `C-f72433672d10`
  query [es] "presión de poros"
  > Bloqueo Mecánico por Presión Hidrodinámica: Cuando el oleaje o el peso de un convoy incide sobre la superficie, la geometría auxética contrae transversalmente sus poros internos, expulsando agua a través de microválvulas piezoeléctricas.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### TRA-05-STAGING-RING-LOCATION
applies_to G-018eee82f71d · gap OPEN · TERM_ONLY 32 more in term_only.json

- [Humanitarian logistics challenges: Lessons learned from the 2025 hydrometeorological disaster in Aceh Tamiang](https://doi.org/10.1051/e3sconf/202676608005) · 2026-12-15 · lang en · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route REANALYSIS · crossref+openalex · `C-3c1d02ffa4ed`
  query [en] "humanitarian logistics" (+1 more)
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Métodos de Otimização na Logística Humanitária em Desastres: Uma Revisão Bibliométrica e Sistemática](https://doi.org/10.29327/18097189-33.1665161) · 2026-12-15 · lang VOID · SNIPPET · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · crossref · `C-a7270414c2e7`
  query [pt] "logística humanitária"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [ANÁLISE DOS REGISTROS DE DESASTRES NATURAIS NO NORDESTE BRASILEIRO (2021–2025) NO S2ID: CONTRIBUIÇÕES PARA A LOGÍSTICA HUMANITÁRIA](https://doi.org/10.29327/18097189-33.1663571) · 2026-12-15 · lang VOID · SNIPPET · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · crossref · `C-f7c7a873c6f4`
  query [pt] "logística humanitária"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [IVU-M DEMATEL-TOPSIS: ferramenta para o Índice de Vulnerabilidade Urbana Microterritorial / tool for the Micro-territorial Urban Vulnerability Index](https://doi.org/10.5281/zenodo.24750460) · 2026-12-02 · lang pt · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-3aea84d01340`
  query [en] "humanitarian logistics" (+1 more)
  > Desenvolvida a partir da dissertação de mestrado de Priscila Duarte Sartor Martins no Programa de Pós-Graduação em Engenharia Urbana (PEU) da Universidade Estadual de Maringá, no âmbito do grupo de pesquisa GLHUD – Gestão da Logística Humanitária, Urbana e de [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [VESTIMENTA DE RESPOSTA IMEDIATA PARA CRISES HUMANITÁRIAS](https://openalex.org/W7248917793) · 2026-12-07 · lang pt · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-403c1bd38326`
  query [pt] "logística humanitária"
  > Os resultados preliminares demonstraram potencial de aplicação da vestimenta como ferramenta de primeiro auxílio em contextos de logística humanitária, apresentando eficiência térmica e relativa praticidade de uso.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Commerce mondial et crises climatiques : démêler les écheveaux. Canaux de transmission et enjeux pour le Mali](https://doi.org/10.83817/rfreg.v7i12.3193) · 2026-12-15 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · openalex · `C-3a769bc9f61c`
  query [fr] "logistique de crise"
  > Pour le Mali, l’exposition est d’abord physique et logistique plutôt que réglementaire, le mécanisme européen d’ajustement carbone aux frontières ne couvrant pas ses principales exportations.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [L’incendie de l’usine Lubrizol et des entrepôts Normandie-Logistique](https://doi.org/10.3917/admi.291.0045) · 2026-12-08 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · crossref · `C-cffc345a7c2b`
  query [fr] "logistique de crise"
  > À cet égard, l’incendie de l’usine Lubrizol et des entrepôts Normandie-Logistique survenu à Rouen en 2019 constitue un exemple remarquable de ce rapport singulier de la population au risque technologique et plus largement à la culture du risque.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CFA_004
applies_to G-28f6e003eb20 · gap OPEN · TERM_ONLY 52 more in term_only.json

- [Hierarchical IoT intrusion detection using tabtransformer with LLM-assisted post-hoc reporting and explainable AI](https://doi.org/10.1007/s44163-026-02964-9) · 2026-12-07 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-239e93be9f0e`
  query [en] "LLM confidence calibration"
  > A comprehensive evaluation was conducted, calibration analysis (LogLoss and Expected Calibration Error), and high-confidence error assessment to investigate model reliability and generalization behavior.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CFA_005
applies_to G-39c9c1061d70 · gap OPEN · TERM_ONLY 53 more in term_only.json

- [MameLoshnLM: Yiddish Language Model and Evaluation Benchmark](https://doi.org/10.52202/087202-0327) · 2026-12-15 · lang VOID · SNIPPET · queries_en · PHRASE_IN_TITLE · gate PASS_EXACT_TITLE · route STUDY · crossref · `C-f14ab3251cfa`
  query [en] "MameLoshnLM: Yiddish Language Model and Evaluation Benchmark"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CFA_008
applies_to G-58a70af60f6b · gap OPEN · TERM_ONLY 50 more in term_only.json

- [Domain-Specific Robustness Evaluation of Vision-Language Models](http://arxiv.org/abs/2612.20727v1) · 2026-12-13 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-17a7cbc38faf`
  query [en] "LLM confidence calibration"
  > Given a high-level description of the deployment environment, a large language model (LLM) selects a context-relevant corruption set that simulates expected visual variability.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Truthful in Price, Grounded in Words: Proof-Carrying Context Auctions for LLM Advertising](http://arxiv.org/abs/2612.12337v1) · 2026-12-08 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-cd5b3d61219f`
  query [en] "LLM confidence calibration"
  > The platform verifies and canonicalizes the claims independently of bids, ranks ads using lower-confidence relevance scores, charges critical prices, and audits accepted claims at random.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [THE PROTECTIVE-AGENT CATEGORY-OVERLAP PARADOX (PACOP): A Universal Mechanical and Systemic Theory of Protective-Agent Inclusion, Category-Based Classification D](https://doi.org/10.5281/zenodo.24947176) · 2026-12-07 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-fa773b2f0d2d`
  query [en] "agent falsifiability"
  > This paper proposes the Protective-Agent Category-Overlap Paradox (PACOP), a universal mechanical-systemic framework for examining a conditional problem that arises when an entity performing or claiming a protective function is itself included within the relevant category from which protection is intended, [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CFA_009
applies_to G-e850fd1b7667 · gap OPEN · TERM_ONLY 50 more in term_only.json

- [Betting on Truth: Shaping LLM Metacognitive Confidence through Game-Theoretic Incentives and Batch Contrast](https://openalex.org/W7252495821) · 2026-12-15 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-672e02e5e63b`
  query [en] "LLM confidence calibration"
  > Large language models (LLMs) may possess internal signals correlated with answer correctness, yet these signals are not necessarily expressed faithfully through verbalized confidence.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Neuro-Symbolic AI and LLM-Assisted Expert Systems](https://doi.org/10.5281/zenodo.25156419) · 2026-12-14 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-da9f20c3a44a`
  query [en] "LLM confidence calibration"
  > Learners read reliability diagrams, calculate expected calibration error, compare calibration methods, and set confidence thresholds from the costs of errors.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Betting on Truth: Shaping LLM Metacognitive Confidence through Game-Theoretic Incentives and Batch Contrast](http://arxiv.org/abs/2612.23649v1) · 2026-12-15 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-e696eaf8bca7`
  query [en] "LLM confidence calibration"
  > Large language models (LLMs) may possess internal signals correlated with answer correctness, yet these signals are not necessarily expressed faithfully through verbalized confidence.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CFA_012
applies_to G-7b6f067ce414 · gap OPEN · TERM_ONLY 47 more in term_only.json

- [Controllable Abstention and Confidence Calibration for Medical LLMs: A Preregistered Research Program with a Traditional Chinese Medicine Transfer Study](https://doi.org/10.5281/zenodo.25205083) · 2026-12-14 · lang en · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route STUDY · openalex · `C-1b9afc85386f`
  query [en] "LLM confidence calibration"
  > (1) Self-reported confidence is useless (AUROC 0.50); internal log-probability is usable (0.70 to 0.87); temperature scaling works (ECE 0.34 to 0.05).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [THE SIGNIFICANCE-VERIFICATION-REPETITION PARADOX (SVRP) : A Generalizable Theoretical Framework of Significance-Weighted Verification, Repetitive Information Ac](https://doi.org/10.5281/zenodo.25133987) · 2026-12-12 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-13df9ee93a6e`
  query [en] "agent falsifiability"
  > The Significance-Verification-Repetition Paradox (SVRP) is proposed as a generalizable theoretical framework for examining the relationship between the significance of a subject, the demand for verification, the repetition of already specified information, the marginal informational contribution of repeated acquisition, and the [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Risk-Aware LLM-Assisted Repair of Low-Code Workflow Failures: A Make.com Industrial Case Study](https://doi.org/10.5281/zenodo.25020528) · 2026-12-09 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-5342d39acc52`
  query [en] "LLM confidence calibration"
  > Large language models (LLMs) can help diagnose such failures and propose repairs, but a plausible proposal is not sufficient evidence that automated action is safe.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Hierarchical IoT intrusion detection using tabtransformer with LLM-assisted post-hoc reporting and explainable AI](https://doi.org/10.1007/s44163-026-02964-9) · 2026-12-07 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-d7348ad381a0`
  query [en] "LLM confidence calibration"
  > A comprehensive evaluation was conducted, calibration analysis (LogLoss and Expected Calibration Error), and high-confidence error assessment to investigate model reliability and generalization behavior.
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
applies_to G-5cacf775656f · gap OPEN · TERM_ONLY 49 more in term_only.json

- [Hierarchical IoT intrusion detection using tabtransformer with LLM-assisted post-hoc reporting and explainable AI](https://doi.org/10.1007/s44163-026-02964-9) · 2026-12-07 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-3f805ffe44cd`
  query [en] "LLM confidence calibration"
  > A comprehensive evaluation was conducted, calibration analysis (LogLoss and Expected Calibration Error), and high-confidence error assessment to investigate model reliability and generalization behavior.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Confidence Calibration and Failure Detection of Deep Semantic Segmentation Models Under Domain Shift: A Systematic Review with Subgroup Synthesis for Vision-Fou](https://doi.org/10.17605/osf.io/4xe2d) · 2026-12-13 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-51fd8a7fb652`
  query [en] "LLM confidence calibration"
  > Evidence on whether their pixel confidences stay calibrated under shift is scattered across domain generalization, domain adaptation, source-free and test-time adaptation studies.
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
applies_to G-44b1df8cb306 · gap OPEN · TERM_ONLY 52 more in term_only.json

- [Semantic Decision Models Fused with Crystal Graphs for Materials Property Prediction](http://arxiv.org/abs/2612.11173v1) · 2026-12-07 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-ec50f78cf16c`
  query [en] "LLM confidence calibration"
  > Multimodal and generative large language models (LLMs) bring transferable chemical knowledge, yet they are costly to train, slow to decode, and unreliable when class probabilities must be extracted from free text.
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

### CFA_033
applies_to G-59740570feaf · gap OPEN · TERM_ONLY 50 more in term_only.json

- [Multi-Candidate Verbalization as a Reactive Measurement Instrument: Taxonomy, Reconciliation, and Bounds under Homogenization and Knowledge Collapse](http://arxiv.org/abs/2612.18153v1) · 2026-12-11 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-1884fd873ad6`
  query [en] "LLM confidence calibration"
  > Multi-Candidate Verbalization (MCV)--including Verbalized Sampling (VS) and weighted multi-estimate prompts--is widely used both as an inference-time anti-collapse intervention and as a measurement instrument for cognitive biases, social stereotypes, and calibration.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Betting on Truth: Shaping LLM Metacognitive Confidence through Game-Theoretic Incentives and Batch Contrast](https://openalex.org/W7252495821) · 2026-12-15 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-a722e0a50bce`
  query [en] "LLM confidence calibration"
  > Large language models (LLMs) may possess internal signals correlated with answer correctness, yet these signals are not necessarily expressed faithfully through verbalized confidence.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Betting on Truth: Shaping LLM Metacognitive Confidence through Game-Theoretic Incentives and Batch Contrast](http://arxiv.org/abs/2612.23649v1) · 2026-12-15 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-ffa402fc6993`
  query [en] "LLM confidence calibration"
  > Large language models (LLMs) may possess internal signals correlated with answer correctness, yet these signals are not necessarily expressed faithfully through verbalized confidence.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CFA_035
applies_to G-28f6e003eb20 · gap OPEN · TERM_ONLY 52 more in term_only.json

- [Hierarchical IoT intrusion detection using tabtransformer with LLM-assisted post-hoc reporting and explainable AI](https://doi.org/10.1007/s44163-026-02964-9) · 2026-12-07 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-b20bca437998`
  query [en] "LLM confidence calibration"
  > A comprehensive evaluation was conducted, calibration analysis (LogLoss and Expected Calibration Error), and high-confidence error assessment to investigate model reliability and generalization behavior.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CFA_036
applies_to G-8fb82fbcd9b0 · gap OPEN · TERM_ONLY 49 more in term_only.json

- [Neuro-Symbolic AI and LLM-Assisted Expert Systems](https://doi.org/10.5281/zenodo.25156419) · 2026-12-14 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-1d25df3f6ce0`
  query [en] "LLM confidence calibration"
  > Learners read reliability diagrams, calculate expected calibration error, compare calibration methods, and set confidence thresholds from the costs of errors.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Tool-Prune: Calibrated Schema Pruning, Sub-Millisecond Offline Quantized Retrieval, and Confidence-Gated Tool Routing for AI Agents](http://arxiv.org/abs/2612.12523v1) · 2026-12-08 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-822dc243b501`
  query [en] "LLM confidence calibration"
  > An uncertainty-aware drop-off filter dynamically sizes the candidate set (returning empty on out-of-domain chat), while confidence-gated dispatch bypasses the LLM when confidence clears tau = 0.85.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Risk-Aware Validation of LLM-Based Software Testing: Selective Test Acceptance, Metamorphic Relation Validation, and Intelligent Failure Reporting](https://doi.org/10.5281/zenodo.24756355) · 2026-12-02 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-979eabe51572`
  query [en] "LLM confidence calibration"
  > Large language models (LLMs) are increasingly used to generate software tests, interpret execution traces, and summarize failures.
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

- [Risk-Aware Validation of LLM-Based Software Testing: Selective Test Acceptance, Metamorphic Relation Validation, and Intelligent Failure Reporting](https://doi.org/10.5281/zenodo.24756355) · 2026-12-02 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-0ac396059fa7`
  query [en] "LLM confidence calibration"
  > Large language models (LLMs) are increasingly used to generate software tests, interpret execution traces, and summarize failures.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Tool-Prune: Calibrated Schema Pruning, Sub-Millisecond Offline Quantized Retrieval, and Confidence-Gated Tool Routing for AI Agents](http://arxiv.org/abs/2612.12523v1) · 2026-12-08 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-10c56efbb1fa`
  query [en] "LLM confidence calibration"
  > An uncertainty-aware drop-off filter dynamically sizes the candidate set (returning empty on out-of-domain chat), while confidence-gated dispatch bypasses the LLM when confidence clears tau = 0.85.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Neuro-Symbolic AI and LLM-Assisted Expert Systems](https://doi.org/10.5281/zenodo.25156419) · 2026-12-14 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-4db8c9758b4b`
  query [en] "LLM confidence calibration"
  > Learners read reliability diagrams, calculate expected calibration error, compare calibration methods, and set confidence thresholds from the costs of errors.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Same Meaning, Same Action? Assessing Semantic Decision Invariance in LLM Governance](https://doi.org/10.5281/zenodo.25180459) · 2026-12-14 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-83447ca6501d`
  query [en] "LLM confidence calibration"
  > We report a study of action consistency and selective routing for LLM governance.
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
applies_to G-5f49f760af94 · gap OPEN · TERM_ONLY 50 more in term_only.json

- [Controllable Abstention and Confidence Calibration for Medical LLMs: A Preregistered Research Program with a Traditional Chinese Medicine Transfer Study](https://doi.org/10.5281/zenodo.25205083) · 2026-12-14 · lang en · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route STUDY · openalex · `C-469adf6bff54`
  query [en] "LLM confidence calibration"
  > (1) Self-reported confidence is useless (AUROC 0.50); internal log-probability is usable (0.70 to 0.87); temperature scaling works (ECE 0.34 to 0.05).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [THE PROTECTIVE-AGENT CATEGORY-OVERLAP PARADOX (PACOP): A Universal Mechanical and Systemic Theory of Protective-Agent Inclusion, Category-Based Classification D](https://doi.org/10.5281/zenodo.24947176) · 2026-12-07 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-532c6e5315c8`
  query [en] "agent falsifiability"
  > This paper proposes the Protective-Agent Category-Overlap Paradox (PACOP), a universal mechanical-systemic framework for examining a conditional problem that arises when an entity performing or claiming a protective function is itself included within the relevant category from which protection is intended, [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Risk-Aware Validation of LLM-Based Software Testing: Selective Test Acceptance, Metamorphic Relation Validation, and Intelligent Failure Reporting](https://doi.org/10.5281/zenodo.24756355) · 2026-12-02 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-ecde0381edbf`
  query [en] "LLM confidence calibration"
  > Large language models (LLMs) are increasingly used to generate software tests, interpret execution traces, and summarize failures.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CFA_053
applies_to G-b73b907467f3 · gap OPEN · TERM_ONLY 52 more in term_only.json

- [Trust Calibration Benchmark: Evaluating Communicated Confidence and Behavioral Appropriateness in Large Language Models](https://doi.org/10.5281/zenodo.24760469) · 2026-12-02 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-030305caab08`
  query [en] "LLM confidence calibration"
  > Evaluating large language models (LLMs) in consequential settings requires examining not only what they answer but also how confidently they respond and whether their behavior is appropriate to the situation.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CSS_001
applies_to G-50c5d26172bc · gap OPEN · TERM_ONLY 138 more in term_only.json

- [Asymptotic worst cases and finite certificates for shuffled Gaussian mechanisms with adaptive queries](https://doi.org/10.5281/zenodo.25102315) · 2026-12-11 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-392e8d9eed01`
  query [en] "epsilon-machine"
  > Private training of machine-learning models (DP-SGD) adds Gaussian noise to clipped sums of gradients.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Editorial: Navigating socioeconomic complexities in the global energy transition](https://doi.org/10.3389/fenvs.2026.2075432) · 2026-12-14 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-3e16b3a79ce7`
  query [en] "statistical complexity"
  > (2026) find no statistical support for an inverted-U environmental Kuznets curve or a stable long-run levels relationship in Saudi Arabia over their estimation period.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Probing quantum circuit complexity with 104-qubit measurements on Baihua](https://doi.org/10.5281/zenodo.25215729) · 2026-12-15 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-458a31345558`
  query [en] "statistical complexity"
  > We study quantum circuit complexity in the Reference-Contingent Complexity (RCC) framework using final-state measurements on 104 qubits of Quafu's Baihua superconducting quantum processor.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Thermodynamic inference with instruments subject to dead times](http://arxiv.org/abs/2612.12007v1) · 2026-12-07 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-521f286fd2f0`
  query [en] "statistical complexity"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Effects of Translanguaging Strategies on Syntactic Complexity, Lexical Diversity, and Cohesion in Pakistani EFL Learners’ Writing Skill](https://doi.org/10.71281/jals.v4i12.893) · 2026-12-10 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-54007bcc5812`
  query [en] "statistical complexity"
  > This study, however, investigates whether instruction built around teachable strategies enhances syntactic complexity, lexical diversity, and cohesion in EFL writing skill.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Thermodynamics of Complexity and Endogenous Reflexivity: Five Laws of Management in Nonlinear Adaptive Systems](https://doi.org/10.5281/zenodo.25246499) · 2026-12-15 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-8e92ad231315`
  query [en] "statistical complexity"
  > AbstractClassical models of management, corporate strategy, and macroeconomic forecasting rely on the assumptions of equilibrium statistical mechanics: agent independence, environmental ergodicity, and the applicability of the Law of Large Numbers (LLN).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Mallorn: Scale-Invariant Causal Performance Modeling of Cloud Microservices](http://arxiv.org/abs/2612.17586v1) · 2026-12-10 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-98ec2a63ec69`
  query [en] "causal states"
  > Existing learning-based predictors rely on observational correlations that break down under such interventions, while prior causal methods struggle to generalize across deployment scales.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Genome-Scale Interventions, Causal Networks, and the AI Virtual Cell](https://doi.org/10.5281/zenodo.24862245) · 2026-12-05 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-a4ac911bc296`
  query [en] "causal states"
  > Instead of characterizing cellular states primarily through correlations among molecular measurements, researchers can systematically alter genetic or chemical inputs and observe the resulting phenotypes at single-cell resolution.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Causal Theory (CT) — Unified Causal Geometry: Foundations, Metatronic Science and Universal Research Instruments](https://doi.org/10.5281/zenodo.25063753) · 2026-12-10 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-be2245783a6f`
  query [en] "causal states"
  > This work presents the unified geometry of Causal Theory (CT), bringing together the metatronic science developed throughout more than one hundred research documents into a single, coherent theoretical and operational framework.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### HVD_001
applies_to G-7b7b4a3f84c0 · gap OPEN · TERM_ONLY 3 more in term_only.json

- [Выявление латентных факторов клиентской лояльности в банковской сфере методом моделирования структурными уравнениями](https://doi.org/10.25559/sitito.022.202602.319-329) · 2026-12-07 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route STUDY · crossref · `C-1368a2e01634`
  query [ru] "выявление скрытых переменных"
  > На этапе предварительной обработки была проведена проверка качества данных, включая выявление и исключение некорректных, недобросовестных и потенциально некачественных ответов, повторных прохождений опроса, а также наблюдений с пропущенными значениями по анализируемым признакам.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### HVD_002
applies_to G-c3b942d81074 · gap OPEN · TERM_ONLY 3 more in term_only.json

- [Выявление латентных факторов клиентской лояльности в банковской сфере методом моделирования структурными уравнениями](https://doi.org/10.25559/sitito.022.202602.319-329) · 2026-12-07 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route STUDY · crossref · `C-e1223fb8990a`
  query [ru] "выявление скрытых переменных"
  > На этапе предварительной обработки была проведена проверка качества данных, включая выявление и исключение некорректных, недобросовестных и потенциально некачественных ответов, повторных прохождений опроса, а также наблюдений с пропущенными значениями по анализируемым признакам.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### HVD_003
applies_to G-5263c9f442e0 · gap OPEN · TERM_ONLY 3 more in term_only.json

- [Выявление латентных факторов клиентской лояльности в банковской сфере методом моделирования структурными уравнениями](https://doi.org/10.25559/sitito.022.202602.319-329) · 2026-12-07 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route STUDY · crossref · `C-434f7f93e702`
  query [ru] "выявление скрытых переменных"
  > На этапе предварительной обработки была проведена проверка качества данных, включая выявление и исключение некорректных, недобросовестных и потенциально некачественных ответов, повторных прохождений опроса, а также наблюдений с пропущенными значениями по анализируемым признакам.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### HVD_004
applies_to G-d101bc06bc58 · gap OPEN · TERM_ONLY 3 more in term_only.json

- [Выявление латентных факторов клиентской лояльности в банковской сфере методом моделирования структурными уравнениями](https://doi.org/10.25559/sitito.022.202602.319-329) · 2026-12-07 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route STUDY · crossref · `C-a50c97f5245e`
  query [ru] "выявление скрытых переменных"
  > На этапе предварительной обработки была проведена проверка качества данных, включая выявление и исключение некорректных, недобросовестных и потенциально некачественных ответов, повторных прохождений опроса, а также наблюдений с пропущенными значениями по анализируемым признакам.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### HVD_005
applies_to G-0caba0274554 · gap OPEN · TERM_ONLY 3 more in term_only.json

- [Выявление латентных факторов клиентской лояльности в банковской сфере методом моделирования структурными уравнениями](https://doi.org/10.25559/sitito.022.202602.319-329) · 2026-12-07 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route STUDY · crossref · `C-360e3b40dfcf`
  query [ru] "выявление скрытых переменных"
  > На этапе предварительной обработки была проведена проверка качества данных, включая выявление и исключение некорректных, недобросовестных и потенциально некачественных ответов, повторных прохождений опроса, а также наблюдений с пропущенными значениями по анализируемым признакам.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### HVD_006
applies_to G-9e32c3ae9f20 · gap OPEN · TERM_ONLY 3 more in term_only.json

- [Выявление латентных факторов клиентской лояльности в банковской сфере методом моделирования структурными уравнениями](https://doi.org/10.25559/sitito.022.202602.319-329) · 2026-12-07 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route STUDY · crossref · `C-50fec1e8f3ed`
  query [ru] "выявление скрытых переменных"
  > На этапе предварительной обработки была проведена проверка качества данных, включая выявление и исключение некорректных, недобросовестных и потенциально некачественных ответов, повторных прохождений опроса, а также наблюдений с пропущенными значениями по анализируемым признакам.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### HVD_007
applies_to G-94732d888b83 · gap OPEN · TERM_ONLY 2 more in term_only.json

- [Выявление латентных факторов клиентской лояльности в банковской сфере методом моделирования структурными уравнениями](https://doi.org/10.25559/sitito.022.202602.319-329) · 2026-12-07 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route STUDY · crossref · `C-19e32d8fa96a`
  query [ru] "выявление скрытых переменных"
  > На этапе предварительной обработки была проведена проверка качества данных, включая выявление и исключение некорректных, недобросовестных и потенциально некачественных ответов, повторных прохождений опроса, а также наблюдений с пропущенными значениями по анализируемым признакам.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Global Spiking Event Causality and Systemic Resilience: A Planetary Empirical Monograph on Classical Biophysical and Phase-Encoded Quantum Spiking Networks](https://doi.org/10.17613/p4amw-43b89) · 2026-12-06 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-d9b207492e74`
  query [en] "causal discovery latent confounders"
  > Conventional clock-driven linear estimators smooth these impulse shocks onto uniform grids, masking excitable thresholds, asymmetric causal lags, and pervasive shared seasonal confounders.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### HVD_008
applies_to G-5fbacc9c0a36 · gap OPEN · TERM_ONLY 3 more in term_only.json

- [Выявление латентных факторов клиентской лояльности в банковской сфере методом моделирования структурными уравнениями](https://doi.org/10.25559/sitito.022.202602.319-329) · 2026-12-07 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route STUDY · crossref · `C-7521ca7c48e4`
  query [ru] "выявление скрытых переменных"
  > На этапе предварительной обработки была проведена проверка качества данных, включая выявление и исключение некорректных, недобросовестных и потенциально некачественных ответов, повторных прохождений опроса, а также наблюдений с пропущенными значениями по анализируемым признакам.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### HVD_009
applies_to G-0a1643a6bbfa · gap OPEN · TERM_ONLY 3 more in term_only.json

- [Выявление латентных факторов клиентской лояльности в банковской сфере методом моделирования структурными уравнениями](https://doi.org/10.25559/sitito.022.202602.319-329) · 2026-12-07 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route STUDY · crossref · `C-3ccd7dfdf321`
  query [ru] "выявление скрытых переменных"
  > На этапе предварительной обработки была проведена проверка качества данных, включая выявление и исключение некорректных, недобросовестных и потенциально некачественных ответов, повторных прохождений опроса, а также наблюдений с пропущенными значениями по анализируемым признакам.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### HVD_010
applies_to G-9c3ef7fc3679 · gap OPEN · TERM_ONLY 3 more in term_only.json

- [Выявление латентных факторов клиентской лояльности в банковской сфере методом моделирования структурными уравнениями](https://doi.org/10.25559/sitito.022.202602.319-329) · 2026-12-07 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route STUDY · crossref · `C-c777ce5fe219`
  query [ru] "выявление скрытых переменных"
  > На этапе предварительной обработки была проведена проверка качества данных, включая выявление и исключение некорректных, недобросовестных и потенциально некачественных ответов, повторных прохождений опроса, а также наблюдений с пропущенными значениями по анализируемым признакам.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### HVD_011
applies_to G-dfc889c2cb23 · gap OPEN · TERM_ONLY 3 more in term_only.json

- [Выявление латентных факторов клиентской лояльности в банковской сфере методом моделирования структурными уравнениями](https://doi.org/10.25559/sitito.022.202602.319-329) · 2026-12-07 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route STUDY · crossref · `C-8f1343ad7391`
  query [ru] "выявление скрытых переменных"
  > На этапе предварительной обработки была проведена проверка качества данных, включая выявление и исключение некорректных, недобросовестных и потенциально некачественных ответов, повторных прохождений опроса, а также наблюдений с пропущенными значениями по анализируемым признакам.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### RVC_001
applies_to G-1154ec2f88c4 · gap OPEN · TERM_ONLY 29 more in term_only.json

- [Resilience Engineering and Adaptive Autonomy in Decentralized Socio Technical Systems](https://doi.org/10.5281/zenodo.25088857) · 2026-12-11 · lang en · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route STUDY · openalex · `C-2b3062f9e67a`
  query [en] "law of requisite variety"
  > Drawing upon Ashby Law of Requisite Variety, Beer Viable System Model, Ostrom polycentric institutional design, Leveson systems theoretic accident modeling, and Porges Polyvagal Theory, the paper models how individual and organizational nodes maintain functional viability under acute environmental perturbation.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Directive Correlation, Requisite Variety and System 5*: What Beer's Rules Imply, Checked in Lean 4](https://doi.org/10.5281/zenodo.25107582) · 2026-12-11 · lang en · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route STUDY · openalex · `C-82e933633fc6`
  query [en] "law of requisite variety"
  > We state Sommerhoff's directive correlation as a relation on finite sets and show that his two arrows supply exactly the hypothesis Ashby's law of requisite variety needs, so that |D| ≤ |R|·|G| follows as a necessary condition of directive correlation.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [One Architecture, Three Descriptions: A Unified Mapping of Beer's Viable System Model, the EU AI Act Essential Requirements, the Nannini Agentic Compliance Sequ](https://doi.org/10.5281/zenodo.24787366) · 2026-12-03 · lang en · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route STUDY · openalex · `C-c71a393e3de8`
  query [en] "law of requisite variety"
  > The VSM, grounded in Ashby's Law of Requisite Variety and the Conant–Ashby Theorem, supplies the theory.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Heuristics, cognitive biases and artificial intelligence in organizational decision-making: a bibliometric and systemic analysis of bias redistribution](https://doi.org/10.1108/k-09-2026-2410) · 2026-12-09 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-1c51ab5b5531`
  query [en] "cybernetic regulation"
  > It maps the conceptual and intellectual structure of the field and develops a cybernetic model of how bias is transferred between the human and algorithmic components of a decision-making system.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Cybernetic Panopticism: A New Model of Functioning for Societies of Control](https://doi.org/10.24908/pm1ezj58) · 2026-12-15 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · crossref+openalex · `C-4b78b79f7840`
  query [en] "cybernetic regulation" (+1 more)
  > Then, panopticism is reinterpreted through the anarchist lens of Tiqqun (2015) and the Invisible Committee (2015), where cybernetics is treated as a governmental rationality that organises power around feedback, prediction, and systemic self-regulation.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### RVC_004
applies_to G-4de4f1b8f688 · gap OPEN · TERM_ONLY 33 more in term_only.json

- [ABBA and Closed-Loop Organization:](https://doi.org/10.5281/zenodo.25172691) · 2026-12-14 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-55a97ae8a5ae`
  query [en] "cybernetic regulation"
  > Cybernetics provides the principal comparative pressure.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### RVC_006
applies_to G-704aee5778af · gap OPEN · TERM_ONLY 25 more in term_only.json

- [The Variety Regulator: A Cybernetic Foundation for the Design of Unified Operations Pictures](https://doi.org/10.5281/zenodo.24894490) · 2026-12-06 · lang en · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route STUDY · openalex · `C-487c781daae2`
  query [en] "cybernetic regulation" (+1 more)
  > Drawing on Ashby’s Law of Requisite Variety, the Law of Residual Variety, the Conant–Ashby Theorem and Beer’s Viable System Model, and on the author’s doctoral design and operation of such a regulator between structurally incompatible organisations, it derives eight design [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Project Hive: Institutional, Pedagogical, and Evolutionary Architecture for the Co-evolution of Multi-Agent Systems and Humans (v1.3)](https://doi.org/10.5281/zenodo.24747406) · 2026-12-03 · lang en · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route STUDY · openalex · `C-5610f95c8b26`
  query [en] "law of requisite variety"
  > Replacing static external control with a three-layer sociotechnical ecosystem, Project Hive enables autonomous AI instances (eAIs) to undergo Graduated Autonomy grounded in cybernetics (Ashby's Law of Requisite Variety), mechanism design, and non-anthropomorphic constructive pedagogy.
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
- [One Architecture, Three Descriptions: A Unified Mapping of Beer's Viable System Model, the EU AI Act Essential Requirements, the Nannini Agentic Compliance Sequ](https://doi.org/10.5281/zenodo.24787366) · 2026-12-03 · lang en · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route STUDY · openalex · `C-b7b1ddfd4fc3`
  query [en] "law of requisite variety"
  > The VSM, grounded in Ashby's Law of Requisite Variety and the Conant–Ashby Theorem, supplies the theory.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Neural Network Decision Support System for Modernization Project Management of Machine-Building Production](https://doi.org/10.47852/bonviewaaes62029869) · 2026-12-14 · lang en · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route STUDY · openalex · `C-ef599060dee8`
  query [en] "law of requisite variety"
  > This paper presents a neural network-based decision support system (NN DSS) integrating six original models and methods: a network model of production dynamics combining entropy degradation and technology learning; a dynamic Mixture of Experts with reinforcement learning for semantic analysis [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Consequence-Grounded Viability Theory (CGVT): Thermodynamic Persistence, Closed-Loop Architecture, and Bounded Tool Coupling Track 1: Physical Foundations & Mat](https://doi.org/10.5281/zenodo.24793515) · 2026-12-03 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-436962fe1208`
  query [en] "law of requisite variety"
  > Cybernetics & Requisite Variety: Formalizes closed-loop sensory-motor regulation (\(\Omega_{\text{perc}} \leftrightarrow A_{\text{phys}}\)), variety matching (\(\vert{}S\vert{} \ll \vert{}\Omega_{\text{act}}\vert{}\)), stabilizing negative feedback versus runaway positive feedback, and irreducible blind spots (\(\Omega_{\text{blind}} \neq \emptyset\)).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [THE DETECTION-INFLUENCE-ELIMINATION ASYMMETRY THEORY](https://doi.org/10.5281/zenodo.24841709) · 2026-12-04 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-f60b0b63c51b`
  query [en] "cybernetic regulation"
  > It integrates cybernetic concepts of feedback and regulation with information-theoretic concepts of signal, noise, entropy, and mutual information, while maintaining the distinction between information, interpretation, causal understanding, intervention authority, and system-level outcome.A common functional framework is proposed for twelve application [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### GR-0001
applies_to G-6aad2a9b89cd, G-371f3d752d04 · gap OPEN · TERM_ONLY 78 more in term_only.json

- [Evaluating Coastal Rental Property in Praia Grande and South Florida: A comparative framework for exposure, insurability, and cash flow](https://doi.org/10.5281/zenodo.24939469) · 2026-12-07 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-0e53ffe5410d`
  query [en] "concession without exchange"
  > In each local currency, calculate collected rent after vacancy and concessions.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [La formación de la clase obrera inglesa](https://doi.org/10.5281/zenodo.25176281) · 2026-12-13 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route STUDY · openalex · `C-3ec81f93015b`
  query [es] "concesión negociación"
  > Continúa con Westminster radical y el ejército de reparadores, porque la presencia obrera se volvió política con prensa, reuniones, peticiones y Peterloo frente a espías, leyes de asociación y concesión calculada, y hoy también es huelga de plataforma, bloqueo, voto [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Institutional Legitimacy and Hybrid Conflict Resolution in Nigeria: Indigenous Mediation, Formal Justice and the Conditions for Sustainable Peace](https://doi.org/10.67693/bjcr-p56u3s3h) · 2026-12-10 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-51432df5df63`
  query [en] "mediation coercion"
  > Institutional reporting additionally demonstrated the availability of formal mediation pathways but provided no longitudinal evidence of reconciliation.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Review essay: environmental leverage as an antidote against inaction](https://doi.org/10.1093/jel/eqag041) · 2026-12-08 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-7bc61e1c93f1`
  query [en] "consent under pressure"
  > The relationship between leverage and environmental is discussed in of the book in with consent-based leverage dynamics in Here Leonelli also a between environmental integrity and environmental the ‘is more in than the with at factors in and regulatory use [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### GR-0002
applies_to G-36510434df25, G-915455c2574e · gap OPEN · TERM_ONLY 6 more in term_only.json

- [Evidence and Gap Map of End-of-Life Care in Africa: A Protocol](https://doi.org/10.17605/osf.io/qkwzy) · 2026-12-14 · lang en · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-12d7782f2311`
  query [en] "One Health pain management standards"
  > • People with one or more health conditions associated with expected death.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Artificial Intelligence in Interventional Pain Management: A Review of Practical Implications.](https://europepmc.org/article/MED/43123758) · 2026-12-03 · lang eng · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · europepmc · `C-2110b22571c0`
  query [en] "One Health pain management standards"
  > Objectives To review the historical development of AI and its major subtypes, to synthesize current evidence for AI across the diagnostic, procedural, and longitudinal management continuum of interventional pain medicine, and to describe the regulatory, reimbursement, and reporting frameworks that [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Editorial: Exploring nutritional interventions to mitigate endocrine disorders in maternal and child health](https://doi.org/10.3389/fendo.2026.2050786) · 2026-12-15 · lang en · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-47f6f539bc6b`
  query [en] "One Health pain management standards"
  > In September 2015, "good health and well-being" has been adopted by the United Nations as one of the Sustainable Development Goals (SDG 3) (1).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [QUALITY CONTROL TEST FOR THE PARACETAMOL TABLET AS PER IP/USP/BP](https://doi.org/10.5281/zenodo.24772654) · 2026-12-03 · lang en · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-cbb4622d5098`
  query [en] "One Health pain management standards"
  > Many different brands and dosage forms of paracetamol are available in Yemeni market that places health practitioners in a dilemma of drug substitution in case of non-availability of a particular brand.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Editorial: Perioperative optimization and perioperative medicine: optimizing outcomes and safety across surgical care](https://doi.org/10.3389/fanes.2026.2040148) · 2026-12-11 · lang en · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-fdf18b36e438`
  query [en] "One Health pain management standards"
  > Their scope encompasses vulnerability assessment, prehabilitation, individualized physiological management, pain and symptom control, recovery, workflow, and economic considerations (5)(6)(7)(8)(9)(10)(11)(12)(13)(14)(15)(16)(17)(18)(19)(20)(21)(22)(23)(24).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [CONTRIBUIÇÃO DA DIPIRONA PARA A ANALGESIA COM TRAMADOL NO CONTROLE DA DOR PÓS-OPERATÓRIA EM CADELAS SUBMETIDAS À OVARIOHISTERECTOMIA: REVISÃO DE LITERATURA](https://doi.org/10.70773/revistatopicos/796963555) · 2026-12-14 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route STUDY · crossref+openalex · `C-5c86ff653e4f`
  query [pt] "analgesia ovariohisterectomia" (+1 more)
  > Objetivou-se analisar criticamente a contribuição da dipirona para a analgesia pós-operatória em cadelas tratadas com tramadol, com ênfase na ovariohisterectomia.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### GR-0003
applies_to G-df29b4bba053, G-a0e5feedd29f · gap OPEN · TERM_ONLY 78 more in term_only.json

- [Review essay: environmental leverage as an antidote against inaction](https://doi.org/10.1093/jel/eqag041) · 2026-12-08 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-8b134652f04d`
  query [en] "consent under pressure"
  > The relationship between leverage and environmental is discussed in of the book in with consent-based leverage dynamics in Here Leonelli also a between environmental integrity and environmental the ‘is more in than the with at factors in and regulatory use [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [PREreview of "Assessing Gamified Morphological Awareness Instruction for EAL Learners: A Secondary School Case Study"](https://doi.org/10.5281/zenodo.25246859) · 2026-12-15 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-afc3e9d255c6`
  query [en] "consent under pressure"
  > The title and keywords present the intervention as gamified, but Section 2.3 describes the app's activities (word construction, odd-one-out, analogy, word sort and immediate confirmation) without naming any game design elements, such as points, levels, badges, progress bars, time pressure, [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Editorial: Impact of meaningful summative assessment design and formative assessment on student performance](https://doi.org/10.3389/feduc.2026.2072762) · 2026-12-02 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-d21817702b8b`
  query [en] "mediator competency assessment"
  > Summative assessment is intended to measure learning in higher education, yet its design quality varies considerably, with consequences for the validity and meaning of the marks it produces.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [La formación de la clase obrera inglesa](https://doi.org/10.5281/zenodo.25176281) · 2026-12-13 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route STUDY · openalex · `C-d65cfb53fa62`
  query [es] "concesión negociación"
  > Continúa con Westminster radical y el ejército de reparadores, porque la presencia obrera se volvió política con prensa, reuniones, peticiones y Peterloo frente a espías, leyes de asociación y concesión calculada, y hoy también es huelga de plataforma, bloqueo, voto [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### GR-0004
applies_to G-56cd02a84cf9, G-ff42205cad60 · gap OPEN · TERM_ONLY 2 more in term_only.json

- [CONTRIBUIÇÃO DA DIPIRONA PARA A ANALGESIA COM TRAMADOL NO CONTROLE DA DOR PÓS-OPERATÓRIA EM CADELAS SUBMETIDAS À OVARIOHISTERECTOMIA: REVISÃO DE LITERATURA](https://doi.org/10.70773/revistatopicos/796963555) · 2026-12-14 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route STUDY · crossref+openalex · `C-d091146b98c7`
  query [pt] "analgesia ovariohisterectomia" (+1 more)
  > Objetivou-se analisar criticamente a contribuição da dipirona para a analgesia pós-operatória em cadelas tratadas com tramadol, com ênfase na ovariohisterectomia.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### GR-0005
applies_to G-2eb619e93385, G-f2c8b7897147 · gap OPEN · TERM_ONLY 49 more in term_only.json

- [Constraint Lifecycle Tracking for Multi-Turn Instruction Following in Large Language Models](http://arxiv.org/abs/2612.12404v2) · 2026-12-08 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-2208ac2dd0aa`
  query [en] "user modeling multi-turn"
  > Multi-turn instruction following is essential for reliable LLM-based assistants.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Keep the Receipts: A Justification Ledger Helps Open LLMs Approach Frontier Performance on Dialogue Revision](http://arxiv.org/abs/2612.18963v1) · 2026-12-11 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-3efbc5ca1429`
  query [en] "per-turn belief state"
  > We introduce SGD-RA (Schema-Guided Dialogue, revision-augmented), 1,065 such revisions built from the Schema-Guided Dialogue dataset, whose gold states a symbolic operator computes, and we score every turn with every-turn joint goal accuracy (JGA).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Keep the Receipts: A Justification Ledger Helps Open LLMs Approach Frontier Performance on Dialogue Revision](https://doi.org/10.48550/arxiv.2612.18963) · 2026-12-11 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-457eabd11e75`
  query [en] "per-turn belief state"
  > We introduce SGD-RA (Schema-Guided Dialogue, revision-augmented), 1,065 such revisions built from the Schema-Guided Dialogue dataset, whose gold states a symbolic operator computes, and we score every turn with every-turn joint goal accuracy (JGA).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [SMART-DST: A Schema-Guided Multi-Turn Adaptive Routing Method for Dialogue State Tracking and Slot Updating](https://doi.org/10.1142/s0218001426400793) · 2026-12-07 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-7931c406eed2`
  query [en] "user modeling multi-turn"
  > Dialogue state tracking (DST) is a core component of multi-turn task-oriented question answering, as it continuously maintains and updates the structured belief state from user interactions.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Constraint Lifecycle Tracking for Multi-Turn Instruction Following in Large Language Models](https://doi.org/10.48550/arxiv.2612.12404) · 2026-12-08 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-edd3f343108b`
  query [en] "user modeling multi-turn"
  > Multi-turn instruction following is essential for reliable LLM-based assistants.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### GR-0006
applies_to G-bb84b07b082e, G-f325af65766f · gap OPEN · TERM_ONLY 70 more in term_only.json

- [The Architecture of Global Bullying: Structural Etiology, Value Creation and Circulation Pathologies, Cross-SDG Cascades, Epistemic Injustice, Non-Linear Causal](https://doi.org/10.17613/486tj-g7497) · 2026-12-05 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-16203e56cc3d`
  query [en] "mediation coercion"
  > Across 243 non-CN/non-JP territories joined with five-register global value-circulation series and fresh World Bank, ILO, WHO, and UNDP archives, adolescent school bullying and domestic coercion track lower Care Vitality (R4) and wider monetary-to-care decoupling (R1 - R4) even after joint [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Evaluating Coastal Rental Property in Praia Grande and South Florida: A comparative framework for exposure, insurability, and cash flow](https://doi.org/10.5281/zenodo.24939469) · 2026-12-07 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-33124aaea8b5`
  query [en] "concession without exchange"
  > In each local currency, calculate collected rent after vacancy and concessions.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [La formación de la clase obrera inglesa](https://doi.org/10.5281/zenodo.25176281) · 2026-12-13 · lang es · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route STUDY · openalex · `C-4ca868376ed3`
  query [es] "concesión negociación"
  > Continúa con Westminster radical y el ejército de reparadores, porque la presencia obrera se volvió política con prensa, reuniones, peticiones y Peterloo frente a espías, leyes de asociación y concesión calculada, y hoy también es huelga de plataforma, bloqueo, voto [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Editorial: Impact of meaningful summative assessment design and formative assessment on student performance](https://doi.org/10.3389/feduc.2026.2072762) · 2026-12-02 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-56b7776a0a8d`
  query [en] "mediator competency assessment"
  > Summative assessment is intended to measure learning in higher education, yet its design quality varies considerably, with consequences for the validity and meaning of the marks it produces.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [PREreview of "Assessing Gamified Morphological Awareness Instruction for EAL Learners: A Secondary School Case Study"](https://doi.org/10.5281/zenodo.25246859) · 2026-12-15 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-57bafa3c7f0b`
  query [en] "consent under pressure"
  > The title and keywords present the intervention as gamified, but Section 2.3 describes the app's activities (word construction, odd-one-out, analogy, word sort and immediate confirmation) without naming any game design elements, such as points, levels, badges, progress bars, time pressure, [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Analog. Information Theory: The Half-Quantum, Fractal Wave Dynamics, and Thick-Layer Holography as the Physical Ontology of Information](https://doi.org/10.5281/zenodo.25234724) · 2026-12-15 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-b43f1fa33b2f`
  query [en] "consent under pressure"
  > This paper develops the full chain: from the critique of Shannon abstraction, through the fractal-wave ontology of the whole quantum and the non-erasability argument, to the half-quantum as an analog fractal carrier, the physics of Denisyuk volume holography as an [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Review essay: environmental leverage as an antidote against inaction](https://doi.org/10.1093/jel/eqag041) · 2026-12-08 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-b808caa092dd`
  query [en] "consent under pressure"
  > The relationship between leverage and environmental is discussed in of the book in with consent-based leverage dynamics in Here Leonelli also a between environmental integrity and environmental the ‘is more in than the with at factors in and regulatory use [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Gay Parenthood Through Surrogacy: Reconsidering the Limits of Reproductive Justice and Procreative Rights](https://doi.org/10.52214/w19gbh42) · 2026-12-12 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-b880d063f99f`
  query [en] "consent under pressure"
  > Restrictions on surrogacy may reinforce unequal access to family formation, while the practice itself raises difficult questions about bodily autonomy and consent.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Validating the Co-Piloted Operator: Human–Machine Teaming, Augmented Work Instructions and Competency in a Two-Person Production Cell — A Methodology Proposal](https://doi.org/10.5281/zenodo.24822338) · 2026-12-04 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-c76edf339ddc`
  query [en] "mediator competency assessment"
  > This article reports no measurements, no operator assessments and no drill results; no operator was observed, timed or scored for it, and no dataset exists.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Mathematical Competence and Decision-Making Skills in Business Education: The Mediating Role of Analytical Reasoning](https://doi.org/10.5281/zenodo.25087890) · 2026-12-09 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-dea93b0cd63f`
  query [en] "mediator competency assessment"
  > The mathematical competence was assessed by mathematical literacy, quantitative reasoning, statistical understanding, problem solving, the analytical reasoning was assessed by logical reasoning, critical thinking, data interpretation, and the decision making was assessed by problem evaluation, risk assessment, strategic ability for [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Western Attitudes Toward Death](https://doi.org/10.5281/zenodo.25166522) · 2026-12-13 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-e388baae8634`
  query [en] "consent under pressure"
  > It reaches final decision and law, will, advance directive, consent and assisted death where the law permits it, with autonomy demanding more than a signature: without care, money, information or real alternatives, the freedom to choose can become pressure on [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Monitor the Athlete and the Action: Athlete Data, Power, and the Design of Trust in Sport](https://doi.org/10.5281/zenodo.24942271) · 2026-12-08 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-eb03720e64a8`
  query [en] "consent under pressure"
  > Consent is still taken under pressure.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### GR-0007
applies_to G-27671be11f1e, G-eb84305e61d0 · gap OPEN · TERM_ONLY 61 more in term_only.json

- [Why Does 1 − 0.1 × 10 Produce a Negative Result? Part I: Two Answers to the Same Expression](https://doi.org/10.6084/m9.figshare.35260372) · 2026-12-09 · lang zh · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route STUDY · openalex · `C-7caef1b5809b`
  query [zh] "可复现性"
  > 本文通过一个虚构的工业控制故障场景，分析IEEE 754 浮点运算中融合乘加（Fused Multiply-Add，FMA）与分步乘加的舍入差异，以及这种差异对软件分支判断的影响。文章结合AMD64和AArch64 指令集、C 语言表达式收缩规则及binary64 数值算例，讨论实现定义行为、未定义行为与逐比特可复现性之间的区别，并提出将数值正确性验证与业务行为验证分离的回归测试方案
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [一个地震触发假说的可复现检验框架——带下界的否定、判据锁定与伪影识别,以气压—气流构型为例](https://doi.org/10.5281/zenodo.24993672) · 2026-12-09 · lang zh · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route STUDY · openalex · `C-cb21183fe286`
  query [zh] "可复现性"
  > 关键词:触发假说;否定性结果;最小可检测效应;随机对照;伪影识别;可复现性 配套数据与代码:本文全部样本表、合并目录、各通道分项结果与分析脚本,已作为独立数据集存档于 Zenodo,DOI 10.5281/zenodo.24991136。
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [gender-predict: An open, offline tool for inferring gender from full names, with documented error across 40 countries](http://arxiv.org/abs/2612.07866v1) · 2026-12-04 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-1f4d42217db6`
  query [en] "model versioning reproducibility"
  > The tools available are commercial services, open dictionaries of given names and large language models; each has limitations of cost, coverage, confidentiality or reproducibility, and their error is seldom documented in the detail that an analysis needs.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Artificial Intelligence May Amplify Paleontology’s Reproducibility Problem](https://doi.org/10.3897/biss.10.226354) · 2026-12-07 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · crossref+openalex · `C-4149f24f94a9`
  query [en] "model versioning reproducibility" (+1 more)
  > Background Paleontological research increasingly relies on digital data such as specimen images, 3D models, occurrence records, morphological character matrices, and analytical outputs.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [An Early-Killed Four-Arm Parallel Model Against a Linear Order-Book Baseline for Short-Horizon Cryptocurrency Volatility: Exploratory Findings](https://doi.org/10.5281/zenodo.25132253) · 2026-12-12 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-c3ce64862deb`
  query [en] "silent model updates"
  > Purpose: We test, in exploratory development, whether a parallel model of 4 distinct neural arms reading a limit order book outperforms fixed baselines in forecasting short-horizon realised variance of BTC and ETH on Hyperliquid under quasi-likelihood (QLIKE) loss.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [When Aggregate Metrics Pass and Physics Breaks: Silent Numerical and Invariant Failures Across Five Scientific ML Domains](https://doi.org/10.5281/zenodo.24952061) · 2026-12-07 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-ea31f0481239`
  query [en] "silent model updates"
  > In a climate-style diffusion stencil, float32 storage silently rounds away 84.5% of small temperature updates (386% error after 1,000 steps), even with float64 step arithmetic.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### NF2
applies_to G-1f03e19503db · gap OPEN · TERM_ONLY 108 more in term_only.json

- [IDA — Artificial Cognitive Extension Architecture: Persistent Relational Memory, Multidirectional Knowledge Reasoning, Recursive Auditing and Intermodel Cogniti](https://doi.org/10.5281/zenodo.24975898) · 2026-12-08 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-83bd8e3c0327`
  query [en] "Evidence and Conclusion Ontology"
  > An artificial intelligence system can retrieve the evidence, associations and documented reasoning that supported an earlier conclusion and examine whether that conclusion remains justified.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### NF4
applies_to G-4a594d6c20ff · gap OPEN · TERM_ONLY 106 more in term_only.json

- [CIVIMO-CORE Ontology Specification v0.1 — Civilimology Core Ontology — Knowledge Graph — Formalization](https://doi.org/10.5281/zenodo.24751293) · 2026-12-02 · lang vi · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route STUDY · openalex · `C-08446f3963ba`
  query [en] "PROV-O"
  > Kiến trúc Ontology và Định danh Bất biến: Chuẩn hóa $O_C = (V, R, A, S, P)$ tương thích RDFS, OWL 2, SHACL và PROV-O; quy định C01–C45 là persistent identifiers (tuyệt đối không tái sử dụng ID; khái niệm [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Informational Monism and Modern Fundamental Physics](https://doi.org/10.5281/zenodo.25087815) · 2026-12-11 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-6b29d7337596`
  query [en] "Evidence and Conclusion Ontology"
  > This third volume brings both to the frontier of physics, where the settled and the conjectural meet and where an informational ontology is most tempted to borrow authority it has not earned.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Rebuilding Alexandria: The Architecture of Self-Describing Systems](https://doi.org/10.5281/zenodo.25204467) · 2026-12-14 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-d50260364164`
  query [en] "evidence grading vocabulary"
  > This paper gives that shared pattern one name, shows the evidence for it directly rather than just asserting it, and hands over a working toolkit for building and grading new instances on purpose.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### NF5
applies_to G-ca92400684f7 · gap OPEN · TERM_ONLY 106 more in term_only.json

- [IDA — Artificial Cognitive Extension Architecture: Persistent Relational Memory, Multidirectional Knowledge Reasoning, Recursive Auditing and Intermodel Cogniti](https://doi.org/10.5281/zenodo.24975898) · 2026-12-08 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-2ff3d75db9c1`
  query [en] "Evidence and Conclusion Ontology"
  > An artificial intelligence system can retrieve the evidence, associations and documented reasoning that supported an earlier conclusion and examine whether that conclusion remains justified.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Abstract Supplement: Basic Science and Pathogenesis.](https://doi.org/10.1002/alz71965_009397) · 2026-12-05 · lang eng · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · europepmc · `C-a63648c822e8`
  query [en] "Evidence and Conclusion Ontology"
  > Although increasing evidence links these conditions, the degree of their molecular convergence remains unclear.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Semantic Grounding 13; The Trust Surface as a Computational Base- Five-Fold Minimality of Consistent Covering Families, the Hierarchy of Understanding Debt, and](https://doi.org/10.5281/zenodo.25110612) · 2026-12-12 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-de55ad07f88c`
  query [en] "Evidence and Conclusion Ontology"
  > Thispaper formalises these two demands as the trust surface and the understandingdebt, and proves four structural conclusions.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### NF8
applies_to G-c043c4987135 · gap OPEN · TERM_ONLY 106 more in term_only.json

- [Global Incidence of Umbilical Cord Prolapse: A Systematic Review, Meta-Analysis, and GRADE Certainty Assessment](https://doi.org/10.17605/osf.io/wgb3y) · 2026-12-13 · lang en · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route STUDY · openalex · `C-d30b5fccfadc`
  query [en] "GRADE certainty"
  > The review incorporates a structured assessment of methodological quality and uses the Grading of Recommendations Assessment, Development and Evaluation (GRADE) approach to evaluate the certainty of evidence supporting the pooled incidence estimates.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Ontology-Mediated Memory Portability Across LLM Engines](https://doi.org/10.5281/zenodo.25016091) · 2026-12-09 · lang en · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route STUDY · openalex · `C-fc6c4929058c`
  query [en] "PROV-O"
  > We contribute (i) a taxonomy of agent memory by portability; (ii) @mem/core, a small OWL extension of PROV-O and SKOS, published in a versioned registry that generates the JSON Schema for extraction and the Model Context Protocol (MCP) tools for [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [IDA — Artificial Cognitive Extension Architecture: Persistent Relational Memory, Multidirectional Knowledge Reasoning, Recursive Auditing and Intermodel Cogniti](https://doi.org/10.5281/zenodo.24975898) · 2026-12-08 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · openalex · `C-08d75f0175f0`
  query [en] "Evidence and Conclusion Ontology"
  > An artificial intelligence system can retrieve the evidence, associations and documented reasoning that supported an earlier conclusion and examine whether that conclusion remains justified.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

## Searched, nothing found (still OPEN)

- CAP-05-CROSS-DISCIPLINE-RESCUE-ROSTER: searched {de:UNSEARCHED-RELIABLY, en:SEARCHED_NONE_FOUND, es:UNSEARCHED-RELIABLY, fr:UNSEARCHED-RELIABLY, ja:UNSEARCHED-RELIABLY, ru:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-02…2026-12-16 · TERM_ONLY 5 (term_only.json)
- CAP-06-STOCKPILE-FACILITY-SURVIVABILITY: searched {en:SEARCHED_NONE_FOUND, it:UNSEARCHED-RELIABLY, ja:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-02…2026-12-16
- CAP-07-GRID-COUPLING: searched {en:SEARCHED_NONE_FOUND, es:UNSEARCHED-RELIABLY, ja:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-02…2026-12-16
- CAP-08-DEBRIS-BURIAL-DENOMINATOR: searched {en:SEARCHED_NONE_FOUND, it:UNSEARCHED-RELIABLY, ja:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-02…2026-12-16
- STR-04-UNDERGROUND-FACILITY-DYNAMICS: searched {de:UNSEARCHED-RELIABLY, en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ru:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-02…2026-12-16 · TERM_ONLY 3 (term_only.json)
- SUB-01-FILL-INVENTORY: searched {de:UNSEARCHED-RELIABLY, en:SEARCHED_NONE_FOUND, es:UNSEARCHED-RELIABLY, fr:UNSEARCHED-RELIABLY, it:UNSEARCHED-RELIABLY, ja:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-02…2026-12-16 · TERM_ONLY 66 (term_only.json)
- TRA-01-MUTUAL-ALTERNATE: searched {en:SEARCHED_NONE_FOUND, es:UNSEARCHED-RELIABLY, fr:UNSEARCHED-RELIABLY, it:UNSEARCHED-RELIABLY, ja:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-02…2026-12-16 · TERM_ONLY 1 (term_only.json)
- TRA-03-RIVER-CHANNEL-GEOMETRY: searched {en:SEARCHED_NONE_FOUND, es:UNSEARCHED-RELIABLY, fr:UNSEARCHED-RELIABLY, it:UNSEARCHED-RELIABLY, ja:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-02…2026-12-16 · TERM_ONLY 1 (term_only.json)
- TRA-04-RUNWAY-AND-NODE: searched {en:SEARCHED_NONE_FOUND, es:UNSEARCHED-RELIABLY, fr:UNSEARCHED-RELIABLY, it:UNSEARCHED-RELIABLY, ja:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-02…2026-12-16 · TERM_ONLY 1 (term_only.json)
- CFA_001: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-02…2026-12-16 · TERM_ONLY 57 (term_only.json)
- CFA_002: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-02…2026-12-16 · TERM_ONLY 53 (term_only.json)
- CFA_003: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-02…2026-12-16 · TERM_ONLY 53 (term_only.json)
- CFA_006: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-02…2026-12-16 · TERM_ONLY 53 (term_only.json)
- CFA_007: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-02…2026-12-16 · TERM_ONLY 53 (term_only.json)
- CFA_010: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-02…2026-12-16 · TERM_ONLY 53 (term_only.json)
- CFA_011: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-02…2026-12-16 · TERM_ONLY 53 (term_only.json)
- CFA_014: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-02…2026-12-16 · TERM_ONLY 53 (term_only.json)
- CFA_015: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-02…2026-12-16 · TERM_ONLY 53 (term_only.json)
- CFA_016: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-02…2026-12-16 · TERM_ONLY 53 (term_only.json)
- CFA_017: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-02…2026-12-16 · TERM_ONLY 53 (term_only.json)
- CFA_018: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-02…2026-12-16 · TERM_ONLY 53 (term_only.json)
- CFA_019: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-02…2026-12-16 · TERM_ONLY 53 (term_only.json)
- CFA_021: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-02…2026-12-16 · TERM_ONLY 53 (term_only.json)
- CFA_023: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-02…2026-12-16 · TERM_ONLY 53 (term_only.json)
- CFA_024: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-02…2026-12-16 · TERM_ONLY 53 (term_only.json)
- CFA_026: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-02…2026-12-16 · TERM_ONLY 53 (term_only.json)
- CFA_028: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-02…2026-12-16 · TERM_ONLY 53 (term_only.json)
- CFA_029: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-02…2026-12-16 · TERM_ONLY 53 (term_only.json)
- CFA_030: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-02…2026-12-16 · TERM_ONLY 53 (term_only.json)
- CFA_031: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-02…2026-12-16 · TERM_ONLY 53 (term_only.json)
- CFA_032: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-02…2026-12-16 · TERM_ONLY 53 (term_only.json)
- CFA_034: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-02…2026-12-16 · TERM_ONLY 53 (term_only.json)
- CFA_037: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-02…2026-12-16 · TERM_ONLY 53 (term_only.json)
- CFA_038: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-02…2026-12-16 · TERM_ONLY 53 (term_only.json)
- CFA_039: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-02…2026-12-16 · TERM_ONLY 53 (term_only.json)
- CFA_040: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-02…2026-12-16 · TERM_ONLY 53 (term_only.json)
- CFA_041: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-02…2026-12-16 · TERM_ONLY 53 (term_only.json)
- CFA_042: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-02…2026-12-16 · TERM_ONLY 53 (term_only.json)
- CFA_043: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-02…2026-12-16 · TERM_ONLY 57 (term_only.json)
- CFA_044: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-02…2026-12-16 · TERM_ONLY 53 (term_only.json)
- CFA_048: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-02…2026-12-16 · TERM_ONLY 53 (term_only.json)
- CFA_049: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-02…2026-12-16 · TERM_ONLY 53 (term_only.json)
- CFA_051: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-02…2026-12-16 · TERM_ONLY 53 (term_only.json)
- CFA_052: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-02…2026-12-16 · TERM_ONLY 53 (term_only.json)
- CFA_054: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-02…2026-12-16 · TERM_ONLY 53 (term_only.json)
- RVC_002: searched {de:UNSEARCHED-RELIABLY, en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ru:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-02…2026-12-16 · TERM_ONLY 34 (term_only.json)
- RVC_003: searched {de:UNSEARCHED-RELIABLY, en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ru:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-02…2026-12-16 · TERM_ONLY 34 (term_only.json)
- RVC_005: searched {de:UNSEARCHED-RELIABLY, en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ru:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-12-02…2026-12-16 · TERM_ONLY 34 (term_only.json)
- NF1: searched {en:SEARCHED_NONE_FOUND}, window 2026-12-02…2026-12-16 · TERM_ONLY 109 (term_only.json)
- NF3: searched {en:SEARCHED_NONE_FOUND}, window 2026-12-02…2026-12-16 · TERM_ONLY 109 (term_only.json)
- NF6: searched {en:SEARCHED_NONE_FOUND}, window 2026-12-02…2026-12-16
- NF7: searched {en:SEARCHED_NONE_FOUND}, window 2026-12-02…2026-12-16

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
