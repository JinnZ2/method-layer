# Gap search 2026-08-30 … 2026-11-29 (PROPOSED, unreviewed)

Every row is a CANDIDATE: lexical match on title + abstract, read depth SNIPPET/ABSTRACT,
so CANDIDATE is the ceiling. Order within a gap (declared sort key, not relevance): basis
queries_en before term_set, then match strength PHRASE_IN_TITLE > ALL_IN_TITLE >
PHRASE_IN_ABSTRACT > ALL_IN_TITLE_PLUS_ABSTRACT. Audit decides FILLED / PARTIAL / reject (with reason) in
`search/audit.jsonl`; this file is never edited by the loop. A gap with nothing found is
still OPEN: "searched {langs, venues, date}", never "no evidence exists".

```
records 17 · jobs 553 · saved 436 · NOT_RUN 117 · returned 5827 · matched 699 · candidates 104 on 14 records · TERM_ONLY 754 (term_only.json)
removed {"NO_MATCH": 4907, "NO_TITLE": 221, "OUT_OF_WINDOW": 0, "SEEN_IN_EARLIER_RUN": 0}
language states {"CANDIDATES": 5, "NOT_RUN": 74, "UNSEARCHED-RELIABLY": 37}
OpenAlex RUN
```

## NOT_RUN (run failed)

- `openalex` en "bathymetric survey date reservoirs": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "post-settlement alluvium thickness Mississippi": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "LLM dynamic user modeling benchmark per turn": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "dam safety": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "subglacial hydrology": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "made ground mapping liquefaction": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "API model drift reproducibility": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "magnitude of completeness glacier catalog": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "historic artificial fill mapping Sanborn": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "mediator certification beyond hours": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "emergency action plan": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "dam hazard reclassification downstream development": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "angle of reach screening reservoirs": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "spay analgesia guideline cervical procedure analgesia comparison": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "theory of mind LLM dynamic": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "Bradley 2026 committed loss adaptation": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "coastal design standard": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "hazard creep dams": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "concession without exchange": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "artificial fill mapping": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "dam break cascade": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "veterinary human analgesia guideline comparison": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "slope above reservoir": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "icequake": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "basal water pressure": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "landslide-generated tsunami": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "mediation coercion": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "LLM API version drift": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "unilateral concession good faith dataset": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "made ground": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "impulse wave": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "colposcopy analgesia": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "observing system simulation experiment Thwaites": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "design code committed sea level rise minimum": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "storage loss": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "silent model updates": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "mediator competency assessment rubric": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "single point of failure observations": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "committed sea-level rise": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "sea-level rise design basis": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "theory of mind multi-turn belief tracking": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` de "Analgesie Kastration Hündin Leitlinie": OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached; not sent
- `openalex` en "user modeling multi-turn": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "earthquake aquifer contamination": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` de "Dammbruch Kaskade": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` fr "envasement des retenues": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` zh "心智理论 大模型": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` ja "盛土 造成地 液状化": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "reservoir sedimentation remote sensing storage loss": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` es "sedimentación de embalses": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` zh "水库淤积": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` zh "冰床 水压": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` zh "观测网 设计": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "IUD insertion pain management": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` ja "ダム決壊": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "One Health pain management standards": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` pt "mediação coação": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "earthquake groundwater contamination aquitard": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` pt "analgesia ovariohisterectomia": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` es "rotura en cascada": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "magnetotelluric subglacial water radar co-located": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "model versioning reproducibility": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` ru "подледниковая гидрология": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` zh "海平面上升 设计标准 海岸工程": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` de "Mediatorenausbildung Kompetenz": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "hazard classification": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "historic fill": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "bathymetric survey": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` es "seguridad de presas": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "Thwaites seismicity detection threshold network change": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "LLM reporting checklist model version": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` de "Klimazuschlag Bemessungswasserstand": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` zh "大坝安全": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` es "rellenos antrópicos cartografía": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` es "aterramiento": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` nl "zeespiegelstijging ontwerpnorm": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "observing system redundancy funding gap Antarctic": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` ja "観測網 冗長性": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` ja "避妊手術 鎮痛": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` ru "заиление водохранилищ": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` ja "貯水容量 減少": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` ja "気候変動 海岸保全": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` zh "库容损失": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` zh "冰震": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` ja "海面上昇 設計外力": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` ja "地すべり津波": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` fr "sécurité des barrages": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` de "basaler Wasserdruck": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` es "concesión negociación": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "Memphis aquifer breach liquefaction": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "aquitard breach": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "observing system redundancy": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` de "Schmerztherapie IUP-Einlage": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "network design": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "liquefaction groundwater quality": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "reservoir sedimentation": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "negotiation concession timing coding scheme": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` de "Impulswelle Hangrutschung": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "consent under pressure mediation measurement": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` ja "譲歩 交渉": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "veterinary analgesia guidelines ovariohysterectomy": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "cesium lead dating floodplain deposition": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` ja "底面水圧": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` ja "大規模盛土造成地マップ": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "per-turn belief state": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "Thwaites borehole basal water pressure": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "mediation coercion rate settlement": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` ru "избыточность системы наблюдений": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "consent under pressure": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` pt "dor inserção DIU": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "mediator competency assessment": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "detection threshold": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` it "terremoto falda contaminazione": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` zh "调解 自愿原则 强迫": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` es "sismo contaminación de acuíferos": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` en "national screening landslide tsunami potential DEM": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached
- `openalex` fr "douleur pose de stérilet": not sent: OPENALEX_BUDGET_CAP: per-run cap of 0 requests reached

## Candidates per gap

### SCR-01-TERRAIN-IMPOUNDMENT-SCREEN
applies_to G-8d6af07ac3a2 · gap OPEN · TERM_ONLY 52 more in term_only.json

- [TsunaWAVE: coupling uncertain landslide-generated tsunami scenarios with agent-based evacuation modelling through an interactive web platform. Application to Ma](https://doi.org/10.2139/ssrn.7593147) · 2026-10-10 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route STUDY,WATCH · crossref · `C-69ec839b3916`
  query [en] "landslide-generated tsunami"
  > Pedestrian tsunami evacuation depends on wave arrival time, warning dissemination, the spatial configuration of the exposed area and population response.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [三峡水库巨型顺层滑坡涌浪机理与风险防控](https://doi.org/10.3799/dqkx.2026.202) · 2026-11-16 · lang VOID · SNIPPET · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route STUDY,WATCH · crossref · `C-b592d0ab120b`
  query [zh] "滑坡涌浪"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [PROBABILISTIC TSUNAMI HAZARD ASSESSMENT OF SUBMARINE LANDSLIDE TSUNAMIS IN MARMARA SEA マルマラ海における海底地すべり津波の確率論的ハザード評価に関する検討](https://doi.org/10.2208/jscejj.26-17037) · 2026-11-01 · lang VOID · SNIPPET · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route STUDY,WATCH · crossref · `C-d0919625f496`
  query [ja] "地すべり津波"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Underwater Explosion Shock Waves Reflected from Sandy Bottoms: Theoretical Modeling and Damage Zone Evolution](https://doi.org/10.21203/rs.3.rs-11811657/v1) · 2026-11-28 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY,WATCH · europepmc · `C-dc26387cfdfa`
  query [en] "impulse wave"
  > Abstract Underwater explosion (UNDEX) loads on submerged structures and personnel are usually predicted with the seabed either ignored or treated as a rigid wall, so that the wave returned by the bottom is misplaced in both amplitude and arrival time.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### SCR-02-HAZARD-CLASS-CURRENCY
applies_to G-7d62d5686c51 · gap OPEN · TERM_ONLY 112 more in term_only.json

- [LGPD E SEGURANÇA DE BARRAGENS: DESAFIOS NORMATIVOS E BOAS PRÁTICAS NA GOVERNANÇA DE DADOS DOS PLANOS DE AÇÃO DE EMERGÊNCIA](https://doi.org/10.47094/cobramseg2026.1/51) · 2026-10-30 · lang VOID · SNIPPET · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · crossref · `C-23b67982d729`
  query [pt] "segurança de barragens"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [PROTEÇÃO E DEFESA CIVIL NA SEGURANÇA DE BARRAGENS NO MARANHÃO: GOVERNANÇA DE RISCOS E VULNERABILIDADES INSTITUCIONAIS](https://doi.org/10.66104/qphtsg15) · 2026-11-03 · lang pt · ABSTRACT · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · openalex · `C-4ca345429289`
  query [pt] "segurança de barragens"
  > Nesse contexto, o presente estudo teve como objetivo analisar o papel do serviço estatal de Proteção e Defesa Civil como instrumento de integração da segurança de barragens no Estado do Maranhão.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [水库大坝安全监测与坝体稳定分析](https://doi.org/10.61654/zzjzjdjcyzj1668) · 2026-11-05 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · crossref · `C-6717b7cdc825`
  query [zh] "大坝安全"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [水电工程运行期大坝安全监测技术应用分析](https://doi.org/10.69979/3060-8767.26.08.069) · 2026-09-02 · lang VOID · SNIPPET · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · crossref · `C-6928c09a4821`
  query [zh] "大坝安全"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [COMPORTAMENTO CRÍTICO COMPARATIVO DE REJEITOS: IMPLICAÇÕES PARA AVALIAÇÃO DA LIQUEFAÇÃO E SEGURANÇA DE BARRAGENS](https://doi.org/10.47094/cobramseg2026.9/47) · 2026-11-25 · lang VOID · SNIPPET · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · crossref · `C-a1fc89daf190`
  query [pt] "segurança de barragens"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [A assimetria regulatória da segurança de barragens no Brasil: uma análise comparativa entre a legislação de Minas Gerais, Pará e Mato Grosso](https://doi.org/10.4025/bolgeogr.v44.a2026.e81144) · 2026-11-10 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · crossref · `C-a45d687ca69f`
  query [pt] "segurança de barragens"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [INTEGRAÇÃO ENTRE PAEBM, PNSB E O GISTM: AVANÇOS E LACUNAS NA GOVERNANÇA DA SEGURANÇA DE BARRAGENS DE MINERAÇÃO NO BRASIL](https://doi.org/10.47094/cobramseg2026.1/50) · 2026-10-30 · lang VOID · SNIPPET · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · crossref · `C-fb05fad65e05`
  query [pt] "segurança de barragens"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [IMPACTOS DAS CHUVAS EXTREMAS NA SEGURANÇA E ESTABILIDADE DE BARRAGENS: DESAFIOS E ESTRATÉGIAS DE MITIGAÇÃO](https://doi.org/10.47094/cobramseg2026.8/23) · 2026-11-27 · lang VOID · SNIPPET · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · crossref · `C-0f0f695be4e6`
  query [pt] "segurança de barragens"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [From cascade rupture to restricted discharge: a mass-conservative model of coal–gas outbursts](https://doi.org/10.2139/ssrn.7548812) · 2026-10-01 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · crossref · `C-10db24d15b2a`
  query [fr] "rupture en cascade"
  > We develop a reduced mathematical–physical model coupling heterogeneous cascade rupture to gas–solid transport through finite gas inventories, shared usable work and an evolving admission interface.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [CÁLCULO DO ÍNDICE DE SEGURANÇA DAS BARRAGENS AUXILIARES DO COMPLEXO OITICICA NO RIO GRANDE DO NORTE, BRASIL](https://doi.org/10.47094/cobramseg2026.1/28) · 2026-10-30 · lang VOID · SNIPPET · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · crossref · `C-5c3a4029809e`
  query [pt] "segurança de barragens"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [CÁLCULO DO ÍNDICE DE SEGURANÇA DA BARRAGEM PRINCIPAL DO COMPLEXO OITICICA NO RIO GRANDE DO NORTE, BRASIL](https://doi.org/10.47094/cobramseg2026.1/27) · 2026-10-30 · lang VOID · SNIPPET · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · crossref · `C-6569d4abe285`
  query [pt] "segurança de barragens"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [A diagnostic cascade from cholecystitis to Meckel’s diverticulum rupture: a case report](https://doi.org/10.1097/rc9.0000000000000951) · 2026-10-30 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · crossref · `C-7b4aa25daca5`
  query [fr] "rupture en cascade"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [AVALIAÇÃO DOS GRADIENTES HIDRÁULICOS E DA SEGURANÇA HIDRÁULICA EM BARRAGENS DE TERRA SOB DIFERENTES TRATAMENTOS DE FUNDAÇÃO](https://doi.org/10.47094/cobramseg2026.1/23) · 2026-10-30 · lang VOID · SNIPPET · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · crossref · `C-81b6b54e969d`
  query [pt] "segurança de barragens"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [A Human–AI Interactive Agent Collaboration Framework and Its Application to Dam Seepage Safety Assessment](https://doi.org/10.3390/app16189354) · 2026-09-22 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route LOOKUP · crossref · `C-9433cf975ce7`
  query [en] "dam safety"
  > This study proposes a human–computer interactive agent collaboration framework for reservoir dam seepage safety assessment.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [ANÁLISE DE SENSIBILIDADE DO FATOR DE SEGURANÇA DE ESTABILIDADE GEOTÉCNICA DE UMA BARRAGEM EM RELAÇÃO AOS PARÂMETROS DE RESISTÊNCIA DOS MATERIAIS](https://doi.org/10.47094/cobramseg2026.1/8) · 2026-10-30 · lang VOID · SNIPPET · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · crossref · `C-d647d0e1c567`
  query [pt] "segurança de barragens"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Rios do Rio: Rios e riachos que desaguam na costa do Rio de Janeiro. Volume II: Paraíba do Sul](https://doi.org/10.5281/zenodo.23978797) · 2026-11-05 · lang pt · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · openalex · `C-032dfb7295d2`
  query [pt] "segurança de barragens"
  > A obra integra, de forma inédita, múltiplas fontes de dados geoespaciais e ambientais: bases cartográficas de alta resolução (1:25.000), imagens de satélite do projeto MapBiomas (Coleção 9, 2023), dados de qualidade da água da Agência Nacional de Águas (ANA) e [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Barragens como fontes de degradação na bacia do rio doce](https://openalex.org/W7237314272) · 2026-11-19 · lang pt · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · openalex · `C-2893a23aec2b`
  query [pt] "segurança de barragens"
  > Metodologia: Pesquisa bibliográfica e documental, utilizando informações de órgãos oficiais como Sistema Nacional de Informações sobre Segurança de Barragens (SNISB), Agência Nacional de Águas (ANA), IBAMA e Secretaria de Meio Ambiente de Minas Gerais (SEMAD).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [碾压式土石坝施工质量控制与渗流安全分析](https://doi.org/10.61654/zzjzjdjcyzj2195) · 2026-11-07 · lang VOID · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · crossref · `C-52b4b984786f`
  query [zh] "大坝安全"
  > 碾压式土石坝是水利水电工程中应用最广泛的坝型,其施工质量直接关系到大坝安全运行。本文研究碾压式土石坝施工质量控制关键技术和渗流安全分析方法。结合某中型水库除险加固工程,阐述了坝基处理、坝料填筑、碾压参数控制和反滤层施工等质量控制要点,并通过渗流有限元计算分析了坝体渗流稳定性。施工质量检测结果表明,坝体压实度达百分之九十七以上,渗透系数满足设计要求。渗流计算结果显示,坝体最大渗流量和逸出坡降均在允许范围内,渗流稳定安全系数大于规范要求。研究表明严格的施工质量控制和完善的渗流分析是土石坝安全的重要保障。
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Barragens com risco baixo e territórios em risco alto em uma cidade da Amazônia brasileira](https://doi.org/10.14195/1647-7723_33-2_7) · 2026-10-14 · lang pt · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · openalex · `C-56c695ab927d`
  query [pt] "segurança de barragens"
  > A Política Nacional de Segurança de Barragens (PNSB) no Brasil classifica as barragens com base em variáveis que indicam sua segurança.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [DIAGNÓSTICO ESTRUTURAL E CONDIÇÕES DE CONSERVAÇÃO DE RESERVATÓRIOS NO SEMIÁRIDO BRASILEIRO: ESTUDO DE CASO NO MÉDIO CURSO INFERIOR DA BACIA HIDROGRÁFICA DO RIO ](https://doi.org/10.14393/rcg2781398) · 2026-11-05 · lang pt · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · openalex · `C-90027a7c6b03`
  query [pt] "segurança de barragens"
  > Constatou-se que essas anomalias não se restringem a limitações construtivas históricas, mas refletem, sobretudo, lacunas institucionais relacionadas à gestão, à manutenção e à governança da segurança de barragens.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Données et observations relatives à la surveillance des barrages – Méthodes d’analyse pour l’interprétation des données de surveillance et la détermination du c](https://doi.org/10.68765/ssny1265) · 2026-11-03 · lang VOID · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · crossref · `C-d19a03da8f25`
  query [fr] "sécurité des barrages"
  > Le Bulletin 210 de la CIGB porte sur l’utilisation des données de surveillance pour mieux comprendre le comportement des barrages, détecter rapidement d’éventuelles anomalies et améliorer la sécurité.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [碾压式土石坝施工质量控制与渗流安全分析](https://doi.org/10.61654/zzjzjdjcyzj16319) · 2026-11-10 · lang VOID · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · crossref · `C-e319e130ffb6`
  query [zh] "大坝安全"
  > 碾压式土石坝是水利水电工程中应用最广泛的坝型,其施工质量直接关系到大坝安全运行。本文研究碾压式土石坝施工质量控制关键技术和渗流安全分析方法。结合某中型水库除险加固工程,阐述了坝基处理、坝料填筑、碾压参数控制和反滤层施工等质量控制要点,并通过渗流有限元计算分析了坝体渗流稳定性。施工质量检测结果表明,坝体压实度达百分之九十七以上,渗透系数满足设计要求。渗流计算结果显示,坝体最大渗流量和逸出坡降均在允许范围内,渗流稳定安全系数大于规范要求。研究表明严格的施工质量控制和完善的渗流分析是土石坝安全的重要保障。
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Rios do Rio - Volume I](https://doi.org/10.5281/zenodo.23192870) · 2026-10-06 · lang pt · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · openalex · `C-fb901593cecb`
  query [pt] "segurança de barragens"
  > A obra integra, de forma inédita, múltiplas fontes de dados geoespaciais e ambientais: bases cartográficas de alta resolução (1:25.000), imagens de satélite do projeto MapBiomas (Coleção 9, 2023), dados de qualidade da água da Agência Nacional de Águas (ANA) e [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Influência de reagentes no tratamento de diferentes rejeitos por filtros prensa](https://doi.org/10.5151/2594-357x-44221) · 2026-09-01 · lang pt · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · openalex · `C-12b4adada0f3`
  query [pt] "segurança de barragens"
  > PDF | A gestão de rejeitos na mineração exige a transição da disposição hidráulica em barragens para métodos a seco (dry stacking), visando segurança geotécnica e recuperação hídrica.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [SEGURANÇA HÍDRICA PARA QUEM? ACESSO À ÁGUA POTÁVEL NO REASSENTAMENTO AGROVILA CAJÁ DE ITATUBA - PARAÍBA](https://openalex.org/W7225356158) · 2026-11-03 · lang pt · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · openalex · `C-3dad1accaa52`
  query [pt] "segurança de barragens"
  > A implantação de barragens para o abastecimento hídrico tem provocado transformações significativas nos modos de vida de comunidades ribeirinhas.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [CARACTERIZAÇÃO GEOFÍSICA E HIDROGEOLÓGICA SUBSUPERFICIAL APLICADA À AVALIAÇÃO GEOTÉCNICA DE BARRAGEM DE REJEITOS DE AREIA](https://doi.org/10.56238/livrosindi202660-004) · 2026-10-30 · lang pt · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · openalex · `C-5739d6ad8d60`
  query [pt] "segurança de barragens"
  > A segurança e o monitoramento de barragens de rejeitos demandam o emprego de técnicas capazes de caracterizar, de forma indireta e não invasiva, as condições estruturais e hidrogeológicas do maciço e de sua fundação.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [ОПЫТ ИСПОЛЬЗОВАНИЯ ВЫСОКОТОЧНОГО ЭЛЕКТРОННОГО ТАХЕОМЕТРА ПРИДЕФОРМАЦИОННОМ МОНИТОРИНГЕ ГИДРОТЕХНИЧЕСКИХ СООРУЖЕНИЙ](https://doi.org/10.48498/minmag.2026.257.9.010) · 2026-10-05 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · crossref · `C-732e96867918`
  query [ru] "безопасность гидротехнических сооружений"
  > В статье представлены результаты мониторинга деформационных процессов гидротехнических сооружений Капчагайской гидроэлектростанции (ГЭС), расположенной в Алматинской области Республики Казахстан.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Simulation of the Keureuto Dam collapse disaster based on flood distribution.](https://doi.org/10.4102/jamba.v18i1.2045) · 2026-09-06 · lang eng · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route LOOKUP · europepmc · `C-7d5e96c82f9b`
  query [en] "dam safety"
  > Dams play a vital role in supporting agricultural productivity, water supply and flood control in Indonesia.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Méthodes d'amélioration de la qualité des données et de la gestion des données de suivi des performances des barrages](https://doi.org/10.68765/oblm6116) · 2026-11-03 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · crossref · `C-851000611877`
  query [fr] "sécurité des barrages"
  > Ce bulletin rappelle que la surveillance des barrages est un processus continu et structuré, essentiel à la sécurité des ouvrages.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Análise dos riscos em barragens associados a eventos climáticos extremos: uma revisão integrativa](https://doi.org/10.52641/cadcajv11i13.3961) · 2026-09-11 · lang pt · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · openalex · `C-9dc232d756f5`
  query [pt] "segurança de barragens"
  > Observou-se que métodos tradicionais baseados em séries históricas subestimam a magnitude e frequência desses eventos, assim, comprometem a segurança das estruturas das barragens.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Detecção de rachaduras em superfícies de concreto a partir de técnicas de Processamento Digital de Imagens (PDI) e imagens de baixa resolução](https://doi.org/10.33448/rsd-v15i10.51892) · 2026-10-23 · lang pt · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · openalex · `C-b3bca87b6a1f`
  query [pt] "segurança de barragens"
  > As barragens de concreto são estruturas indispensáveis na geração de energia hidrelétrica no Brasil, tornando o monitoramento de sua integridade estrutural de extrema importância para garantir segurança operacional e manutenção preventiva.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Aide à la décision pour la gestion exploitation maintenance des constructions basée sur des approches qualitatives et quantitatives](https://uca.hal.science/tel-05739959v1) · 2026-09-06 · lang fr · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · hal · `C-b5a3bcae8989`
  query [fr] "sécurité des barrages"
  > Lors de mon poste d’ATER, ces méthodes qualitatives et quantitatives ont été mises en œuvre dans deux projets de recherche : (1) Projet National Ingénierie de la Sécurité Incendie (PN ISI) et (2) Projet UNIT Cyberrisques.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Оценка влияния масштабных карстовых процессов на безопасность плотины Рабия-Ашейх в Сирии](https://doi.org/10.55326/2227-8400-2026-3-52-57) · 2026-09-11 · lang ru · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · openalex · `C-d17a396ba2c5`
  query [ru] "безопасность гидротехнических сооружений"
  > Статья посвящена исследованиям состояния гидротехнических сооружений и ложа водохра-нилища гидроузла с каменно-земляной плотиной Рабия-Ашейх в Сирии, которые проводи-лись по причине возникновения масштабных карстовых процессов с образованием крупных воронок в зоне расположения ГТС и ложа водохранилища, что влияло на безопасность со-оружений [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Estudo de caso em barragem de mineração por modelagem tridimensional da poropressão do solo](https://doi.org/10.55905/revconv.19n.9-019) · 2026-09-18 · lang pt · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · openalex · `C-dd4c363b08fe`
  query [pt] "segurança de barragens"
  > A segurança geotécnica de barragens de mineração exige sistemas de monitoramento capazes de superar a limitação da instrumentação convencional, que interpreta cada piezômetro de forma isolada, por meio de leituras pontuais e séries temporais individualizadas.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [A água que espera pela ponta](https://doi.org/10.5281/zenodo.24236132) · 2026-11-14 · lang pt · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · openalex · `C-e6045724d1d2`
  query [pt] "segurança de barragens"
  > Com os dados horários da Plataforma de Transparência da ENTSO-E, de 1 de janeiro de 2015 a 13 de novembro de 2026, o artigo mostra que ao meio-dia as barragens portuguesas produzem hoje 0,44 vezes a sua média do dia [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Efetividade de soluções baseadas na natureza e de intervenções hidráulicas para a resiliência de barragens urbanas](https://doi.org/10.11606/d.18.2026.tde-05102026-104712) · 2026-09-04 · lang pt · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP · openalex · `C-f3388ae7689b`
  query [pt] "segurança de barragens"
  > Esses resultados demonstram que a adaptação de barragens urbanas assoreadas requer estratégias integradas de engenharia e gestão da bacia, capazes de reduzir riscos hidrológicos e aumentar a segurança das populações expostas.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### SCR-03-IMPOUNDMENT-STORAGE-LOSS
applies_to G-d20d753eddc2 · gap OPEN · TERM_ONLY 101 more in term_only.json

- [The Assessment of Reservoir Sedimentation Using Optical and Microwave Sensors, and Water Level Data](https://doi.org/10.21203/rs.3.rs-11223837/v1) · 2026-11-13 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route LOOKUP,REANALYSIS · crossref+europepmc · `C-12eb8892e702`
  query [en] "reservoir sedimentation" (+2 more)
  > Abstract Sedimentation of reservoirs is a perpetual threat to water security.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Quantifying USACE reservoir sedimentation knowledge gaps by expanding the Reservoir Sedimentation Information Portal](https://doi.org/10.21079/11681/50424) · 2026-08-31 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route LOOKUP,REANALYSIS · crossref · `C-59bcd8582d91`
  query [en] "reservoir sedimentation"
  > The Reservoir Sedimentation Information (RSI) Portal provides a database of US Army Corps of Engineers (USACE)–managed reservoir information, including estimates of storage capacity loss.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Morphodynamic modelling of sedimentation rates in a large riverine reservoir](https://doi.org/10.22541/essoar.15011608/v1) · 2026-11-03 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route LOOKUP,REANALYSIS · crossref · `C-00d7a07b58ad`
  query [en] "reservoir sedimentation"
  > Reservoir sedimentation poses a critical global challenge to freshwater storage capacity and aquatic ecosystems.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Multimethod approach to estimate spatial sedimentation rates and volumes in a ~70-year-old, large reservoir](https://doi.org/10.22541/essoar.15011613/v1) · 2026-11-03 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route LOOKUP,REANALYSIS · crossref · `C-0b91bbf96edb`
  query [en] "reservoir sedimentation"
  > Sediment accumulation in aging reservoirs is a growing challenge for water‑resource management, yet few systems have high‑resolution, spatially distributed measurements of long-term sedimentation.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Time-Dependent Reservoir-Coefficient Framework for Forecasting Sedimentation in Data-Scarce Hill Reservoirs](https://doi.org/10.1061/jhyeff.heeng-6951) · 2026-11-10 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route LOOKUP,REANALYSIS · crossref · `C-0ede7d9b6a5d`
  query [en] "reservoir sedimentation"
  > Abstract Sedimentation is a major factor that threatens the sustainability of water infrastructure by compromising reservoir storage capacity and dam multifunctionality.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Hydrodynamic Modeling of Flow Velocity and Sedimentation in the Tuyamuyun Channel Reservoir on the Amu Darya River](https://doi.org/10.3390/limnolrev26040067) · 2026-11-23 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route LOOKUP,REANALYSIS · crossref · `C-c6bc191dedb5`
  query [en] "reservoir sedimentation"
  > The article examines the hydrodynamic regime and siltation processes of the channel reservoir of the Tuyamuyun Hydro Complex (THC), located in the lower reaches of the transboundary Amu Darya River.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [ASSOREAMENTO DO AÇUDE SÃO MATEUS, EM CANINDÉ–CE: CAUSAS, IMPACTOS SOCIOAMBIENTAIS E DESAFIOS PARA A CONSERVAÇÃO DOS RECURSOS HÍDRICOS NO SEMIÁRIDO CEARENSE](https://doi.org/10.70773/revistatopicos/795469937) · 2026-11-24 · lang pt · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP,REANALYSIS · crossref+openalex · `C-002e20d018cf`
  query [pt] "assoreamento de reservatórios" (+1 more)
  > O assoreamento de reservatórios constitui um processo de degradação ambiental que pode comprometer a capacidade de armazenamento, a qualidade da água e a segurança hídrica, especialmente em regiões semiáridas, nas quais os açudes desempenham papel estratégico no atendimento às demandas [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Joint water-supply and hydropower management in a capacity-depleted multipurpose reservoir: the two-input AD-2I–WE model for Akhangaran](https://doi.org/10.21203/rs.3.rs-11074220/v1) · 2026-10-16 · lang VOID · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route LOOKUP,REANALYSIS · europepmc · `C-d106973641ef`
  query [en] "reservoir sedimentation"
  > Abstract Reservoir sedimentation alters not only geometric storage but also seasonal carryover capacity, the physical meaning of legacy rule curves, and hydropower operating conditions.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Ficha de Allobates brunneus](https://doi.org/10.37002/salve.ficha.19141.3) · 2026-09-14 · lang pt · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP,REANALYSIS · openalex · `C-165d07d1897f`
  query [pt] "assoreamento de reservatórios"
  > Atualmente, a espécie enfrenta perda e degradação contínua da habitat devido ao pisoteio das áreas alagadas por gado, drenagem e assoreamento de brejos, desmatamento, poluição e avanço agropecuário.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [RECUPERAÇÃO DE ÁREA DEGRADADA EM APP HÍDRICA: PRAD PARA PASSIVO AMBIENTAL DE BARRAGEM NO SÍTIO BELA VISTA, CARATINGA, MG](https://doi.org/10.56238/arev8n10-002) · 2026-10-01 · lang pt · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP,REANALYSIS · openalex · `C-237159057d7e`
  query [pt] "assoreamento de reservatórios"
  > A elaboração de reservatórios hídricos em propriedades rurais exige intervenções intensas que frequentemente geram passivos ambientais em Áreas de Preservação Permanente (APPs).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Comparative hydro-climatic forecasting of reservoir storage and cross-scale bathymetric evaluation in Mingde and Shihmen reservoirs.](https://doi.org/10.1007/s11356-026-38246-1) · 2026-09-28 · lang eng · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route LOOKUP,REANALYSIS · europepmc · `C-3668ca52da65`
  query [en] "reservoir sedimentation"
  > Accurate reservoir storage forecasting is critical for water security and risk management, yet most data-driven approaches emphasize short-term predictive skill without accounting for long-term changes in storage capacity caused by sedimentation.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Efetividade de soluções baseadas na natureza e de intervenções hidráulicas para a resiliência de barragens urbanas](https://doi.org/10.11606/d.18.2026.tde-05102026-104712) · 2026-09-04 · lang pt · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP,REANALYSIS · openalex · `C-5a027757d654`
  query [pt] "assoreamento de reservatórios"
  > Barragens e lagos urbanos vêm apresentando redução progressiva de sua capacidade de armazenamento devido ao assoreamento associado à expansão urbana e ao aumento dos processos erosivos nas bacias contribuintes.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Barragens como fontes de degradação na bacia do rio doce](https://openalex.org/W7237314272) · 2026-11-19 · lang pt · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP,REANALYSIS · openalex · `C-78099a740a6a`
  query [pt] "assoreamento de reservatórios"
  > A formação dos reservatórios causa o alagamento de extensas áreas, resultando na perda de vegetação nativa e na redução da fauna local.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [DINÂMICA DE RIOS INTERMITENTES E INTERVENÇÕES ANTRÓPICAS: UM ESTUDO NO RIO DAS FURNAS, RIO DE CONTAS (BA)](https://doi.org/10.70773/revistatopicos/788229638) · 2026-09-04 · lang pt · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP,REANALYSIS · openalex · `C-82661a20a012`
  query [pt] "assoreamento de reservatórios"
  > A retenção hídrica a montante favorece o assoreamento acelerado, reduz a capacidade de armazenamento dos reservatórios e altera o microclima local, enquanto a jusante a interrupção do fluxo contínuo compromete a conectividade ecológica, a dispersão de nutrientes, a vegetação ribeirinha [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [RECUPERAÇÃO DE ÁREA DEGRADADA EM APP HÍDRICA: PRAD PARA PASSIVO AMBIENTAL DE BARRAGEM NO SÍTIO BELA VISTA, CARATINGA, MG](https://doi.org/10.56238/iimulticientifica-156) · 2026-10-01 · lang pt · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP,REANALYSIS · openalex · `C-858e9905b983`
  query [pt] "assoreamento de reservatórios"
  > A elaboração de reservatórios hídricos em propriedades rurais exige intervenções intensas que frequentemente geram passivos ambientais em Áreas de Preservação Permanente (APPs).
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [A Non‐Isothermal Dynamic Model for Vanadium Redox Flow Batteries With Gravitational Loss Analysis](https://doi.org/10.1002/est2.70557) · 2026-10-29 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route LOOKUP,REANALYSIS · crossref · `C-de218563038e`
  query [en] "storage loss"
  > ABSTRACT Vanadium redox flow batteries (VRFB) are promising for long‐duration and large‐scale energy storage owing to their high safety, long cycle life, and independently scalable power and energy capacities.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Организация комплексного мониторинга заливов русловых водохранилищ Юга России с использованием данных дистанционного зондирования](https://doi.org/10.46698/vnc.2026.20.16.001) · 2026-10-08 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route LOOKUP,REANALYSIS · crossref · `C-f6820e7dea83`
  query [ru] "заиление водохранилищ"
  > Русловые водохранилища Юга России на всем протяжении своего существования подвергаются значительным изменениям за счет интенсивной переработки берегов, заиления и зарастания.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### SUB-02-DEPOSITION-DEPTH
applies_to G-051390b91902 · gap OPEN · TERM_ONLY 49 more in term_only.json

- [BodyBridge: Grounded Body Layers for Sim-to-Real Translation of Vulnerable Road Users](http://arxiv.org/abs/2610.24436v1) · 2026-10-17 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route ASSEMBLY · arxiv · `C-ede5092300af`
  query [en] "made ground"
  > We present BodyBridge and Grounded Body Layers (GBL), a simulator-derived, pixel-aligned representation that combines scene geometry, canonical per-pixel body correspondence, and exact VRU masks.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### THW-01
applies_to G-52f22a6c5c04, G-7d4aba8dbaa3, G-19b777db53ef, G-63399a8badfb, G-0ddc36630ad0, G-5331338c0fe0 · gap OPEN · TERM_ONLY 6 more in term_only.json

- [Was der Klimawandel dem Küstenschutz abverlangt](https://doi.org/10.51202/0042-1758-2026-21-39) · 2026-10-16 · lang VOID · SNIPPET · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · crossref · `C-7e814a6d4865`
  query [de] "Küstenschutz"
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Küstenschutz](https://doi.org/10.1007/978-3-662-74035-4_13) · 2026-11-05 · lang de · SNIPPET · term_set · PHRASE_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · crossref+openalex · `C-b81af6857575`
  query [de] "Küstenschutz" (+1 more)
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [VeMoLahn - Interaktion von Vegetation und Morphodynamik in Lahnungsfeldern; VeMoLahn A: Räumliche Verteilung von Vegetation und Seegang in Lahnungsfeldern; VeMo](https://doi.org/10.34657/41281) · 2026-09-09 · lang de · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · openalex · `C-437e7b1d8ee8`
  query [de] "Küstenschutz"
  > Das Forschungsverbundprojekt "VeMoLahn" (2022-2025) widmete sich der Optimierung von Lahnungsbauwerken als naturbasierte Lösung im präventiven Küstenschutz an der deutschen Nordseeküste.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Resistance and Climate Adaption in Dunesystems (ResCAD) - Widerstand und Klimaanpassung von Dünensystemen](https://doi.org/10.34657/43237) · 2026-09-27 · lang de · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route WATCH · openalex · `C-ad2fe47286b7`
  query [de] "Küstenschutz"
  > Das Projekt ResCAD B untersucht die hydrodynamischen Belastungen der deutschen Ostseeküste und deren Auswirkungen auf Küstenschutzdünen vor dem Hintergrund des Klimawandels.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Costa, Sierra, Selva: A Territory-Adaptive Implementation Framework for Water-Safe, Water-Efficient Sanitary Installations in Peru](https://doi.org/10.21203/rs.3.rs-10398386/v1) · 2026-09-30 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · europepmc · `C-5217fcc3444d`
  query [en] "coastal design standard"
  > Abstract Background Peru's three natural regions — an arid, highly seismic coastal strip; a high-altitude Andean highland with dispersed rural settlements; and a humid, flood-prone Amazon rainforest — present sanitary-installation design conditions that no single normative framework, including the mid-twentieth-century [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [States' obligations towards displaced persons due to sea level rise](https://doi.org/10.2139/ssrn.7499160) · 2026-09-21 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · crossref · `C-f1c2b1d836af`
  query [en] "committed sea-level rise"
  > The rise in global sea levels is well documented and continues to displace thousands of people living in coastal areas.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Unavoidable future increase in West Antarctic ice-shelf melting over the twenty-first century.](https://doi.org/10.1038/s41558-023-01818-x) · 2026-09-05 · lang eng · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · europepmc · `C-f8629119c058`
  query [en] "committed sea-level rise"
  > Ocean-driven melting of floating ice-shelves in the Amundsen Sea is currently the main process controlling Antarctica's contribution to sea-level rise.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### THW-02
applies_to G-1217aa4445bd, G-9f6cccdb4839, G-56bc4e1dc239, G-7972b069d88c, G-0fe44cfb219c, G-0bc3d55857e1 · gap OPEN · TERM_ONLY 71 more in term_only.json

- [The impact of the friction law on coupled subglacial hydrology and ice flow modeling](https://doi.org/10.1017/jog.2026.10216) · 2026-10-14 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route ASSEMBLY · crossref · `C-6e546bf0a9cd`
  query [en] "subglacial hydrology"
  > Recent two-way model coupling has utilized temporally changing effective pressure from subglacial hydrology models to drive ice dynamics models.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### THW-03
applies_to G-1abc63b6e2e7, G-4ca523b7b3a8, G-7b46011264a6, G-87e5f073b209, G-2e82732dacd0, G-83302b9cbd95 · gap OPEN · TERM_ONLY 68 more in term_only.json

- [Adaptive Threshold Control Scheme Based on Detection Confidence Distribution for Data Association in Multi-Object Tracking](https://doi.org/10.3390/electronics15174047) · 2026-09-07 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route REANALYSIS · crossref · `C-9cf462b3f69f`
  query [en] "detection threshold"
  > Tracking-by-detection (TBD) frameworks for multi-object tracking (MOT) commonly employ fixed confidence thresholds for data association, making them sensitive to frame-level variations caused by camera motion, illumination changes, and object occlusions.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Systematic biases in protein-level orphan-gene calls: annotation gaps, isoform artefacts, detection confounding and evidence-threshold selection](https://doi.org/10.21203/rs.3.rs-11830885/v1) · 2026-11-24 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route REANALYSIS · crossref+europepmc · `C-f8d116f57bf5`
  query [en] "detection threshold" (+1 more)
  > (iii) Detection-rate confounding : naive phylostratigraphic histograms conflate genuine age structure with uneven homolog detection across species and strong protein-length effects (orphan rates fall from 13.4% to 4.8% as the minimum-length threshold rises from 50 to 200 aa); length-conditioned rates [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Sub-Threshold Stochastic Vibration Improves Fingertip Tactile Sensitivity in Stroke Survivors and Healthy Adults, with Source-Localized EEG Evidence for Cortica](https://doi.org/10.64898/2026.11.10.26367694) · 2026-11-14 · lang VOID · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route REANALYSIS · europepmc · `C-85beee4b81b9`
  query [en] "detection threshold"
  > For each participant we first determined the detection threshold for stochastic vibration alone, then the threshold for a 30 Hz sinusoidal vibration, and then the threshold for that sinusoidal vibration combined with imperceptible stochastic noise fixed at 80% of the [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Conditioned pain modulation is associated with anesthesia efficacy in patients with temporomandibular disorder.](https://doi.org/10.1590/1807-3107bor-2026.vol40.092) · 2026-11-13 · lang eng · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate PASS · route REANALYSIS · europepmc · `C-a2af50fef990`
  query [en] "detection threshold"
  > There was a moderate, positive correlation (r = 0.54; p = 0.001) between the relative change in the cold detection threshold in the lidocaine session and CPM for participants with chronic painful TMD.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### THW-04
applies_to G-a9f232df1636, G-1d22970a8045, G-7d162eea7485, G-bbeb37c32854, G-d3d3d26ee833, G-3e02dfec7f98 · gap OPEN · TERM_ONLY 91 more in term_only.json

- [Optimal Network Design under Node Failures](http://arxiv.org/abs/2611.21856v1) · 2026-11-16 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route WATCH · arxiv · `C-a5b5b2875b34`
  query [en] "network design"
  > For networks with up to six nodes, restricting the design to this class results in no loss under explicit conditions.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Budget-Constrained Graph Augmentation for Robust Network Design via Kirchhoff Index Minimization](http://arxiv.org/abs/2609.29790v1) · 2026-09-24 · lang VOID · ABSTRACT · term_set · PHRASE_IN_TITLE · gate PASS · route WATCH · arxiv · `C-fee0564aea51`
  query [en] "network design"
  > Enhancing the robustness of deployed networks against failures and disruptions is critical for reliable operation.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Design Principles for Reproducible Networks](http://arxiv.org/abs/2609.03852v1) · 2026-09-03 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route WATCH · arxiv · `C-2cfa302dbabe`
  query [en] "network design"
  > We introduce the framework of network design where we encode the local constraints obeyed by a system's building blocks in a design set, and derive the Unigraphical Design Theorem, which determines when these constraints guarantee reproducible assembly into a unique [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Design and Experimental Evaluation of a NetDevOps Framework for Automated Network Deployment, Testing and Troubleshooting](https://doi.org/10.3390/network6040094) · 2026-10-20 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route WATCH · crossref · `C-d01066f36410`
  query [en] "network design"
  > Network automation increasingly requires reproducible workflows that connect deployment with objective post-deployment assurance.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Out-of-Distribution Inverse Design of Elastic Networks with Differentiable Graph Neural Network Molecular Dynamics](http://arxiv.org/abs/2609.06655v1) · 2026-09-06 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate PASS · route WATCH · arxiv · `C-f6b32e9723fb`
  query [en] "network design"
  > Here, we present a differentiable inverse design framework based on a graph neural network molecular dynamics simulator.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Keepsake: Selective Spatial Memory for Long-Horizon Video Generation](http://arxiv.org/abs/2610.06588v1) · 2026-10-05 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · arxiv · `C-3e2bbfccbb3d`
  query [en] "observing system redundancy"
  > Existing systems follow two strategies to achieve this consistency.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Model-Order-Adaptive Channel Estimation for AFDM Systems with Fractional Delay and Doppler](http://arxiv.org/abs/2610.09970v1) · 2026-10-07 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · arxiv · `C-5d2f4b7c21c9`
  query [en] "observing system redundancy"
  > In this paper, we investigate the channel estimation for AFDM systems.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [From Redundancy to Minimality: Fixed-Point-Guided Hierarchical Reduction of Learned Piecewise-Linear Dynamics](http://arxiv.org/abs/2610.01369v2) · 2026-10-01 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · arxiv · `C-6ab30586fa2f`
  query [en] "observing system redundancy"
  > Understanding a nonlinear dynamical system from time series requires not only reproducing its trajectories, but also identifying a simple representation that preserves its essential dynamical structure.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Finite-sample certification of coverage regret for budgeted document selection under adaptive stratified auditing](http://arxiv.org/abs/2610.19207v1) · 2026-10-13 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · arxiv · `C-7473beb41bec`
  query [en] "observing system redundancy"
  > Selecting a budget-constrained set of documentary fragments, for instance the knowledge base of a retrieval-augmented generation system, raises a statistical question: how much expected query coverage is lost relative to the best feasible selection when the query distribution is unknown?
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [OASIS: Online Anchor-centric Scene Inference System for Open-Vocabulary Retrieval and Navigation in Dynamic Environments](http://arxiv.org/abs/2610.30589v1) · 2026-10-22 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · arxiv · `C-960c6c1e6642`
  query [en] "observing system redundancy"
  > To address these challenges, we propose the Online Anchor-centric Scene Inference System (OASIS), a unified system for online mapping, complex open-vocabulary retrieval, and navigation in dynamic environments.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Metamaterial Absorbers Based on Deep Learning Inverse Design and MXene Ink.](https://doi.org/10.1021/acsami.6c18010) · 2026-11-27 · lang eng · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · europepmc · `C-9a6d4966cf51`
  query [en] "network design"
  > Traditional metamaterial absorber design suffers from reliance on manual experience, lengthy optimization cycles, and high computational costs.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Forecast-Ensemble-Based Active Binary-Threshold Query Design for Interval Data Assimilation](http://arxiv.org/abs/2609.05307v1) · 2026-09-04 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · arxiv · `C-9a83236535c1`
  query [en] "observing system redundancy"
  > Data assimilation estimates the evolving state of a dynamical system by combining model forecasts with observations.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [CDKF-Track: Cluster-aware Data-Driven Kalman Filtering for Cooperative 3D Multi-Object Tracking](http://arxiv.org/abs/2609.25668v1) · 2026-09-22 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · arxiv · `C-ae3b1020f2d7`
  query [en] "observing system redundancy"
  > Multi-Object Tracking (MOT) is essential for EdgeAI perception systems, where accurate object localization and reliable identification enable safe decision-making.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Observability Analysis and Online Calibration of Visual-Inertial-Wheel Odometry for 4WIS4WID Mobile Robots](http://arxiv.org/abs/2609.38462v1) · 2026-09-29 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · arxiv · `C-b15f4494fe50`
  query [en] "observing system redundancy"
  > An observability analysis of the linearized VIWO system shows that a drive-only model makes all steering offsets unobservable, whereas the proposed redundant model restores their observability.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Immiscible Diffusion Policy: Preserving Multimodal Robot Actions through Label-Free Noise Assignment](http://arxiv.org/abs/2610.09369v2) · 2026-10-07 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · arxiv · `C-ece9c1fd2972`
  query [en] "single point of failure observations"
  > Across five simulated and two real-world humanoid manipulation tasks spanning state, RGB, and point-cloud observations, our method significantly improves the policy's preservation of action modalities while maintaining strong task performance.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Exploring QoS metrics in SDN-based IoUT: A comparative study of 3D topology design techniques.](https://doi.org/10.1371/journal.pone.0357016) · 2026-10-31 · lang eng · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route WATCH · europepmc · `C-f3f3f2a167cf`
  query [en] "network design"
  > This paper investigates Quality of Service (QoS) optimization in Software-Defined Networking (SDN)-based IoUT environments through the implementation and analysis of various 3D topology design algorithms, including Cubic, Hexagonal Prism, Rhombic Dodecahedron, and Truncated Octahedron.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### GR-0001
applies_to G-6aad2a9b89cd, G-371f3d752d04 · gap OPEN · TERM_ONLY 20 more in term_only.json

- [Implementation and Access Gaps in Infectious Disease Screening for Migrants in Europe: A Structured Review with Thematic Synthesis From the ESGITM Group.](https://doi.org/10.5334/aogh.5363) · 2026-09-06 · lang eng · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · europepmc · `C-1f8aeac18fe4`
  query [en] "mediation coercion"
  > Results: Six interconnected thematic domains shaped screening implementation: administrative and legal barriers; communication, language, and cultural mediation; trust, stigma, and perceived coercion; organizational capacity and fragmented care pathways; the role of NGOs and community actors; and contextual differences across the [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Consent Under Constraint: Women’s Accounts of Postpartum Contraceptive Governance in an Urban Village in Delhi](https://doi.org/10.62823/exre/03.03.268) · 2026-10-20 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · crossref · `C-bc3cd93a084d`
  query [en] "consent under pressure"
  > Nevertheless, marginalized women’s lived experiences frequently highlight pressure, a lack of complete information, and the dismissal of their refusals during postpartum contraceptive interactions.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### GR-0002
applies_to G-36510434df25, G-915455c2574e · gap OPEN · TERM_ONLY 4 more in term_only.json

- [Protocol: WorkoutCPP - a pilot series of N-of-1 trials evaluating RL-generated adaptive exercise recommendations for pelvic pain management](https://doi.org/10.64898/2026.09.25.26356699) · 2026-09-28 · lang VOID · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · europepmc · `C-8502dccf10d1`
  query [en] "One Health pain management standards"
  > Introduction Chronic pelvic pain disorders (CPPDs) affect up to one in four reproductive-age women and are characterized by fluctuating, heterogeneous symptoms that complicate engagement in regular physical exercise.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Perioperative Management of Antiplatelet and Anticoagulant Therapy in Patients Undergoing Interventional Techniques: A Critical and Analytical Summary of the 20](https://europepmc.org/article/MED/42804307) · 2026-09-29 · lang eng · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · europepmc · `C-b8e5b30cc3e2`
  query [en] "One Health pain management standards"
  > In 2024, the American Society of Interventional Pain Physicians (ASIPP) published updated guidelines for the perioperative management of antiplatelet and anticoagulant therapy in patients undergoing interventional techniques.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Translating Evidence to Practice: A Critical and Analytical Summary of the Evidence-Based Guidelines of Facet Joint Interventions in Management of Chronic Spina](https://europepmc.org/article/MED/42804304) · 2026-09-29 · lang eng · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · europepmc · `C-f0a37d2566d9`
  query [en] "One Health pain management standards"
  > Background Chronic axial spinal pain is a major contributor to disability and healthcare expenditures, with facet joints recognized as one of the established sources of pain.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [COMPARAÇÃO DO BLOQUEIO QUADRADO LOMBAR E FENTANIL NA ANALGESIA INTRAOPERATÓRIA E NAS RESPOSTAS NOCICEPTIVAS DE CADELAS SUBMETIDAS À OVARIOHISTERECTOMIA](https://doi.org/10.35171/42f9wz52) · 2026-10-27 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route STUDY · crossref · `C-2fd6ae0d2584`
  query [pt] "analgesia ovariohisterectomia"
  > Acredita-se que os resultados deste estudo reforçarão o papel das técnicas locorregionais dentro da analgesia multimodal, possibilitando um manejo da dor em cadelas submetidas a ovariohisterectomia com foco em segurança.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [More than a pinch: a review of pain management during intrauterine device placement.](https://doi.org/10.1097/gco.0000000000001144) · 2026-09-25 · lang eng · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · europepmc · `C-3dc33cc3cdeb`
  query [en] "IUD insertion pain management"
  > Future research should prioritize standardized outcome measures, comparative effectiveness studies, and implementation and cost-effectiveness analyses to inform equitable integration of evidence-based pain management strategies for IUD insertions.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Call to Action: Pain Management at the Time of Colposcopy: It Should Be Routinely Offered](https://doi.org/10.1097/lgt.0000000000000989) · 2026-10-12 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · crossref+europepmc · `C-50f9ac502770`
  query [en] "colposcopy analgesia" (+1 more)
  > Objective: To advocate for routine discussion and offering of pain-management options to patients undergoing colposcopy with biopsies and/or endocervical sampling.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Prevention and Management of Pain Associated With Intrauterine Device Insertion: Protocol for a Systematic Review of Clinical Practice Guidelines v1](https://doi.org/10.17504/protocols.io.54v98enozl3e/v1) · 2026-11-29 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · crossref · `C-a80afa640d41`
  query [en] "IUD insertion pain management"
  > The review will identify which decisions concerning pain management during IUD insertion are addressed by CPGs and which scenarios lack recommendations.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### GR-0004
applies_to G-56cd02a84cf9, G-ff42205cad60 · gap OPEN · TERM_ONLY 5 more in term_only.json

- [COMPARAÇÃO DO BLOQUEIO QUADRADO LOMBAR E FENTANIL NA ANALGESIA INTRAOPERATÓRIA E NAS RESPOSTAS NOCICEPTIVAS DE CADELAS SUBMETIDAS À OVARIOHISTERECTOMIA](https://doi.org/10.35171/42f9wz52) · 2026-10-27 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE · gate NOT_APPLIED_CROSS_LANGUAGE · route STUDY · crossref · `C-bb784a5abadb`
  query [pt] "analgesia ovariohisterectomia"
  > Acredita-se que os resultados deste estudo reforçarão o papel das técnicas locorregionais dentro da analgesia multimodal, possibilitando um manejo da dor em cadelas submetidas a ovariohisterectomia com foco em segurança.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Prevention and Management of Pain Associated With Intrauterine Device Insertion: Protocol for a Systematic Review of Clinical Practice Guidelines v1](https://doi.org/10.17504/protocols.io.54v98enozl3e/v1) · 2026-11-29 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · crossref · `C-1b4e766a7319`
  query [en] "IUD insertion pain management"
  > The review will identify which decisions concerning pain management during IUD insertion are addressed by CPGs and which scenarios lack recommendations.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### GR-0005
applies_to G-2eb619e93385, G-f2c8b7897147 · gap OPEN · TERM_ONLY 42 more in term_only.json

- [DailySafe: Benchmarking Dynamic Safety Awareness in Everyday Multi-Turn Multimodal Interactions](http://arxiv.org/abs/2611.26298v2) · 2026-11-19 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-337a0f99d1d8`
  query [en] "user modeling multi-turn"
  > In practice, users pursue legitimate goals through multi-turn, multimodal interactions, where seemingly benign requests may become safety-critical when considered alongside earlier actions and visual observations.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### GR-0006
applies_to G-bb84b07b082e, G-f325af65766f · gap OPEN · TERM_ONLY 20 more in term_only.json

- [A methodological framework for understanding the development of conflict mediation competencies among women: an explanatory sequential mixed methods study.](https://doi.org/10.3389/fpsyg.2026.1952576) · 2026-11-20 · lang eng · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · europepmc · `C-cc9a54e759ed`
  query [en] "mediator competency assessment"
  > Subsequently, interviews and focus groups were used to explore participants' experiences and the psychological, pedagogical and relational processes associated with competency development.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Who Owns Digital News, and Who Gets Cited: Measuring Media Concentration Across 77 Countries and Seven AI Systems](http://arxiv.org/abs/2610.40164v1) · 2026-10-29 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-d9d5dd3432ac`
  query [en] "mediator competency assessment"
  > Yet, the lack of a consistent data collection infrastructure between national-level regulatory bodies has hindered between-country comparative analysis of media concentration, and with it any assessment of how these intermediaries reshape digital news markets.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

### GR-0007
applies_to G-27671be11f1e, G-eb84305e61d0 · gap OPEN · TERM_ONLY 40 more in term_only.json

- [Critical Model Lifecycle Dependency for Scientific Progress](http://arxiv.org/abs/2611.37612v1) · 2026-11-27 · lang VOID · ABSTRACT · queries_en · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-7ce0e44c69ef`
  query [en] "LLM reporting checklist model version" (+1 more)
  > To this end, we propose a model-usage checklist covering each model's exact version, access platform, lifecycle status, replicability-after-retirement plan, and cost, serving as a codebook for authors and reviewers of LLM-mediated science.
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [用 winget + PowerShell 自动化 PC 装机 ── 让操作手册可执行 (archived 2026-08-30)](https://doi.org/10.5281/zenodo.22175096) · 2026-08-30 · lang zh · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route STUDY · openalex · `C-04c419078408`
  query [zh] "可复现性"
  > 本文整理了让新员工电脑的初始设置具备可复现性的方法,涵盖通过 winget 进行应用安装与 export/import、WinGet Configuration 的声明式配置、用 PowerShell 补充的设置,直至无人值守执行时的注意事项。
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [Inter-Containment Framework - Research Data & Code (V1.0)](https://doi.org/10.5281/zenodo.22686222) · 2026-09-10 · lang zh · ABSTRACT · term_set · PHRASE_IN_ABSTRACT · gate NOT_APPLIED_CROSS_LANGUAGE · route STUDY · openalex · `C-bc9740be79c6`
  query [zh] "可复现性"
  > 本仓库原始数据与代码归档,支持可复现性与审稿核查
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____
- [SYLVA: Self-Correcting Multi-Agent Markets over Frozen LLMs via Escrow Settlement, Step-Level Fault Isolation, and Contextual Routing](http://arxiv.org/abs/2611.28148v1) · 2026-11-19 · lang VOID · ABSTRACT · term_set · ALL_IN_TITLE_PLUS_ABSTRACT · gate PASS · route STUDY · arxiv · `C-7186537ab9ab`
  query [en] "silent model updates"
  > Open agent standards like the Model Context Protocol (MCP) and Agent2Agent (A2A) connect independent AI tools, yet open multi-agent markets fail under three real-world hazards: local rules shift silently outside pretraining, copycat wrappers and confident hallucinators game ratings, and uniform [TRUNCATED]
  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____

## Searched, nothing found (still OPEN)

- SUB-01-FILL-INVENTORY: searched {de:UNSEARCHED-RELIABLY, en:NOT_RUN, es:NOT_RUN, fr:UNSEARCHED-RELIABLY, it:UNSEARCHED-RELIABLY, ja:NOT_RUN, zh:UNSEARCHED-RELIABLY}, window 2026-08-30…2026-11-29 · TERM_ONLY 50 (term_only.json)
- SUB-05-AQUIFER-BREACH-COUPLING: searched {en:NOT_RUN, es:NOT_RUN, it:NOT_RUN, ja:UNSEARCHED-RELIABLY, zh:UNSEARCHED-RELIABLY}, window 2026-08-30…2026-11-29 · TERM_ONLY 1 (term_only.json)
- GR-0003: searched {de:NOT_RUN, en:NOT_RUN, es:NOT_RUN, fr:UNSEARCHED-RELIABLY, ja:NOT_RUN, pt:NOT_RUN, zh:NOT_RUN}, window 2026-08-30…2026-11-29 · TERM_ONLY 22 (term_only.json)

## Venues not searched by the loop

Listed per record in search_log.json (`venues_not_searched_by_loop`). Totals:

- BAM / BBK / THW reports (venue has no keyless API): 14 records
- BASE (API needs IP registration): 31 records
- BDTD (venue has no keyless API): 7 records
- CNKI (venue has no keyless API): 17 records
- CORE (API needs a key): 17 records
- CQVIP (venue has no keyless API): 17 records
- Cabinet Office 内閣府防災 (venue has no keyless API): 17 records
- Cerema / BRGM reports (venue has no keyless API): 13 records
- CiNii Research (OpenSearch needs an appid): 17 records
- CyberLeninka (venue has no keyless API): 6 records
- DBpia (venue has no keyless API): 3 records
- DNB (venue has no keyless API): 14 records
- Dialnet (venue has no keyless API): 14 records
- Google Scholar with language filter (no API; terms of service): 17 records
- IRIS institutional repositories (venue has no keyless API): 4 records
- ISPRA / INGV reports (venue has no keyless API): 4 records
- KCI (API needs a key): 3 records
- La Referencia (venue has no keyless API): 14 records
- MChS МЧС documents (venue has no keyless API): 6 records
- MLIT 国土交通省 reports (venue has no keyless API): 17 records
- NARCIS (venue has no keyless API): 1 records
- Oasisbr (venue has no keyless API): 7 records
- Persée (venue has no keyless API): 13 records
- RISS (venue has no keyless API): 3 records
- Redalyc (venue has no keyless API): 14 records
- Rijkswaterstaat / Deltaprogramma documents (venue has no keyless API): 1 records
- SciELO (venue has no keyless API): 21 records
- Wanfang Data (venue has no keyless API): 17 records
- eLIBRARY.ru (venue has no keyless API): 6 records
- ministry pages (MEM 应急管理部, MWR 水利部, MOT 交通运输部) (venue has no keyless API): 17 records
- Érudit (venue has no keyless API): 13 records
