"""
rendering_audit.py -- audit what a rendering into a target language kept, dropped, added or changed.
CC0, stdlib only, Python >= 3.8. Target language defaults to English ("en"); set target_lang for
any other, including a same-language step (body -> abstract). Field names that say "english"
(english_terms_for_this_source, ...) mean "target language" and keep their names for schema 1.0.

A term, phrase or passage carried from its original language into English can lose a
distinction the original made (who saw it, whether it is a thing or a happening, which of
several senses), gain one the original did not make, or pass through other languages on
the way. The English then reads as the source. This module records one rendering with its
transmission chain and the features the caller declares for the source and for the English,
and reports each divergence with the rule that found it. It does not translate, it knows no
language, and it never says which rendering is right: alternatives are kept unranked.

Shape
-----
    INPUT  source unit (language, script, text, date) as given
           + English rendering as used, and where it is used
           + transmission chain: one link per hop (from, to, agent, agent kind, date,
             operation: translation | calque | loan | transliteration | gloss | paraphrase |
             convention_substitution | summary | omission | unknown)
           + literal gloss (who made it)                     void until given
           + declared source features   (feature, value, evidence, status, token, coverage)
                                                             coverage present | absent | not_examined
           + declared rendering features (feature, value, evidence, status)
                                                             value None = carries nothing
           + source sense / register audited; who declared the features;
             who mapped the declarer's prose into this record
           + alternatives (rendering, by whom)               unranked
           + counts: source terms -> this English, English terms -> this source
           + not_interpretable (caller's mark; never set by the tool)
      |
      | F1 FEATURES  per declared source feature (coverage present):
      |      no rendering entry at all   -> UNDECLARED (not the same as DROPPED)
      |      rendering value None        -> DROPPED
      |      tokens on both sides, equal -> KEPT
      |      tokens on both sides, differ-> CHANGED
      |      a token missing             -> UNCOMPARED (prose is never compared)
      |    per source feature declared absent / not_examined, rendering carries a value:
      |      coverage absent             -> ADDED (that feature was looked for)
      |      coverage not_examined       -> NOT_CHECKED_IN_SOURCE
      |    per rendering feature with no source entry at all:
      |      source declared complete    -> ADDED
      |      otherwise                   -> NOT_CHECKED_IN_SOURCE
      |    every feature item carries the source and rendering status it was built on
      |    (OBSERVED / DERIVED / PROPOSED / VOID / None); the tool never reassigns a class
      | F2 COUNTS    source terms -> this English > 1   -> MANY_TO_ONE
      |              English terms -> this source > 1   -> ONE_TO_MANY
      | F3 CHAIN     link languages do not join source -> ... -> English -> CHAIN_BROKEN
      |              any hop through a third language                    -> RELAYED_VIA
      |              hop agent kind unknown                              -> AGENT_UNKNOWN
      |              hop operation convention_substitution               -> SUBSTITUTED_AT_HOP
      |              hop operation omission                              -> OMITTED_AT_HOP
      |              hop operation unknown                               -> void slot chain[k].operation
      | F4 WITNESS   distinct renderers (by id, else name) == 1               -> SINGLE_RENDERER
      |              several, some counted by name only                    -> WITNESS_BY_NAME
      |              one named declarer of the features                     -> SINGLE_DECLARER
      |              prose mapped into fields by someone other than declarer -> MAPPED_BY_OTHER
      |              origins: always 1 (one source unit); renderings are transmission links
      | F5 COVERAGE  gloss, source date, rendering location, features: each VOID if absent
      v
    OUTPUT Audit record: findings (each with its rule and input classes), void slots,
           counts: divergent, compared (determined), not compared; to_dict / from_dict
           "divergent: 0" with "compared: 0" means nothing was compared, not that nothing changed

Refusals that are deliberate
----------------------------
    a translation or a "correct" rendering    -> none; the tool produces no language text
    built-in knowledge of any language        -> none; every feature is declared by the
                                                 caller with evidence and status
    ranking alternatives                      -> none; kept in input order, unranked
    UNDECLARED read as DROPPED                -> never; a missing entry is not a null value
    a relay counted as an independent origin  -> never; origins stay 1
    filling not_interpretable                 -> never; only the caller sets it
"""
from __future__ import annotations

import json
import sys
from dataclasses import dataclass, field
from enum import Enum
from typing import Any, Dict, List, Mapping, Optional, Tuple

from branch_set import _check_keys

SCHEMA_VERSION = "1.2"
ACCEPTED_SCHEMAS = frozenset({"1.0", "1.1", "1.2"})  # 1.0 records read unchanged; new fields default
TARGET = "en"  # default target_lang


class Status(str, Enum):
    OBSERVED = "OBSERVED"
    DERIVED = "DERIVED"
    PROPOSED = "PROPOSED"
    VOID = "VOID"  # declared: no information (P2 IF-06: VOID was rejected as a value)


class Coverage(str, Enum):
    """Per-feature source coverage (P2 IF-04: one record-wide flag could not say 'examined, absent'
    for one feature and 'never examined' for another)."""
    PRESENT = "present"
    ABSENT = "absent"
    NOT_EXAMINED = "not_examined"


class AgentKind(str, Enum):
    HUMAN = "human"
    PUBLISHED = "published"
    MACHINE = "machine"
    MODEL = "model"
    UNKNOWN = "unknown"


class LinkOp(str, Enum):
    """What a hop did (Kimi K3 G-T6). Declared by the caller; the tool never infers it."""
    TRANSLATION = "translation"
    CALQUE = "calque"                    # morpheme-by-morpheme copy into the target
    LOAN = "loan"                        # source word carried over
    TRANSLITERATION = "transliteration"  # script change only
    GLOSS = "gloss"                      # literal explanatory rendering
    PARAPHRASE = "paraphrase"
    CONVENTION_SUBSTITUTION = "convention_substitution"  # target's own convention put in place
    SUMMARY = "summary"
    OMISSION = "omission"                # the hop dropped the unit or part of it
    UNKNOWN = "unknown"


class Finding(str, Enum):
    KEPT = "kept"
    DROPPED = "dropped"
    CHANGED = "changed"
    UNDECLARED = "undeclared"
    ADDED = "added"
    MANY_TO_ONE = "many_to_one"
    ONE_TO_MANY = "one_to_many"
    CHAIN_BROKEN = "chain_broken"
    RELAYED_VIA = "relayed_via"
    AGENT_UNKNOWN = "agent_unknown"
    SINGLE_RENDERER = "single_renderer"
    UNCOMPARED = "uncompared"
    NOT_CHECKED_IN_SOURCE = "not_checked_in_source"
    WITNESS_BY_NAME = "witness_by_name"
    SINGLE_DECLARER = "single_declarer"
    MAPPED_BY_OTHER = "mapped_by_other"
    SUBSTITUTED_AT_HOP = "substituted_at_hop"
    OMITTED_AT_HOP = "omitted_at_hop"


DIVERGENT = frozenset({Finding.DROPPED, Finding.CHANGED, Finding.ADDED,
                       Finding.MANY_TO_ONE, Finding.ONE_TO_MANY,
                       Finding.SUBSTITUTED_AT_HOP, Finding.OMITTED_AT_HOP})
COMPARED = frozenset({Finding.KEPT, Finding.CHANGED, Finding.DROPPED, Finding.ADDED})
NOT_COMPARED = frozenset({Finding.UNCOMPARED, Finding.UNDECLARED, Finding.NOT_CHECKED_IN_SOURCE})


def _opt_str(value: Any, name: str) -> Optional[str]:
    if value is None:
        return None
    if not isinstance(value, str):
        raise TypeError(f"{name} must be a string or None")
    return value if value.strip() else None


def _required(value: Any, name: str) -> str:
    v = _opt_str(value, name)
    if v is None:
        raise ValueError(f"{name} is required")
    return v


def _opt_count(value: Any, name: str) -> Optional[int]:
    if value is None:
        return None
    if isinstance(value, bool) or not isinstance(value, int) or value < 1:
        raise ValueError(f"{name} must be a positive integer or None")
    return value


@dataclass(frozen=True)
class Link:
    from_lang: str
    to_lang: str
    agent: Optional[str] = None
    agent_kind: AgentKind = AgentKind.UNKNOWN
    date: Optional[str] = None
    text_out: Optional[str] = None
    agent_id: Optional[str] = None  # canonical identity; names are display strings only
    operation: LinkOp = LinkOp.UNKNOWN

    def __post_init__(self) -> None:
        object.__setattr__(self, "operation", LinkOp(self.operation))
        object.__setattr__(self, "from_lang", _required(self.from_lang, "from_lang"))
        object.__setattr__(self, "to_lang", _required(self.to_lang, "to_lang"))
        object.__setattr__(self, "agent", _opt_str(self.agent, "agent"))
        object.__setattr__(self, "agent_id", _opt_str(self.agent_id, "agent_id"))
        object.__setattr__(self, "agent_kind", AgentKind(self.agent_kind))
        object.__setattr__(self, "date", _opt_str(self.date, "date"))
        object.__setattr__(self, "text_out", _opt_str(self.text_out, "text_out"))

    def to_dict(self) -> Dict[str, Any]:
        return {"from_lang": self.from_lang, "to_lang": self.to_lang, "agent": self.agent,
                "agent_kind": self.agent_kind.value, "date": self.date,
                "text_out": self.text_out, "agent_id": self.agent_id,
                "operation": self.operation.value}

    @classmethod
    def from_dict(cls, d: Mapping[str, Any]) -> "Link":
        keys = ("from_lang", "to_lang", "agent", "agent_kind", "date", "text_out", "agent_id",
                "operation")
        _check_keys(d, keys, "link")
        kw = {k: d.get(k) for k in keys if k in d}
        if kw.get("operation") is None:
            kw.pop("operation", None)
        return cls(**kw)


@dataclass(frozen=True)
class SourceFeature:
    feature: str
    value: Optional[str] = None  # required when coverage is present
    evidence: Optional[str] = None
    status: Optional[Status] = None
    token: Optional[str] = None  # comparable value token; prose in `value` is never compared
    coverage: Coverage = Coverage.PRESENT

    def __post_init__(self) -> None:
        object.__setattr__(self, "feature", _required(self.feature, "feature"))
        object.__setattr__(self, "coverage", Coverage(self.coverage))
        if self.coverage == Coverage.PRESENT:
            object.__setattr__(self, "value", _required(self.value, "source feature value"))
        else:
            object.__setattr__(self, "value", _opt_str(self.value, "source feature value"))
        object.__setattr__(self, "evidence", _opt_str(self.evidence, "evidence"))
        object.__setattr__(self, "token", _opt_str(self.token, "token"))
        if self.status is not None:
            object.__setattr__(self, "status", Status(self.status))
        if self.coverage != Coverage.PRESENT and self.token is not None:
            raise ValueError("a token needs coverage present; absent / not_examined carry no value")

    def to_dict(self) -> Dict[str, Any]:
        return {"feature": self.feature, "value": self.value, "evidence": self.evidence,
                "status": self.status.value if self.status else None, "token": self.token,
                "coverage": self.coverage.value}

    @classmethod
    def from_dict(cls, d: Mapping[str, Any]) -> "SourceFeature":
        _check_keys(d, ("feature", "value", "evidence", "status", "token", "coverage"),
                    "source feature")
        return cls(d.get("feature"), d.get("value"), d.get("evidence"), d.get("status"),
                   d.get("token"), d.get("coverage") or Coverage.PRESENT)


@dataclass(frozen=True)
class RenderingFeature:
    feature: str
    value: Optional[str] = None  # None = the English carries nothing for this feature
    evidence: Optional[str] = None
    status: Optional[Status] = None
    token: Optional[str] = None  # comparable value token; prose in `value` is never compared

    def __post_init__(self) -> None:
        object.__setattr__(self, "feature", _required(self.feature, "feature"))
        object.__setattr__(self, "value", _opt_str(self.value, "rendering feature value"))
        object.__setattr__(self, "evidence", _opt_str(self.evidence, "evidence"))
        object.__setattr__(self, "token", _opt_str(self.token, "token"))
        if self.status is not None:
            object.__setattr__(self, "status", Status(self.status))
        if self.value is None and self.token is not None:
            raise ValueError("a token needs a value; value None means the English carries nothing")

    def to_dict(self) -> Dict[str, Any]:
        return {"feature": self.feature, "value": self.value, "evidence": self.evidence,
                "status": self.status.value if self.status else None, "token": self.token}

    @classmethod
    def from_dict(cls, d: Mapping[str, Any]) -> "RenderingFeature":
        _check_keys(d, ("feature", "value", "evidence", "status", "token"), "rendering feature")
        return cls(d.get("feature"), d.get("value"), d.get("evidence"), d.get("status"),
                   d.get("token"))


@dataclass(frozen=True)
class Alternative:
    rendering: str
    by: Optional[str] = None
    by_id: Optional[str] = None  # canonical identity of `by`

    def __post_init__(self) -> None:
        object.__setattr__(self, "rendering", _required(self.rendering, "alternative"))
        object.__setattr__(self, "by", _opt_str(self.by, "by"))
        object.__setattr__(self, "by_id", _opt_str(self.by_id, "by_id"))

    def to_dict(self) -> Dict[str, Any]:
        return {"rendering": self.rendering, "by": self.by, "by_id": self.by_id}

    @classmethod
    def from_dict(cls, d: Mapping[str, Any]) -> "Alternative":
        _check_keys(d, ("rendering", "by", "by_id"), "alternative")
        return cls(d.get("rendering"), d.get("by"), d.get("by_id"))


@dataclass(frozen=True)
class Input:
    source_lang: str
    source_text: str
    rendering: str
    source_script: Optional[str] = None
    source_date: Optional[str] = None
    rendering_location: Optional[str] = None
    gloss: Optional[str] = None
    gloss_by: Optional[str] = None
    chain: Tuple[Link, ...] = ()
    source_features: Tuple[SourceFeature, ...] = ()
    rendering_features: Tuple[RenderingFeature, ...] = ()
    alternatives: Tuple[Alternative, ...] = ()
    source_terms_to_this_english: Optional[int] = None
    english_terms_for_this_source: Optional[int] = None
    not_interpretable: Optional[str] = None
    source_sense: Optional[str] = None      # which sense / register of the source unit is audited
    declared_by: Optional[str] = None       # who declared the features (may differ from renderers)
    declared_by_kind: AgentKind = AgentKind.UNKNOWN
    schema_mapped_by: Optional[str] = None  # who turned the declarer's prose into this record
    source_features_complete: Optional[bool] = None  # True only if the source side was examined
                                                     # for every feature listed on either side
    target_lang: str = TARGET
    schema_declared: Optional[str] = SCHEMA_VERSION  # what a loaded record carried; None = none

    def __post_init__(self) -> None:
        for n in ("source_lang", "source_text", "rendering", "target_lang"):
            object.__setattr__(self, n, _required(getattr(self, n), n))
        object.__setattr__(self, "declared_by_kind", AgentKind(self.declared_by_kind))
        for n in ("source_script", "source_date", "rendering_location", "gloss", "gloss_by",
                  "not_interpretable", "source_sense", "declared_by", "schema_mapped_by"):
            object.__setattr__(self, n, _opt_str(getattr(self, n), n))
        for n, typ in (("chain", Link), ("source_features", SourceFeature),
                       ("rendering_features", RenderingFeature), ("alternatives", Alternative)):
            vals = tuple(getattr(self, n))
            if not all(isinstance(v, typ) for v in vals):
                raise TypeError(f"{n} must hold {typ.__name__}")
            object.__setattr__(self, n, vals)
        for n in ("source_terms_to_this_english", "english_terms_for_this_source"):
            object.__setattr__(self, n, _opt_count(getattr(self, n), n))
        if self.source_features_complete is not None and not isinstance(
                self.source_features_complete, bool):
            raise TypeError("source_features_complete must be True, False or None")
        names = [f.feature for f in self.source_features]
        if len(names) != len(set(names)):
            raise ValueError("source feature declared twice")
        names = [f.feature for f in self.rendering_features]
        if len(names) != len(set(names)):
            raise ValueError("rendering feature declared twice")

    KEYS = ("schema", "source_lang", "source_text", "rendering", "source_script", "source_date",
            "rendering_location", "gloss", "gloss_by", "chain", "source_features",
            "rendering_features", "alternatives", "source_terms_to_this_english",
            "english_terms_for_this_source", "not_interpretable", "source_sense",
            "declared_by", "declared_by_kind", "schema_mapped_by", "source_features_complete",
            "target_lang")

    def to_dict(self) -> Dict[str, Any]:
        d: Dict[str, Any] = {"schema": SCHEMA_VERSION}
        for k in self.KEYS[1:]:
            v = getattr(self, k)
            if isinstance(v, tuple):
                v = [x.to_dict() for x in v]
            elif isinstance(v, Enum):
                v = v.value
            d[k] = v
        return d

    @classmethod
    def from_dict(cls, d: Mapping[str, Any]) -> "Input":
        _check_keys(d, cls.KEYS, "input")
        schema = d.get("schema")
        if schema is not None and schema not in ACCEPTED_SCHEMAS:
            raise ValueError(f"schema {schema!r} not accepted; accepted: {sorted(ACCEPTED_SCHEMAS)} "
                             "(P2 G6: '9.9' was read silently)")
        return cls(
            source_lang=d.get("source_lang"), source_text=d.get("source_text"),
            rendering=d.get("rendering"), source_script=d.get("source_script"),
            source_date=d.get("source_date"), rendering_location=d.get("rendering_location"),
            gloss=d.get("gloss"), gloss_by=d.get("gloss_by"),
            chain=tuple(Link.from_dict(x) for x in d.get("chain") or ()),
            source_features=tuple(SourceFeature.from_dict(x)
                                  for x in d.get("source_features") or ()),
            rendering_features=tuple(RenderingFeature.from_dict(x)
                                     for x in d.get("rendering_features") or ()),
            alternatives=tuple(Alternative.from_dict(x) for x in d.get("alternatives") or ()),
            source_terms_to_this_english=d.get("source_terms_to_this_english"),
            english_terms_for_this_source=d.get("english_terms_for_this_source"),
            not_interpretable=d.get("not_interpretable"), source_sense=d.get("source_sense"),
            declared_by=d.get("declared_by"),
            declared_by_kind=d.get("declared_by_kind") or AgentKind.UNKNOWN,
            schema_mapped_by=d.get("schema_mapped_by"),
            source_features_complete=d.get("source_features_complete"),
            target_lang=d.get("target_lang") or TARGET, schema_declared=schema)


@dataclass(frozen=True)
class Item:
    finding: Finding
    subject: str
    detail: str
    rule: str
    source_status: Optional[str] = None     # class of the source declaration the item rests on
    rendering_status: Optional[str] = None  # class of the rendering declaration; None = not given

    def to_dict(self) -> Dict[str, Any]:
        return {"finding": self.finding.value, "subject": self.subject,
                "detail": self.detail, "rule": self.rule,
                "source_status": self.source_status, "rendering_status": self.rendering_status}


def _st(f: Any) -> Optional[str]:
    return f.status.value if f is not None and f.status is not None else None


@dataclass(frozen=True)
class Audit:
    input: Input
    items: Tuple[Item, ...]
    independent_origins: int
    void_slots: Tuple[str, ...]

    @property
    def divergent(self) -> Tuple[Item, ...]:
        return tuple(i for i in self.items if i.finding in DIVERGENT)

    @property
    def compared(self) -> Tuple[Item, ...]:
        return tuple(i for i in self.items if i.finding in COMPARED)

    @property
    def not_compared(self) -> Tuple[Item, ...]:
        return tuple(i for i in self.items if i.finding in NOT_COMPARED)

    def to_dict(self) -> Dict[str, Any]:
        return {"schema": SCHEMA_VERSION, "input": self.input.to_dict(),
                "items": [i.to_dict() for i in self.items],
                "divergent_count": len(self.divergent),
                "compared_count": len(self.compared),
                "not_compared_count": len(self.not_compared),
                "independent_origins": self.independent_origins,
                "independent_origins_rule": "one source unit; renderings are transmission links",
                "void_slots": list(self.void_slots),
                "not_interpretable": self.input.not_interpretable}


def check_features(inp: Input) -> List[Item]:
    """Values are compared by declared token only. Prose in `value` is for people: two phrasings of
    one value, or one phrasing of two values, cannot be told apart by string comparison (found by
    Kimi K3 on the first Chinese case: false CHANGED and false KEPT, both silent).
    Tokens are compared as exact strings: notation, Unicode form, spacing all count (P2 IF-01).
    A matching token says the caller's two tokens are one string -- not that denominator, unit or
    generating operation match; declare those as features of their own (P2 IF-02)."""
    out: List[Item] = []
    rend = {f.feature: f for f in inp.rendering_features}
    for sf in inp.source_features:
        rf = rend.get(sf.feature)
        cls = dict(source_status=_st(sf), rendering_status=_st(rf))
        if sf.coverage != Coverage.PRESENT:
            if rf is None or rf.value is None:
                continue  # nothing on the rendering side to account for
            if sf.coverage == Coverage.ABSENT:
                out.append(Item(Finding.ADDED, sf.feature, f"rendering={rf.value!r}; source examined, "
                                "feature absent", "F1: source coverage absent; rendering carries it",
                                **cls))
            else:
                out.append(Item(Finding.NOT_CHECKED_IN_SOURCE, sf.feature,
                                f"rendering={rf.value!r}; source not examined for this feature",
                                "F1: source coverage not_examined", **cls))
            continue
        if rf is None:
            out.append(Item(Finding.UNDECLARED, sf.feature, f"source={sf.value!r}; no rendering entry",
                            "F1: source feature declared, rendering entry absent", **cls))
        elif rf.value is None:
            out.append(Item(Finding.DROPPED, sf.feature, f"source={sf.value!r}; rendering carries none",
                            "F1: rendering value declared None", **cls))
        elif sf.token is not None and rf.token is not None:
            if sf.token == rf.token:
                out.append(Item(Finding.KEPT, sf.feature, f"token {sf.token!r}",
                                "F1: tokens equal (exact string)", **cls))
            else:
                out.append(Item(Finding.CHANGED, sf.feature, f"token {sf.token!r} -> {rf.token!r}",
                                "F1: tokens differ (exact string)", **cls))
        else:
            out.append(Item(Finding.UNCOMPARED, sf.feature,
                            f"source={sf.value!r} | rendering={rf.value!r}",
                            "F1: no token on one or both sides; prose is not compared, so kept vs "
                            "changed is undetermined", **cls))
    declared = {f.feature for f in inp.source_features}
    for rf in inp.rendering_features:
        if rf.feature not in declared and rf.value is not None:
            cls = dict(source_status=None, rendering_status=_st(rf))
            if inp.source_features_complete is True:
                out.append(Item(Finding.ADDED, rf.feature, f"rendering={rf.value!r}; not in source",
                                "F1: source side declared complete; rendering feature absent there",
                                **cls))
            else:
                out.append(Item(Finding.NOT_CHECKED_IN_SOURCE, rf.feature,
                                f"rendering={rf.value!r}; no source entry",
                                "F1: source side not declared complete, so absent there is not "
                                "established (set source_features_complete=True, or declare the "
                                "feature with coverage absent, to assert ADDED)", **cls))
    return out


def check_counts(inp: Input) -> List[Item]:
    out: List[Item] = []
    n = inp.source_terms_to_this_english
    if n is not None and n > 1:
        out.append(Item(Finding.MANY_TO_ONE, "counts",
                        f"{n} source terms render as {inp.rendering!r}",
                        "F2: source_terms_to_this_english > 1"))
    m = inp.english_terms_for_this_source
    if m is not None and m > 1:
        out.append(Item(Finding.ONE_TO_MANY, "counts",
                        f"{m} English terms used for {inp.source_text!r}",
                        "F2: english_terms_for_this_source > 1"))
    return out


def check_chain(inp: Input) -> List[Item]:
    out: List[Item] = []
    if not inp.chain:
        return out
    langs = [inp.chain[0].from_lang]
    broken = inp.chain[0].from_lang != inp.source_lang
    for prev, nxt in zip(inp.chain, inp.chain[1:]):
        if prev.to_lang != nxt.from_lang:
            broken = True
    for link in inp.chain:
        langs.append(link.to_lang)
    if inp.chain[-1].to_lang != inp.target_lang:
        broken = True
    if broken:
        out.append(Item(Finding.CHAIN_BROKEN, "chain", " -> ".join(langs),
                        f"F3: links must join {inp.source_lang} -> ... -> {inp.target_lang}"))
    via = [lang for lang in langs[1:-1] if lang not in (inp.source_lang, inp.target_lang)]
    if via:
        out.append(Item(Finding.RELAYED_VIA, "chain", ", ".join(dict.fromkeys(via)),
                        "F3: hop through a third language"))
    for k, link in enumerate(inp.chain):
        if link.agent_kind == AgentKind.UNKNOWN:
            out.append(Item(Finding.AGENT_UNKNOWN, f"link[{k}]",
                            f"{link.from_lang} -> {link.to_lang}", "F3: agent kind unknown"))
        if link.operation == LinkOp.CONVENTION_SUBSTITUTION:
            out.append(Item(Finding.SUBSTITUTED_AT_HOP, f"link[{k}]",
                            f"{link.from_lang} -> {link.to_lang}",
                            "F3: hop declared to put the target's own convention in place"))
        elif link.operation == LinkOp.OMISSION:
            out.append(Item(Finding.OMITTED_AT_HOP, f"link[{k}]",
                            f"{link.from_lang} -> {link.to_lang}", "F3: hop declared to omit"))
    return out


def check_witness(inp: Input) -> List[Item]:
    """Renderers are counted by canonical id where given; a bare name is a display string, and two
    spellings of one agent would count twice (found by Kimi K3: 'Kimi K3' vs 'Kimi K3 (2026-12-03)')."""
    keys = []
    named_only = []
    if inp.chain and (inp.chain[-1].agent_id or inp.chain[-1].agent):
        keys.append(inp.chain[-1].agent_id or inp.chain[-1].agent)
        if not inp.chain[-1].agent_id:
            named_only.append(inp.chain[-1].agent)
    for a in inp.alternatives:
        if a.by_id or a.by:
            keys.append(a.by_id or a.by)
            if not a.by_id:
                named_only.append(a.by)
    distinct = set(keys)
    out: List[Item] = []
    if len(distinct) == 1:
        out.append(Item(Finding.SINGLE_RENDERER, "witness", next(iter(distinct)),
                        "F4: one distinct renderer across chain end and alternatives"))
    elif len(distinct) > 1 and named_only:
        out.append(Item(Finding.WITNESS_BY_NAME, "witness",
                        f"{len(distinct)} distinct keys; {len(named_only)} counted by name only",
                        "F4: renderer count uses name strings where no id is given; aliases of one "
                        "agent would count as several (give agent_id / by_id)"))
    return out


def check_declarer(inp: Input) -> List[Item]:
    out: List[Item] = []
    if inp.declared_by and inp.source_features:
        out.append(Item(Finding.SINGLE_DECLARER, "declarer", inp.declared_by,
                        "F4: every feature in this record declared by one reader; a second reader "
                        "of the source language is needed before the features count as confirmed"))
    if inp.schema_mapped_by and inp.schema_mapped_by != inp.declared_by:
        out.append(Item(Finding.MAPPED_BY_OTHER, "mapping", inp.schema_mapped_by,
                        "F4: the declarer's prose was mapped into fields by someone else "
                        "(a transmission link; compare against the declarer's original)"))
    return out


def void_slots(inp: Input) -> Tuple[str, ...]:
    v = [n for n in ("source_script", "source_date", "rendering_location", "gloss", "gloss_by",
                     "source_sense", "declared_by") if getattr(inp, n) is None]
    if not inp.chain:
        v.append("chain")
    for k, link in enumerate(inp.chain):
        if link.operation == LinkOp.UNKNOWN:
            v.append(f"chain[{k}].operation")
    if not inp.source_features:
        v.append("source_features")
    if not inp.rendering_features:
        v.append("rendering_features")
    for n in ("source_terms_to_this_english", "english_terms_for_this_source"):
        if getattr(inp, n) is None:
            v.append(n)
    if inp.schema_declared is None:
        v.append("schema")
    for k, rf in enumerate(inp.rendering_features):
        if rf.status is None:
            v.append(f"rendering_features[{k}].status")
        if rf.evidence is None:  # P2 E06: listed for the source side only
            v.append(f"rendering_features[{k}].evidence")
    for k, sf in enumerate(inp.source_features):
        if sf.coverage == Coverage.NOT_EXAMINED:
            v.append(f"source_features[{k}].coverage=not_examined")
        if sf.evidence is None:
            v.append(f"source_features[{k}].evidence")
        if sf.status is None:
            v.append(f"source_features[{k}].status")
    return tuple(v)


def audit(inp: Input) -> Audit:
    items = (check_features(inp) + check_counts(inp) + check_chain(inp) + check_witness(inp)
             + check_declarer(inp))
    return Audit(inp, tuple(items), 1, void_slots(inp))


def fixture() -> Input:
    """CONSTRUCTED. Invented language labels and features; no real language is described."""
    return Input(
        source_lang="LANG-X", source_text="(constructed unit)", rendering="(constructed English)",
        rendering_location="constructed fixture",
        chain=(Link("LANG-X", "LANG-Y", "renderer-1", AgentKind.PUBLISHED, "1900"),
               Link("LANG-Y", "en", "renderer-2", AgentKind.MODEL, "2026")),
        source_features=(SourceFeature("feature-a", "value-1", "constructed", Status.PROPOSED,
                                       "v1"),
                         SourceFeature("feature-b", "value-2", "constructed", Status.PROPOSED),
                         SourceFeature("feature-c", "value-3", "constructed", Status.PROPOSED)),
        rendering_features=(RenderingFeature("feature-a", "value-1", token="v1"),
                            RenderingFeature("feature-b", None),
                            RenderingFeature("feature-d", "value-4")),
        alternatives=(Alternative("(constructed alternative)", "renderer-2"),),
        source_terms_to_this_english=3, source_features_complete=True)


def selftest() -> Tuple[int, int]:
    checks = []
    a = audit(fixture())
    got = {(i.finding, i.subject) for i in a.items}
    checks.append(((Finding.KEPT, "feature-a") in got, "kept"))
    checks.append(((Finding.DROPPED, "feature-b") in got, "dropped (declared None)"))
    checks.append(((Finding.UNDECLARED, "feature-c") in got, "undeclared != dropped"))
    checks.append(((Finding.ADDED, "feature-d") in got, "added"))
    checks.append(((Finding.MANY_TO_ONE, "counts") in got, "many to one"))
    checks.append(((Finding.RELAYED_VIA, "chain") in got, "relay"))
    checks.append(((Finding.SINGLE_RENDERER, "witness") in got, "single renderer"))
    checks.append((a.independent_origins == 1, "origins stay 1"))
    checks.append((not any(i.finding == Finding.CHAIN_BROKEN for i in a.items), "chain joins"))
    broken = Input.from_dict({**fixture().to_dict(), "chain": [
        Link("LANG-X", "LANG-Y").to_dict(), Link("LANG-Z", "en").to_dict()]})
    checks.append((any(i.finding == Finding.CHAIN_BROKEN for i in audit(broken).items),
                   "broken chain fires"))
    rt = Input.from_dict(json.loads(json.dumps(fixture().to_dict())))
    checks.append((rt == fixture(), "round trip"))
    split = Input("LANG-X", "u", "e", source_features=(
        SourceFeature("p", coverage=Coverage.ABSENT), SourceFeature("q", coverage="not_examined")),
        rendering_features=(RenderingFeature("p", "1"), RenderingFeature("q", "2")))
    g = {(i.finding, i.subject) for i in audit(split).items}
    checks.append(({(Finding.ADDED, "p"), (Finding.NOT_CHECKED_IN_SOURCE, "q")} <= g,
                   "per-feature coverage: absent -> added, not_examined -> not checked"))
    hop = Input("LANG-X", "u", "e", chain=(
        Link("LANG-X", "LANG-Y", operation=LinkOp.CONVENTION_SUBSTITUTION),
        Link("LANG-Y", "en", operation="omission")))
    g = {(i.finding, i.subject) for i in audit(hop).items}
    checks.append(({(Finding.SUBSTITUTED_AT_HOP, "link[0]"), (Finding.OMITTED_AT_HOP, "link[1]")} <= g,
                   "hop operations reported"))
    try:
        Input.from_dict({**fixture().to_dict(), "schema": "9.9"})
        checks.append((False, "unknown schema refused"))
    except ValueError:
        checks.append((True, "unknown schema refused"))
    for ok, name in checks:
        print(("PASS " if ok else "FAIL ") + name)
    failed = sum(1 for ok, _ in checks if not ok)
    print(f"selftest: {len(checks)} checks, {failed} failed")
    return len(checks), failed


def render(rec: Audit) -> str:
    i = rec.input
    lines = [f"source [{i.source_lang}] {i.source_text!r} -> {i.target_lang} {i.rendering!r}",
             f"divergent: {len(rec.divergent)}   compared: {len(rec.compared)}   "
             f"not compared: {len(rec.not_compared)}   "
             f"independent origins: {rec.independent_origins}"]
    if not rec.compared and rec.not_compared:
        lines.append("  note: nothing was compared; divergent 0 is not evidence that nothing changed")
    for it in rec.items:
        cls = ""
        if it.source_status or it.rendering_status:
            cls = f"   [src {it.source_status or '-'} / ren {it.rendering_status or '-'}]"
        lines.append(f"  {it.finding.value:16s} {it.subject:14s} {it.detail}   ({it.rule}){cls}")
    if i.not_interpretable:
        lines.append(f"not interpretable (caller): {i.not_interpretable}")
    lines.append(f"void slots ({len(rec.void_slots)}): {', '.join(rec.void_slots) or 'none'}")
    return "\n".join(lines)


def main(argv: List[str]) -> int:
    import rendering_audit as M  # one copy of the enums (see de_weld.main)
    if argv[:1] == ["selftest"] or argv[:1] == ["--selftest"]:
        _, failed = M.selftest()
        return 1 if failed else 0
    if argv[:1] == ["fixture"]:
        print(json.dumps(M.fixture().to_dict(), indent=1))
        return 0
    if len(argv) == 2 and argv[0] == "evaluate":
        with open(argv[1], encoding="utf-8") as fh:
            data = json.load(fh)
        items = data if isinstance(data, list) else [data]
        for d in items:
            print(M.render(M.audit(M.Input.from_dict(d))))
            print()
        return 0
    print(__doc__)
    print("usage: python3 rendering_audit.py selftest | fixture | evaluate INPUT.json")
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
