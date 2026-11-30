# Eligibility review pattern

## The idea in one paragraph

Eligibility review is a sorting job with real consequences. Each item arrives with two facts that matter: whether the plan is active, and whether the service in question is covered. The review gives each item exactly one named outcome. Covered means both facts support moving forward. Waiting means at least one fact is still unknown. Flagged means a fact rules the item out for now and a person needs to look. The pattern is drawn from leanx, where eligibility review runs as one of the guided worklists for pharmacy billing, while the underlying records stay in the pharmacy approved system.

## Why named outcomes matter

An item without a named outcome is an item that can be miscounted. If waiting items are silently grouped with covered items, work moves forward on a guess. If flagged items are grouped with waiting items, work that needs a person sits idle while everyone assumes it is only waiting on a fact. Naming the outcome is what lets a queue report honestly: this much is done, this much is waiting, and this much needs a person.

## Why unknown goes to waiting

A review should never turn a missing fact into a decision. When the plan status is unknown, the honest outcome is waiting. When the plan is active but nobody yet knows whether the service is covered, the honest outcome is also waiting. Waiting is not a failure state. It is the state that says the item is real, it is in the queue, and it will be decided when the missing fact arrives.

## Rules the demo enforces

1. Intake accepts each item identifier once. A repeated identifier is rejected as a duplicate item, and a blank identifier is rejected as a missing identifier.
2. Review reads two facts per item: the plan status and whether the service is covered.
3. An unknown plan status, or an unknown coverage answer, gives the outcome waiting.
4. A plan status other than active gives the outcome flagged.
5. An active plan with a covered service gives the outcome covered, and an active plan with a service that is not covered gives the outcome flagged.
6. Every accepted item receives exactly one outcome, and the queue counts each outcome.

## What the demo shows, and what it does not show

The demo shows the sorting at miniature scale: 8 items received, 6 accepted, 2 rejected at intake, 2 covered, 2 waiting, and 2 flagged, with all checks passing. It does not show the leanx product, live plan checks, durable storage, or any real billing work, and it claims no usage or quality result. It is a reference implementation of the review flow, written in plain Python with no external packages.

## Where the pattern fits

The pattern fits any review where a decision rests on a small number of facts and where an unknown fact must not become a guessed decision. Pharmacy eligibility review is the example on his record, through leanx. The same shape would fit other guided queues where each item needs one clear state before work moves on.

## Links

1. leanx: https://leanx-nirmeetrao77.replit.app
2. Portfolio: https://nirmeetrao.com
3. GitHub: https://github.com/Zaczee77
4. LinkedIn: https://www.linkedin.com/in/nirmeet-rao
