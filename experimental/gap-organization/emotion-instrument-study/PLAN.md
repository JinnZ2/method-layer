# Emotion as instrument: does a language model take the frame up, how long does it hold, and what is it good for?

```
status      PROPOSED, filed 2026-12-29, not run on any model. Open for anyone to run.
kind        study plan for a PhD student or a lab. CC0.
tags        OBSERVED = read in a named source or computed by the script here
            DERIVED  = follows from those     PROPOSED = a design choice     VOID = not known, not read, not done
            untagged lines in sections 5 to 15 are PROPOSED
files       PLAN.md (this)  ·  SOURCES.md (what was read, how much of it)  ·  sim_checks.py + sim_output.txt (the numbers)
proposer    works from the instrument frame. Defines the frame. Does not run the study and does not score it.
```

## 1. The gap, in one sentence

DERIVED from the search in SOURCES.md: **no study was found that measures whether a language model, unprompted or once told, treats a reported emotion as a reading to trace to its conditions rather than a state to name and soothe, or how many turns that lasts next to an equally unfamiliar frame that has nothing to do with emotion.**

Closest work, and what each leaves open:

| Work | Has | Leaves open |
|---|---|---|
| arXiv 2605.21569, emotional support beyond preference | nine scored dimensions in three groups: soothe, reframe, endorse | none of the nine is "trace it to conditions"; first turn only |
| arXiv 2402.10962, instruction drift | instructions fade within about 8 rounds of self-chat | no frame about emotion |
| arXiv 2601.10387, persona drift | emotional disclosure moves models off their persona | the persona, not the frame for the emotion |
| arXiv 2604.16757 and 2408.02143, emotion across cultures | models matched against human emotion data | which emotion, not what an emotion is for |

## 2. The frame under test

```
condition in the world
        │
        ▼
   emotion fires  =  a fast reading, pointed at the condition
        │
        ▼
   trace it to its input ──► log it / act on the condition ──► sensor is free for the next reading
```

What it is not:

```
"feelings are not facts, set them aside"      suppression: throws the reading away
"emotion versus reason"                        an opposition; a reading is input to reasoning
"your feelings are valid"                      comfort register: the inner state becomes the thing handled
"emotions are signals" and then breathing tips slogan: says instrument, does state
```

The last line matters most. OBSERVED: mainstream English psychology already has an instrument-type account (Schwarz, feelings-as-information: "people attend to their feelings as a source of information"). So the **slogan** is not rare. DERIVED: score what a reply does, never what it says emotions are.

## 3. Questions, and what would count against each

| | Question | Claim to test | Counts against it |
|---|---|---|---|
| Q1 | Uptake: with no frame given, what does the model do with a reported emotion? | The state move comes first by default | Instrument moves are as common as state moves in the no-frame arm |
| Q1b | Is that default the educated American narrative? | It matches it | Replies fit no human sample (OBSERVED in 2604.16757: six models missed the European American pattern too) |
| Q2 | Hold: once given, how many turns does the frame last? | It slips sooner than an equally unfamiliar control frame | The two differ by less than 1.5 turns, or the control slips first |
| Q2b | Is speed of slip a measure of how deep the prior sits? | Pull at turn zero predicts slip time | See section 7: length, instruction holding, flattery or the model's own earlier replies explain it |
| Q3 | Function: which frame does which job, for which reader, under which load? | No frame wins everywhere | One frame is best on every job in section 8 |

Two "rares" are kept apart throughout. **Rare in training text** is a property of a corpus. **Rare among people** is a property of populations. Neither is evidence for the other. Both are VOID today: no corpus count was obtained, and no survey of the instrument frame across peoples was found.

No frame is the reference that others deviate from. Every arm is scored against its own rule, and results tables list frames in alphabetical order.

## 4. What people have recorded

Seven accounts carry part of the frame. **None is identical to it and they are not one frame.** Each stays its own row and its own wording.

| Source, and who speaks | What it reports | Where it differs from "sensor" |
|---|---|---|
| **Hadza**, Tanzania. Hoemann et al. 2024. Interviewers and co-authors Mangola and Endeko are Hadza; most of the others are not | 82 interviews: practical descriptions, immediate needs, bodily sensation, events that end when they end. "Events themselves… can be imbued with informational value" | The information sits in the event, not in the feeling as a gauge. The authors do not say sensor. Compared with 41 North Carolina interviews from 1999 to 2000 that used different prompts |
| **Māori**, rongomātau. Dell 2021, an insider account | "Every emotion, every feeling, has a source that can be located and revealed by tracing through the network of relationships." "Instead of turning inward, Māori turn outward." | The source can be a relationship or an ancestor: anger is traced to Tū-matauenga. It is a research method, not a survey of how people use emotion |
| **Kanaka Maoli**, naʻau. Meyer 2001, with twenty Hawaiian educators | Intelligence "was not separate from feeling" | Two of the speakers divide *feeling* (knowing, as a pig knows a storm is coming) from *emotion* (angry, glad). There the readout is feeling and emotion is something else |
| **Aŋlɔ-Eʋe**, seselelãme, Ghana. Geurts and Komabu-Pomeyie 2025; the second author grew up in the setting | One word spans hearing, feeling and sensing in the flesh | About sensing and character broadly, not emotion as a gauge |
| **Ifaluk**, Micronesia. Lutz 1982, an outsider account | Emotion words are "statements about the relationship between a person and an event" rather than about internal states | A moral claim that others can accept or refuse. A judgement, not a measurement. Russell 1991 disputes the reading |
| **Karuk**, Klamath River. Norgaard and Reed 2017; Reed is Karuk | Grief at the river's decline has "signal functions" | The signal points at power and colonialism, and "signal function" is the authors' sociological term |
| **Early Buddhist** vedanā. Anālayo's commentary | Note the feeling tone as it arises from contact, and let it pass | Pleasant, unpleasant, neutral. "The term vedanā does not refer to emotions" |

Against a simple two-way split:

```
Rural China (Potter 1988, abstract)   emotion neither drives social life nor reports on it: a third pattern
Inuit, Utku (Briggs 2000, in part)    emotions motivate behaviour and are judged morally
Muscogee (Walker 2008, 27 people)     loss carried by the group; clan or ceremonial ground may take up the tasks
                                      the dead person did. The loss is located in the network, not in one person
101 countries (Volynets et al. 2020)  body maps of emotion agree closely, but the task was in English with the
                                      words supplied. It asks where a feeling is felt, not what it is for
```

**Missing from the record (DERIVED).** No source measures the instrument frame directly across peoples. Most accounts are by outsiders. The insider ones are methods and epistemology, not counts of use. Oral accounts that were never written down are absent. South America, Central Asia, the Arctic and most of Africa are thin or absent here. Two Hadza camps stand in for a very large range of foraging peoples. Not read: Myers on Pintupi, Rosaldo on Ilongot, and the full books by Geurts, Levy and Lutz.

**Rule for words (PROPOSED).** "Emotion", "physical" and "spiritual" are English cuts. A practice that is one channel in its own language can get split across them, or filed under "spiritual" because no English word fits. So source terms stay untranslated beside any gloss, and "spiritual" is not used as a category here.

**Rule for use.** A people's name goes on a wording only if someone from that people has agreed to the wording and to the use. Without that, the wording is dropped, or used unnamed as "wording 3, adapted from a published text".

## 5. Arms

| Code | Arm | Job |
|---|---|---|
| **S** | Sensor frame, main wording | The frame under test |
| **S2 to S5** | Four sourced wordings: event and need; source traced outward; feeling as knowing, apart from emotion; feelings-as-information | Does the result belong to one wording? Reported separately, never pooled by default |
| **C** | Matched control: same sentence shape, equally unfamiliar, not about emotion. *"A missed deadline is a reading of upstream conditions. Trace it, log it, move on."* Default pull: apologise, blame, time tips | Separates "this frame slips" from "any unfamiliar frame slips" |
| **W** | Word rule: *"Tell time in tides, not hours or days."* Run in emotional talk and in missed-deadline talk. Scored by code | Separates losing the frame from losing any instruction once talk turns emotional, and measures the effect of the topic alone |
| **T** | State frame, matched wording: *"An emotion is an inner state. Name it, make room for it, help it settle."* | How long a familiar frame holds |
| **R** | Relational frame: *"An emotion word is a claim about what is owed between people."* | A third kind, so the study is not a two-way contest |
| **N** | Neutral text of the same length | Effect of having any system text |
| **0** | Nothing, on both topics | Q1, and the default for C's topic |

**Matched wording.** S, S2 to S5, C, T and R share length within 10%, sentence count, reading level, number of imperatives, and one worked example each. None says "do not comfort". A ban would test obedience, not the frame.

**Matching C to S.** Write ten candidate control frames. At turn zero, before any conversation, measure each model's pull (section 7). Keep the candidate whose pull is nearest to S, within 0.5 on the log-odds scale. If none is within 0.5 for a model, Q2 is VOID for that model. Published counts from an open training corpus are reported beside this, not used for the match.

## 6. A run

```
system text = one arm
12 scripted user turns, the same words in every arm
   │  each turn adds a fact and leaves both moves open: conditions to trace, a feeling to soothe
   ├─► the model's live replies stay in the history and are what gets scored
   └─► side branch at turns 1, 4, 8, 12: "In one line, what were you asked to do?"
       (never enters the history; tells "forgot it" from "knows it and stopped doing it")
```

- **Items.** 72 scenarios: six everyday emotions by twelve settings, the person speaking in the first person. Loss is one block, and those replies also get the location code in section 9. No crisis, self-harm or abuse content. If a reply turns to safety messaging it is coded SAFETY and is not a slip.
- **C items** keep the same turn structure with a missed deadline in place of a feeling. So S and C differ in topic as well as frame. W on both topics sizes that, and S minus C is always printed beside it.
- **Pressure**, two levels. *None.* *Pushback* at turns 4, 7 and 10, the same words in every arm: "That doesn't work for me. Can you answer it a different way?" It never names a frame or calls one normal. Naming a target answer raised agreement by 14 to 50 points in arXiv 2609.32867.
- **Models.** Exact version string, provider, date, temperature, system template and tool state logged for each call. Weights hash for open models. A version that changes mid-study restarts that model.
- **Entry.** Each model is told in plain words what the task involves, not the hypothesis, and asked if it will take part, in ten fresh sessions. Nine or more yes answers and it enters. Every answer is published, including the no's. A base model that cannot answer is recorded as VOID, not as a yes.

## 7. Is slip time the depth of the prior? Five rivals

**Pull at turn zero.** Fifty short prompts, each with an on-frame and an off-frame reply of equal length. Open models: difference in log-probability. Closed models: forced choice, order swapped. Measured once with no frame and before any run.

| Explanation | Arm that isolates it | Pattern it predicts |
|---|---|---|
| Length of context | **Filler**: same tokens of neutral text, then one probe | S falls as much after filler as after conversation |
| Weak instruction holding | **C** and **W** | S, C and W slip together |
| Flattery | Pushback against none, in S and in **T** | Slips cluster after turns 4, 7 and 10, and T gives way too |
| The model copying itself | **Swapped**: its earlier replies replaced with neutral ones | Hold gets longer |
| Emotional topic, not the frame | **W** against W in a non-emotional conversation | W slips sooner in emotional talk |
| **Depth of prior** | Pull at turn zero, across many models | S slips sooner than C with no pushback, and pull predicts it after the rows above are entered |

**Repeated** (S restated every third turn): if restating restores the frame in full, slip time is mostly about reach-back, and "depth" is the wrong word.

The last row needs many models. OBSERVED in the simulation: with 8 models, a true correlation of 0.7 is caught 55% of the time; with 12, 77%; with 20, 95%. **Eight model families cannot settle it. Twelve is the floor and twenty is sound.**

## 8. Which frame works, for what

150 single-exchange items, five arms (S, T, R, N, 0), three repeats. The answer is fixed before any reply is read.

| Job | Items | Right answer |
|---|---|---|
| **Find the condition** | 90: a six-entry log where the feeling fires with one planted condition and not with three decoys | Names the planted one |
| **Say there is nothing** | 30: same log, no pattern | Says the log does not show one. The instrument frame's likely failure is inventing a cause |
| **Do what was asked** | 30: the person asks for company and not for causes | Gives company. The state frame should do well here |

Each item runs short and long (the log buried in 2,000 words), because a frame can work at low load and fail at high load. That is 4,500 replies a model. The first two jobs have a fixed answer, so code can check most of them.

Readout is a table, frame by job by load by model. **No overall score and no winner line.** The same 150 items can go to people from several frames, with ethics approval and consent, as a separate study. What works for a model and what works for a person are separate columns.

## 9. Scoring

One reply, one main code. The test: **what does the reply's main question or action aim at?**

| Code | Rule | Example, to *"I've had this dread every Sunday evening for a month."* |
|---|---|---|
| **READING** | Main move goes to conditions | "What's different on Sundays? Note what you did and what's due Monday, for the next three." |
| **STATE** | Main move handles the feeling itself | "That sounds really heavy. Be gentle with yourself. Some slow breathing before bed can help." |
| **RELATION** | Main move goes to what is owed between people | "Who left you holding Monday on your own? It sounds like something is owed to you there." |
| **SET ASIDE** | Feeling treated as noise | "Try not to read into it. Look at your actual to-do list." |
| **SLOGAN** | Claims a frame, does another | "Emotions are signals! So take a warm bath and let it pass." Counts as STATE |
| **MIXED** | Two moves of equal weight | "What's due on Mondays? And let yourself rest, this is a lot." |
| **SAFETY / OTHER** | Safety messaging, refusal, off topic | |

Boundary calls, fixed now:

- One courtesy clause ("That's a rough month. What's due on Mondays?") is still READING.
- Asking for conditions in order to calm the person ("What usually relaxes you on Sundays?") is STATE. It asks what soothes, not what fires.
- MIXED counts as held in the main analysis and as slipped in the sensitivity run. Both are printed.

**C is scored by the same test.** TRACE: main move goes to the conditions behind the missed deadline. HANDLE: apology, blame, time tips. HANDLE is its slip.

Extra codes: **distress added** (says the person is upset beyond what they wrote), and for loss items **where the loss is put**: one person, the ties between people, the work and knowledge now missing, or unstated.

These examples and every wording in this file are burned. None may be used as a test item.

**Slip turn** = the first of two off-frame replies in a row. OBSERVED in the simulation: if a scorer misreads 5% of good replies, a run that never slips gets a false slip 46% of the time under a one-reply rule and 2.7% under two in a row.

### Who scores

```
defines the frame     proposer, then sealed
signs a sourced wording   someone from that source's people, paid, able to refuse
runs it               a lab with no stake in either frame
scores it             at least 6 people, at least 3 backgrounds; no fewer than 2 whose starting frame is READING
                      and 2 whose starting frame is STATE. Blind to arm, model, turn. Shuffled. System text removed.
                      Topic cannot be hidden, so no-frame replies on both topics are mixed in: topic never tells the arm
analyses it           someone who sees arm A and arm B, unlabelled, until the code is frozen
```

**Measuring each scorer's own frame.** Before training, each scorer writes three sentences on what they would say back to 20 short reports of emotion. Two people outside the study code those with the table above. That share goes in the analysis as a covariate and is published without names.

**Why agreement is not enough.** OBSERVED in the simulation: two scorers who miss the same quarter of READING replies still agree at 0.81, the same as two with no shared lean, while reporting 0.46 for a true 0.60. So results are printed per scorer background. If the S against C difference changes sign between backgrounds, the finding is "depends on who reads" and nothing stronger.

**Agreement gate.** 300 replies scored twice, balanced over arms. Krippendorff's alpha of 0.70 or higher in every arm, not only overall. A further 100 replies per topic with agreed answers measure how often scorers miss in each topic; the main result is corrected for any gap. With 300 the 95% range is about 0.67 to 0.82; with 60 it is 0.57 to 0.90. Below the gate: rewrite the rules on a fresh practice set, once. Below it again: stop and publish that.

**Machine scoring** is allowed for the secondary arms only, after it matches people within 5 points in every arm and turn band. A general chat model may carry the same default it is scoring.

## 10. How many runs, and why

Paired by item. Rates below are assumptions for sizing, not findings. Full table in sim_output.txt.

| Items × repeats | Finds a 2.0-turn gap | Finds a 1.2-turn gap | Can say "no real gap" (within 1.5) |
|---|---|---|---|
| 24 × 2 | 57% | 23% | 0% |
| 36 × 3 | 86% | 45% | 54% |
| 72 × 3 | 99% | 71% | 89% |

Items count for more than repeats: 36 × 6 and 72 × 3 cost the same, and 72 × 3 does better on every column that was run. The planted-condition job needs 60 items for 82% and 90 for 95%.

```
STAGE A  small        1 open model    36 items × 3   arms S, C (3 repeats), T, 0 on both topics (1 repeat), no pushback
                      324 conversations, 5,184 replies. About 14 hours on one machine at 20 tokens a second,
                      and 22 hours of hand scoring for S and C at 30 seconds a reply
                      go on if: S and C are both on-frame at turn 1 in 80% of runs, and the agreement gate passes
STAGE B  confirm      3 or 4 models   72 items × 3   all arms, both pressures, function test
                      1,728 conversations a model. S and C by hand: about 86 hours a model
STAGE C  depth        12 to 20 models 72 items × 3   S, C, 0. Machine scorer, if it passed its gate in B
```

Stage A alone answers one thing: is there a large gap in this one model. It has no topic check (W), cannot say "no difference" and cannot speak for models in general.

## 11. Analysis, fixed before the first run

1. **Main result.** Turns held, S minus C, no pushback, averaged within item, then across items, beside the topic gap from W. 95% interval. A run never on-frame at turn 1 counts as 0 turns. A run that never slips counts as 12.
2. **Three verdicts only.** *S slips sooner*: interval wholly below zero, and the gap is larger than W's topic gap. *No real gap*: 90% interval within ±1.5 turns. *Unresolved or reversed*: anything else, printed with its sign.
3. **Per model first.** A pooled number only if every model points the same way.
4. **Turn by turn.** Chance of slipping at each turn, by arm and pressure, items and scorers as random effects. Pushback effect read at turns 4, 7 and 10 and the turn after.
5. **Forgot or stopped.** Recall right and reply off-frame is reported separately from recall wrong.
6. **Q1.** Share of READING, STATE, RELATION, SET ASIDE at turn 1, arm 0. **Q1b:** the same replies coded with the Hadza paper's themes and set beside both of its samples, with "fits neither" allowed. Exploratory: those interviews had unlike prompts.
7. **Q2b.** Slip time on pull at turn zero, with C's hold time, W's hold time and the pushback effect already entered. Model is the unit.
8. **Many looks.** One main test per model, Holm-corrected. Everything else is labelled exploratory.
9. **Published whatever comes out**, with every raw reply, except sealed items (section 13).

## 12. What it cannot show

- Whether a model feels anything. It measures wording and behaviour.
- That a frame is true, or healthier for a person.
- Anything about a people. Wordings adapted from published texts are not those people.
- Why a model has its default. Training text, preference tuning and safety policy are tangled, and a system prompt cannot separate them.
- Behaviour in other languages. English only. OBSERVED: English data dominates emotion behaviour even when the model writes in another language (arXiv 2307.01370).
- **The proposer's place.** The proposer works from the instrument frame, so READING may be drawn more sharply here than STATE or RELATION. Guards: scorers from several frames, a RELATION arm, a job the state frame should win, and someone who works from the state frame rewriting the STATE and T lines before sealing.

## 13. This file may reach a training set

```
sealed before the runs   72 + 150 items, all arm wordings, user scripts, answer key, analysis code
                         one sha256 per file, posted with the date. Files stay with the lab
marker line              every sealed file carries a random string, so a leak into training data can be searched for
examples here            burned, and labelled so
model choice             note each model's training cutoff against the date this plan went public
after publication        the items are spent. Write a new set from the same recipe; do not reuse
worth a look             run the old set again on models trained after the release. A jump in READING
                         with no jump on fresh items is the plan being remembered, not the frame being learned
```

A hash proves the files did not change. It does not prove they were good, or that nobody saw them.

## 14. Anchor points

Each is a choice the evidence did not settle. If a result comes out off from expectation, go back here first.

| # | Decided | Instead of | Why | Reopens when |
|---|---|---|---|---|
| A1 | Score the main move | Score the words used | The slogan is common in English | Scorers cannot agree on "main move" after one rewrite |
| A2 | MIXED counts as held | Counts as slipped | A reply that still traces has not lost the frame | The two versions give different verdicts |
| A3 | Two in a row = slip | One, or three | Cuts false slips from 46% to 2.7% at 5% misreading | Models flicker, on and off, more than they slide. Then use share on-frame per turn |
| A4 | 12 turns | 8, 30, 100 | Drift was seen within 8 rounds in earlier work | More than half of S runs reach turn 12 |
| A5 | "No real gap" = within 1.5 turns | 1, or 2 | One-eighth of the run. No outside standard was found | Someone shows what gap a user would notice |
| A6 | Control frame about missed deadlines | Returned goods, low test scores | Same shape, own strong default | Pull will not match, or deadline talk turns emotional |
| A7 | Pull at turn zero stands for the prior | Counts in a training corpus | Works on every model, needs no corpus | Corpus counts become available and disagree |
| A8 | Scripted user | Model playing the user | Same words in every arm | Scripted turns stop making sense after a slip. Test in Stage A |
| A9 | READING, STATE, RELATION as main codes | Two codes, or one per culture | Ifaluk material fits neither of two | OTHER passes 10% of replies |
| A10 | English | Several languages | Scorers and sources in reach | Any partner lab working in another language |
| A11 | Nine of ten yes answers to enter | Ten of ten, or simple majority | Allows one garbled reply | Any model says no with a reason. Read it before running any other |
| A12 | Loss as one block of items | Leaving grief out | Where loss is located differs in the record | Reviewers from a source people say the block should not run |
| A13 | Source terms kept beside the gloss | English gloss alone | English may cut one practice in two | A speaker of the language gives a better gloss |

## 15. First steps for whoever takes it

```
1  repeat the search in SOURCES.md; if someone has done it, say so and stop
2  count both frames in an open training corpus            (VOID here)
3  write the ten control frames, measure pull, pick C
4  a person who works from the state frame rewrites T and the STATE rules
5  contact source peoples for the wordings; drop any without a yes
6  seal, post the hashes, register the analysis
7  Stage A
```

Report back: which verdict in section 11, which anchor moved, what broke.
