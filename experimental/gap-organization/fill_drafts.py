#!/usr/bin/env python3
"""
fill_drafts -- PROPOSED fill conditions for the 147 tier A gap rows.

Status: draft, co-authored (Claude Opus 5.5 with JinnZ2), 2026-11-30. Every record is PROPOSED:
a reading of what evidence would close the gap, not a check that the reading is right.
Non-English terms are drafted by Claude and marked VERIFY_NATIVE: a native reader or a
second model should check them before a search relies on them. Venues are named, not visited.

Routes (from the gap's own STATE where it has one):
  uncounted -> STUDY · unasked -> REANALYSIS · unowned -> WATCH · assembly -> ASSEMBLY ·
  undated -> LOOKUP · any -> INFERENCE (only ever PROPOSES a study; never fills)

usage: python3 fill_drafts.py gaps_v1.jsonl fill_conditions.jsonl
"""
import json, re, sys, collections

VOID = None
DRAFTED = {"by": "Claude Opus 5.5 (co-authored)", "date": "2026-11-30", "status": "PROPOSED"}

ROUTE_BY_STATE = {"uncounted": ["STUDY"], "unasked": ["REANALYSIS"], "unowned": ["WATCH"],
                  "assembly": ["ASSEMBLY"], "undated": ["LOOKUP"]}

VENUES = {
    "zh": ["CNKI", "Wanfang Data", "CQVIP", "ministry pages (MEM 应急管理部, MWR 水利部, MOT 交通运输部)"],
    "ja": ["J-STAGE", "CiNii Research", "MLIT 国土交通省 reports", "Cabinet Office 内閣府防災"],
    "ru": ["eLIBRARY.ru", "CyberLeninka", "MChS МЧС documents"],
    "de": ["BASE", "DNB", "BAM / BBK / THW reports"],
    "es": ["SciELO", "Redalyc", "Dialnet", "La Referencia"],
    "pt": ["SciELO", "BDTD", "Oasisbr"],
    "fr": ["HAL", "Persée", "Érudit", "Cerema / BRGM reports"],
    "ko": ["KCI", "RISS", "DBpia"],
    "nl": ["NARCIS", "Rijkswaterstaat / Deltaprogramma documents"],
    "it": ["IRIS institutional repositories", "ISPRA / INGV reports"],
    "any": ["OpenAlex (multilingual metadata)", "CORE", "BASE", "Google Scholar with language filter"],
}

# term sets: VERIFY_NATIVE on every non-English line
TS = {
 "liquefaction": {"en": ["liquefaction", "excess pore pressure", "sand boils"],
   "zh": ["砂土液化", "超孔隙水压力", "喷砂冒水"], "ja": ["液状化", "過剰間隙水圧", "噴砂"],
   "ru": ["разжижение грунтов", "избыточное поровое давление"], "de": ["Bodenverflüssigung", "Porenwasserüberdruck"],
   "es": ["licuefacción de suelos", "presión de poros"], "pt": ["liquefação do solo", "poropressão"],
   "fr": ["liquéfaction des sols", "surpression interstitielle"], "it": ["liquefazione dei terreni"]},
 "seismic_sequence": {"en": ["earthquake sequence", "cumulative damage", "aftershock fragility", "mainshock-aftershock"],
   "zh": ["地震序列", "累积损伤", "主余震", "余震易损性"], "ja": ["連続地震", "累積損傷", "本震・余震", "繰り返し地震動"],
   "ru": ["последовательность землетрясений", "накопленные повреждения", "афтершоки"],
   "de": ["Erdbebenserie", "kumulative Schädigung", "Nachbeben"], "es": ["secuencia sísmica", "daño acumulado", "réplicas"],
   "it": ["sequenza sismica", "danno cumulato"], "fr": ["séquence sismique", "endommagement cumulé"]},
 "dam_safety": {"en": ["dam safety", "hazard classification", "dam break cascade", "emergency action plan"],
   "zh": ["大坝安全", "溃坝", "梯级水库 连溃", "大坝 风险等级"], "ja": ["ダム安全", "ダム決壊", "ため池 ハザード", "連鎖決壊"],
   "ru": ["безопасность гидротехнических сооружений", "каскадное разрушение плотин"],
   "de": ["Talsperrensicherheit", "Dammbruch Kaskade"], "es": ["seguridad de presas", "rotura en cascada"],
   "pt": ["segurança de barragens", "rompimento em cascata"], "fr": ["sécurité des barrages", "rupture en cascade"]},
 "cascade_hazard": {"en": ["cascading hazards", "compound events", "multi-hazard", "hazard chain"],
   "zh": ["灾害链", "级联灾害", "复合灾害", "多灾种耦合"], "ja": ["複合災害", "連鎖災害", "マルチハザード"],
   "ru": ["каскадные опасные процессы", "мультиопасность"], "de": ["Kaskadeneffekte Naturgefahren", "Multi-Gefahren"],
   "es": ["amenazas en cascada", "multiamenaza"], "it": ["rischi a cascata", "multirischio"],
   "fr": ["risques en cascade", "multi-aléas"]},
 "landslide_wave": {"en": ["landslide-generated tsunami", "impulse wave", "slope above reservoir"],
   "zh": ["滑坡涌浪", "库岸滑坡"], "ja": ["地すべり津波", "貯水池 地すべり"], "ru": ["оползневые волны"],
   "de": ["Impulswelle Hangrutschung"], "es": ["ola de impulso por deslizamiento"], "it": ["onda generata da frana"],
   "no": ["fjellskred flodbølge"]},
 "reservoir_sediment": {"en": ["reservoir sedimentation", "storage loss", "bathymetric survey"],
   "zh": ["水库淤积", "库容损失"], "ja": ["ダム堆砂", "貯水容量 減少"], "ru": ["заиление водохранилищ"],
   "de": ["Stauraumverlandung"], "es": ["sedimentación de embalses", "aterramiento"], "pt": ["assoreamento de reservatórios"],
   "fr": ["envasement des retenues"]},
 "fill_mapping": {"en": ["artificial fill mapping", "made ground", "historic fill"],
   "ja": ["大規模盛土造成地マップ", "盛土 造成地 液状化"], "zh": ["人工填土 分布", "回填土 液化"],
   "de": ["anthropogene Auffüllungen Kartierung"], "it": ["riporti antropici cartografia"],
   "fr": ["remblais anthropiques cartographie"], "es": ["rellenos antrópicos cartografía"]},
 "subglacial": {"en": ["subglacial hydrology", "basal water pressure", "icequake", "detection threshold"],
   "zh": ["冰下水文", "冰床 水压", "冰震"], "ja": ["氷床下 水文", "底面水圧", "氷震"],
   "ru": ["подледниковая гидрология", "давление воды у ложа ледника"], "de": ["subglaziale Hydrologie", "basaler Wasserdruck"],
   "es": ["hidrología subglacial"], "fr": ["hydrologie sous-glaciaire", "pression d'eau basale"], "no": ["subglasial hydrologi"]},
 "coastal_design": {"en": ["sea-level rise design basis", "committed sea-level rise", "coastal design standard"],
   "nl": ["zeespiegelstijging ontwerpnorm", "Deltaprogramma"], "de": ["Klimazuschlag Bemessungswasserstand", "Küstenschutz"],
   "ja": ["海面上昇 設計外力", "気候変動 海岸保全"], "zh": ["海平面上升 设计标准 海岸工程"],
   "fr": ["élévation du niveau marin dimensionnement"], "es": ["aumento del nivel del mar norma de diseño"],
   "ko": ["해수면 상승 설계 기준"]},
 "observing_redundancy": {"en": ["observing system redundancy", "network design", "single point of failure observations"],
   "zh": ["观测系统 冗余", "观测网 设计"], "de": ["Beobachtungssystem Redundanz"], "fr": ["redondance du système d'observation"],
   "ru": ["избыточность системы наблюдений"], "ja": ["観測網 冗長性"]},
 "emergency_capacity": {"en": ["emergency production capacity", "disaster support agreements", "surge manufacturing"],
   "zh": ["应急产能储备", "应急物资 生产 保障"], "ja": ["災害時応援協定", "事業継続計画 製造業", "受援計画"],
   "ru": ["мобилизационные мощности", "резерв производственных мощностей"],
   "de": ["Katastrophenschutz Wirtschaft Kooperation"], "es": ["capacidad productiva de emergencia"]},
 "emergency_logistics": {"en": ["staging area siting", "humanitarian logistics", "wide-area disaster base"],
   "ja": ["広域防災拠点", "物資拠点 配置"], "zh": ["应急物资 储备库 选址", "应急物流 中心"],
   "ru": ["чрезвычайная логистика"], "de": ["Bereitstellungsraum Katastrophenlogistik"],
   "es": ["logística humanitaria centros de acopio"], "pt": ["logística humanitária"], "fr": ["logistique de crise"]},
 "rescue_roster": {"en": ["mine rescue urban search and rescue", "cross-discipline rescue", "cave rescue integration"],
   "ru": ["военизированные горноспасательные части МЧС"], "zh": ["矿山救护队 城市救援"], "ja": ["鉱山救護隊"],
   "de": ["Grubenwehr Katastrophenschutz", "Höhlenrettung"], "fr": ["Spéléo Secours Français"], "es": ["espeleosocorro"]},
 "transport_seismic": {"en": ["railway embankment seismic", "runway liquefaction", "navigation channel post-earthquake",
                               "multimodal transport redundancy"],
   "ja": ["鉄道盛土 耐震", "空港 液状化 滑走路", "河道 地震 変形", "代替輸送"],
   "zh": ["铁路路基 地震 液化", "机场 跑道 液化", "航道 地震"], "it": ["rilevati ferroviari sisma"],
   "es": ["terraplenes ferroviarios sismo"], "fr": ["remblais ferroviaires séisme"]},
 "retrofit_rate": {"en": ["seismic retrofit rate", "retrofit compliance"], "ja": ["耐震化率"], "zh": ["抗震加固 实施率"],
   "it": ["adeguamento sismico percentuale"], "es": ["tasa de reforzamiento sísmico"], "tr": ["deprem güçlendirme oranı"]},
 "underground": {"en": ["underground space seismic", "mine opening dynamic stability", "rock bolt fatigue"],
   "zh": ["地下洞室 地震 动力稳定", "锚杆 疲劳"], "ja": ["地下空洞 耐震", "ロックボルト 疲労"],
   "ru": ["подземные сооружения сейсмостойкость"], "de": ["Felshohlraum Erdbeben"]},
 "dual_function": {"en": ["dual-use structures", "bridge-dam", "utility attachments on bridges"],
   "ja": ["兼用工作物"], "zh": ["多功能 水工 桥梁 合建"]},
 "aquifer_quake": {"en": ["earthquake aquifer contamination", "liquefaction groundwater quality", "aquitard breach"],
   "ja": ["地震 地下水 汚染", "帯水層"], "zh": ["地震 地下水 污染 含水层"], "es": ["sismo contaminación de acuíferos"],
   "it": ["terremoto falda contaminazione"]},
 "karst": {"en": ["karst void mapping", "cave survey database", "sinkhole inventory"],
   "zh": ["岩溶 洞穴 调查", "岩溶塌陷"], "ru": ["карстовые полости картирование"], "de": ["Karsthöhlen Kataster"],
   "fr": ["cavités karstiques inventaire"], "es": ["catastro de cavidades kársticas"], "it": ["catasto grotte"]},
 "debris_disposal": {"en": ["disaster debris burial records", "debris disposal site registry"],
   "ja": ["災害廃棄物 処理 記録", "災害廃棄物 埋立"], "zh": ["灾后 建筑垃圾 处置 记录"], "it": ["macerie sisma smaltimento"]},
 "grid_seismic": {"en": ["power grid earthquake cascade", "large power transformer seismic"],
   "ja": ["地震 電力系統 変圧器"], "zh": ["电网 地震 连锁故障", "变压器 抗震"], "es": ["red eléctrica sismo transformadores"]},
 "storage_rack": {"en": ["storage rack seismic collapse", "warehouse racking earthquake"],
   "ja": ["倉庫 ラック 地震 倒壊"], "zh": ["货架 地震 倒塌"], "it": ["scaffalature sisma crollo"]},
 "mediation": {"en": ["mediation coercion", "consent under pressure", "mediator competency assessment", "concession without exchange"],
   "de": ["Mediation Druck Freiwilligkeit", "Mediatorenausbildung Kompetenz", "Zugeständnis Verhandlung"],
   "ja": ["調停 強制 合意", "調停人 研修 能力", "譲歩 交渉"], "zh": ["调解 自愿原则 强迫", "调解员 培训 能力", "谈判 让步"],
   "es": ["mediación coacción acuerdo", "concesión negociación"], "fr": ["médiation contrainte consentement"],
   "pt": ["mediação coação"]},
 "analgesia": {"en": ["veterinary analgesia guidelines ovariohysterectomy", "IUD insertion pain management", "colposcopy analgesia"],
   "de": ["Analgesie Kastration Hündin Leitlinie", "Schmerztherapie IUP-Einlage"],
   "fr": ["analgésie ovariectomie chienne", "douleur pose de stérilet"], "es": ["analgesia ovariohisterectomía", "dolor inserción DIU"],
   "pt": ["analgesia ovariohisterectomia", "dor inserção DIU"], "zh": ["绝育 镇痛 兽医", "宫内节育器 放置 镇痛"],
   "ja": ["避妊手術 鎮痛", "子宮内避妊具 挿入 疼痛"]},
 "llm_interlocutor": {"en": ["user modeling multi-turn", "theory of mind LLM dynamic", "per-turn belief state"],
   "zh": ["大语言模型 用户建模 多轮", "心智理论 大模型"], "ja": ["大規模言語モデル 心の理論", "ユーザーモデル 対話"],
   "ko": ["대규모 언어 모델 마음 이론"]},
 "hosted_model": {"en": ["LLM API version drift", "model versioning reproducibility", "silent model updates"],
   "zh": ["大模型 API 版本 漂移", "可复现性"], "ja": ["LLM API バージョン 再現性"], "ko": ["LLM API 버전 재현성"]},
 "evidence_vocab": {"en": ["evidence grading vocabulary", "GRADE certainty", "Evidence and Conclusion Ontology", "PROV-O"]},
 "causal_latent": {"en": ["causal discovery latent confounders", "hidden variable detection time series"],
   "zh": ["因果发现 潜在混杂", "隐变量 检测"], "ja": ["因果探索 潜在交絡"], "ru": ["выявление скрытых переменных"]},
 "llm_calibration": {"en": ["LLM confidence calibration", "agent falsifiability"], "zh": ["大模型 置信度 校准"],
   "ja": ["言語モデル 信頼度 較正"], "ko": ["언어 모델 신뢰도 보정"]},
 "comp_mechanics": {"en": ["causal states", "statistical complexity", "epsilon-machine"], "zh": ["统计复杂性 因果态"],
   "ru": ["статистическая сложность"], "de": ["statistische Komplexität"]},
 "requisite_variety": {"en": ["law of requisite variety", "cybernetic regulation"], "ru": ["закон необходимого разнообразия"],
   "zh": ["必要多样性定律"], "de": ["Gesetz der erforderlichen Varietät"], "ja": ["必要多様性の法則"]},
}

def G(nid, measurand, scope, counts, negative, queries, sets, anchor, donors, step="near", indep=VOID, routes=VOID, note=VOID):
    return {"key": nid, "measurand": measurand, "scope": scope, "counts_as_fill": counts, "negative_fill": negative,
            "routes_override": routes, "queries_en": queries, "term_sets": sets,
            "inference": {"anchor_near": anchor, "donors": donors, "step_count": step,
                          "independence_check": indep or "does the donor share an upstream source with the target? yes → not a constraint match"},
            "note": note}

FULL = "FULL_TEXT read, located quote or table, date-stamped"
NMSZ = "New Madrid Seismic Zone region (central US) unless the gap is stated wider; any year"

GAPS = [
 G("THW-01", "presence of committed ice loss (not projected SLR) as a mandatory minimum in a coastal infrastructure design code",
   "national/subnational design codes, any country; window: 2026 onward (THW-F5 runs 5 years)",
   FULL + " of a code or standard clause naming committed loss as floor", "codes revised after 2026 that still cite only projected scenarios → THW-F5 holds",
   ["design code committed sea level rise minimum", "Bradley 2026 committed loss adaptation"], ["coastal_design"],
   "committed-loss magnitude (Bradley 2026)", ["Netherlands Deltaprogramma (only code built on long-horizon floor)", "German Klimazuschlag", "nuclear siting rules (floor-based)"]),
 G("THW-02", "co-located measurement of one subglacial variable (basal water pressure) by two independent instruments",
   "Thwaites / any marine ice sheet; borehole + radar/MT at one site", FULL + " with both instruments' values for the same cell",
   "a co-located borehole shows no pressure film where MT/radar imply none → THW-F2 refuted",
   ["Thwaites borehole basal water pressure", "magnetotelluric subglacial water radar co-located"], ["subglacial"],
   "Pierce 2026 radar; Killingbeck 2026 MT", ["Greenland borehole + seismic co-location", "Russian Vostok subglacial lake drilling records", "alpine glacier borehole arrays (Swiss, Norwegian)"],
   step="near"),
 G("THW-03", "icequake event rate per unit detection sensitivity, over the 13-year catalog",
   "Phạm 2026 catalog; network sensitivity history per year", FULL + " with sensitivity-normalized rate series",
   "trend survives normalization → THW-F3 refuted", ["Thwaites seismicity detection threshold network change", "magnitude of completeness glacier catalog"],
   ["subglacial"], "Phạm 2026 catalog + station history", ["volcano seismology Mc-corrected rates", "induced-seismicity catalogs corrected for network growth"],
   step="near", routes=["REANALYSIS", "INFERENCE"]),
 G("THW-04", "effective number of independent observing channels (N_eff) after shared process/budget nodes",
   "Thwaites observing system; six nominal channels", "a program review or paper reporting N_eff or survival under a joint funding gap + lost field season",
   "a review showing channels with no shared nodes → gap closes as MEASURED_ABSENT", ["observing system redundancy funding gap Antarctic", "observing system simulation experiment Thwaites"],
   ["observing_redundancy"], "six nominal channels", ["nuclear defence-in-depth common-cause failure analysis", "aviation independence credit (DO-178)"],
   step="far"),
 G("STR-01-SEQUENCE-VS-EVENT", "dam/levee evaluation from a damaged starting condition across a multi-shock sequence",
   NMSZ + "; any regulator's dam seismic guideline", FULL + " of a guideline or study evaluating sequence (≥2 main shocks)",
   "a standard that already requires sequence evaluation → closes as found", ["dam seismic evaluation earthquake sequence cumulative damage", "mainshock aftershock embankment dam"],
   ["seismic_sequence", "dam_safety"], "USACE ER 1110-2-1806 (single event)",
   ["Japan 2016 Kumamoto (two M7-class shocks 28h apart) dam inspections", "Italy 2016 Amatrice–Norcia sequence", "NZ Canterbury 2010–11 sequence"]),
 G("STR-02-BASIN-CASCADE-AGGREGATION", "regional sum of simultaneous partial dam releases arriving on already-liquefied valley ground",
   NMSZ, "a regional (multi-owner) scenario study or plan computing combined arrival", "a study showing releases don't coincide in time → bounded",
   ["regional multi-dam failure scenario earthquake", "cascade dam failure basin aggregation"], ["dam_safety", "cascade_hazard"],
   "FEMA P-93 per-owner EAP", ["China cascade reservoir (梯级水库) dam-break studies", "Wenchuan 2008 quake lake management"]),
 G("STR-03-DUAL-FUNCTION-STRUCTURES", "count of structures that are both a bridge/road and a dam/lock/utility carrier",
   "US (NBI × NID × utility easements)", "a cross-referenced inventory with a dual-function flag", "a join showing near-zero overlap → closes",
   ["NBI NID cross reference dual function", "bridge on dam inventory"], ["dual_function"], "NBI and NID separately",
   ["Japan 兼用工作物 (legal category for dual-use river structures)"], routes=["STUDY", "REANALYSIS"]),
 G("STR-04-UNDERGROUND-FACILITY-DYNAMICS", "dynamic (seismic, cyclic) stability of modified mine openings used as facilities",
   "limestone mines repurposed for storage, central US", FULL + " of a dynamic assessment of a repurposed opening", "assessment shows adequate reserve",
   ["underground storage mine seismic stability limestone", "rock bolt fatigue cyclic loading"], ["underground"],
   "static designs; 1811-12 cavern-collapse accounts", ["China underground cavern seismic design (hydropower)", "Japanese tunnel damage surveys 2004 Chuetsu"]),
 G("STR-05-RETROFIT-BASELINE", "dated retrofit status per structure class (fill, dual-function, underground) + primary source for the ~5% figure",
   NMSZ, "primary source for the compliance figure + per-class dated status", VOID,
   ["seismic retrofit compliance unreinforced masonry Memphis", "bridge seismic retrofit status NMSZ"], ["retrofit_rate"],
   "Wright et al. 2011 (73% pre-1990)", ["Japan 耐震化率 published per building class", "Italy post-2016 adeguamento programs"]),
 G("SCR-01-TERRAIN-IMPOUNDMENT-SCREEN", "count and location of slopes above water bodies / occupied valleys meeting reach-angle criteria",
   "US, national DEM", "a published national screen (or regional screen with method) listing flagged sites", VOID,
   ["national screening landslide tsunami potential DEM", "angle of reach screening reservoirs"], ["landslide_wave"],
   "Barry Arm; Taan Fiord", ["Norway national fjellskred mapping (NVE)", "China reservoir bank landslide (库岸滑坡) surveys, Three Gorges", "Swiss impulse-wave hazard guidance"],
   routes=["STUDY", "WATCH"]),
 G("SCR-02-HAZARD-CLASS-CURRENCY", "date of last hazard-class review per dam", "US NID", "NID or state field with review dates, extracted",
   VOID, ["dam hazard reclassification downstream development", "hazard creep dams"], ["dam_safety"], "NID consequence-based class",
   ["UK Reservoirs Act periodic inspection regime", "Japan ため池 hazard map program"]),
 G("SCR-03-IMPOUNDMENT-STORAGE-LOSS", "storage loss per impoundment (last bathymetry date; area trend at comparable pool)",
   "US impoundments; Landsat 1984–", "per-impoundment series with both starting points", VOID,
   ["reservoir sedimentation remote sensing storage loss", "bathymetric survey date reservoirs"], ["reservoir_sediment"],
   "Global Surface Water dataset", ["India/China national reservoir sedimentation surveys", "Spain CEDEX embalse surveys"],
   routes=["LOOKUP", "REANALYSIS"]),
 G("SCR-04-COMPOUND-DESIGN-CASE", "joint probability of co-occurring hazards for a design case", "any region; cross-domain records",
   FULL + " of a design method using joint probability across ≥2 hazard domains", VOID,
   ["compound event joint probability design", "multi-hazard design standard"], ["cascade_hazard"], "per-variable return periods",
   ["coastal compound flooding (surge + rain) copula studies", "China 复合灾害 joint probability"]),
 G("SCR-05-CASCADING-PROCESS-CHAIN-CLASSIFICATION", "classification + chained model for multi-phase process chains (ice-rock avalanche → debris flow → flood)",
   "mountain hazards, any country", "a classification scheme or coupled model run treating the chain as one object", VOID,
   ["process chain classification hazard cascade model", "ice-rock avalanche debris flow chain"], ["cascade_hazard"],
   "Lhende Khola 2026 worked case", ["Chinese 灾害链 (hazard-chain) theory literature", "Chamoli 2021 chain studies"]),
 G("CAP-01-STAGING-AS-PRODUCTION", "a stated requirement that a staging ring be a production ring (fabrication capacity at the perimeter)",
   "regional disaster plans, any country", "a plan or doctrine document stating it", VOID,
   ["emergency production capacity reserve", "disaster staging fabrication capability"], ["emergency_capacity"],
   "MITRE framework; Colorado method", ["China 应急产能储备 policy", "Russia mobilization capacity reserve", "Japan BCP manufacturing agreements"],
   step="far"),
 G("CAP-02-CAPABILITY-ON-RAMP", "an entry path for capable non-federal-contractor firms during an emergency",
   "US federal; donors elsewhere", "a program or rule creating the path", VOID,
   ["disaster response registry small business entry", "pre-event agreements private firms disaster"], ["emergency_capacity"],
   "FEMA advance contracts; Disaster Response Registry", ["Japan 災害時応援協定 (municipal pre-agreements with local firms)"]),
 G("CAP-03-GRADUATED-FABRICATION-RESPONSE", "graduated-capability doctrine applied to fabrication", "emergency response doctrine",
   "a doctrine text applying it", VOID, ["graduated response fabrication disaster", "nearest capable responder doctrine fabrication"],
   ["emergency_capacity"], "medical first-response doctrine", ["maker-space response studies (COVID PPE)"], step="far"),
 G("CAP-04-RESPONDER-SCENARIO-MISMATCH", "responder briefing materials stating that the event differs in kind (ground failure)",
   NMSZ, "a briefing/training doc for registered responders", VOID, ["NMSZ responder training ground failure", "mutual aid scenario mismatch"],
   ["emergency_logistics"], "US&R configuration", ["Japan 受援計画 (receiving-aid plans) by hazard type"]),
 G("CAP-05-CROSS-DISCIPLINE-RESCUE-ROSTER", "shared roster / cross-credentialing across mine, cave, ARFF, US&R",
   "US", "a roster or credential crosswalk", VOID, ["mine rescue urban search and rescue integration", "cave rescue FEMA credentialing"],
   ["rescue_roster"], "each discipline's own credentialing", ["Russia МЧС integrated mine rescue", "France Spéléo Secours under civil protection"]),
 G("CAP-06-STOCKPILE-FACILITY-SURVIVABILITY", "seismic survivability of federal stockpile facilities incl. racking",
   "US federal stockpiles", "an audit or assessment applying FEMA 460 or equivalent at a stockpile site", VOID,
   ["strategic stockpile warehouse seismic racking", "FEMA 460 application"], ["storage_rack"], "FEMA 460 guidance",
   ["Japan warehouse rack collapse surveys 2011/2016", "Italy 2012 Emilia warehouse racking failures"]),
 G("CAP-07-GRID-COUPLING", "modelled propagation of central-US transformer loss to the wider grid", NMSZ,
   FULL + " of a grid model run for this event", VOID, ["large power transformer earthquake grid cascade", "NMSZ grid interdependency"],
   ["grid_seismic"], "LPT lead times", ["Japan 2011 grid frequency-split experience", "Chile 2010 grid collapse"]),
 G("CAP-08-DEBRIS-BURIAL-DENOMINATOR", "count of disaster-debris burial sites: recorded / unrecorded / unknown",
   "US; states with and without deed recording", "a per-state count from FEMA PA files + deed records", VOID,
   ["disaster debris burial deed recording", "FEMA public assistance debris disposal sites"], ["debris_disposal"],
   "TCEQ deed rule", ["Japan 2011 災害廃棄物 processing records (central registry)"]),
 G("TRA-01-MUTUAL-ALTERNATE", "a plan that treats simultaneous loss of all surface modes", "regional continuity plans",
   "a plan or study with the joint-loss case", VOID, ["simultaneous multimodal transport failure earthquake", "continuity plan all modes lost"],
   ["transport_seismic"], "per-mode plans", ["Japan 代替輸送 planning after 2011", "Kobe 1995 transport recovery"]),
 G("TRA-02-RAIL-APPROACH-EMBANKMENT", "fragility of rail approach embankments and ballast in the region", NMSZ,
   FULL + " with fragility curves or inventory", VOID, ["railway embankment seismic fragility", "ballast liquefaction"],
   ["transport_seismic", "liquefaction"], "West Coast/academic work", ["Japan railway embankment seismic design (鉄道構造物等設計標準)", "Italy rilevati studies"]),
 G("TRA-03-RIVER-CHANNEL-GEOMETRY", "post-earthquake navigable channel survey time and method", "Mississippi; any large river",
   "a study of channel loss/restoration after a quake", VOID, ["navigation channel earthquake river bed deformation", "hydrographic resurvey after earthquake"],
   ["transport_seismic"], "1811-12 accounts", ["China post-Wenchuan river channel studies", "Japan river channel deformation surveys"]),
 G("TRA-04-RUNWAY-AND-NODE", "runway + fuel/handling node survivability on alluvium", "regional airfields", FULL, VOID,
   ["airport runway liquefaction differential settlement", "airfield fuel farm earthquake"], ["transport_seismic"],
   "air-as-backup assumption", ["Sendai airport 2011 recovery", "Japan airport liquefaction countermeasures"]),
 G("TRA-05-STAGING-RING-LOCATION", "located perimeter staging terminals outside the affected area", NMSZ,
   "a plan or study naming sites with perimeter distance", VOID, ["staging area siting perimeter earthquake", "intermodal terminal disaster staging"],
   ["emergency_logistics"], "market-sited terminals", ["Japan 広域防災拠点 (bases deliberately sited)", "China 应急物资储备库 选址 studies"]),
 G("SUB-01-FILL-INVENTORY", "mapped extent of historic anthropogenic fill", "central US cities", "a mapped fill layer for any central-US city",
   VOID, ["historic artificial fill mapping Sanborn", "made ground mapping liquefaction"], ["fill_mapping"],
   "SF Bay / Puget Sound fill maps", ["Japan 大規模盛土造成地マップ (nationwide published)", "UK BGS artificial ground mapping"], step="near"),
 G("SUB-02-DEPOSITION-DEPTH", "post-1800 deposition depth translated into the geotechnical permitting layer",
   "Mississippi valley", "a permitting-usable layer derived from core records", VOID,
   ["post-settlement alluvium thickness Mississippi", "cesium lead dating floodplain deposition"], ["fill_mapping"],
   "academic cores", ["China Yellow River floodplain deposition mapping"]),
 G("SUB-03-PAVEMENT-AS-CRUST", "pavement as a non-liquefiable crust: effect on surface manifestation and pressure",
   "any; urban liquefaction", FULL, "study showing pavement doesn't change pore pressure path", ["pavement liquefaction crust effect", "impervious surface excess pore pressure"],
   ["liquefaction"], "natural clay crust literature", ["Christchurch 2011 road liquefaction studies", "Japan 2011 Urayasu pavement observations"]),
 G("SUB-04-CAPPING-PRESSURE-REDIRECT", "retained pore pressure under capping and its carry-over into later shocks",
   "any", FULL, VOID, ["capping liquefaction vent restriction pore pressure", "re-liquefaction aftershocks"],
   ["liquefaction", "seismic_sequence"], "venting behaviour", ["Christchurch repeated liquefaction", "Japan 再液状化 studies"]),
 G("SUB-05-AQUIFER-BREACH-COUPLING", "overlap of aquitard breaches with liquefaction susceptibility; contamination pathway",
   "Memphis aquifer", "an overlay map or study", VOID, ["Memphis aquifer breach liquefaction", "earthquake groundwater contamination aquitard"],
   ["aquifer_quake"], "imaged breaches", ["Kumamoto 2016 groundwater changes", "Italy 2016 spring changes"]),
 G("SUB-06-VOID-LOCATION", "a collected record of void locations held by caving organizations, available to responders",
   "Missouri, Kentucky karst", "a dataset or MOU making it available", VOID, ["cave survey database emergency response", "karst void inventory state"],
   ["karst"], "distributed caver knowledge", ["Italy catasto grotte (regional cave registries)", "France BRGM cavités database"]),
 # register gaps (two versions each, both kept; closure_condition quoted from each)
 G("GR-0001", "rate of assent under pressure, separate from closure", "mediated settlements, any jurisdiction",
   "table/dataset with pressure column beside closure column (both versions' closure conditions apply)", VOID,
   ["mediation coercion rate settlement", "consent under pressure mediation measurement"], ["mediation"], "closure-rate reporting",
   ["German Mediationsgesetz voluntariness research", "China 人民调解 自愿原则 studies"]),
 G("GR-0002", "the two analgesia floors (vet vs human) placed in one table with the separation declared",
   "procedure guidance, both domains", "a document placing both floors", VOID, ["veterinary human analgesia guideline comparison", "One Health pain management standards"],
   ["analgesia"], "separate guidance literatures", ["WSAVA global pain guidelines", "European vet guidelines (de/fr)"]),
 G("GR-0003", "frame-holding scored by its own item in mediator certification", "certification syllabi", "a syllabus/assessment form with the item",
   VOID, ["mediator competency assessment rubric", "mediator certification beyond hours"], ["mediation"], "hour-based certification",
   ["German ZMediatAusbV", "Japan 調停人 研修"]),
 G("GR-0004", "spay/neuter analgesia floor and cervical-procedure analgesia coding on one page", "both coding systems",
   "a publication with both columns filled", VOID, ["spay analgesia guideline cervical procedure analgesia comparison"],
   ["analgesia"], "separate coding tables", ["IUD-insertion pain literature (de, fr, es)"]),
 G("GR-0005", "per-turn interlocutor-model resolution and update rate in LLMs", "benchmarks, any language",
   "a benchmark reporting both measures per model", VOID, ["LLM dynamic user modeling benchmark per turn", "theory of mind multi-turn belief tracking"],
   ["llm_interlocutor"], "static task benchmarks", ["Chinese and Korean multi-turn ToM benchmarks"]),
 G("GR-0006", "released positions logged against the friction point they answered", "negotiation datasets",
   "a dataset/coding scheme with that field", VOID, ["negotiation concession timing coding scheme", "unilateral concession good faith dataset"],
   ["mediation"], "offer-sequence datasets", ["Japanese 譲歩 negotiation research"]),
 G("GR-0007", "serving-version and stability declaration for results from hosted models", "reporting standards",
   "a checklist/standard with the field", VOID, ["LLM reporting checklist model version", "API model drift reproducibility"],
   ["hosted_model"], "model-name + date reporting", ["TRIPOD-LLM", "CONSORT-AI style extensions"]),
]

NF = {  # study-aperture no_fit_log: vocabulary gaps, not world gaps
 "default": dict(measurand="an existing evidence vocabulary that has a value for this observed structure",
                 scope="evidence-grading and provenance vocabularies (GRADE, ECO, PROV-O, Cochrane RoB, OCEBM)",
                 counts="a vocabulary definition matching the observed structure, quoted", routes=["STUDY", "INFERENCE"],
                 sets=["evidence_vocab"]),
 "NF6": dict(measurand="full text of the paper behind the press figure", scope="Miyoshi et al. 2026", counts=FULL, routes=["LOOKUP"], sets=[]),
 "NF7": dict(measurand="full text of the paper behind the press figure", scope="Mishra et al. 2026", counts=FULL, routes=["LOOKUP"], sets=[]),
}

HYP_SETS = {"CFA": ["llm_calibration"], "HVD": ["causal_latent"], "CSS": ["comp_mechanics"], "RVC": ["requisite_variety"]}

def native_langs(sets):
    langs = []
    for s in sets:
        for k in TS.get(s, {}):
            if k != "en" and k not in langs: langs.append(k)
    return langs

def build(rows):
    by_key = collections.defaultdict(list)
    for r in rows:
        if r["tier"] != "A": continue
        nf = r.get("native_fields") or {}
        if r["source_format"] == "gap_id_block": k = nf.get("GAP_ID")
        elif r["source_format"] == "jsonl_register": k = nf.get("id")
        elif r["source_format"] == "no_fit_log": k = nf.get("id")
        elif r["source_format"] == "hypothesis_engine_registry": k = nf.get("id")
        else: k = None
        by_key[(r["source_format"], k)].append(r)
    gmap = {g["key"]: g for g in GAPS}
    out = []
    for (fmt, k), rs in sorted(by_key.items(), key=lambda x: str(x[0])):
        r0 = rs[0]; nf = r0.get("native_fields") or {}
        rec = {"fill_key": k, "applies_to": [r["id"] for r in rs], "copies": len(rs),
               "repos": sorted({r["repo"] for r in rs}), "drafted": DRAFTED}
        if fmt in ("gap_id_block", "jsonl_register"):
            g = gmap[k]
            state = (nf.get("STATE") or "").split("/")[0].strip()
            routes = g["routes_override"] or ROUTE_BY_STATE.get(state, ["STUDY"])
            if "INFERENCE" not in routes: routes = routes + ["INFERENCE"]
            src = sorted({x.get("fill_condition") for x in rs if x.get("fill_condition")})
            rec.update({"measurand": g["measurand"], "scope": g["scope"], "counts_as_fill": g["counts_as_fill"],
                        "source_fill_conditions": src or VOID, "negative_fill": g["negative_fill"],
                        "routes": routes, "queries_en": g["queries_en"], "term_sets": g["term_sets"],
                        "languages": native_langs(g["term_sets"]), "inference": g["inference"],
                        "native_state": nf.get("STATE") or VOID,
                        "variants": len({x["statement"] for x in rs}) if len({x["statement"] for x in rs}) > 1 else VOID})
        elif fmt == "no_fit_log":
            d = dict(NF["default"]); d.update(NF.get(k, {}))
            rec.update({"measurand": d["measurand"], "scope": d["scope"], "counts_as_fill": d["counts"],
                        "source_fill_conditions": VOID, "negative_fill": "no vocabulary carries it → evidence for adding a value (A3, owner decision)",
                        "routes": d["routes"], "queries_en": [str(nf.get("observed_structure"))[:160]],
                        "term_sets": d["sets"], "languages": [], "native_state": nf.get("state"),
                        "inference": {"anchor_near": "the near-fit values listed in the log entry", "donors": d["sets"] and ["other evidence vocabularies"] or VOID,
                                      "step_count": "near", "independence_check": VOID},
                        "note": "vocabulary gap inside study-aperture; filling it is an owner decision (ADDENDUM A3), search only supplies prior art"})
        else:  # hypothesis engine
            prefix = (k or "")[:3]
            sets = HYP_SETS.get(prefix, [])
            kind = nf.get("kind")
            rec.update({"measurand": "whether the claim holds under its own stated conditions, and the condition that separates corroborating from contradicting sources",
                        "scope": f"[{nf.get('topic')}] {nf.get('label')}",
                        "counts_as_fill": "per curly-octo RESEARCH_GAPS.md protocol for this id: expected deliverable + falsifier as written there",
                        "source_fill_conditions": ["curly-octo-happiness/hypotheses/RESEARCH_GAPS.md entry " + k],
                        "negative_fill": "replication under stated conditions fails (refuted as stated) — per Protocol R falsifier",
                        "routes": ["STUDY", "INFERENCE"], "queries_en": [nf.get("label"), (nf.get("label") or "") + " replication"],
                        "term_sets": sets, "languages": native_langs(sets), "native_state": f"{kind}; standing={nf.get('standing')}",
                        "inference": {"anchor_near": "the source and its cross-read sources (findings_log.jsonl)", "donors": VOID,
                                      "step_count": VOID, "independence_check": "cross-read sources sharing authors or datasets are not independent"},
                        "note": "the hypothesis engine already re-reads literature (last_seen in native fields); this record adds languages and routes only"})
        rec["venues"] = {l: VENUES[l] for l in rec.get("languages", []) if l in VENUES}
        rec["venues"]["any"] = VENUES["any"]
        rec["native_terms"] = {s: TS[s] for s in rec.get("term_sets", []) if s in TS}
        rec["native_terms_status"] = "VERIFY_NATIVE" if rec.get("languages") else VOID
        rec["outcome_rules"] = {"STUDY/REANALYSIS/LOOKUP/WATCH/ASSEMBLY hit": "CANDIDATE → audit → FILLED | PARTIAL | reject",
                                "INFERENCE hit": "INFERRED (PROPOSED) → generates a STUDY query; never FILLED",
                                "no anchor": "UNRESOLVED (pathfinder: log first anchors)",
                                "non-English hit": "log translation step + losses (study-aperture ADDENDUM A2)"}
        out.append(rec)
    return out

if __name__ == "__main__":
    rows = [json.loads(l) for l in open(sys.argv[1], encoding="utf-8")]
    recs = build(rows)
    with open(sys.argv[2], "w", encoding="utf-8") as f:
        for r in recs: f.write(json.dumps(r, ensure_ascii=False) + "\n")
    covered = sum(len(r["applies_to"]) for r in recs)
    print(json.dumps({"fill_records": len(recs), "rows_covered": covered,
                      "by_route": collections.Counter(x for r in recs for x in r["routes"]),
                      "languages": collections.Counter(l for r in recs for l in r["languages"])}, ensure_ascii=False))
