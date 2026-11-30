#!/usr/bin/env python3
"""The sponsor's decisions from the Outreach Board's "Needs you" tab (sponsor, 2026-11-30: "make it visible in the
artifact so I can engage, track and approve without asking you").

The tab writes one db doc per card: decisions/<card id> = {card, kind, slug, choice, note, when, at}. Each tick the
manager saves the collection (ArtifactData list, collection "decisions", out_dir /tmp/decisions) and runs:

  python campaign/decisions.py /tmp/decisions/decisions     # prints the pending ones as JSON, with what to do

A doc is pending until it carries `applied_at` (the manager sets it with ArtifactData update after acting, with the
outcome in `result`). These are the sponsor's own choices, exactly like his words in chat; owner-only writes.
"""
import glob
import json
import os
import sys

TODO = {
    ("gate", "Approve"): "Gate 1-2 approval: do 'When the sponsor replies here' with sponsor_words = 'approved on the Outreach Board' (or approved_waiting if another audit is working).",
    ("gate", "Request changes"): "Gate 1-2 changes: write gate_1_2_feedback.json with the note, as 'When the sponsor replies here'.",
    ("send", "Next weekday 09:00 their time"): "Add a send_queue entry at the next weekday 09:00 in the recipient's time zone and a send_later reminder (Scheduled sending).",
    ("send", "Send at a set time"): "Add a send_queue entry at `when` (UTC) and a send_later reminder (Scheduled sending).",
    ("send", "Hold"): "Leave the draft; note the hold in draft_note.",
    ("verify", "Check with Hunter"): "Hunter /v2/email-verifier on the contact's address (and one alternative pattern at most); readdress the draft if deliverable.",
    ("verify", "Hold"): "Leave it; note the hold in draft_note.",
    ("question", None): "Act on the answer; remove the question from state.json -> open_questions.",
}


def main(argv):
    d = argv[1] if len(argv) > 1 else "/tmp/decisions/decisions"
    out = []
    for f in sorted(glob.glob(os.path.join(d, "*.json"))):
        doc = json.load(open(f))
        doc = doc.get("data", doc)
        if doc.get("applied_at"):
            continue
        key = (doc.get("kind"), doc.get("choice") if doc.get("kind") != "question" else None)
        doc["doc_id"] = os.path.splitext(os.path.basename(f))[0]
        doc["todo"] = TODO.get(key, "Unknown choice: ask the sponsor in one line.")
        out.append(doc)
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main(sys.argv)
