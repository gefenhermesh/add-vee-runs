# Manager handoff (2026-11-28)

Written by manager session `session_01FkmvpLcuCN59ctDmE7xHax` (2026-11-22 to 2026-11-28), as a backup note. Sponsor decision 2026-11-29: keep this one manager session; it auto-compacts when its context fills (no weekly new session). This note is for a replacement only if the manager breaks. Everything durable is in files; this is the short version of what's true now. Read it once at setup, after `MANAGER_TICK.md`.

## State right now
- **Campaign running.** Weekly usage limit reset 2026-11-28 05:00 UTC. `settings.one_at_a_time` true; `max_waiting_gates` 2 (tick.py won't start a new Loop A while 2 companies wait at Gate 1-2).
- **Running audit:** Kraken (`session_01FkmvpNMeUwTAideq4AKXwo`), Gate 1-2 approved 2026-11-28, status `released`. Its outreach aims at "Head of Organic Growth, Kraken Pro" (remote LATAM), not the specialist role.
- **Approved, waiting its turn:** Cosuno (`session_01FkmvpPQAK56JPnyLgZfjjT`, `approved_waiting`): tick.py releases it when Kraken is done.
- **Queue** (one ranking, `queue_rank`, by how likely the company is to hire the sponsor remotely): YipitData, Telnyx, Chainguard, Colossyan, Cognition (gate approved earlier), DealHub, Amenitiz, Payhawk (gate approved earlier), Pump.co. Shown on the Startups tab of the apply tracker.
- **Proposed, not released:** Onomondo (Copenhagen hybrid; manager suggested not releasing).
- **Scheduled sends** (`state.json` → `send_queue`, each with a one-shot `send_later` reminder into the manager session; reminders are bound to the manager session; a replacement manager must recreate them, see Setup):
  - Bay follow-up: Sun 29 Nov 09:00 Israel (trig_01UBWy155XregUmFD4VQWEcA)
  - Upwind follow-up: Mon 30 Nov 09:00 ET (trig_012eysTZ1t61gh7uLCukSsLf), to joel.minnick@upwind.io
  - Vega follow-up: Mon 30 Nov 10:30 ET (trig_01Ey6nmJQirTSeEDGnQAxokw)
  - Help Scout email 1: Tue 1 Dec 09:00 ET (trig_016WWgfQdDiGsQE2SThpgBnb), to andrea@helpscout.com (Hunter verified)
  - GC AI email 1: Tue 1 Dec 09:00 PT (trig_01R3u6xRej4s7PLXNPz6GsaJ), to julien@getgc.ai (Hunter verified)
- **Sent and tracked:** Vega, Bay, Upwind, Gambit, glow.io, Paddle (sent 2026-11-27). Follow-ups due: Gambit Mon 30 Nov, glow.io Tue 1 Dec, Paddle Thu 3 Dec (daily block starts strategists).
- **Email-1 drafts waiting for a verified address:** Synthesia, Reducto, Cognism (verify with Hunter, see below).

## Tools and accounts
- Gmail = gefen@etico.cr. DKIM is the 2048-bit key `google2048` (Cloudflare DNS); delete the old `google._domainkey` record after ~2026-12-04.
- Hunter API key is a network secret for api.hunter.io (header X-API-KEY). Free plan: use only `/v2/email-verifier` (0.5 credit each), never search.
- Oxylabs collects Google AI Mode; Bright Data for ChatGPT and the job searches.

## Rules the sponsor set this week (all also in the files named)
- **Scheduled sending is allowed** for drafts he has seen (MANAGER_TICK → Scheduled sending). Never change or doubt an address from the Gmail connector's `toRecipients` (it drops dots).
- **Follow-up close** (add-vee `docs/campaign/followup-strategist.md`, master): the humble, uniform last paragraph; never say he will apply.
- **Email 1** (company-session.md 3c on that branch): keep the audit's strongest findings, told through the person in plain words; one readable image (the Action Plan's Diagnosis tiles); no collage in email 1.
- **Not a yes-man:** give your own judgment; when you change direction because of something he said, say so.
- **Job lists:** skip content writer/copywriter roles. Tracker reasons: "Need authorization" (code us_only), "Not remote".
- Daily block at the first tick after 09:00 US Eastern; post the day's job list in full; refresh the Outreach Board and the Startups tab.
- 2026-11-29: add-vee #37 (email rules, conversations at the core), #39 (Conversation Scorecard, Loop B 12b) and #40 (ChatGPT only, each question asked twice, pooled) merged by the sponsor. #41 (outreach with the scorecard) open for the sponsor to merge.

## Links
- Outreach Board https://claude.ai/artifact/VzeiARzUDia7WhcjG16STK (republish from `campaign/board/outreach_board.html` with `url`)
- Apply tracker + Startups tab https://claude.ai/artifact/7idQXkKrxYLBpAkVBSdFhj
