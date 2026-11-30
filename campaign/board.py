#!/usr/bin/env python3
"""Follow-up board: one row per outreach thread, plus email-1 drafts not yet sent (sponsor, 2026-11-26:
"due dates are passing ... I will start forgetting"). Writes campaign/board/board.json for the
"Outreach Board" artifact. Deterministic; reads state.json only. Run it in every daily block and after
any send, reply, draft or decision, then republish the artifact.

  python campaign/board.py            # writes campaign/board/board.json, prints a one-line summary
"""
import datetime as dt
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(__file__))
import followup as fu  # noqa: E402
from startups_view import links_for  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "board", "board.json")


def next_due(last, weekend):
    """First date on which a decision is due: GAP_BUSINESS_DAYS business days after the last touch."""
    d = last
    while fu.business_days_between(last, d, weekend) < fu.GAP_BUSINESS_DAYS:
        d += dt.timedelta(days=1)
    return d.date().isoformat()


def build(state, at):
    rows, waiting_email1 = [], []
    sq = {q["slug"]: q for q in state.get("send_queue", [])}
    for p in state["prospects"]:
        threads = p.get("threads", [])
        name = p.get("company") or p.get("name") or p["slug"]
        if not threads:
            if p.get("status") == "done" and p.get("draft_id"):
                note = p.get("draft_note") or "email 1 drafted, waiting for a verified address"
                if p["slug"] in sq:
                    note += f". Scheduled {sq[p['slug']]['local']} once you confirm the address"
                waiting_email1.append({"company": name, "slug": p["slug"], "draft_id": p.get("draft_id"), "note": note,
                                       "links": links_for(p["slug"]), "job_url": (p.get("job") or {}).get("url")})
            continue
        weekend = set(threads[0].get("weekend", [5, 6]))
        tl = fu.touches(p)
        last = tl[-1][0] if tl else None
        stopped = fu.company_stopped(p)
        for t in threads:
            sent = fu.sent_steps(t)
            draft = fu.open_draft(t)
            st = t.get("status", "active")
            if st == "replied":
                state_, action = "replied", "Reply received: answer it yourself"
            elif st != "active":
                state_, action = st, "Closed"
            elif draft and p["slug"] in sq:
                state_, action = "scheduled_send", f"Follow-up drafted; sends {sq[p['slug']]['local']} unless a reply comes in"
            elif draft:
                state_, action = "you_send", f"Follow-up {draft.get('type','')} is drafted in Gmail: review and send"
            elif t.get("pending"):
                state_, action = "drafting", "Strategist is writing the next step"
            elif t.get("defer_until") and fu.parse(t["defer_until"]) > at:
                state_, action = "waiting", f"Waiting until {t['defer_until'][:10]}"
            elif len(sent) >= fu.MAX_FOLLOWUPS:
                state_, action = "done", "Both follow-ups sent"
            else:
                d = next_due(last, weekend) if last else None
                state_ = "due" if d and d <= at.date().isoformat() else "scheduled"
                action = "Next step due now" if state_ == "due" else f"Next step due {d}"
            rows.append({
                "company": name, "slug": p["slug"], "contact": t.get("contact"), "role": t.get("role"),
                "email": t.get("email"), "sent_at": (t.get("sent_at") or "")[:10],
                "followups_sent": len(sent), "max_followups": fu.MAX_FOLLOWUPS,
                "last_touch": last.date().isoformat() if last else None,
                "next_due": next_due(last, weekend) if (last and not stopped) else None,
                "state": state_, "action": action,
                "draft_id": draft.get("draft_id") if draft else None,
                "links": links_for(p["slug"]), "job_url": (p.get("job") or {}).get("url"),
            })
    order = {"replied": 0, "you_send": 1, "scheduled_send": 2, "due": 2, "drafting": 3, "waiting": 4, "scheduled": 5, "done": 6}
    rows.sort(key=lambda r: (order.get(r["state"], 9), r["next_due"] or "9999"))
    return {"updated_at": fu.iso(at), "rows": rows, "email1_waiting": waiting_email1, "next_runs": next_runs(state),
            "needs_you": needs_you(state)}


ART = re.compile(r"https://claude\.ai/artifact/[A-Za-z0-9]+")


def needs_you(state):
    """Everything waiting on the sponsor, as decision cards for the board's "Needs you" tab (sponsor, 2026-11-30:
    "make it visible in the artifact so I can engage, track and approve without asking you"). Each card has a stable
    id; the tab writes the sponsor's choice to the db doc decisions/<id>, and campaign/decisions.py hands it to the
    manager on the next tick. Kinds: gate (Gate 1-2), send (email-1 send time), verify (address check), question."""
    out = []
    sq = {q["slug"] for q in state.get("send_queue", [])}
    root = os.path.dirname(HERE)
    for p in state["prospects"]:
        slug, name, st = p["slug"], p.get("company") or p["slug"], p.get("status")
        job = p.get("job") or {}
        if st == "waiting_gate":
            links = []
            sp = os.path.join(root, "companies", slug, "status.json")
            if os.path.exists(sp):
                links = ART.findall(open(sp).read())
            out.append({"id": f"gate-{slug}", "kind": "gate", "slug": slug, "company": name,
                        "title": f"{name}: Gate 1-2 approval", "detail": (job.get("title") or "") + (" · " + job["location"] if job.get("location") else ""),
                        "links": [{"label": "Scope & Prompts", "url": u} for u in links[:1]],
                        "options": ["Approve", "Request changes"]})
        elif st in ("done", "sent") and p.get("draft_id") and not p.get("threads"):
            ev = p.get("email_verified") or {}
            if slug in sq:
                continue
            if ev.get("result") == "deliverable":
                out.append({"id": f"send-{slug}", "kind": "send", "slug": slug, "company": name,
                            "title": f"{name}: when to send email 1", "detail": f"To {ev.get('address')} (Hunter verified). Draft in Gmail.",
                            "links": [], "options": ["Next weekday 09:00 their time", "Hold"], "allow_time": True})
            else:
                out.append({"id": f"verify-{slug}", "kind": "verify", "slug": slug, "company": name,
                            "title": f"{name}: address not verified", "detail": p.get("draft_note") or "",
                            "links": [], "options": ["Check with Hunter", "Hold"]})
    for q in state.get("open_questions", []):
        out.append({"id": f"q-{q['id']}", "kind": "question", "slug": q.get("slug"), "company": q.get("slug"),
                    "title": q["text"], "detail": "", "links": [], "options": q.get("options", []), "allow_note": True})
    order = {"gate": 0, "question": 1, "send": 2, "verify": 3}
    out.sort(key=lambda c: order.get(c["kind"], 9))
    return out


RUN_LABEL = {"starting": "Starting", "running": "Running", "released": "Running (gate approved)", "waiting_gate": "Waiting for your Gate 1-2",
             "paused": "Paused", "stuck": "Stuck", "approved_waiting": "Gate approved, waiting its turn", "queued": "Released, waiting its turn",
             "proposed": "Found, not released"}


def next_runs(state):
    """The add-vee audit line for the "Next runs" tab (sponsor, 2026-11-29: "observe and control next add-vee runs").
    Same order tick.py starts them in; the tab writes the sponsor's new order to the artifact's db (doc control/queue),
    which campaign/queue_control.py applies on the next tick."""
    def item(p, pos=None):
        job = p.get("job") or {}
        return {"slug": p["slug"], "company": p.get("company") or p["slug"], "status": p.get("status"),
                "label": RUN_LABEL.get(p.get("status"), p.get("status")), "position": pos,
                "track": "job" if p.get("track") == "seo_job" else "prospect",
                "role": job.get("title"), "location": job.get("location"), "job_url": job.get("url"),
                "links": links_for(p["slug"]),
                "fit": {k: (wf.get(p["slug"]) or {}).get(k) for k in ("employee_rating", "consultant_rating", "one_line", "checked")}
                       if p["slug"] in wf else None,
                "why": (lambda w: w if len(w) <= 240 else w[:237].rsplit(" ", 1)[0] + "…")(p.get("reason") or ""), "stage": p.get("stage")}
    wf_p = os.path.join(HERE, "scout", "work_fit.json")
    wf = json.load(open(wf_p)) if os.path.exists(wf_p) else {}
    # New scout picks carry their own work_fit in companies/<slug>/scout.json (RECON_BRIEF 9b); it wins when newer.
    for p in state["prospects"]:
        sp = os.path.join(os.path.dirname(HERE), "companies", p["slug"], "scout.json")
        if os.path.exists(sp):
            try:
                w = json.load(open(sp)).get("work_fit")
            except (ValueError, AttributeError):
                w = None
            if isinstance(w, dict) and (w.get("checked") or "") >= ((wf.get(p["slug"]) or {}).get("checked") or ""):
                wf[p["slug"]] = w
    ps = state["prospects"]
    now = [item(p) for p in ps if p.get("status") in ("starting", "running", "released", "waiting_gate", "paused", "stuck")]
    waiting = [p for p in ps if p.get("status") in ("approved_waiting", "queued")]
    key = lambda p: (p.get("queue_rank") or 999, 0 if p.get("status") == "approved_waiting" else 1, -int(p.get("priority") or 0),
                     (p.get("gate_approval") or {}).get("ts") or "9", (p.get("gate_approval") or {}).get("order", 0))
    queue = [item(p, i + 1) for i, p in enumerate(sorted(waiting, key=key))]
    mix = state["settings"].get("job_mix") or {}
    for r, p in zip(queue, sorted(waiting, key=key)):
        if mix and p.get("track") == "seo_job" and (p.get("queue_rank") or 999) > mix.get("protected_through_rank", 0):
            r["label"] += f" · SEO-job backlog: {mix.get('max_per_7d', 2)} a week among the scout picks"
    proposed = [item(p) for p in ps if p.get("status") == "proposed"]
    proposed.sort(key=lambda r: (r["track"] != "job", r["company"].lower()))
    qc = state["settings"].get("queue_control") or {}
    return {"running": now, "queue": queue, "proposed": proposed, "max_running": 1 if state["settings"].get("one_at_a_time") else None,
            "applied_control_at": qc.get("applied_updated_at"), "hold_until": state["settings"].get("hold_new_work_until")}


def main():
    at = fu.now_utc()
    state = fu.load()
    board = build(state, at)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w") as f:
        json.dump(board, f, indent=1)
    c = {}
    for r in board["rows"]:
        c[r["state"]] = c.get(r["state"], 0) + 1
    print(f"board: {len(board['rows'])} threads {c}; {len(board['email1_waiting'])} email-1 drafts unsent")


if __name__ == "__main__":
    main()
