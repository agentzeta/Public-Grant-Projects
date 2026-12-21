# DealDrift Bench *

**Pre-fellowship standalone demonstration for the [Halluminate Research Fellowship](https://www.halluminate.ai/research/fellowship) application (Arifa Khan, December 2026).**

> **Note on Project Evolution:** This folder began as an extension of our AI verification work and recent Faultline submission to Subquadratic long context challenge (`ModelCheck-Finance`). After reviewing Halluminate's published **Westworld Finance Diligence Bench** and **DealTrace** (*Extract → Reconcile → Forecast → Market → Recommend* with knockouts and repairs), the proposal evolved to **`DealDrift Bench`**: evaluating **mid-deal amendment tracking, temporal authority, and selective spreadsheet revalidation** across evolving multi-checkpoint Leveraged Finance and M&A deal packages. Formula-delta verification from `ModelCheck-Finance` now anchors the deterministic workbook grader inside `DealDrift Bench`.

---

## What This Seed Repo Demonstrates (and What It Does *Not* Claim)

**Included here (runnable with Python 3 standard library — zero external dependencies):**
- One original, **fictitious synthetic Leveraged Finance deal** (`Northgate Precision Components — Sample LBO`, `sample_deal_checkpoints.json`) spanning three temporal checkpoints (`t0` → `t1` → `t2`).
- A **deterministic, zero-LLM-judge Python verifier** (`verifier.py`) scoring:
  1. **Temporal & Legal Authority** — accepts `executed` governing documents; rejects `superseded` citations and unsigned `draft` amendments.
  2. **Deterministic Financial-Model Reconciliation** — recomputes `Adj. EBITDA`, `Total Leverage (x)`, `Interest Coverage (x)`, and `Covenant Headroom (x)` from scratch and checks both **affected-cell update recall** and **unaffected-cell preservation** (zero regressions).
  3. **No-Op Negative Control** — verifies that a harmless non-material memo triggers *zero* false restatements.
  4. **Fail-Closed Abstention** — flags premature `PROCEED` recommendations when a material side letter remains an unsigned `DRAFT` (requiring `HOLD`).
- A 6-case automated unit test suite (`test_verifier.py`) demonstrating exact failure detection across common frontier-agent errors.

**Honesty & Scope Disclosure:**
- This is a **small, pre-fellowship standalone synthetic seed demo** illustrating the *verification contract* only.
- It makes **no claim** of expert validation, real PE/client deal data, or frontier-model leaderboard results.
- Contains **zero** client MNPI, **zero** live securities advice, and **zero** proprietary/patent-pending runtime IP from unrelated projects (`Faultline`, `QBridge`/`QS1`, `Soulsoothe`).

---

## Positioning Relative to Existing Finance Benchmarks

| Benchmark | Primary Focus | Gap Addressed by `DealDrift Bench` |
|---|---|---|
| **Westworld Finance Diligence Bench** *(Halluminate, 2026)* | End-to-end static PE acquisition diligence (88 tasks) | Frozen data room snapshot; does not test incremental updates after mid-deal amendments |
| **DealTrace** *(Halluminate, FinNLP)* | 5-stage PE deal review + offline *knockout/repair* probes | Turns offline mutation ideas into **live stateful multi-checkpoint episodes** |
| **ATLAS Finance** *(Handshake AI / AA, 2026)* | From-scratch Excel model builds across 13 simulated firm apps | Grades one final artifact once; no draft-vs-executed conflicts or blast-radius preservation |
| **`DealDrift Bench`** *(Proposed Fellowship Project)* | **60 dynamic deals · ~200 checkpoints** with deterministic formula + authority grading + RL reward layer | Tests **temporal authority, surgical workbook deltas, negative controls, and calibrated abstention** |

---
