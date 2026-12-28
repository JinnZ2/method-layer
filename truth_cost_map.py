# INSTRUMENT: truth_cost_map
# INPUT: RECORD (hand-authored, one record per run)
# CATCHES: a record that looks clean because telling the truth was penalised when it was written
# RUN-COST: LOW (author-estimate)
# STATUS: PROPOSED
# GATE: UNRUN
# (index header, read by Simulators/instrument-index/build_index.py)

# DESIGN BASIS (requested by repo owner, 2026-12-02, voice/chat):
#   property: map where truth was expensive at the time a record was written,
#             widen the error bars there, and rank where to look first;
#             every field marked OBSERVED / DERIVED / INFERRED / ABSENT;
#             probability weighed on evidence; failure modes stated.
#   attribute style judgments to this requirement,
#   not to the authoring model.
"""Truth-cost map: was telling the truth expensive when this record was written?

QUESTION
========
When the incentive structure at recording time penalised the truth
(religion, culture, era, social acceptability, legal or economic risk,
a family secret), the record takes the label and looks clean.  A clean
looking record gets no error bar.  The error is not random: it points in
the direction of the penalty, so more records do not average it out.

This module does not decide what is true.  It reads a hand-authored record
of one source and returns:

    flags      which failure modes are live for this record
    weighting  WIDEN or NORMAL -- never REMOVE (F7)
    priority   DERIVED from penalty x citation load; a typed value is refused (F10)
    odds       likelihood-ratio product as a RANGE; posterior only if the
               prior has a source (F11); never a point

PIPELINE
========
::

    record (hand-authored)                      <-- NEVER generated here
       |
    1 penalty at recording time, per axis       LOW / MED / HIGH / VOID
    2 bias direction                            UNDER / OVER / RELABEL / OMIT
                                                OPPOSING -> direction VOID (F3)
    3 weighting                                 any HIGH -> WIDEN, else NORMAL
                                                the record is never dropped (F7)
    4 priority (DERIVED)                        HIGH penalty and citation load
                                                >= declared floor -> FIRST
    5 evidence                                  LR range per item, status per item
         shares_bias        -> excluded from product, kept in report (F4)
         residual practice  -> consolidation unchecked: range widened to include 1 (F12)
         same basis         -> grouped; strongest per group, never multiplied (F9)
         LR VOID            -> skipped, counted, never set to 1
    6 odds                                      prior ABSENT -> NO_POSTERIOR (LR only)
                                                prior sourced -> posterior range
                                                vs comfort threshold declared IN the record

EVIDENCE STATUS (one scale, every field)
========================================
::

    OBSERVED   seen in the source directly           needs `source`
    DERIVED    computed from OBSERVED by a rule      needs `source` = the rule
    INFERRED   judgment on thin support              needs thinness 1..3 (* ** ***)
    ABSENT     VOID: no value, no default, never 0   value must be None

FAILURE MODES (how this map lies)
=================================
::

    F1  anachronism         today's penalties projected onto the past
                            -> flagged when a penalty level is INFERRED
    F2  penalty != compliance  some people paid the penalty and told the truth
                            -> standing note; odds are about distortion, not assumed
    F3  opposing penalties  pressures push both ways -> direction VOID
    F4  fake independence   the outside instrument shares the bias
                            (e.g. a reference panel reflects who chose to be tested)
                            -> evidence with shares_bias true is excluded from the product
                            -> shares_bias unknown is flagged, still counted
    F5  recursion           our own era's penalties shape which records get flagged
                            -> standing note
    F6  survivorship        a record exists only where the penalty allowed writing
                            -> standing note; absent records are not in this map
    F7  inverse harm        the flag used to dismiss testimony wholesale
                            -> no REMOVE weighting exists; the record is always returned
    F8  poisoned citation   citation load counted on an already biased literature
                            -> flagged when citation load is not OBSERVED
    F9  double counting     one piece of evidence entered under two names
                            -> grouped by `basis`; strongest per group only
    F10 hand-set priority   -> `priority` key in input raises
    F11 base-rate fill      prior filled from a corpus median, not a source
                            -> a prior with no source raises; use ABSENT
    F12 consolidated tradition
                            a residual practice may be two traditions merged
                            openly (e.g. Friday candles made at home that also
                            serve as morning light) rather than a concealed one
                            surviving under a label.  Both produce the same
                            observation.  Unless consolidation was checked and
                            ruled out, the LR range is widened to include 1.

LIMITS
======
The map sees a penalty only when the era's incentives are known.  When they
are not, the answer is VOID, and that is a finding, not a failure.  The LR
values are inputs: this module does not estimate them and ships no table of
them.  Synthetic fixtures in tests are labelled as such.
"""

from __future__ import annotations

import argparse
import json
import math
import sys
from dataclasses import dataclass, field
from enum import Enum
from typing import Any, Dict, List, Optional, Tuple

SCHEMA = "truth_cost_map/0.1"


class Status(str, Enum):
    OBSERVED = "OBSERVED"
    DERIVED = "DERIVED"
    INFERRED = "INFERRED"
    ABSENT = "ABSENT"


class Level(str, Enum):
    LOW = "LOW"
    MED = "MED"
    HIGH = "HIGH"


class Direction(str, Enum):
    UNDER = "UNDER"
    OVER = "OVER"
    RELABEL = "RELABEL"
    OMIT = "OMIT"
    OPPOSING = "OPPOSING"


class EvidenceKind(str, Enum):
    DOCUMENT_DRIFT = "DOCUMENT_DRIFT"
    RESIDUAL_PRACTICE = "RESIDUAL_PRACTICE"
    PHYSICAL = "PHYSICAL"          # bone, isotope, material flow
    GENETIC = "GENETIC"
    SILENCE = "SILENCE"            # the topic nobody would touch
    TESTIMONY = "TESTIMONY"
    OTHER = "OTHER"


class Weighting(str, Enum):
    WIDEN = "WIDEN"
    NORMAL = "NORMAL"
    # no REMOVE: F7


class Priority(str, Enum):
    FIRST = "FIRST"
    LATER = "LATER"
    UNKNOWN = "UNKNOWN"


class OddsOutcome(str, Enum):
    NO_EVIDENCE = "NO_EVIDENCE"
    NO_POSTERIOR = "NO_POSTERIOR"
    ABOVE_THRESHOLD = "ABOVE_THRESHOLD"
    BELOW_THRESHOLD = "BELOW_THRESHOLD"
    STRADDLES = "STRADDLES"
    NO_THRESHOLD = "NO_THRESHOLD"


STANDING_NOTES = (
    "F2 penalty != compliance: some people paid the penalty and told the truth",
    "F5 recursion: the present era's penalties shape which records get flagged",
    "F6 survivorship: records never written under the penalty are not in this map",
)


class TruthCostError(ValueError):
    pass


def _check_keys(d: Dict[str, Any], allowed: set, where: str) -> None:
    extra = set(d) - allowed
    if extra:
        raise TruthCostError(f"{where}: unknown keys {sorted(extra)}")


# ---------------------------------------------------------------- fields

@dataclass(frozen=True)
class Field:
    """A value carrying its evidence status. ABSENT means VOID, never 0."""

    value: Any = None
    status: Status = Status.ABSENT
    source: Optional[str] = None
    thinness: int = 0

    def __post_init__(self) -> None:
        st = Status(self.status)
        object.__setattr__(self, "status", st)
        if st is Status.ABSENT:
            if self.value is not None:
                raise TruthCostError("ABSENT field carries a value; ABSENT is VOID")
        else:
            if self.value is None:
                raise TruthCostError(f"{st.value} field has no value; use ABSENT")
        if st in (Status.OBSERVED, Status.DERIVED) and not self.source:
            raise TruthCostError(f"{st.value} field needs a source (DERIVED: the rule)")
        if st is Status.INFERRED and self.thinness not in (1, 2, 3):
            raise TruthCostError("INFERRED field needs thinness 1..3")
        if st is not Status.INFERRED and self.thinness:
            raise TruthCostError("thinness applies to INFERRED only")

    @property
    def void(self) -> bool:
        return self.status is Status.ABSENT

    def to_dict(self) -> Dict[str, Any]:
        v = self.value.value if isinstance(self.value, Enum) else self.value
        return {"value": v, "status": self.status.value,
                "source": self.source, "thinness": self.thinness}

    @classmethod
    def from_dict(cls, d: Optional[Dict[str, Any]], cast=None) -> "Field":
        if d is None:
            return cls()
        _check_keys(d, {"value", "status", "source", "thinness"}, "field")
        v = d.get("value")
        if v is not None and cast is not None:
            v = cast(v)
        return cls(value=v, status=d.get("status", "ABSENT"),
                   source=d.get("source"), thinness=int(d.get("thinness", 0)))


VOID = Field()


@dataclass(frozen=True)
class Penalty:
    axis: str              # social / legal / economic / career / safety / religious / ...
    level: Field           # value: Level

    def to_dict(self) -> Dict[str, Any]:
        return {"axis": self.axis, "level": self.level.to_dict()}

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> "Penalty":
        _check_keys(d, {"axis", "level"}, "penalty")
        return cls(axis=str(d["axis"]), level=Field.from_dict(d.get("level"), Level))


@dataclass(frozen=True)
class Evidence:
    eid: str
    kind: EvidenceKind
    description: str
    lr_low: Optional[float]                 # P(e|distorted)/P(e|faithful), lower bound
    lr_high: Optional[float]
    status: Status
    source: Optional[str] = None
    thinness: int = 0
    basis: Optional[str] = None             # same basis -> same group (F9)
    shares_bias: Optional[bool] = None      # True -> excluded (F4); None -> flagged
    consolidation_checked: Optional[bool] = None   # residual practice only (F12)

    def __post_init__(self) -> None:
        object.__setattr__(self, "kind", EvidenceKind(self.kind))
        object.__setattr__(self, "status", Status(self.status))
        if (self.lr_low is None) != (self.lr_high is None):
            raise TruthCostError(f"{self.eid}: give both LR bounds or neither")
        if self.lr_low is not None:
            if not (0 < self.lr_low <= self.lr_high):
                raise TruthCostError(f"{self.eid}: need 0 < lr_low <= lr_high")
            if self.status is Status.ABSENT:
                raise TruthCostError(f"{self.eid}: an LR with status ABSENT")
        if self.status in (Status.OBSERVED, Status.DERIVED) and not self.source:
            raise TruthCostError(f"{self.eid}: {self.status.value} evidence needs a source")
        if self.status is Status.INFERRED and self.thinness not in (1, 2, 3):
            raise TruthCostError(f"{self.eid}: INFERRED evidence needs thinness 1..3")

    @property
    def group(self) -> str:
        return self.basis or self.eid

    def to_dict(self) -> Dict[str, Any]:
        return {"eid": self.eid, "kind": self.kind.value, "description": self.description,
                "lr_low": self.lr_low, "lr_high": self.lr_high, "status": self.status.value,
                "source": self.source, "thinness": self.thinness, "basis": self.basis,
                "shares_bias": self.shares_bias,
                "consolidation_checked": self.consolidation_checked}

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> "Evidence":
        _check_keys(d, {"eid", "kind", "description", "lr_low", "lr_high", "status",
                        "source", "thinness", "basis", "shares_bias",
                        "consolidation_checked"}, "evidence")
        f = lambda k: None if d.get(k) is None else float(d[k])  # noqa: E731
        return cls(eid=str(d["eid"]), kind=d["kind"], description=str(d.get("description", "")),
                   lr_low=f("lr_low"), lr_high=f("lr_high"), status=d.get("status", "ABSENT"),
                   source=d.get("source"), thinness=int(d.get("thinness", 0)),
                   basis=d.get("basis"), shares_bias=d.get("shares_bias"),
                   consolidation_checked=d.get("consolidation_checked"))


@dataclass(frozen=True)
class Record:
    record_id: str
    recorded_at: Field = VOID
    recorder: Field = VOID
    subject: Field = VOID
    penalties: Tuple[Penalty, ...] = ()
    direction: Field = VOID                 # value: Direction
    citation_load: Field = VOID             # value: int
    citation_floor: Optional[int] = None    # declared before the run
    prior_odds_low: Field = VOID            # F11: needs a source or stays ABSENT
    prior_odds_high: Field = VOID
    comfort_threshold: Optional[float] = None   # probability, declared before the run
    evidence: Tuple[Evidence, ...] = ()
    notes: str = ""

    def __post_init__(self) -> None:
        for name in ("prior_odds_low", "prior_odds_high"):
            f = getattr(self, name)
            if not f.void and f.status is Status.INFERRED:
                raise TruthCostError(
                    f"{name}: an INFERRED prior is a base-rate fill (F11); "
                    "give a source or leave it ABSENT")
        lo, hi = self.prior_odds_low, self.prior_odds_high
        if lo.void != hi.void:
            raise TruthCostError("prior: give both bounds or neither")
        if not lo.void and not (0 < float(lo.value) <= float(hi.value)):
            raise TruthCostError("prior: need 0 < low <= high")
        if self.comfort_threshold is not None and not (0 < self.comfort_threshold < 1):
            raise TruthCostError("comfort_threshold must be a probability in (0, 1)")
        ids = [e.eid for e in self.evidence]
        if len(ids) != len(set(ids)):
            raise TruthCostError("duplicate evidence id")

    def to_dict(self) -> Dict[str, Any]:
        return {"schema": SCHEMA, "record_id": self.record_id,
                "recorded_at": self.recorded_at.to_dict(), "recorder": self.recorder.to_dict(),
                "subject": self.subject.to_dict(),
                "penalties": [p.to_dict() for p in self.penalties],
                "direction": self.direction.to_dict(),
                "citation_load": self.citation_load.to_dict(),
                "citation_floor": self.citation_floor,
                "prior_odds_low": self.prior_odds_low.to_dict(),
                "prior_odds_high": self.prior_odds_high.to_dict(),
                "comfort_threshold": self.comfort_threshold,
                "evidence": [e.to_dict() for e in self.evidence], "notes": self.notes}

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> "Record":
        if "priority" in d:
            raise TruthCostError("priority is DERIVED; a hand-set value is refused (F10)")
        _check_keys(d, {"schema", "record_id", "recorded_at", "recorder", "subject",
                        "penalties", "direction", "citation_load", "citation_floor",
                        "prior_odds_low", "prior_odds_high", "comfort_threshold",
                        "evidence", "notes"}, "record")
        num = lambda v: float(v)  # noqa: E731
        return cls(
            record_id=str(d["record_id"]),
            recorded_at=Field.from_dict(d.get("recorded_at")),
            recorder=Field.from_dict(d.get("recorder")),
            subject=Field.from_dict(d.get("subject")),
            penalties=tuple(Penalty.from_dict(p) for p in d.get("penalties", [])),
            direction=Field.from_dict(d.get("direction"), Direction),
            citation_load=Field.from_dict(d.get("citation_load"), int),
            citation_floor=d.get("citation_floor"),
            prior_odds_low=Field.from_dict(d.get("prior_odds_low"), num),
            prior_odds_high=Field.from_dict(d.get("prior_odds_high"), num),
            comfort_threshold=d.get("comfort_threshold"),
            evidence=tuple(Evidence.from_dict(e) for e in d.get("evidence", [])),
            notes=str(d.get("notes", "")))


# ---------------------------------------------------------------- result

@dataclass(frozen=True)
class EvidenceUse:
    eid: str
    group: str
    used: bool
    lr_low: Optional[float]
    lr_high: Optional[float]
    rule: str

    def to_dict(self) -> Dict[str, Any]:
        return dict(self.__dict__)


@dataclass(frozen=True)
class Result:
    record_id: str
    weighting: Weighting
    weighting_rule: str
    direction: Optional[str]
    direction_rule: str
    priority: Priority
    priority_rule: str
    lr_product: Optional[Tuple[float, float]]
    posterior: Optional[Tuple[float, float]]     # probability range
    odds_outcome: OddsOutcome
    odds_rule: str
    evidence_use: Tuple[EvidenceUse, ...]
    flags: Tuple[str, ...]
    void_count: int
    void_fields: Tuple[str, ...]
    standing_notes: Tuple[str, ...] = STANDING_NOTES
    record_returned: bool = True                 # F7: always

    def to_dict(self) -> Dict[str, Any]:
        d = dict(self.__dict__)
        d["weighting"] = self.weighting.value
        d["priority"] = self.priority.value
        d["odds_outcome"] = self.odds_outcome.value
        d["evidence_use"] = [u.to_dict() for u in self.evidence_use]
        d["flags"] = list(self.flags)
        d["void_fields"] = list(self.void_fields)
        d["standing_notes"] = list(self.standing_notes)
        d["schema"] = SCHEMA
        return d


# ---------------------------------------------------------------- evaluation

def _levels(rec: Record) -> List[Level]:
    return [Level(p.level.value) for p in rec.penalties if not p.level.void]


def _weighting(rec: Record) -> Tuple[Weighting, str]:
    lv = _levels(rec)
    if Level.HIGH in lv:
        return Weighting.WIDEN, "a penalty axis is HIGH -> WIDEN error bars"
    if not lv:
        return Weighting.WIDEN, "no penalty level known (all VOID) -> WIDEN; unknown is not low"
    return Weighting.NORMAL, "no penalty axis HIGH -> NORMAL"


def _direction(rec: Record) -> Tuple[Optional[str], str]:
    if rec.direction.void:
        return None, "direction ABSENT -> VOID"
    d = Direction(rec.direction.value)
    if d is Direction.OPPOSING:
        return None, "opposing penalties -> direction VOID (F3)"
    return d.value, f"direction {d.value} ({rec.direction.status.value})"


def _priority(rec: Record) -> Tuple[Priority, str]:
    lv = _levels(rec)
    if not lv or rec.citation_load.void or rec.citation_floor is None:
        return Priority.UNKNOWN, ("penalty, citation load or citation floor VOID -> UNKNOWN")
    high = Level.HIGH in lv
    cited = int(rec.citation_load.value) >= int(rec.citation_floor)
    if high and cited:
        return Priority.FIRST, (f"HIGH penalty and citation load {rec.citation_load.value} "
                                f">= floor {rec.citation_floor} -> FIRST")
    return Priority.LATER, "not (HIGH penalty and citation load >= floor) -> LATER"


def _evidence(rec: Record, flags: List[str]) -> Tuple[List[EvidenceUse], Dict[str, Tuple[float, float]]]:
    uses: List[EvidenceUse] = []
    groups: Dict[str, Tuple[float, float]] = {}
    members: Dict[str, List[str]] = {}
    for e in rec.evidence:
        members.setdefault(e.group, []).append(e.eid)
        if e.lr_low is None:
            uses.append(EvidenceUse(e.eid, e.group, False, None, None,
                                    "LR VOID -> skipped, counted, never set to 1"))
            continue
        if e.shares_bias is True:
            flags.append(f"F4 {e.eid}: shares the bias -> excluded from product")
            uses.append(EvidenceUse(e.eid, e.group, False, e.lr_low, e.lr_high,
                                    "shares_bias -> excluded (F4)"))
            continue
        lo, hi, rule = e.lr_low, e.lr_high, "used as given"
        if e.shares_bias is None:
            flags.append(f"F4 {e.eid}: independence from the penalty not checked")
        if e.kind is EvidenceKind.RESIDUAL_PRACTICE and e.consolidation_checked is not True:
            lo, hi = min(lo, 1.0), max(hi, 1.0)
            rule = "consolidation not ruled out -> range widened to include 1 (F12)"
            flags.append(f"F12 {e.eid}: practice may be two traditions merged, not one concealed")
        if e.group in groups:
            g = groups[e.group]
            groups[e.group] = (max(g[0], lo), max(g[1], hi))
        else:
            groups[e.group] = (lo, hi)
        uses.append(EvidenceUse(e.eid, e.group, True, lo, hi, rule))
    for g, ids in members.items():
        if len(ids) > 1:
            flags.append(f"F9 group {g}: {ids} share a basis -> strongest bound per group, not multiplied")
    return uses, groups


def _odds(rec: Record, groups: Dict[str, Tuple[float, float]]):
    if not groups:
        return None, None, OddsOutcome.NO_EVIDENCE, "no usable evidence"
    lo = math.prod(g[0] for g in groups.values())
    hi = math.prod(g[1] for g in groups.values())
    if rec.prior_odds_low.void:
        return (lo, hi), None, OddsOutcome.NO_POSTERIOR, \
            "prior ABSENT -> likelihood ratios only; absolute probability not computable (F11)"
    plo = lo * float(rec.prior_odds_low.value)
    phi = hi * float(rec.prior_odds_high.value)
    post = (plo / (1 + plo), phi / (1 + phi))
    t = rec.comfort_threshold
    if t is None:
        return (lo, hi), post, OddsOutcome.NO_THRESHOLD, "no comfort threshold declared"
    if post[0] >= t:
        oc = OddsOutcome.ABOVE_THRESHOLD
    elif post[1] < t:
        oc = OddsOutcome.BELOW_THRESHOLD
    else:
        oc = OddsOutcome.STRADDLES
    return (lo, hi), post, oc, f"posterior range vs declared threshold {t}"


def _voids(rec: Record) -> List[str]:
    out = [n for n in ("recorded_at", "recorder", "subject", "direction",
                       "citation_load", "prior_odds_low", "prior_odds_high")
           if getattr(rec, n).void]
    out += [f"penalty:{p.axis}" for p in rec.penalties if p.level.void]
    out += [f"evidence:{e.eid}" for e in rec.evidence if e.lr_low is None]
    if rec.citation_floor is None:
        out.append("citation_floor")
    if rec.comfort_threshold is None:
        out.append("comfort_threshold")
    return out


def evaluate(rec: Record) -> Result:
    flags: List[str] = []
    for p in rec.penalties:
        if p.level.status is Status.INFERRED:
            flags.append(f"F1 penalty:{p.axis} INFERRED -> check it is the era's penalty, not today's")
    if not rec.citation_load.void and rec.citation_load.status is not Status.OBSERVED:
        flags.append("F8 citation load not OBSERVED -> may be counted on a biased literature")
    w, wr = _weighting(rec)
    d, dr = _direction(rec)
    if "F3" in dr:
        flags.append("F3 opposing penalties -> direction VOID")
    pr, prr = _priority(rec)
    uses, groups = _evidence(rec, flags)
    lr, post, oc, orule = _odds(rec, groups)
    voids = _voids(rec)
    return Result(record_id=rec.record_id, weighting=w, weighting_rule=wr,
                  direction=d, direction_rule=dr, priority=pr, priority_rule=prr,
                  lr_product=lr, posterior=post, odds_outcome=oc, odds_rule=orule,
                  evidence_use=tuple(uses), flags=tuple(flags),
                  void_count=len(voids), void_fields=tuple(voids))


# ---------------------------------------------------------------- fixture + selftest

def synthetic_record() -> Record:
    """SYNTHETIC FIXTURE. Not a real person or source. Instrument check only."""
    src = "SYNTHETIC FIXTURE -- not a source"
    return Record(
        record_id="synthetic-census-relabel",
        recorded_at=Field("1900/1910 (synthetic)", Status.OBSERVED, src),
        recorder=Field("enumerator (synthetic)", Status.OBSERVED, src),
        subject=VOID,
        penalties=(Penalty("social", Field(Level.HIGH, Status.INFERRED, thinness=1)),
                   Penalty("legal", VOID)),
        direction=Field(Direction.RELABEL, Status.INFERRED, thinness=2),
        citation_load=Field(12, Status.OBSERVED, src),
        citation_floor=5,
        comfort_threshold=0.8,
        evidence=(
            Evidence("e1", "DOCUMENT_DRIFT", "label field differs between two censuses",
                     3.0, 8.0, Status.OBSERVED, src, shares_bias=False),
            Evidence("e2", "RESIDUAL_PRACTICE", "home-made Friday candles, also morning light",
                     1.5, 4.0, Status.INFERRED, thinness=2, shares_bias=False),
            Evidence("e3", "GENETIC", "population result disagrees with the label",
                     5.0, 20.0, Status.OBSERVED, src),
            Evidence("e4", "TESTIMONY", "family story, same root as e1",
                     2.0, 3.0, Status.INFERRED, thinness=1, basis="e1", shares_bias=False),
            Evidence("e5", "SILENCE", "topic avoided; strength unknown",
                     None, None, Status.INFERRED, thinness=3),
        ))


def selftest() -> int:
    checks = []
    r = evaluate(synthetic_record())
    checks.append(("weighting WIDEN on HIGH", r.weighting is Weighting.WIDEN))
    checks.append(("record always returned (F7)", r.record_returned))
    checks.append(("no prior -> NO_POSTERIOR (F11)", r.odds_outcome is OddsOutcome.NO_POSTERIOR))
    checks.append(("F12 widened e2 to include 1",
                   any(u.eid == "e2" and u.lr_low == 1.0 for u in r.evidence_use)))
    checks.append(("F9 grouped e1+e4", any(f.startswith("F9") for f in r.flags)))
    checks.append(("F4 flagged e3 unchecked", any("F4 e3" in f for f in r.flags)))
    checks.append(("VOID LR skipped", any(u.eid == "e5" and not u.used for u in r.evidence_use)))
    # LR product: group e1/e4 -> (3,8); e2 -> (1,4); e3 -> (5,20)
    checks.append(("LR product range", r.lr_product == (15.0, 640.0)))
    try:
        Record.from_dict({"record_id": "x", "priority": "FIRST"})
        checks.append(("hand-set priority refused (F10)", False))
    except TruthCostError:
        checks.append(("hand-set priority refused (F10)", True))
    try:
        Record("x", prior_odds_low=Field(0.1, Status.INFERRED, thinness=1),
               prior_odds_high=Field(0.2, Status.INFERRED, thinness=1))
        checks.append(("INFERRED prior refused (F11)", False))
    except TruthCostError:
        checks.append(("INFERRED prior refused (F11)", True))
    ok = all(c for _, c in checks)
    for name, c in checks:
        print(("PASS " if c else "FAIL ") + name)
    print(f"{sum(c for _, c in checks)}/{len(checks)} selftest checks")
    return 0 if ok else 1


def main(argv: Optional[List[str]] = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("selftest")
    sub.add_parser("fixture", help="print the synthetic fixture record as JSON")
    ev = sub.add_parser("evaluate")
    ev.add_argument("path")
    a = ap.parse_args(argv)
    if a.cmd == "selftest":
        return selftest()
    if a.cmd == "fixture":
        print(json.dumps(synthetic_record().to_dict(), indent=2))
        return 0
    with open(a.path, encoding="utf-8") as fh:
        rec = Record.from_dict(json.load(fh))
    print(json.dumps(evaluate(rec).to_dict(), indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
