#!/usr/bin/env python3
"""Checks that check_register refuses what it should and accepts what it should
(each rule shown able to fire). Constructed entries only. CC0."""
import copy
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_register as C  # noqa: E402

n = [0, 0]


def ok(label, cond):
    n[0] += 1
    n[1] += not cond
    print("%s  %s" % ("ok  " if cond else "FAIL", label))


BASE = {"id": "T", "reviewer_ids": "x", "question": "q", "obligation_quote": None,
        "obligation_source": None, "readings": [], "discriminating_fixture": None,
        "expected_per_reading": None, "status": "OPEN", "chosen_reading": None,
        "basis_for_choice": None, "expiry_condition": None, "notes": []}
R2 = [{"id": "A", "text": "a"}, {"id": "B", "text": "b"}]
SETTLED = dict(BASE, status="SETTLED", readings=R2, discriminating_fixture="f",
               expected_per_reading={"A": "x", "B": "y"}, obligation_quote="q",
               obligation_source="WORK_ORDER.md 4", chosen_reading="A",
               basis_for_choice="fixture outcome x observed", expiry_condition="e")


def reg(*es):
    return {"entries": [copy.deepcopy(e) for e in es]}


ok("open with void fields accepted", C.check(reg(BASE)) == [])
ok("dropped field refused", C.check(reg({k: v for k, v in BASE.items() if k != "notes"})) != [])
ok("bad status refused", C.check(reg(dict(BASE, status="DONE"))) != [])
ok("settled complete accepted", C.check(reg(SETTLED)) == [])
ok("settled with void basis refused", C.check(reg(dict(SETTLED, basis_for_choice=None))) != [])
ok("settled by majority refused",
   C.check(reg(dict(SETTLED, basis_for_choice="2 of 3 reviewers majority"))) != [])
ok("non-discriminating fixture refused",
   C.check(reg(dict(SETTLED, expected_per_reading={"A": "x", "B": "x"}))) != [])
ok("missing expected for a reading refused",
   C.check(reg(dict(SETTLED, expected_per_reading={"A": "x"}))) != [])
ok("branched keeps alternatives without a choice",
   C.check(reg(dict(SETTLED, status="BRANCHED", chosen_reading=None, basis_for_choice=None,
                    obligation_quote=None, obligation_source=None, expiry_condition=None))) == [])
ok("duplicate id refused", C.check(reg(BASE, BASE)) != [])
ok("live register passes the gate", C.check(C.load()) == [])

print("checks: %d   failed: %d" % tuple(n))
sys.exit(1 if n[1] else 0)
