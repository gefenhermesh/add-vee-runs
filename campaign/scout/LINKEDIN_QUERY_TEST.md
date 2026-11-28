# LinkedIn posts: query test (sponsor, 2026-11-25)

**Goal:** pick the daily searches for `LINKEDIN_POSTS.md` that catch the same good posts with less noise and fewer page loads. "Good" means a post that lands in the apply list (apply or maybe) or in `startups`. More searches are fine if each is narrow and adds good posts the others miss.

**Why:** on 2026-11-25, `hiring SEO remote` loaded 82 posts and only ~15 were SEO openings, 4 of them kept. Junk (mass recruiter posts, open-to-work posts, unrelated jobs) fills LinkedIn's capped result list, so a broad search covers only a few hours. Nine searches in a row also got the run throttled.

**Changes on day 1 (2026-11-28):** the anchors are now the two daily searches in `LINKEDIN_POSTS.md` (D1 `hiring SEO GEO AEO remote`, D2 `hiring SEO GEO AEO`) instead of B1/B2, and the Day 0 operator check is dropped (sponsor: test real queries only). Searches ran 3 minutes apart with no throttling. Day 1 results: `linkedin_query_test/2026-11-28.json`.

## Candidates
Baselines (today's best):
- **B1** `hiring SEO remote`
- **B2** `hiring SEO AEO GEO` (startups, not remote)

Narrow versions:
- **N1** `"hiring" "SEO" remote NOT "open to work"`
- **N2** `"SEO specialist" hiring remote NOT "open to work"`
- **N3** `"SEO manager" hiring remote NOT "open to work"`
- **N4** `"we're hiring" SEO remote NOT "open to work"`
- **N5** `SEO hiring LATAM NOT "open to work"`
- **N6** `"hiring" SEO AEO GEO NOT "open to work"` (startup version of B2)
- **N7** `"head of SEO" hiring NOT "open to work"` (senior and startup roles, any location)

## Day 0: check the operators (once, 2 searches)
LinkedIn's post search handles quotes and NOT unevenly (`hiring AEO OR GEO` got broader, not narrower). Before the test, run `SEO "open to work"` and `SEO NOT "open to work"` (Posts, Past 24 hours, Latest) and read the first 20 posts of each. If the NOT version still shows "open to work" posts, or the quoted version returns the same posts as unquoted, drop that operator from the candidates and note it.

## Test days (3 days, max 5 searches a day)
Five searches stay under today's throttling, run at least 5 minutes apart, at the same time each day (after the jobs scout, ~10:00 US Eastern).
- **Day 1:** B1, B2, N1, N2, N3
- **Day 2:** B1, B2, N4, N5, N6
- **Day 3:** B1, B2, N7, plus the two best new candidates from days 1-2

B1 and B2 run every day, so each day's candidates are measured against the same anchors.

Each search runs the normal way (`LINKEDIN_POSTS.md` steps 1-2), with each post's link taken from its activity id. Then **one** classification pass (steps 3-4) runs over all posts of the day, so a post gets the same verdict whichever searches found it.

## What to record
`campaign/scout/linkedin_query_test/<date>.json`:
- `searches`: one per query: `query`, `posts_loaded`, `oldest` (how far back it reached), `stopped` (24h / list ended / throttled), `seo_openings` (posts offering an SEO/AEO/GEO role anywhere), `good` (post URLs that are apply, maybe or startup).
- `posts`: one per unique post: `post_url`, `found_by` (list of queries), `verdict` (apply / maybe / startup / seo-other / noise), `reason`.

On test days, the apply list and startups still go to `linkedin_posts/<date>.json` and `.md` as usual, so the sponsor doesn't lose a day.

## Scoring per search (over the 3 days)
- **Unique good:** good posts no other search found. This is the main number.
- **Recall:** its good posts ÷ all good posts that day.
- **Precision:** SEO openings ÷ posts loaded (how much of what it loads is noise).
- **Depth:** hours back reached (24h is the target).

## Decision rule
1. Over the 3 days, list every good post and the searches that found it.
2. Pick searches greedily: first the one with the most good posts, then each time the one adding the most good posts not yet covered. Stop when the picked set covers at least 90% of all good posts, or when the next search adds none.
3. Tie-break by better precision, then deeper reach.
4. Drop any search that added no unique good post in all 3 days.
5. Write the result as a proposal in `linkedin_query_test/result.md`: the chosen searches, the good posts each caught, and what the dropped ones would have added. **The sponsor approves before `LINKEDIN_POSTS.md` changes.**

## Limits
- Three days is a small sample. A query that's rare but valuable (e.g. LATAM) may score zero by chance. Say so in the result instead of dropping it silently.
- If LinkedIn throttles mid-day, record which searches were cut and don't score them for that day.
