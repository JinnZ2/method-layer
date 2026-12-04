# Gap search 2026-11-16 … 2026-11-30 (PROPOSED, unreviewed)

Every row is a CANDIDATE: lexical match on title + abstract, read depth SNIPPET/ABSTRACT,
so CANDIDATE is the ceiling. Order within a gap (declared sort key, not relevance): basis
queries_en before term_set, then match strength PHRASE_IN_TITLE > ALL_IN_TITLE >
PHRASE_IN_ABSTRACT > ALL_IN_TITLE_PLUS_ABSTRACT. Audit decides FILLED / PARTIAL / reject (with reason) in
`search/audit.jsonl`; this file is never edited by the loop. A gap with nothing found is
still OPEN: "searched {langs, venues, date}", never "no evidence exists".

```
records 120 · jobs 1221 · saved 1221 · NOT_RUN 0 · returned 14179 · matched 726 · candidates 127 on 38 records · TERM_ONLY 3196 (term_only.json)
removed {"NO_MATCH": 12581, "NO_TITLE": 861, "OUT_OF_WINDOW": 11, "SEEN_IN_EARLIER_RUN": 0}
language states {"CANDIDATES": 59, "SEARCHED_NONE_FOUND": 90, "UNSEARCHED-RELIABLY": 422}
OpenAlex NOT_SEARCHED_BY_LOOP
```

## Candidates per gap

### CAP-01-STAGING-AS-PRODUCTION
applies_to G-f3813f56b2af · gap OPEN · TERM_ONLY 4 more in term_only.json

- [A STUDY ON THE EFFECTIVENESS OF PUBLIC-PRIVATE DISASTER ASSISTANCE AGREEMENTS USING UNMANNED AERIAL VEHICLES IN MUNICIPALITIES 市町村における無人航空機を用いた災害時応援協定の実効性に関する研究](https://doi.org/10.2208/jscejj.26-24169) · 2026-11-19 · lang VOID · SNIPPET · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · crossref · `C-3e10304e92d9`
  query [ja] "災害時応援協定"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CAP-02-CAPABILITY-ON-RAMP
applies_to G-c343a45ae60c · gap OPEN · TERM_ONLY 4 more in term_only.json

- [A STUDY ON THE EFFECTIVENESS OF PUBLIC-PRIVATE DISASTER ASSISTANCE AGREEMENTS USING UNMANNED AERIAL VEHICLES IN MUNICIPALITIES 市町村における無人航空機を用いた災害時応援協定の実効性に関する研究](https://doi.org/10.2208/jscejj.26-24169) · 2026-11-19 · lang VOID · SNIPPET · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · crossref · `C-dd6e3d96dfd1`
  query [ja] "災害時応援協定"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CAP-03-GRADUATED-FABRICATION-RESPONSE
applies_to G-890b01039c33 · gap OPEN · TERM_ONLY 4 more in term_only.json

- [A STUDY ON THE EFFECTIVENESS OF PUBLIC-PRIVATE DISASTER ASSISTANCE AGREEMENTS USING UNMANNED AERIAL VEHICLES IN MUNICIPALITIES 市町村における無人航空機を用いた災害時応援協定の実効性に関する研究](https://doi.org/10.2208/jscejj.26-24169) · 2026-11-19 · lang VOID · SNIPPET · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route ASSEMBLY · crossref · `C-22d6ca6ee27f`
  query [ja] "災害時応援協定"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CAP-04-RESPONDER-SCENARIO-MISMATCH
applies_to G-7b27f6d79b75 · gap OPEN · TERM_ONLY 12 more in term_only.json

- [Application of Artificial Intelligence to the Resilience and Viability of Supply Chains / Application de l'intelligence artificielle à la résilience et à la via](https://theses.hal.science/tel-05882607v1) · 2026-11-26 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · hal · `C-beaad9900dad`
  query [fr] "logistique de crise"
  > L’ensemble de ces travaux contribue à enrichir la compréhension des mécanismes par lesquels les technologies d’IA, lorsqu’elles sont conçues de manière interprétable et intégrées à des approches de simulation, peuvent renforcer la robustesse, la flexibilité et la continuité des chaînes [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Les leçons tirées des expériences de terrain sur la résilience des hôpitaux face à la pandémie de Covid-19](https://hal.science/hal-05883455v1) · 2026-11-26 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · hal · `C-eb2b5b4a98e2`
  query [fr] "logistique de crise"
  > Nous présentons ici une analyse comparative des leçons apprises par les hôpitaux et leur personnel autour de quatre thèmes communs qui ont fait l'objet d'analyses empiriques : 1) la réorganisation des infrastructures; 2) la gestion des ressources humaines;3) la prévention [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### SCR-01-TERRAIN-IMPOUNDMENT-SCREEN
applies_to G-8d6af07ac3a2 · gap OPEN · TERM_ONLY 11 more in term_only.json

- [三峡水库巨型顺层滑坡涌浪机理与风险防控](https://doi.org/10.3799/dqkx.2026.202) · 2026-11-16 · lang VOID · SNIPPET · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route STUDY,WATCH · crossref · `C-b592d0ab120b`
  query [zh] "滑坡涌浪"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Underwater Explosion Shock Waves Reflected from Sandy Bottoms: Theoretical Modeling and Damage Zone Evolution](https://doi.org/10.21203/rs.3.rs-11811657/v1) · 2026-11-28 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY,WATCH · europepmc · `C-dc26387cfdfa`
  query [en] "impulse wave"
  > Abstract Underwater explosion (UNDEX) loads on submerged structures and personnel are usually predicted with the seabed either ignored or treated as a rigid wall, so that the wave returned by the bottom is misplaced in both amplitude and arrival time.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### SCR-02-HAZARD-CLASS-CURRENCY
applies_to G-7d62d5686c51 · gap OPEN · TERM_ONLY 34 more in term_only.json

- [COMPORTAMENTO CRÍTICO COMPARATIVO DE REJEITOS: IMPLICAÇÕES PARA AVALIAÇÃO DA LIQUEFAÇÃO E SEGURANÇA DE BARRAGENS](https://doi.org/10.47094/cobramseg2026.9/47) · 2026-11-25 · lang VOID · SNIPPET · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · crossref · `C-a1fc89daf190`
  query [pt] "segurança de barragens"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [AVANCOS E DESAFIOS NA GESTÃO DA SEGURANCA DE BARRAGENS NO BRASIL](https://doi.org/10.47094/xiiclbg.2026/28) · 2026-11-28 · lang VOID · SNIPPET · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · crossref · `C-0ca919dcc428`
  query [pt] "segurança de barragens"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Grands aménagements hydrauliques et sécurité alimentaire au Burkina Faso : les stratégies paysannes d'adaptation, cas de l'amont du barrage de Bagré.](https://doi.org/10.57054/codesria.pub.1893) · 2026-11-21 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · crossref · `C-0dbc591d6ecf`
  query [fr] "sécurité des barrages"
  > ressource en eau, ces activités "hors projet" menées dans des zones non aménagées par l'autorité de mise en valeur de Bagré ont-elles des impacts sur la sécurité alimentaire et participent-elles à l'amélioration des conditions de vie des producteurs?
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [IMPACTOS DAS CHUVAS EXTREMAS NA SEGURANÇA E ESTABILIDADE DE BARRAGENS: DESAFIOS E ESTRATÉGIAS DE MITIGAÇÃO](https://doi.org/10.47094/cobramseg2026.8/23) · 2026-11-27 · lang VOID · SNIPPET · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · crossref · `C-0f0f695be4e6`
  query [pt] "segurança de barragens"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### SCR-03-IMPOUNDMENT-STORAGE-LOSS
applies_to G-d20d753eddc2 · gap OPEN · TERM_ONLY 62 more in term_only.json

- [Hydrodynamic Modeling of Flow Velocity and Sedimentation in the Tuyamuyun Channel Reservoir on the Amu Darya River](https://doi.org/10.3390/limnolrev26040067) · 2026-11-23 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route LOOKUP,REANALYSIS · crossref · `C-c6bc191dedb5`
  query [en] "reservoir sedimentation"
  > The article examines the hydrodynamic regime and siltation processes of the channel reservoir of the Tuyamuyun Hydro Complex (THC), located in the lower reaches of the transboundary Amu Darya River.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [ASSOREAMENTO DO AÇUDE SÃO MATEUS, EM CANINDÉ–CE: CAUSAS, IMPACTOS SOCIOAMBIENTAIS E DESAFIOS PARA A CONSERVAÇÃO DOS RECURSOS HÍDRICOS NO SEMIÁRIDO CEARENSE](https://doi.org/10.70773/revistatopicos/795469937) · 2026-11-24 · lang VOID · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP,REANALYSIS · crossref · `C-002e20d018cf`
  query [pt] "assoreamento de reservatórios"
  > O assoreamento de reservatórios constitui um processo de degradação ambiental que pode comprometer a capacidade de armazenamento, a qualidade da água e a segurança hídrica, especialmente em regiões semiáridas, nas quais os açudes desempenham papel estratégico no atendimento às demandas [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### SCR-04-COMPOUND-DESIGN-CASE
applies_to G-d783804623a9 · gap OPEN · TERM_ONLY 78 more in term_only.json

- [Quantifying Historical Tropical Cyclone‐Heat Compound Events Using Global Climate Models](https://doi.org/10.1029/2026jd047940) · 2026-11-24 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route REANALYSIS · crossref · `C-1edba002d01b`
  query [en] "compound events"
  > We use three high‐resolution global climate models (GCMs) from the NOAA Geophysical Fluid Dynamics Laboratory alongside observation‐based data sets to assess the historical global distribution of TC‐heat compound events from 1980 to 2019, and GCMs’ ability to capture these hazards.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [西藏吉隆“8·26” 跨境冰岩崩泥石流灾害链卫星遥感应急响应与决策支撑 Satellite Remote Sensing-Based Emergency Response and Decision Support for the “8·26” Transboundary Ice–Rock Avalanche–Debri](https://doi.org/10.11834/jrs.20266481) · 2026-11-17 · lang VOID · SNIPPET · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · crossref · `C-795a3817a018`
  query [zh] "灾害链"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Translating Multi-Hazard Risk into Early Childhood Preparedness: A Mixed-Methods Study of a Culturally Grounded Disaster Risk Reduction Curriculum in Lombok, In](https://doi.org/10.20944/preprints202611.2015.v1) · 2026-11-23 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route REANALYSIS · crossref+europepmc · `C-8900d8b76ca7`
  query [en] "multi-hazard" (+1 more)
  > Child-centred disaster risk reduction (DRR) has reframed children as learners capable of protective action, yet hazard and risk assessments rarely reach early childhood classrooms in multi-hazard regions of the Global South.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [The 26 August 2026 Cascading Disaster at the Nepal-China Border: A Transboundary Hazard Chain and Its Implications for Early Warning](https://doi.org/10.1007/s13753-026-00786-y) · 2026-11-16 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route REANALYSIS · crossref · `C-cde9cf8188a7`
  query [en] "hazard chain"
  > Abstract High Mountain Asia (HMA) as a whole is losing glacier mass at an accelerating rate since 2000, and cryosphere-related hazard chains are a growing concern.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Risk Assessment and Mitigation for International Multimodal Container Transport Networks Under Compound Flood and Tropical Cyclone Events](https://doi.org/10.1111/risa.70413) · 2026-11-18 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route REANALYSIS · crossref+europepmc · `C-59a293ff4840`
  query [en] "compound events" (+1 more)
  > ABSTRACT International multimodal container transport networks (IMCTNs) play a critical role in supporting modern logistics systems and global trade, yet they are increasingly exposed to the risk of climate extremes, particularly compound flood and tropical cyclone (TC) events.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Assessing economic impacts of Compound Coastal Water Events](https://doi.org/10.3389/frwa.2026.1718453) · 2026-11-24 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route REANALYSIS · crossref · `C-cfdd5c19a153`
  query [en] "compound events"
  > This study investigates the often undercounted and hard-to-value economic consequences of Compound Coastal Water Events (CCWEs) in rural Eastern North Carolina (ENC), a region facing significant deep uncertainty due to future conditions.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Summer Compound Hot–Drought Extreme Events over Northwest China: A Review of Recent Studies](https://doi.org/10.3390/atmos17121160) · 2026-11-23 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route REANALYSIS · crossref · `C-dcb80a5bacf2`
  query [en] "compound events"
  > Under global warming, compound extreme events threaten ecosystems and socioeconomic systems more than individual extremes do.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Compound Hot–Dry Events and the Resilience of Cropland Systems: Divergent Effects of Technological Adaptation and Policy Intervention](https://doi.org/10.3390/land15112213) · 2026-11-18 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route REANALYSIS · crossref · `C-e74b87e4c07b`
  query [en] "compound events"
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
- [A penalized Bayesian semiparametric cumulative hazard transformation model for long-term survival in breast cancer.](https://doi.org/10.1177/09622802261509363) · 2026-11-23 · lang eng · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · europepmc · `C-1a8026371b46`
  query [en] "hazard chain"
  > Posterior inference is conducted through a Metropolis-within-Gibbs Markov chain Monte Carlo algorithm that jointly updates regression parameters, cure coefficients, transformation components, and baseline hazard increments.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Livre blanc – Risques d’origine glaciaire et périglaciaire](https://hal.science/hal-05883088v1) · 2026-11-26 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · hal · `C-20b5b5a02fc0`
  query [fr] "risques en cascade"
  > Les risques d’origines glaciaire et périglaciaire (ROGP) désignent l’ensemble des phénomènes naturels potentiellement dommageables associés aux glaciers et au pergélisol, qu’ils concernent des zones englacées, récemment déglacées ou encore sous influence glaciaire.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [AVIFAUNA DEL BOSQUE PROTECTOR GOLONDRINAS-CASCADA EL PAILÓN, UN REFUGIO DE VIDA BirdLife of the Protect Forest Swallows -El Pailon Waterfall A Hacen for life](https://doi.org/10.18272/reo.vi12.4290) · 2026-11-20 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · crossref · `C-32c291e6cad6`
  query [es] "amenazas en cascada"
  > La cascada El Pailón, ubicada en el Bosque Protector Golondrinas, parroquia El Goaltal, provincia de Carchi, es un territorio prioritario para la conservación de la avifauna altoandina y los ecosistemas montanos.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [PEPR Risques - IRIMA - Projet IRICLIM : Recherche intégrée sur les risques liés au climat](https://hal.science/hal-05879403v1) · 2026-11-26 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · hal · `C-42356c87e9f6`
  query [fr] "multi-aléas"
  > Le changement climatique modifie la fréquence et l’intensité des aléas météorologiques, ce qui rend nécessaire une adaptation constante des méthodes de prévention et de gestion des risques.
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
- [Pesticide Residue Profiles and Screening-Level Dietary Exposure in Fruits and Vegetables: A Romanian Retail Study.](https://doi.org/10.3390/toxics14111015) · 2026-11-26 · lang eng · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · europepmc · `C-d5fd2b45a408`
  query [en] "multi-hazard"
  > The pesticide residues in fruits and vegetables frequently occur as multi-residue profiles, highlighting the demand to characterize the contamination patterns and identify the samples requiring further exposure assessment.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### SCR-05-CASCADING-PROCESS-CHAIN-CLASSIFICATION
applies_to G-676a4f9f45fd · gap OPEN · TERM_ONLY 79 more in term_only.json

- [西藏吉隆“8·26” 跨境冰岩崩泥石流灾害链卫星遥感应急响应与决策支撑 Satellite Remote Sensing-Based Emergency Response and Decision Support for the “8·26” Transboundary Ice–Rock Avalanche–Debri](https://doi.org/10.11834/jrs.20266481) · 2026-11-17 · lang VOID · SNIPPET · queries_en · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route ASSEMBLY · crossref · `C-a9804b71a8e3`
  query [en] "ice-rock avalanche debris flow chain" (+1 more)
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Enhancing resilience through recovery modeling in multi-hazard contexts.](https://doi.org/10.1038/s44172-026-00724-2) · 2026-11-23 · lang eng · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route ASSEMBLY · europepmc · `C-1bdbf051c796`
  query [en] "cascading hazards" (+1 more)
  > Our results demonstrate that accounting for multi-hazard interactions leads to exacerbated restoration times, informing adaptive policy measures that support efficient resource allocation.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Repeated Landslides, Gully Erosion and Irrigation: Interactions and Implications for Multi-hazard Management in Northern Ethiopia](https://doi.org/10.1007/978-3-032-37958-0_2) · 2026-11-23 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route ASSEMBLY · crossref · `C-46bc9fbadcf9`
  query [en] "multi-hazard"
  > Abstract The Adishu area in northern Ethiopia is a typical example of sites affected by multi-hazards (repeated landslides, gully erosion, siltation) with cascading effects, but where small-scale irrigation, soil and water conservation (SWC), and water harvesting (WH) are practiced.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Decision Traceability for Urban Multi-Hazard Resilience: A Critical Integrative Review with a Documentary Analysis of Published Evidence from Skikda, Algeria](https://doi.org/10.3390/urbansci10120688) · 2026-11-25 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route ASSEMBLY · crossref · `C-a67e57368ed5`
  query [en] "multi-hazard"
  > A purposive review of sources on resilience assessment, multi-hazard and natural-hazard-triggered technological (NaTech) risk, infrastructure interdependence, governance, and equity was combined with a documentary analysis of published evidence from Skikda, Algeria.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [The 26 August 2026 Cascading Disaster at the Nepal-China Border: A Transboundary Hazard Chain and Its Implications for Early Warning](https://doi.org/10.1007/s13753-026-00786-y) · 2026-11-16 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route ASSEMBLY · crossref · `C-c9335fd3bf28`
  query [en] "hazard chain"
  > Abstract High Mountain Asia (HMA) as a whole is losing glacier mass at an accelerating rate since 2000, and cryosphere-related hazard chains are a growing concern.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Risk Assessment and Mitigation for International Multimodal Container Transport Networks Under Compound Flood and Tropical Cyclone Events](https://doi.org/10.1111/risa.70413) · 2026-11-18 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route ASSEMBLY · crossref+europepmc · `C-1a929000a1e5`
  query [en] "compound events" (+1 more)
  > ABSTRACT International multimodal container transport networks (IMCTNs) play a critical role in supporting modern logistics systems and global trade, yet they are increasingly exposed to the risk of climate extremes, particularly compound flood and tropical cyclone (TC) events.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Assessing economic impacts of Compound Coastal Water Events](https://doi.org/10.3389/frwa.2026.1718453) · 2026-11-24 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route ASSEMBLY · crossref · `C-2c529e88b127`
  query [en] "compound events"
  > This study investigates the often undercounted and hard-to-value economic consequences of Compound Coastal Water Events (CCWEs) in rural Eastern North Carolina (ENC), a region facing significant deep uncertainty due to future conditions.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Dynamique temporelle de la vulnérabilité des infrastructures pour l'évaluation des risques : proposition d'un cadre méthodologique](https://hal.science/hal-05874730v1) · 2026-11-20 · lang fr · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route ASSEMBLY · hal · `C-62505a5af984`
  query [fr] "multi-aléas"
  > Cet indicateur est soumis à une évolution temporelle en raison de nombreux facteurs, tels que les aléas multiples, le vieillissement, la maintenance ou la fatigue des matériaux.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Tracing Subsurface Hydrological Reorganization in Cryosphere-Related Hazard Systems Using Isotope Hydrology](https://doi.org/10.21203/rs.3.rs-11607616/v1) · 2026-11-27 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · europepmc · `C-7f5325ef6eaf`
  query [en] "multi-hazard"
  > We propose an isotope-enabled framework for the assessment of hazards related to glacier and ground ice degradation using a multi tracer approach.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [AVIFAUNA DEL BOSQUE PROTECTOR GOLONDRINAS-CASCADA EL PAILÓN, UN REFUGIO DE VIDA BirdLife of the Protect Forest Swallows -El Pailon Waterfall A Hacen for life](https://doi.org/10.18272/reo.vi12.4290) · 2026-11-20 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route ASSEMBLY · crossref · `C-88dbfe259e5c`
  query [es] "amenazas en cascada"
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
- [SYLVA: Self-Correcting Multi-Agent Markets over Frozen LLMs via Escrow Settlement, Step-Level Fault Isolation, and Contextual Routing](http://arxiv.org/abs/2611.28148v1) · 2026-11-19 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · arxiv · `C-d082a255ba97`
  query [en] "hazard chain" (+1 more)
  > Open agent standards like the Model Context Protocol (MCP) and Agent2Agent (A2A) connect independent AI tools, yet open multi-agent markets fail under three real-world hazards: local rules shift silently outside pretraining, copycat wrappers and confident hallucinators game ratings, and uniform [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Livre blanc – Risques d’origine glaciaire et périglaciaire](https://hal.science/hal-05883088v1) · 2026-11-26 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route ASSEMBLY · hal · `C-e25c2f9f3b9f`
  query [fr] "risques en cascade"
  > Les risques d’origines glaciaire et périglaciaire (ROGP) désignent l’ensemble des phénomènes naturels potentiellement dommageables associés aux glaciers et au pergélisol, qu’ils concernent des zones englacées, récemment déglacées ou encore sous influence glaciaire.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### STR-01-SEQUENCE-VS-EVENT
applies_to G-0123e8edea19 · gap OPEN · TERM_ONLY 67 more in term_only.json

- [François Mitterrand: pensamientos, réplicas y anécdotas](https://doi.org/10.67647/estrategiaminerva.2026.11) · 2026-11-29 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · crossref · `C-30abce35740e`
  query [es] "réplicas"
  > Este texto comenta una selección de pensamientos, réplicas y anécdotas de François Mitterrand, recogidos en su libro Pensées, répliques et anecdotes (1997), desde la perspectiva de la Estrategia Minerva.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [COMPORTAMENTO CRÍTICO COMPARATIVO DE REJEITOS: IMPLICAÇÕES PARA AVALIAÇÃO DA LIQUEFAÇÃO E SEGURANÇA DE BARRAGENS](https://doi.org/10.47094/cobramseg2026.9/47) · 2026-11-25 · lang VOID · SNIPPET · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · crossref · `C-3b2b317eaaa6`
  query [pt] "segurança de barragens"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Sintaxe dialogal, interturnos ou inter-réplicas](https://doi.org/10.26512/2447-7052.2026.v12.n1.e61597) · 2026-11-18 · lang VOID · SNIPPET · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · crossref · `C-a4b9563a8198`
  query [es] "réplicas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Coupled mechanical effects of foot arch morphology and toe box space on cumulative damage of lower-limb ligaments 足弓形态与鞋头空间对下肢韧带累积损伤的耦合效应](https://doi.org/10.1007/s10409-026-60571-x) · 2026-11-23 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · crossref · `C-c5efb4fbebd8`
  query [en] "cumulative damage" (+1 more)
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [AVANCOS E DESAFIOS NA GESTÃO DA SEGURANCA DE BARRAGENS NO BRASIL](https://doi.org/10.47094/xiiclbg.2026/28) · 2026-11-28 · lang VOID · SNIPPET · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · crossref · `C-42f4a57664ba`
  query [pt] "segurança de barragens"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [IMPACTOS DAS CHUVAS EXTREMAS NA SEGURANÇA E ESTABILIDADE DE BARRAGENS: DESAFIOS E ESTRATÉGIAS DE MITIGAÇÃO](https://doi.org/10.47094/cobramseg2026.8/23) · 2026-11-27 · lang VOID · SNIPPET · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · crossref · `C-6a7541f411ed`
  query [pt] "segurança de barragens"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Grands aménagements hydrauliques et sécurité alimentaire au Burkina Faso : les stratégies paysannes d'adaptation, cas de l'amont du barrage de Bagré.](https://doi.org/10.57054/codesria.pub.1893) · 2026-11-21 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · crossref · `C-fcdf34e55526`
  query [fr] "sécurité des barrages"
  > ressource en eau, ces activités "hors projet" menées dans des zones non aménagées par l'autorité de mise en valeur de Bagré ont-elles des impacts sur la sécurité alimentaire et participent-elles à l'amélioration des conditions de vie des producteurs?
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Construcción y Caracterización de un Biosensor para Analizar el Daño Promovido por Nanoplásticos Sobre la Envoltura Celular de Bacillus subtilis Construction an](https://doi.org/10.15174/jc.2026.5451) · 2026-11-26 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · crossref · `C-1a765ba93a46`
  query [es] "daño acumulado"
  > Distintos factores, incluyendo algunos antibióticos que interfieren con la síntesis de la pared celular en esta bacteria, activan Respuestas de Daño a las Envolturas Celulares activadas por reguladores como LiaRS.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Experimental Study on the Anti-Cavitation Performance of Repair Materials and Joint-Filling Materials in the Adjacent Areas of Structural Joints on Overflow Sur](https://doi.org/10.3390/ma19224789) · 2026-11-27 · lang eng · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · europepmc · `C-27f7b5ac4791`
  query [en] "cumulative damage" (+1 more)
  > Dams, their spillways, and water conveyance structures are constantly exposed to high-velocity water flow, making them susceptible to cavitation and erosion that can compromise structural durability and operational safety.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Impact of Successive Earthquakes on Incremental Structural Damage during the 2025 Sındırgı, Türkiye Earthquake Doublets](https://doi.org/10.21203/rs.3.rs-11609916/v1) · 2026-11-27 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route REANALYSIS · europepmc · `C-52cfcead9cb5`
  query [en] "earthquake sequence"
  > This closely spaced sequence makes it possible to examine, in a real-world setting, how successive earthquakes compound damage in structures already weakened by an initial event.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### STR-02-BASIN-CASCADE-AGGREGATION
applies_to G-d8454b450e03 · gap OPEN · TERM_ONLY 122 more in term_only.json

- [西藏吉隆“8·26” 跨境冰岩崩泥石流灾害链卫星遥感应急响应与决策支撑 Satellite Remote Sensing-Based Emergency Response and Decision Support for the “8·26” Transboundary Ice–Rock Avalanche–Debri](https://doi.org/10.11834/jrs.20266481) · 2026-11-17 · lang VOID · SNIPPET · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · crossref · `C-597d8bc65959`
  query [zh] "灾害链"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [COMPORTAMENTO CRÍTICO COMPARATIVO DE REJEITOS: IMPLICAÇÕES PARA AVALIAÇÃO DA LIQUEFAÇÃO E SEGURANÇA DE BARRAGENS](https://doi.org/10.47094/cobramseg2026.9/47) · 2026-11-25 · lang VOID · SNIPPET · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · crossref · `C-6f0521d6ef85`
  query [pt] "segurança de barragens"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [The 26 August 2026 Cascading Disaster at the Nepal-China Border: A Transboundary Hazard Chain and Its Implications for Early Warning](https://doi.org/10.1007/s13753-026-00786-y) · 2026-11-16 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route WATCH · crossref · `C-c86dde8bf8f2`
  query [en] "hazard chain"
  > Abstract High Mountain Asia (HMA) as a whole is losing glacier mass at an accelerating rate since 2000, and cryosphere-related hazard chains are a growing concern.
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
- [AVANCOS E DESAFIOS NA GESTÃO DA SEGURANCA DE BARRAGENS NO BRASIL](https://doi.org/10.47094/xiiclbg.2026/28) · 2026-11-28 · lang VOID · SNIPPET · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · crossref · `C-c3d6ee0f68f4`
  query [pt] "segurança de barragens"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Dynamique temporelle de la vulnérabilité des infrastructures pour l'évaluation des risques : proposition d'un cadre méthodologique](https://hal.science/hal-05874730v1) · 2026-11-20 · lang fr · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · hal · `C-93c64e194f5c`
  query [fr] "multi-aléas"
  > Cet indicateur est soumis à une évolution temporelle en raison de nombreux facteurs, tels que les aléas multiples, le vieillissement, la maintenance ou la fatigue des matériaux.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [AVIFAUNA DEL BOSQUE PROTECTOR GOLONDRINAS-CASCADA EL PAILÓN, UN REFUGIO DE VIDA BirdLife of the Protect Forest Swallows -El Pailon Waterfall A Hacen for life](https://doi.org/10.18272/reo.vi12.4290) · 2026-11-20 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · crossref · `C-02a64b2301e9`
  query [es] "amenazas en cascada"
  > La cascada El Pailón, ubicada en el Bosque Protector Golondrinas, parroquia El Goaltal, provincia de Carchi, es un territorio prioritario para la conservación de la avifauna altoandina y los ecosistemas montanos.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [PEPR Risques - IRIMA - Projet IRICLIM : Recherche intégrée sur les risques liés au climat](https://hal.science/hal-05879403v1) · 2026-11-26 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · hal · `C-08ca41140c58`
  query [fr] "multi-aléas"
  > Le changement climatique modifie la fréquence et l’intensité des aléas météorologiques, ce qui rend nécessaire une adaptation constante des méthodes de prévention et de gestion des risques.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Livre blanc – Risques d’origine glaciaire et périglaciaire](https://hal.science/hal-05883088v1) · 2026-11-26 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · hal · `C-5f65976ff77e`
  query [fr] "risques en cascade"
  > Les risques d’origines glaciaire et périglaciaire (ROGP) désignent l’ensemble des phénomènes naturels potentiellement dommageables associés aux glaciers et au pergélisol, qu’ils concernent des zones englacées, récemment déglacées ou encore sous influence glaciaire.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### STR-03-DUAL-FUNCTION-STRUCTURES
applies_to G-24b76f98f703 · gap OPEN · TERM_ONLY 15 more in term_only.json

- [Testing and Evaluation of Existing Bridge Strengthening by Steel Truss](https://doi.org/10.71026/lsj.v2i2.71) · 2026-11-17 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY,REANALYSIS · crossref · `C-0f522013789b`
  query [en] "bridge-dam"
  > However most of bridges are old, low design loading, moreover there are damage by over loading and environment.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [The Triple Duty Law for Mortality Accounted Infrastructure](https://doi.org/10.21203/rs.3.rs-11385385/v1) · 2026-11-21 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY,REANALYSIS · europepmc · `C-3504126d85a1`
  query [en] "bridge-dam"
  > A bridge that only carries traffic, a dam wall that only resists water, a government building that only shelters files, each consumes land, cement, steel, money and carbon to perform exactly one function, then decays in silence until it fails [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### SUB-03-PAVEMENT-AS-CRUST
applies_to G-b3eb0e121a41 · gap OPEN · TERM_ONLY 33 more in term_only.json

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
- [Mitigating Liquefaction-Induced Manhole Uplift with a Surface-Installed Weight Collar: Exploratory Shaking Table Tests and Implications for Post-Earthquake Road](https://doi.org/10.21203/rs.3.rs-11763832/v1) · 2026-11-28 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route ASSEMBLY · crossref+europepmc · `C-e46cf077546f`
  query [en] "liquefaction" (+2 more)
  > The unweighted model was uplifted by 9.6–14.0 mm (8–12% of its height) after a substantial buildup of excess pore water pressure.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### SUB-04-CAPPING-PRESSURE-REDIRECT
applies_to G-ec4486dc84b7 · gap OPEN · TERM_ONLY 70 more in term_only.json

- [François Mitterrand: pensamientos, réplicas y anécdotas](https://doi.org/10.67647/estrategiaminerva.2026.11) · 2026-11-29 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · crossref · `C-0968ad4f9a2e`
  query [es] "réplicas"
  > Este texto comenta una selección de pensamientos, réplicas y anécdotas de François Mitterrand, recogidos en su libro Pensées, répliques et anecdotes (1997), desde la perspectiva de la Estrategia Minerva.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [COMPARAÇÃO DE MÉTODOS DE INSTALAÇÃO DE PIEZÔMETROS DE CORDA VIBRANTE NO MONITORAMENTO DA POROPRESSÃO EM ESTRUTURAS GEOTÉCNICAS](https://doi.org/10.47094/cobramseg2026.8/97) · 2026-11-28 · lang VOID · SNIPPET · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · crossref · `C-af756d236584`
  query [pt] "poropressão"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Coupled mechanical effects of foot arch morphology and toe box space on cumulative damage of lower-limb ligaments 足弓形态与鞋头空间对下肢韧带累积损伤的耦合效应](https://doi.org/10.1007/s10409-026-60571-x) · 2026-11-23 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · crossref · `C-d30feccc8f52`
  query [en] "cumulative damage" (+1 more)
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [DISCUSSÃO TEÓRICA SOBRE A AVALIAÇÃO DA SUSCETIBILIDADE À LIQUEFAÇÃO DO SOLO COM BASE NA CURVA CARACTERÍSTICA SOLO-ÁGUA](https://doi.org/10.47094/cobramseg2026.10/94) · 2026-11-26 · lang VOID · SNIPPET · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · crossref · `C-d5959fffd7ec`
  query [pt] "liquefação do solo"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Sintaxe dialogal, interturnos ou inter-réplicas](https://doi.org/10.26512/2447-7052.2026.v12.n1.e61597) · 2026-11-18 · lang VOID · SNIPPET · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · crossref · `C-f94bc2a9e8d5`
  query [es] "réplicas"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Construcción y Caracterización de un Biosensor para Analizar el Daño Promovido por Nanoplásticos Sobre la Envoltura Celular de Bacillus subtilis Construction an](https://doi.org/10.15174/jc.2026.5451) · 2026-11-26 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · crossref · `C-3c41d4ecf50f`
  query [es] "daño acumulado"
  > Distintos factores, incluyendo algunos antibióticos que interfieren con la síntesis de la pared celular en esta bacteria, activan Respuestas de Daño a las Envolturas Celulares activadas por reguladores como LiaRS.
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
applies_to G-ea31e1a7f96b · gap OPEN · TERM_ONLY 0 more in term_only.json

- [Experimental Investigation of deformation evolution in cover-collapse sinkholes under groundwater drawdown: An underground excavation site in SW China Étude exp](https://doi.org/10.1007/s10040-026-03217-w) · 2026-11-18 · lang VOID · SNIPPET · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · crossref · `C-d2ef31b9642d`
  query [zh] "岩溶塌陷"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### THW-03
applies_to G-1abc63b6e2e7, G-4ca523b7b3a8, G-7b46011264a6, G-87e5f073b209, G-2e82732dacd0, G-83302b9cbd95 · gap OPEN · TERM_ONLY 67 more in term_only.json

- [Systematic biases in protein-level orphan-gene calls: annotation gaps, isoform artefacts, detection confounding and evidence-threshold selection](https://doi.org/10.21203/rs.3.rs-11830885/v1) · 2026-11-24 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route REANALYSIS · crossref+europepmc · `C-f8d116f57bf5`
  query [en] "detection threshold" (+1 more)
  > (iii) Detection-rate confounding : naive phylostratigraphic histograms conflate genuine age structure with uneven homolog detection across species and strong protein-length effects (orphan rates fall from 13.4% to 4.8% as the minimum-length threshold rises from 50 to 200 aa); length-conditioned rates [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### THW-04
applies_to G-a9f232df1636, G-1d22970a8045, G-7d162eea7485, G-bbeb37c32854, G-d3d3d26ee833, G-3e02dfec7f98 · gap OPEN · TERM_ONLY 62 more in term_only.json

- [Optimal Network Design under Node Failures](http://arxiv.org/abs/2611.21856v1) · 2026-11-16 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route WATCH · arxiv · `C-a5b5b2875b34`
  query [en] "network design"
  > For networks with up to six nodes, restricting the design to this class results in no loss under explicit conditions.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Prior-Guided Gene Rankings for Efficient Genome-Scale Constraint-Based Metabolic Network Design Under Time Limits](https://doi.org/10.3390/metabo16120944) · 2026-11-27 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route WATCH · crossref · `C-abed38bb90d4`
  query [en] "network design"
  > Background: The design of genome-scale constraint-based metabolic networks (CBMs) has steadily advanced, with an increasing number of successful cases achieving growth-coupled production (GCP), in which the biosynthesis of key metabolites is linked to cell growth.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Air Service Hub Network Design for Express Delivery Operations](https://doi.org/10.1287/trsc.2025.0528) · 2026-11-27 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route WATCH · crossref · `C-ed80de9e0a96`
  query [en] "network design"
  > We study an air service hub network design problem that jointly optimizes hub location, service network design, and fleet (asset) management for express delivery operations.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Designing Incoherent Multispectral Diffractive Optical Networks for Satellite Image Classification](http://arxiv.org/abs/2611.30079v1) · 2026-11-23 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route WATCH · arxiv · `C-f79c906d9cbd`
  query [en] "network design"
  > Here, we introduce a computationally efficient surrogate model-guided framework for designing incoherent multispectral diffractive optical networks that directly output class probabilities onboard, eliminating the need to capture and transfer the full multispectral data cube for ground-side inference.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Hotspot-Aware Evolutionary Cold Plate for Pouch-Cell Thermal Management: Design and Experimental Validation](http://arxiv.org/abs/2611.36821v1) · 2026-11-27 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · arxiv · `C-4689e0f632d0`
  query [en] "network design"
  > An organic network selected from the simulated design set was machined in aluminium and assembled with a commercial pouch cell.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Metamaterial Absorbers Based on Deep Learning Inverse Design and MXene Ink.](https://doi.org/10.1021/acsami.6c18010) · 2026-11-27 · lang eng · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · europepmc · `C-9a6d4966cf51`
  query [en] "network design"
  > Traditional metamaterial absorber design suffers from reliance on manual experience, lengthy optimization cycles, and high computational costs.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### TRA-02-RAIL-APPROACH-EMBANKMENT
applies_to G-bd6db5a5520f · gap OPEN · TERM_ONLY 37 more in term_only.json

- [DISCUSSÃO TEÓRICA SOBRE A AVALIAÇÃO DA SUSCETIBILIDADE À LIQUEFAÇÃO DO SOLO COM BASE NA CURVA CARACTERÍSTICA SOLO-ÁGUA](https://doi.org/10.47094/cobramseg2026.10/94) · 2026-11-26 · lang VOID · SNIPPET · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route STUDY · crossref · `C-2c926417f985`
  query [pt] "liquefação do solo"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [COMPARAÇÃO DE MÉTODOS DE INSTALAÇÃO DE PIEZÔMETROS DE CORDA VIBRANTE NO MONITORAMENTO DA POROPRESSÃO EM ESTRUTURAS GEOTÉCNICAS](https://doi.org/10.47094/cobramseg2026.8/97) · 2026-11-28 · lang VOID · SNIPPET · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route STUDY · crossref · `C-974552431283`
  query [pt] "poropressão"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### TRA-05-STAGING-RING-LOCATION
applies_to G-018eee82f71d · gap OPEN · TERM_ONLY 12 more in term_only.json

- [Application of Artificial Intelligence to the Resilience and Viability of Supply Chains / Application de l'intelligence artificielle à la résilience et à la via](https://theses.hal.science/tel-05882607v1) · 2026-11-26 · lang en · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · hal · `C-04f44a059316`
  query [fr] "logistique de crise"
  > L’ensemble de ces travaux contribue à enrichir la compréhension des mécanismes par lesquels les technologies d’IA, lorsqu’elles sont conçues de manière interprétable et intégrées à des approches de simulation, peuvent renforcer la robustesse, la flexibilité et la continuité des chaînes [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Les leçons tirées des expériences de terrain sur la résilience des hôpitaux face à la pandémie de Covid-19](https://hal.science/hal-05883455v1) · 2026-11-26 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route REANALYSIS · hal · `C-518d775a15bd`
  query [fr] "logistique de crise"
  > Nous présentons ici une analyse comparative des leçons apprises par les hôpitaux et leur personnel autour de quatre thèmes communs qui ont fait l'objet d'analyses empiriques : 1) la réorganisation des infrastructures; 2) la gestion des ressources humaines;3) la prévention [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CFA_009
applies_to G-e850fd1b7667 · gap OPEN · TERM_ONLY 34 more in term_only.json

- [Evaluating Explainability, Premise Rejection, and Confidence Calibration in LLMs for Science Q&A](https://doi.org/10.70917/ijcisim-2026-2332) · 2026-11-30 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route STUDY · crossref · `C-eda69ebd27d9`
  query [en] "LLM confidence calibration"
  > Specifically, we examine four dimensions of performance: (1) factual accuracy of answers, (2) quality and correctness of explanations, (3) ability to identify and reject misleading or false premises embedded within questions, and (4) confidence calibration, defined as the degree to [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CFA_012
applies_to G-7b6f067ce414 · gap OPEN · TERM_ONLY 33 more in term_only.json

- [Analyzing Large Language Models on Japanese Focus Particle Inference](http://arxiv.org/abs/2611.36939v1) · 2026-11-27 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-a4c5a696ca2e`
  query [en] "LLM confidence calibration"
  > Experiments on several LLMs show that the models 1) achieve high accuracy on straightforward problems, 2) demonstrate strong lexical robustness, and 3) exhibit well-calibrated prediction confidence.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [EmoRouter: Adaptive Modality Cascading for Multimodal Emotion Recognition](http://arxiv.org/abs/2611.28960v1) · 2026-11-21 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-def117db8f19`
  query [en] "LLM confidence calibration"
  > While omni-modal large language models (Omni-LLMs) demonstrate strong capability for MER by jointly processing modalities including text, audio, and vision, different modality combinations yield different prediction outcomes across utterances: acoustic and visual inputs can help recover annotated labels missed by [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CFA_017
applies_to G-bdcc6a5f7f3c · gap OPEN · TERM_ONLY 34 more in term_only.json

- [Stop Going in Circles:Loop-Triggered Routing for System 1 Decision Agents](http://arxiv.org/abs/2611.25363v1) · 2026-11-19 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-6898b0743c1d`
  query [en] "LLM confidence calibration"
  > The rule requires neither additional training nor model-specific confidence calibration.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CFA_020
applies_to G-5cacf775656f · gap OPEN · TERM_ONLY 28 more in term_only.json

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
- [Confidence scores for gated automation of large language models](http://arxiv.org/abs/2611.33394v1) · 2026-11-24 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-e4b41b9f1928`
  query [en] "LLM confidence calibration"
  > However, LLMs may produce incorrect answers with high confidence, limiting their applicability in decisions that affect individuals and organizations.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CFA_031
applies_to G-07c6ff9acd73 · gap OPEN · TERM_ONLY 35 more in term_only.json

- [SAVOR: Self-aware Visual Grounding via Confidence-Calibrated Reinforcement Learning for Multimodal Hallucination Mitigation](https://doi.org/10.1007/978-981-92-8131-2_18) · 2026-11-26 · lang VOID · SNIPPET · queries_en · PHRASE_IN_TITLE · gate PASS_EXACT_TITLE · route STUDY · crossref · `C-930a80b53e42`
  query [en] "SAVOR: Self-Aware Visual Grounding via Confidence-Calibrated Reinforcement Learning for Multimodal Hallucinati"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CFA_036
applies_to G-8fb82fbcd9b0 · gap OPEN · TERM_ONLY 33 more in term_only.json

- [EmoRouter: Adaptive Modality Cascading for Multimodal Emotion Recognition](http://arxiv.org/abs/2611.28960v1) · 2026-11-21 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-16ce250646fa`
  query [en] "LLM confidence calibration"
  > While omni-modal large language models (Omni-LLMs) demonstrate strong capability for MER by jointly processing modalities including text, audio, and vision, different modality combinations yield different prediction outcomes across utterances: acoustic and visual inputs can help recover annotated labels missed by [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Stop Going in Circles:Loop-Triggered Routing for System 1 Decision Agents](http://arxiv.org/abs/2611.25363v1) · 2026-11-19 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-463eb0ab91e2`
  query [en] "LLM confidence calibration"
  > The rule requires neither additional training nor model-specific confidence calibration.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CFA_046
applies_to G-8fb82fbcd9b0 · gap OPEN · TERM_ONLY 33 more in term_only.json

- [Stop Going in Circles:Loop-Triggered Routing for System 1 Decision Agents](http://arxiv.org/abs/2611.25363v1) · 2026-11-19 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-a03321082503`
  query [en] "LLM confidence calibration"
  > The rule requires neither additional training nor model-specific confidence calibration.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [EmoRouter: Adaptive Modality Cascading for Multimodal Emotion Recognition](http://arxiv.org/abs/2611.28960v1) · 2026-11-21 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-e8ca295c0df2`
  query [en] "LLM confidence calibration"
  > While omni-modal large language models (Omni-LLMs) demonstrate strong capability for MER by jointly processing modalities including text, audio, and vision, different modality combinations yield different prediction outcomes across utterances: acoustic and visual inputs can help recover annotated labels missed by [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### CSS_001
applies_to G-50c5d26172bc · gap OPEN · TERM_ONLY 76 more in term_only.json

- [Singular Value Thresholding Algorithm Based on Variational Quantum Pre-compression](https://doi.org/10.21203/rs.3.rs-11327051/v1) · 2026-11-20 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · europepmc · `C-1c1a2100a034`
  query [en] "epsilon-machine"
  > Abstract Singular value thresholding (SVT) is a core subroutine in low-rank matrix recovery and quantum machine learning, but suffers from high computational complexity.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Source Detection in Complex Networks: Observability, Identifiability, and Inference Frameworks](http://arxiv.org/abs/2611.34652v1) · 2026-11-24 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-4c04a851863a`
  query [en] "statistical complexity"
  > System-theoretic observability, statistical identifiability, and information-theoretic constraints provide complementary ways to examine what the available observations can reveal, while separating limitations of the evidence from those of estimation.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Does the Power-Law Advantage in the Tails Outweigh the Global q-Gaussian Description?](https://doi.org/10.3390/e28111190) · 2026-11-26 · lang eng · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · europepmc · `C-ad1437b4fd14`
  query [en] "statistical complexity"
  > An alternative framework based on Tsallis nonextensive statistical mechanics allows both the central region and the tails of the distribution to be represented by a single q-Gaussian functional form.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Chaos Detection Using Artificial Neural Network-Based Copula Entropy Representations for a 6-DOF Mobile Robot.](https://doi.org/10.3390/e28111236) · 2026-11-26 · lang eng · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · europepmc · `C-da49dc3389e1`
  query [en] "statistical complexity"
  > Defining intricate movement in high-dimensional robotic systems necessitates techniques that differentiate signal anomalies, statistical interrelations, reconstruction discrepancies, and sensitivity to beginning conditions, without considering any singular metric as definitive evidence of deterministic chaos.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### HVD_007
applies_to G-94732d888b83 · gap OPEN · TERM_ONLY 3 more in term_only.json

- [Markov-Equivalent Conditional Independence Graphs on Path Spaces](http://arxiv.org/abs/2611.20877v1) · 2026-11-16 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-0fe8ccda26f4`
  query [en] "causal discovery latent confounders"
  > Causal discovery for continuous-time stochastic processes with latent confounding typically faces a trade-off between (i) approaches that are highly informative about the causal structure but are difficult to test statistically, and (ii) approaches that admit practical tests from data but [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### RVC_001
applies_to G-1154ec2f88c4 · gap OPEN · TERM_ONLY 2 more in term_only.json

- [The Good Algorithmic Regulator Theorem: Model It, Transmit It, or Leave It in the World.](https://doi.org/10.3390/e28111182) · 2026-11-26 · lang eng · ABSTRACT · queries_en · PHRASE_IN_TITLE · gate PASS_EXACT_TITLE · route STUDY · europepmc · `C-e91ee9165c82`
  query [en] "The Good Algorithmic Regulator Theorem: Model It, Transmit It, or Leave It in the World"
  > The Good Algorithmic Regulator Theorem bounds their difference in prefix Kolmogorov complexity by the information initially shared between the world and the regulator, plus a counterfactual residual, up to logarithmic coding overhead.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Beyond Materialism and Idealism: The Cybernetic Trinity of Mass, Energy, and Information](https://doi.org/10.2139/ssrn.7696439) · 2026-11-17 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · crossref · `C-f9d25e6edec9`
  query [en] "cybernetic regulation"
  > This paper translates the engineering and control-theoretic findings of the sub-quantum vacuum regulation framework into the domain of the philosophy of science and systemic ontology, proposing the paradigm of Cybernetic Neutral Monism.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### RVC_006
applies_to G-704aee5778af · gap OPEN · TERM_ONLY 2 more in term_only.json

- [Self-directed coaching: repositioning the client as the internalizing agent of developmental self-regulation a conceptual framework and research agenda for coac](https://doi.org/10.3389/fpsyg.2026.1976429) · 2026-11-19 · lang eng · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · europepmc · `C-91a445b39f34`
  query [en] "cybernetic regulation"
  > This paper introduces Self-Directed Coaching (SDC) as a theory-based framework that repositions the client as the principal agent of their own developmental regulation.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### GR-0002
applies_to G-36510434df25, G-915455c2574e · gap OPEN · TERM_ONLY 2 more in term_only.json

- [Prevention and Management of Pain Associated With Intrauterine Device Insertion: Protocol for a Systematic Review of Clinical Practice Guidelines v1](https://doi.org/10.17504/protocols.io.54v98enozl3e/v1) · 2026-11-29 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · crossref · `C-a80afa640d41`
  query [en] "IUD insertion pain management"
  > The review will identify which decisions concerning pain management during IUD insertion are addressed by CPGs and which scenarios lack recommendations.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### GR-0004
applies_to G-56cd02a84cf9, G-ff42205cad60 · gap OPEN · TERM_ONLY 0 more in term_only.json

- [Prevention and Management of Pain Associated With Intrauterine Device Insertion: Protocol for a Systematic Review of Clinical Practice Guidelines v1](https://doi.org/10.17504/protocols.io.54v98enozl3e/v1) · 2026-11-29 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · crossref · `C-1b4e766a7319`
  query [en] "IUD insertion pain management"
  > The review will identify which decisions concerning pain management during IUD insertion are addressed by CPGs and which scenarios lack recommendations.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### GR-0005
applies_to G-2eb619e93385, G-f2c8b7897147 · gap OPEN · TERM_ONLY 26 more in term_only.json

- [DailySafe: Benchmarking Dynamic Safety Awareness in Everyday Multi-Turn Multimodal Interactions](http://arxiv.org/abs/2611.26298v2) · 2026-11-19 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-337a0f99d1d8`
  query [en] "user modeling multi-turn"
  > In practice, users pursue legitimate goals through multi-turn, multimodal interactions, where seemingly benign requests may become safety-critical when considered alongside earlier actions and visual observations.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### GR-0006
applies_to G-bb84b07b082e, G-f325af65766f · gap OPEN · TERM_ONLY 0 more in term_only.json

- [A methodological framework for understanding the development of conflict mediation competencies among women: an explanatory sequential mixed methods study.](https://doi.org/10.3389/fpsyg.2026.1952576) · 2026-11-20 · lang eng · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · europepmc · `C-cc9a54e759ed`
  query [en] "mediator competency assessment"
  > Subsequently, interviews and focus groups were used to explore participants' experiences and the psychological, pedagogical and relational processes associated with competency development.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### GR-0007
applies_to G-27671be11f1e, G-eb84305e61d0 · gap OPEN · TERM_ONLY 9 more in term_only.json

- [Critical Model Lifecycle Dependency for Scientific Progress](http://arxiv.org/abs/2611.37612v1) · 2026-11-27 · lang VOID · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-7ce0e44c69ef`
  query [en] "LLM reporting checklist model version" (+1 more)
  > To this end, we propose a model-usage checklist covering each model's exact version, access platform, lifecycle status, replicability-after-retirement plan, and cost, serving as a codebook for authors and reviewers of LLM-mediated science.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [SYLVA: Self-Correcting Multi-Agent Markets over Frozen LLMs via Escrow Settlement, Step-Level Fault Isolation, and Contextual Routing](http://arxiv.org/abs/2611.28148v1) · 2026-11-19 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-7186537ab9ab`
  query [en] "silent model updates"
  > Open agent standards like the Model Context Protocol (MCP) and Agent2Agent (A2A) connect independent AI tools, yet open multi-agent markets fail under three real-world hazards: local rules shift silently outside pretraining, copycat wrappers and confident hallucinators game ratings, and uniform [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### NF5
applies_to G-ca92400684f7 · gap OPEN · TERM_ONLY 39 more in term_only.json

- [Multineuron whole-cell patch-clamp dataset of layer 5 pyramidal cell synaptic connectivity in juvenile rat somatosensory cortex.](https://doi.org/10.3389/fnins.2026.1971447) · 2026-11-28 · lang eng · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route STUDY · europepmc · `C-e14b9e7aaf5b`
  query [en] "PROV-O"
  > To make the collection queryable and artificial intelligence (AI)-ready without opening every HDF5 file, four analytical index tables are provided in Apache Parquet format-session_metadata (47 rows), acquisition_series (150,121 rows), electrode_metadata (482 rows) and stimulus_series (68,968 rows)-joined on session_id and the [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### NF8
applies_to G-c043c4987135 · gap OPEN · TERM_ONLY 39 more in term_only.json

- [EvidenceAgentBench: rubric-scored evaluation of LLM agents on clinical evidence synthesis](http://arxiv.org/abs/2611.37125v1) · 2026-11-27 · lang VOID · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route STUDY · arxiv · `C-0ae77c266661`
  query [en] "GRADE certainty"
  > An agent searches PubMed and Europe PMC and submits a structured answer, which an LLM judge grades criterion by criterion against an item-specific rubric: direction, estimate, GRADE certainty and its wording, harms, and penalties such as unretrieved citations and overclaiming.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

## Searched, nothing found (still OPEN)

- CAP-05-CROSS-DISCIPLINE-RESCUE-ROSTER: searched {de:UNSEARCHED-RELIABLY, en:SEARCHED_NONE_FOUND, es:UNSEARCHED-RELIABLY, fr:UNSEARCHED-RELIABLY, ja:UNSEARCHED-RELIABLY, ru:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 1 (term_only.json)
- CAP-06-STOCKPILE-FACILITY-SURVIVABILITY: searched {en:SEARCHED_NONE_FOUND, it:UNSEARCHED-RELIABLY, ja:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30
- CAP-07-GRID-COUPLING: searched {en:SEARCHED_NONE_FOUND, es:UNSEARCHED-RELIABLY, ja:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30
- CAP-08-DEBRIS-BURIAL-DENOMINATOR: searched {en:SEARCHED_NONE_FOUND, it:UNSEARCHED-RELIABLY, ja:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30
- STR-04-UNDERGROUND-FACILITY-DYNAMICS: searched {de:UNSEARCHED-RELIABLY, en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ru:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30
- STR-05-RETROFIT-BASELINE: searched {en:SEARCHED_NONE_FOUND, es:UNSEARCHED-RELIABLY, it:UNSEARCHED-RELIABLY, ja:UNSEARCHED-RELIABLY, tr:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30
- SUB-01-FILL-INVENTORY: searched {de:UNSEARCHED-RELIABLY, en:SEARCHED_NONE_FOUND, es:UNSEARCHED-RELIABLY, fr:UNSEARCHED-RELIABLY, it:UNSEARCHED-RELIABLY, ja:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 28 (term_only.json)
- SUB-02-DEPOSITION-DEPTH: searched {de:UNSEARCHED-RELIABLY, en:SEARCHED_NONE_FOUND, es:UNSEARCHED-RELIABLY, fr:UNSEARCHED-RELIABLY, it:UNSEARCHED-RELIABLY, ja:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 28 (term_only.json)
- THW-01: searched {de:UNSEARCHED-RELIABLY, en:SEARCHED_NONE_FOUND, es:UNSEARCHED-RELIABLY, fr:UNSEARCHED-RELIABLY, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, nl:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 1 (term_only.json)
- THW-02: searched {de:UNSEARCHED-RELIABLY, en:SEARCHED_NONE_FOUND, es:UNSEARCHED-RELIABLY, fr:UNSEARCHED-RELIABLY, ja:UNSEARCHED-RELIABLY, no:UNSEARCHED-RELIABLY, ru:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 68 (term_only.json)
- TRA-01-MUTUAL-ALTERNATE: searched {en:SEARCHED_NONE_FOUND, es:UNSEARCHED-RELIABLY, fr:UNSEARCHED-RELIABLY, it:UNSEARCHED-RELIABLY, ja:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 2 (term_only.json)
- TRA-03-RIVER-CHANNEL-GEOMETRY: searched {en:SEARCHED_NONE_FOUND, es:UNSEARCHED-RELIABLY, fr:UNSEARCHED-RELIABLY, it:UNSEARCHED-RELIABLY, ja:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 2 (term_only.json)
- TRA-04-RUNWAY-AND-NODE: searched {en:SEARCHED_NONE_FOUND, es:UNSEARCHED-RELIABLY, fr:UNSEARCHED-RELIABLY, it:UNSEARCHED-RELIABLY, ja:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 2 (term_only.json)
- CFA_001: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 37 (term_only.json)
- CFA_002: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 35 (term_only.json)
- CFA_003: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 35 (term_only.json)
- CFA_004: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 35 (term_only.json)
- CFA_005: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 35 (term_only.json)
- CFA_006: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 35 (term_only.json)
- CFA_007: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 35 (term_only.json)
- CFA_008: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 35 (term_only.json)
- CFA_010: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 35 (term_only.json)
- CFA_011: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 35 (term_only.json)
- CFA_013: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 35 (term_only.json)
- CFA_014: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 35 (term_only.json)
- CFA_015: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 35 (term_only.json)
- CFA_016: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 35 (term_only.json)
- CFA_018: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 35 (term_only.json)
- CFA_019: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 35 (term_only.json)
- CFA_021: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 35 (term_only.json)
- CFA_022: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 35 (term_only.json)
- CFA_023: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 35 (term_only.json)
- CFA_024: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 35 (term_only.json)
- CFA_025: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 35 (term_only.json)
- CFA_026: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 35 (term_only.json)
- CFA_027: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 35 (term_only.json)
- CFA_028: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 35 (term_only.json)
- CFA_029: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 35 (term_only.json)
- CFA_030: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 35 (term_only.json)
- CFA_032: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 35 (term_only.json)
- CFA_033: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 35 (term_only.json)
- CFA_034: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 35 (term_only.json)
- CFA_035: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 35 (term_only.json)
- CFA_037: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 35 (term_only.json)
- CFA_038: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 35 (term_only.json)
- CFA_039: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 35 (term_only.json)
- CFA_040: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 35 (term_only.json)
- CFA_041: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 35 (term_only.json)
- CFA_042: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 35 (term_only.json)
- CFA_043: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 37 (term_only.json)
- CFA_044: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 35 (term_only.json)
- CFA_045: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 35 (term_only.json)
- CFA_047: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 35 (term_only.json)
- CFA_048: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 35 (term_only.json)
- CFA_049: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 35 (term_only.json)
- CFA_050: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 35 (term_only.json)
- CFA_051: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 35 (term_only.json)
- CFA_052: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 35 (term_only.json)
- CFA_053: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 35 (term_only.json)
- CFA_054: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ko:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 35 (term_only.json)
- HVD_001: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ru:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 4 (term_only.json)
- HVD_002: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ru:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 4 (term_only.json)
- HVD_003: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ru:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 4 (term_only.json)
- HVD_004: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ru:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 4 (term_only.json)
- HVD_005: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ru:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 4 (term_only.json)
- HVD_006: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ru:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 4 (term_only.json)
- HVD_008: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ru:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 4 (term_only.json)
- HVD_009: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ru:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 4 (term_only.json)
- HVD_010: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ru:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 4 (term_only.json)
- HVD_011: searched {en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ru:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 4 (term_only.json)
- RVC_002: searched {de:UNSEARCHED-RELIABLY, en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ru:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 3 (term_only.json)
- RVC_003: searched {de:UNSEARCHED-RELIABLY, en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ru:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 3 (term_only.json)
- RVC_004: searched {de:UNSEARCHED-RELIABLY, en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ru:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 3 (term_only.json)
- RVC_005: searched {de:UNSEARCHED-RELIABLY, en:SEARCHED_NONE_FOUND, ja:UNSEARCHED-RELIABLY, ru:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 3 (term_only.json)
- GR-0001: searched {de:UNSEARCHED-RELIABLY, en:SEARCHED_NONE_FOUND, es:UNSEARCHED-RELIABLY, fr:UNSEARCHED-RELIABLY, ja:UNSEARCHED-RELIABLY, pt:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 1 (term_only.json)
- GR-0003: searched {de:UNSEARCHED-RELIABLY, en:SEARCHED_NONE_FOUND, es:UNSEARCHED-RELIABLY, fr:UNSEARCHED-RELIABLY, ja:UNSEARCHED-RELIABLY, pt:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-11-16…2026-11-30 · TERM_ONLY 1 (term_only.json)
- NF1: searched {en:SEARCHED_NONE_FOUND}, window 2026-11-16…2026-11-30 · TERM_ONLY 40 (term_only.json)
- NF2: searched {en:SEARCHED_NONE_FOUND}, window 2026-11-16…2026-11-30 · TERM_ONLY 40 (term_only.json)
- NF3: searched {en:SEARCHED_NONE_FOUND}, window 2026-11-16…2026-11-30 · TERM_ONLY 40 (term_only.json)
- NF4: searched {en:SEARCHED_NONE_FOUND}, window 2026-11-16…2026-11-30 · TERM_ONLY 40 (term_only.json)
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
- OpenAlex (multilingual metadata) (no OPENALEX_API_KEY; anonymous budget is shared per IP (refused from the test sandbox 2026-11-30)): 120 records
- Persée (venue has no keyless API): 27 records
- RISS (venue has no keyless API): 57 records
- Redalyc (venue has no keyless API): 33 records
- Rijkswaterstaat / Deltaprogramma documents (venue has no keyless API): 1 records
- SciELO (venue has no keyless API): 47 records
- Wanfang Data (venue has no keyless API): 112 records
- eLIBRARY.ru (venue has no keyless API): 39 records
- ministry pages (MEM 应急管理部, MWR 水利部, MOT 交通运输部) (venue has no keyless API): 112 records
- Érudit (venue has no keyless API): 27 records
