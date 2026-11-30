"""Reference demo: a small eligibility review helper.

Every sample identifier, plan status, and value in this file is invented.
The demo models one idea behind leanx: eligibility review is run as a
guided worklist, where each item ends in a clear state, covered, waiting,
or flagged for a person to look at. Records stay in the pharmacy approved
system of record. This demo only tracks invented item identifiers in
memory.
It is not the leanx product and it calls no network.
"""


class EligibilityQueue:
    def __init__(self):
        self.items = []
        self.results = {}
        self.rejected = []

    def add_items(self, items):
        for item in items:
            item_id = item.get("id", "")
            if not item_id or not str(item_id).strip():
                self.rejected.append("missing identifier")
                continue
            if item_id in self.results or any(
                existing["id"] == item_id for existing in self.items
            ):
                self.rejected.append("duplicate item")
                continue
            self.items.append(item)

    def review_all(self):
        for item in self.items:
            item_id = item["id"]
            status = item.get("plan_status")
            covered_service = item.get("service_covered")
            if status == "unknown" or covered_service is None:
                outcome = "waiting"
            elif status != "active":
                outcome = "flagged"
            elif covered_service:
                outcome = "covered"
            else:
                outcome = "flagged"
            self.results[item_id] = outcome
        return self.results

    def count(self, outcome):
        return sum(1 for value in self.results.values() if value == outcome)


SAMPLE_ITEMS = [
    {"id": "E001", "plan_status": "active", "service_covered": True},
    {"id": "E002", "plan_status": "active", "service_covered": True},
    {"id": "E003", "plan_status": "active", "service_covered": False},
    {"id": "E004", "plan_status": "inactive", "service_covered": True},
    {"id": "E005", "plan_status": "unknown", "service_covered": None},
    {"id": "E006", "plan_status": "active", "service_covered": None},
    {"id": "E002", "plan_status": "active", "service_covered": True},
    {"id": "", "plan_status": "active", "service_covered": True},
]


def main():
    received = len(SAMPLE_ITEMS)
    queue = EligibilityQueue()
    queue.add_items(SAMPLE_ITEMS)
    accepted = len(queue.items)
    results = queue.review_all()

    reasons = []
    for reason in queue.rejected:
        if reason not in reasons:
            reasons.append(reason)

    print("Items received: %d" % received)
    print("Items accepted: %d" % accepted)
    print("Covered: %d" % queue.count("covered"))
    print("Waiting: %d" % queue.count("waiting"))
    print("Flagged: %d" % queue.count("flagged"))
    print("Rejection reasons: %s" % ", ".join(reasons))
    for item_id in sorted(results):
        print("%s: %s" % (item_id, results[item_id]))

    assert received == 8
    assert accepted == 6
    assert queue.count("covered") == 2
    assert queue.count("waiting") == 2
    assert queue.count("flagged") == 2
    assert results["E001"] == "covered"
    assert results["E003"] == "flagged"
    assert results["E004"] == "flagged"
    assert results["E005"] == "waiting"
    assert results["E006"] == "waiting"
    assert "duplicate item" in reasons
    assert "missing identifier" in reasons
    print("All checks passed.")


if __name__ == "__main__":
    main()
