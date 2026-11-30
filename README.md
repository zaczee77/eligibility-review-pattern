# Eligibility review pattern

A pattern note and a small runnable reference demo for running eligibility review as a guided worklist where every item ends in a clear state. The pattern is drawn from leanx, an automated agent for pharmacy billing built by Nirmeet Rao and live at leanx-nirmeetrao77.replit.app. In leanx, guided worklists cover routine billing review, rejection follow up, and eligibility review, while prescription and claim records stay in the pharmacy approved system. He builds AI native products across healthcare, payments, and enterprise SaaS.

## The problem

Eligibility questions look simple and go wrong quietly. A plan that looks active may not cover the service in question. A plan status may be unknown at the moment of review. An item with no identifier cannot be checked at all. When those cases are handled in passing, with no named state for each one, work that is actually waiting or flagged gets treated as if it were done.

The fix is to give every reviewed item exactly one outcome and to make that outcome visible. Covered means the plan is active and the service is covered. Waiting means a fact needed for a decision is still unknown. Flagged means a person needs to look, because the plan is not active or the service is not covered. Nothing is left in an unnamed middle state.

## What the pattern requires

1. One queue holds the items to review, and intake rejects a duplicate item and an item with no identifier.
2. Each accepted item is checked on two facts only: whether the plan is active, and whether the service in question is covered.
3. An unknown plan status, or an unknown answer on service coverage, sends the item to waiting rather than to a guessed decision.
4. A plan that is not active sends the item to flagged, even when the service would otherwise be covered.
5. An active plan with a covered service ends as covered, and an active plan with a service that is not covered ends as flagged.
6. The queue reports counts for each outcome, so a reviewer can see at a glance how much work is done, how much is waiting, and how much needs a person.

## What the demo in this repository does

The demo folder contains a small reference demo in plain Python with no external packages and no network calls. It feeds 8 invented items into an eligibility review queue. Six items are accepted, and two are rejected, one as a duplicate item and one for a missing identifier. Of the six accepted items, 2 end as covered, 2 end as waiting, and 2 end as flagged. All of its built in checks pass.

The docs folder holds the pattern note: why every item needs a named outcome, why unknown facts go to waiting instead of a guess, and what the demo does and does not model.

## What this is not

This demo is not the leanx product and it is not a billing system. It tracks invented item identifiers in memory only, and it holds no prescription records, no claim records, and no patient information. No metrics, users, or outcomes are claimed for leanx here, and all sample items and statuses are labelled invented. A real system would add the steps this demo does not model, such as live plan checks, durable storage, and the billing rules of the queue itself. None of those are modeled here.

## Links

1. leanx: https://leanx-nirmeetrao77.replit.app
2. Portfolio: https://nirmeetrao.com
3. GitHub: https://github.com/Zaczee77
4. LinkedIn: https://www.linkedin.com/in/nirmeet-rao
