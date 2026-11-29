#!/usr/bin/env python3
"""Turn the scout's recon files into proposals and pick the week's set.

  python campaign/scout/propose.py check                 validate every companies/<slug>/scout.json written this run
  python campaign/scout/propose.py add <slug> [<slug>...] add validated companies to state.json as `proposed`
  python campaign/scout/propose.py pick <n>              write campaign/scout/candidates.json from all `proposed`
                                                        companies and choose n with learn.py (exploit + explore)

A recon file must carry everything the decision and the learning loop need: every learn.py FEATURE, the gating
rating, a two-line reason, at least one recipient candidate, and sources with dates (SCOUT.md, honesty rules).
`add` never queues: only the sponsor releases a company (proposed -> queued).
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "campaign"))
import learn  # noqa: E402

MOMENTS = {"hiring_seo", "close_to_needing", "outside_help_now", "not_yet"}
REQUIRED = ["company", "domain", "reason", "gating_rating", "features", "contacts", "sources"]
SEO_NEED = {"high", "medium", "low"}
GATING = {"sweet_spot", "single_seo", "blocked_seo_team", "no_leader_exception", "too_early", "unclear",
          "seo_job_opening"}  # seo_job_opening: the daily SEO-jobs route (they are hiring for the role itself)


def problems(rec):
    out = [f"missing {k}" for k in REQUIRED if not rec.get(k)]
    feats = rec.get("features") or {}
    out += [f"feature {f} missing" for f in learn.FEATURES if f not in feats and f not in learn.LATE_FEATURES]
    out += [f"unknown feature {f}" for f in feats if f not in learn.FEATURES]
    if rec.get("gating_rating") and rec["gating_rating"] not in GATING:
        out.append(f"gating_rating must be one of {sorted(GATING)}")
    if rec.get("track") == "seo_job":
        job = rec.get("job") or {}
        out += [f"job.{k} missing" for k in ("title", "url", "posted", "open_checked") if not job.get(k)]
        if rec.get("gating_rating") != "seo_job_opening":
            out.append("track seo_job needs gating_rating seo_job_opening")
    if rec.get("gating_rating") == "blocked_seo_team":
        out.append("blocked by an SEO team: record it, but don't propose it")
    if feats.get("buying_journey") == "transactional":
        out.append("transactional purchase: record it, but don't propose it")
    if rec.get("scout_version", 0) >= 3:
        need = rec.get("seo_need") or {}
        if need.get("rating") not in SEO_NEED:
            out.append(f"seo_need.rating must be one of {sorted(SEO_NEED)}")
        elif need["rating"] == "low":
            out.append("low SEO need: record it, but don't propose it")
        else:
            out += [f"seo_need.{k} missing" for k in ("buyer_research", "competitors", "cost_of_absence", "why_not_yet") if not need.get(k)]
        if rec.get("scout_version", 0) >= 4:
            ro = rec.get("reply_odds") or {}
            if ro.get("rating") not in ("high", "medium", "low") or not ro.get("why"):
                out.append("reply_odds needs rating high/medium/low and why (SCOUT.md: reply odds)")
            elif ro["rating"] == "low":
                out.append("low reply odds: record it, but don't propose it")
            if rec.get("scout_version", 0) >= 5:  # SCOUT.md: Sensing the moment
                mr = rec.get("moment_read") or {}
                if mr.get("stage") not in MOMENTS:
                    out.append(f"moment_read.stage must be one of {sorted(MOMENTS)}")
                elif mr["stage"] == "not_yet":
                    out.append("moment not yet: record it, but don't propose it")
                if not mr.get("why_now") or not mr.get("help_kind") or mr.get("confidence") not in ("high", "medium", "low"):
                    out.append("moment_read needs why_now, help_kind and confidence high/medium/low")
                sig = [x for x in (mr.get("signals") or []) if isinstance(x, dict) and x.get("signal") and x.get("source") and x.get("date")]
                if len(sig) < 2:
                    out.append("moment_read needs at least two signals, each with signal, source and date")
                if feats.get("moment") != mr.get("stage"):
                    out.append("feature moment must equal moment_read.stage")
            if rec.get("scout_version", 0) >= 6:  # RECON_BRIEF 9b: work fit for the sponsor (sponsor, 2026-11-29)
                wf = rec.get("work_fit") or {}
                for k in ("employee_rating", "consultant_rating"):
                    if wf.get(k) not in ("high", "medium", "low", "unknown"):
                        out.append(f"work_fit.{k} must be high/medium/low/unknown (RECON_BRIEF 9b)")
                out += [f"work_fit.{k} missing (RECON_BRIEF 9b)" for k in ("hq", "remote_policy", "open_roles_remote", "contractor_signals", "one_line", "checked") if not wf.get(k)]
                if not wf.get("sources"):
                    out.append("work_fit.sources missing (RECON_BRIEF 9b)")
            if not isinstance(rec.get("brightdata_requests"), int):
                out.append("brightdata_requests (int) missing: count them (SCOUT.md: Bright Data budget)")
        if feats.get("seo_need") != need.get("rating"):
            out.append("feature seo_need must equal seo_need.rating")
    for s in rec.get("sources") or []:
        if not (isinstance(s, dict) and s.get("url") and s.get("date") and s.get("kind") in ("direct", "inferred", "unverified")):
            out.append(f"source needs url, date and kind direct/inferred/unverified: {s}")
            break
    return out


def scout_files():
    return sorted((ROOT / "companies").glob("*/scout.json"))


def cmd_check():
    bad = 0
    for f in scout_files():
        rec = json.loads(f.read_text())
        if rec.get("scout_version", 0) < 2:
            continue  # older hand-made files (e.g. Bay) are not proposals
        p = problems(rec)
        bad += bool(p)
        print(f"{f.parent.name}: {'OK' if not p else '; '.join(p)}")
    return 1 if bad else 0


def cmd_add(slugs):
    state_p = ROOT / "campaign" / "state.json"
    state = json.loads(state_p.read_text())
    have = {p["slug"] for p in state["prospects"]}
    for slug in slugs:
        rec = json.loads((ROOT / "companies" / slug / "scout.json").read_text())
        p = problems(rec)
        if p:
            print(f"{slug}: not added ({'; '.join(p)})")
            continue
        if slug in have:
            print(f"{slug}: already in state.json")
            continue
        state["prospects"].append({"slug": slug, "company": rec["company"], "domain": rec["domain"], "status": "proposed",
                                   "b2b": rec.get("b2b", True),
                                   "reason": rec["reason"], "gating_rating": rec["gating_rating"],
                                   "features": {**learn.LATE_FEATURES, **rec["features"]}, "source": "scout",
                                   **({"track": "seo_job", "job": rec["job"], "priority": 1} if rec.get("track") == "seo_job" else {})})
        print(f"{slug}: proposed")
    state_p.write_text(json.dumps(state, indent=2, ensure_ascii=False) + "\n")


NON_B2B_SHARE = 0.2  # SCOUT.md "Who fits": non-B2B startups are explore picks, at most 1 in 5 of a batch


def capped_pick(rows, cands, n, at):
    """learn.pick, then keep at most max(1, round(n * NON_B2B_SHARE)) non-B2B companies; refill from B2B ones."""
    cap = max(1, round(n * NON_B2B_SHARE))
    picks = learn.pick(rows, cands, n, at)
    keep, non = [], 0
    for c in picks:
        if c.get("b2b", True) or non < cap:
            non += not c.get("b2b", True)
            keep.append(c)
    if len(keep) < n:
        chosen = {c["slug"] for c in keep}
        pool = [c for c in cands if c.get("b2b", True) and c["slug"] not in chosen]
        keep += learn.pick(rows, pool, n - len(keep), at)
    return keep


def cmd_pick(n):
    state = json.loads((ROOT / "campaign" / "state.json").read_text())
    cands = [{"slug": p["slug"], "b2b": p.get("b2b", True), "features": p.get("features", {})}
             for p in state["prospects"] if p.get("status") == "proposed"]
    (HERE / "candidates.json").write_text(json.dumps(cands, indent=1) + "\n")
    picks = capped_pick(learn.load(), cands, n, learn.now())
    for c in picks:
        print(f"{c['why_picked']:8s} {c['slug']}")
    return picks


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    if argv[1] == "check":
        return cmd_check()
    if argv[1] == "add":
        return cmd_add(argv[2:]) or 0
    if argv[1] == "pick":
        cmd_pick(int(argv[2]))
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
