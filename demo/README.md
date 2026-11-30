# Demo: eligibility review flow

A small reference demo of the eligibility review flow behind leanx guided worklists: each item is checked on plan status and service coverage, and each accepted item ends as covered, waiting, or flagged.

## How to run it

From the repository root, or from this folder:

```
python3 demo/eligibility_demo.py
```

Plain Python, no external packages, no network calls.

## What it does

1. It feeds 8 invented items into an eligibility review queue.
2. It accepts 6 items and rejects 2 at intake, one as a duplicate item and one for a missing identifier.
3. It reviews each accepted item on two facts: whether the plan is active, and whether the service in question is covered.
4. It reports 2 items as covered, 2 as waiting, and 2 as flagged, with the outcome for each item printed by identifier.
5. All of its built in checks pass.

## What it printed when it was tested

Items received 8, items accepted 6, covered 2, waiting 2, and flagged 2. Rejection reasons were duplicate item and missing identifier. E001 and E002 were covered, E003 and E004 were flagged, and E005 and E006 were waiting. All checks passed.

## What the sample data is

Every item identifier, plan status, and coverage value in `eligibility_demo.py` is invented sample data written only to exercise the flow. Nothing here is a real prescription, a real claim, a real plan, or real product behaviour. A real system would add live plan checks, durable storage, and the billing rules of the queue itself. None of that is modeled here, and the demo calls no network.

## Files

1. `eligibility_demo.py`: the demo. The queue class, the intake rules, the review rules, the sample items, and the built in assertions.
2. `README.md`: this file.
