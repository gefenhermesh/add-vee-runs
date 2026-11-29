#!/usr/bin/env python3
"""Apply the sponsor's queue edits from the Outreach Board's "Next runs" tab (sponsor, 2026-11-29: "I want this as a tab
in the outreach so I can observe and control next add-vee runs").

The tab writes one db doc, control/queue: {"order": [slug, ...], "release": [slug, ...], "hold": [slug, ...],
"updated_at": ISO, "note": str}. Each tick the manager reads it (ArtifactData get, Outreach Board url) into a file and runs:

  python campaign/queue_control.py /tmp/queue_control.json     # prints what changed, or "queue control: nothing new"

- release: a "proposed" company becomes "queued" (the sponsor's own release, same as replying "release <slug>").
- hold: a "queued" company goes back to "proposed" (an approved_waiting one keeps its Gate approval and moves last).
- order: queue_rank 1..n for queued/approved_waiting companies in that order; any left out keep their order after them.
Idempotent: a doc whose updated_at was already applied changes nothing. Never starts or stops a running audit.
"""
import datetime as dt
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
STATE = os.path.join(HERE, "state.json")
WAITING = ("queued", "approved_waiting")


def apply(state, doc, now):
    qc = state["settings"].setdefault("queue_control", {})
    if not doc or not doc.get("updated_at") or doc["updated_at"] == qc.get("applied_updated_at"):
        return []
    by = {p["slug"]: p for p in state["prospects"]}
    changes = []
    for s in doc.get("release") or []:
        p = by.get(s)
        if p and p.get("status") == "proposed":
            p["status"] = "queued"
            p["released"] = {"by": "sponsor", "words": "released on the Outreach Board (Next runs tab)", "at": now}
            changes.append(f"released {s}")
    for s in doc.get("hold") or []:
        p = by.get(s)
        if p and p.get("status") == "queued":
            p["status"] = "proposed"
            p.pop("queue_rank", None)
            changes.append(f"held {s} (back to proposed)")
        elif p and p.get("status") == "approved_waiting":
            p["queue_rank"] = 900
            changes.append(f"{s} moved last (Gate approval kept)")
    held = set(doc.get("hold") or [])
    order = [s for s in doc.get("order") or [] if s in by and by[s].get("status") in WAITING and s not in held]
    rest = sorted((p for p in state["prospects"] if p.get("status") in WAITING and p["slug"] not in order and p["slug"] not in held),
                  key=lambda p: p.get("queue_rank") or 999)
    before = {p["slug"]: p.get("queue_rank") for p in state["prospects"] if p.get("status") in WAITING}
    for i, s in enumerate(order + [p["slug"] for p in rest]):
        by[s]["queue_rank"] = i + 1
    moved = [s for s in before if before[s] != by[s].get("queue_rank")]
    if moved:
        changes.append("new order: " + ", ".join(order + [p["slug"] for p in rest]))
    qc.update(applied_updated_at=doc["updated_at"], applied_at=now, last_changes=changes)
    return changes


def main(argv):
    doc = json.load(open(argv[1])) if len(argv) > 1 and os.path.exists(argv[1]) else None
    if isinstance(doc, dict) and "data" in doc and "order" not in doc:
        doc = doc["data"]
    state = json.load(open(STATE))
    now = dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
    changes = apply(state, doc, now)
    if not changes and (state["settings"].get("queue_control") or {}).get("applied_at") != now:
        print("queue control: nothing new")
        return 0
    json.dump(state, open(STATE, "w"), indent=1)
    with open(os.path.join(HERE, "log.md"), "a") as f:
        f.write(f"- {now} queue control (sponsor, Outreach Board): " + ("; ".join(changes) or "no effective change") + "\n")
    print("queue control: " + ("; ".join(changes) or "no effective change"))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
