# Manager handoff (2026-11-29)

Kept by the manager session `session_01FkmvpLcuCN59ctDmE7xHax`. The sponsor decided on 2026-11-29 to keep this one manager session; it compacts on its own when its context fills. This note is a backup, used only if that session breaks. Everything durable is in files. Read this once, after `MANAGER_TICK.md`.

## State right now
- **Waiting at Gate 1-2:** the sponsor's approval is needed in chat for both companies below. With 2 companies waiting at Gate 1-2, tick.py starts no new audit.
  - **YipitData:** `session_01FkmvpNfLLvLRC51Mdn3HoQ`. Scope & Prompts: https://claude.ai/artifact/6KzKFgPtrF3NKNovSyFWQ7
  - **Telnyx:** `session_01FkmvpPeNLfgR7fMYUFr2wr`. Scope & Prompts: https://claude.ai/artifact/M6u6Cvn3H2H9F2sxyJbi18. Open question: keep IoT + inference in scope? The manager recommended approving as is.
- **Next in line,** by `queue_rank` (the order is editable on the Outreach Board's Next runs tab):
  1. Chainguard
  2. Colossyan
  3. Cognition (Gate approved earlier)
  4. DealHub
  5. Amenitiz
  6. Payhawk (Gate approved earlier)
  7. Pump.co
  8. Then the unranked scout picks: Buildots, Daylight Security, Pliant.
- **Proposed, not released:** 13 scout picks and 2 job openings (Aikido, Onomondo), plus Geomiq (London hybrid; the manager suggested not releasing it). Each company's work-fit facts are in `campaign/scout/work_fit.json` and on the Next runs tab.
- **Scheduled sends** (`state.json` → `send_queue`; each one-shot reminder is bound to the manager session):
  - Upwind follow-up: Mon 30 Nov 09:00 ET (trig_012eysTZ1t61gh7uLCukSsLf), to joel.minnick@upwind.io, draft r3972642650547094863.
  - Vega follow-up: Mon 30 Nov 10:30 ET (trig_01Ey6nmJQirTSeEDGnQAxokw).
  - Help Scout email 1: Tue 1 Dec 09:00 ET (trig_016WWgfQdDiGsQE2SThpgBnb), draft r6512290521638598276.
  - GC AI email 1: Tue 1 Dec 09:00 PT (trig_01R3u6xRej4s7PLXNPz6GsaJ), draft r2653118018569881792.
- **Email 1 drafted, no send time yet (the sponsor picks it):**
  - Kraken: r-6805008488516778808, to darius.tabatabai@kraken.com (Hunter verified).
  - Cosuno: r-273821113632376049, to rena.smidt@cosuno.de (Hunter verified).
- **Email 1 drafted, address not verified yet:** Synthesia, Reducto, Cognism.
- **Sent and tracked:**
  - Email 1 only: Gambit, glow.io, Paddle (27 Nov).
  - Follow-up 1 also sent: Vega, Bay (29 Nov), Upwind.
- **Follow-ups due:**
  - Gambit: Mon 30 Nov.
  - glow.io: Tue 1 Dec.
  - Paddle: Thu 3 Dec.
  - Each strategist builds its company's Conversation Scorecard first (followup-strategist.md).
- **Usage:** the weekly limit is at its warning level until Sat 5 Dec 05:00 UTC. The weekly scout was skipped on 29 Nov for that reason.

## What changed this week (all merged on add-vee master, 29 Nov)
- **#37:** email rules, including "Conversations at the core" (company-session.md 3d). The system sentence reads "...something prompt tracking can't: run realistic buyer conversations with AI, follow-ups included...", and at least one finding proves it.
- **#39:** the Conversation Scorecard is Loop B step 12b in every run. The flow is claims → reviewer scorecard mode → page. Emails quote only CONFIRMED SC- claims.
- **#40:** collection is ChatGPT only, with each question asked twice and both runs pooled into one sample. There is no agreement measure (the sponsor's decision).
- **#41:** outreach uses the scorecard:
  - email 1's conversation bullet comes from SC- claims, with the scorecard crop or the Diagnosis tiles as the image;
  - follow-ups lead with the scorecard, and build it for older threads.
- **Manager's draft gate** (MANAGER_TICK, draft step): the live check, then the pitch check (the 3d sentence plus a conversation finding).
- **Next runs tab** on the Outreach Board: the sponsor reorders, holds or releases companies. The tab writes db doc `control/queue`, and `queue_control.py` applies it each tick (step 2b).
- **Work fit is a required part of scout recon** (RECON_BRIEF 9b, scout_version 6): employee and consultant chances for a Latin America-based sponsor.

## Tools and accounts
- **Gmail:** gefen@etico.cr. DKIM uses the 2048-bit key `google2048`. Delete the old `google._domainkey` record after about 2026-12-04.
- **Hunter:** network secret for api.hunter.io, sent in the `X-API-KEY` header. Free plan: use only `/v2/email-verifier`.
- **Never** change an address based on the Gmail connector's `toRecipients`, because it drops dots.

## Links
- Outreach Board (follow-ups + Next runs tab): https://claude.ai/artifact/VzeiARzUDia7WhcjG16STK
- Apply tracker + Startups tab: https://claude.ai/artifact/7idQXkKrxYLBpAkVBSdFhj
- Outreach strategy reasoning: `campaign/briefs/2026-11-29-manager-response.md`; pitch map: `campaign/pitch.md` 2.4b
