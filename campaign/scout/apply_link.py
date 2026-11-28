#!/usr/bin/env python3
"""The real application link and what the form asks (sponsor, 2026-11-28: "collect that application link and place
it as well in the artifact ... go to the actual application form, maybe it will reveal more").

LinkedIn hides a post's "Apply on company website" link from visitors who aren't signed in, so the link is found the
other way round: the company's own job board (Ashby, Greenhouse, Lever or Workable, through jobs.company_board) and
the posting on it whose title matches. Free: plain requests only, never Bright Data.

For Greenhouse the form's own questions are public, so their eligibility questions are read too: "authorized to
work in the United States", "do you reside in ...", "right to work in the UK". `blocks` is set when the form asks
for work authorization or residence in one named country, which (2026-11-28 clean-up of his Maybe list) was the
commonest reason a "maybe" turned out to be closed to him.

  python campaign/scout/apply_link.py "<company>" "<role title>" [--domain example.com]
"""
import argparse
import html
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import jobs  # noqa: E402

COUNTRY = (r"the united states|united states|the us|the u\.s\.|usa|the uk|united kingdom|ireland|canada|germany|"
           r"france|spain|the netherlands|netherlands|poland|australia|israel|india")
ELIG = re.compile(r"authori[sz]ed to work|right to work|work authori[sz]ation|require (?:\w+ ){0,4}sponsor|"
                  r"\breside\b|\blive in\b|currently (?:located|based)|located in|eligible to work|visa", re.I)
NAMED = re.compile(rf"\b(?:in|within) ({COUNTRY})\b|\b(?:following|these) states\b|\bcity and state\b", re.I)


def _words(s):
    generic = {"senior", "sr", "manager", "lead", "head", "the", "and", "for", "remote", "hybrid", "of", "m", "f", "d"}
    return {w[:6] for w in re.findall(r"[a-z]+", (s or "").lower()) if len(w) > 1 and w not in generic}


def _best(title, jobs_list):
    """The board posting whose title matches the role best (at least two shared word stems, or all of a short one)."""
    want, best, score = _words(title), None, 0
    for j in jobs_list:
        have = _words(j["title"])
        s = len(want & have)
        if s > score and s >= min(2, len(want), len(have)):
            best, score = j, s
    return best


def _board_jobs(board, fetch):
    kind, slug = board.split(":", 1)
    d = json.loads(fetch(jobs.ATS_API[kind].format(slug)))
    if kind == "lever":
        return [{"title": j.get("text") or "", "url": j.get("hostedUrl"), "id": j.get("id"),
                 "location": (j.get("categories") or {}).get("location"), "kind": kind, "slug": slug} for j in d]
    out = []
    for j in d.get("jobs", []):
        if kind == "greenhouse":
            out.append({"title": j.get("title") or "", "url": j.get("absolute_url"), "id": j.get("id"),
                        "location": (j.get("location") or {}).get("name"), "kind": kind, "slug": slug})
        elif kind == "ashby":
            out.append({"title": j.get("title") or "", "url": j.get("jobUrl") or j.get("applyUrl"),
                        "location": j.get("location"), "remote": j.get("isRemote"), "kind": kind, "slug": slug})
        else:  # workable
            out.append({"title": j.get("title") or "", "url": j.get("url") or j.get("application_url"),
                        "location": ", ".join(x for x in (j.get("city"), j.get("country")) if x),
                        "kind": kind, "slug": slug})
    return out


def form_questions(job, fetch):
    """Eligibility questions on the application form (Greenhouse only: its questions are public)."""
    if job.get("kind") != "greenhouse" or not job.get("id"):
        return []
    d = json.loads(fetch(f"https://boards-api.greenhouse.io/v1/boards/{job['slug']}/jobs/{job['id']}?questions=true"))
    labels = [re.sub(r"\s+", " ", html.unescape(q.get("label") or "")).strip() for q in d.get("questions", [])]
    return [q for q in labels if ELIG.search(q)]


def find(company, title, domain=None, fetch=None):
    """{apply_direct, board, board_location, form_questions, blocks} or {} when the company's board isn't found."""
    fetch = fetch or jobs.direct_fetch
    try:
        cb = jobs.company_board(company, domain, fetch)
        if not cb["board"]:
            return {}
        j = _best(title, _board_jobs(cb["board"], fetch))
        if not j:
            return {"board": cb["board"]}
        qs = form_questions(j, fetch)
    except Exception as e:  # a board that won't read is never a reason to drop a role
        return {"error": f"{type(e).__name__}"}
    named = [q for q in qs if NAMED.search(q)]
    loc = j.get("location") or ""
    if not named and re.search(rf"\b(us|u\.s\.|{COUNTRY})\b", loc, re.I) and not re.search(r"anywhere|worldwide|global|latam|americas", loc, re.I):
        named = [f"{q} (the board lists the role as \"{loc}\")" for q in qs if re.search(r"authori|right to work|eligible", q, re.I)][:1]
    return {"apply_direct": j.get("url"), "board": cb["board"], "board_location": j.get("location"),
            "form_questions": qs[:6],
            "blocks": ("The application form asks: " + named[0][:200]) if named else None}


if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("company")
    a.add_argument("title")
    a.add_argument("--domain")
    a = a.parse_args()
    print(json.dumps(find(a.company, a.title, a.domain), indent=1, ensure_ascii=False))
