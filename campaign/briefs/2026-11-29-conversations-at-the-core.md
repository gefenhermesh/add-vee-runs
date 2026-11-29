# Conversations at the core: what the sponsor decided about add-vee, and the outreach question for you

From the sponsor's working session on add-vee (2026-11-28/29), handed to the campaign manager at the sponsor's request.
**This is not a task list.** The sponsor wants you to take this direction and lead the outreach side with your own
judgment, the way you have so far. They asked you two days ago not to be a yes man, and they asked the same of
me here; that applies to this brief too. If you think part of this direction is wrong for outreach, say so, with reasons.

## 1. The sponsor's direction (their words, lightly cleaned)

- "add-vee is a conversations analysis platform, and I want conversations to be under the spotlight rather than a prompt."
- "Score conversations, and with this score show where and what and who is lacking."
- For outreach: "I need my pitch to be more in the core of the messages... specifically that people do conversations
  with AI and prompt tracking doesn't go where is needed."
- "I'm not an expert, I just bring my vision and need your help leading the way to the most effective outreach."
- "It's too early to judge by replies. Be respectful to the work done." (Most emails went out within the last week;
  nothing can be concluded from replies yet. The current format is good work and stays the base.)

## 2. What was built in add-vee this session (facts)

- **Conversation Scorecard (prototype)**: https://claude.ai/artifact/2KGsB7dMvJzCZQ9b6ZGvem (Paddle).
  `scripts/build_conversation_scorecard.py output/<slug>`, branch `feature/conversation-scorecard`, **not merged**.
  - One conversation = one question on a platform where the follow-up continues the same thread (today ChatGPT only;
    on AI Mode the follow-up is a separate question, so it isn't scored).
  - Outcome per conversation: recommended / mentioned / cautioned / **faded to a rival** (only when the follow-up names
    other vendors; a follow-up naming nobody, or a "broadens"/objection follow-up, is not a fade) / lost to a rival /
    nobody named. Score 0-5 (5 = recommended, own site cited, facts right). Site linked = a cited URL on their domain.
  - A matrix (territory x persona, territory x stage, persona x stage): each inside square is one touch point, the row
    and column ends are totals, and clicking any square filters the conversations.
  - Paddle on ChatGPT: 171 conversations; 70 recommended, 56 mentioned, 13 cautioned, 6 faded, 26 lost; 136 of 145
    with Paddle present cite paddle.com. Weakest: Subscription Billing (2.5), Failed-Payment Recovery (2.6), CFO (2.6).
  - **Its numbers are not reviewer-CONFIRMED claims.** Under the existing rule they can't go in an email yet.
- Merged: review sites and Reddit for the crawler (add-vee #38), the company's place in the lists in the Visibility
  Report (#36), the second step following the moment read (#35).

## 3. One finding about the pitch (fact, checked)

The pitch lives in full in `campaign/pitch.md`, but **the sessions that write the emails don't read it**. add-vee
`docs/campaign/company-session.md` carries only a shortened "who I am". Missing from the writers' rules:
- Idea A, prompt tracking isn't enough (pitch.md 2.2);
- "people don't ask AI a keyword, they hold a conversation" and "what would normally take weeks of manual work" (2.5b);
- idea C, an AI agent alone can't dig this ocean (2.4), which the pitch calls the strongest argument for hiring the
  sponsor rather than buying a tool.
Idea B (SEO as conductor) survives in the follow-up rules only. Current email 1 keeps one clause of A ("follow the
real conversations buyers have with AI"), while its findings are counts a prompt tracker would also report
("in 55 of 64 answers").

## 4. Raw material the new view gives outreach (for you to judge)

Paddle has the kind of conversation that a prompt tracker scores as a win:
- An engineering lead moving 6,000 subscriptions asks which merchant of record can import cards without customers
  re-entering them. ChatGPT puts Paddle first of 11. Follow-up: "What's the safest way to run old and new billing in
  parallel during the cutover?" Paddle is gone; Stripe, Braintree, Recurly and Chargebee take the answer.
- A founder leaving Lemon Squeezy (shutting down March 2027) gets Paddle second of 6; follow-up "what happens to my
  existing card subscribers during the move?" moves to Stripe Managed Payments.
Neither is a confirmed claim yet (C-031 and others confirm the counts, not these stories).

Limits I flagged to the sponsor, for your weighing:
- Real fades are rare: 6 of Paddle's 171 conversations. A story is a showcase, not a pattern; some companies won't
  have one (Upwind barely appears in first answers), so the persona/stage view may be the conversation angle there.
- The conversations are realistic simulations with one scripted follow-up, run once. "Real conversations buyers have"
  over-claims; "realistic buyer conversations" doesn't.
- "Prompts give a different answer every time" also applies to our single-run numbers.

## 5. Where I went wrong, so you don't repeat it

I proposed a sample email that dropped the established format: the length, experience first, the "What stood out" /
"Where I'd start" bullets, the collage, the feedback question. The sponsor stopped me: that structure was built
deliberately and you own it. Whatever changes should change the content inside it, unless you can make the case
for changing the structure itself.

## 6. Open questions for you to decide (and bring the sponsor a recommendation)

1. Where should the pitch live in the sequence: email 1, the second step, or both, and in what words, within the
   existing format?
2. How should it be proven per company: a confirmed conversation story, the persona/stage view, or something else?
   And what do the analyst and reviewer need to produce so it passes the confirmed-claims rule?
3. Does the scorecard or matrix belong in outreach at all (an image, the report link, a follow-up), or is it only a
   report feature?
4. The pending drafts (Kraken, Help Scout, GC AI; Cognism, Reducto, Synthesia without recipients; Bay, Vega and Upwind
   follow-ups; the Paddle follow-up not yet drafted): which change, which stay? There are two Upwind follow-up drafts
   in one thread. Corrected by the manager: r3972642650547094863 (15:24) is the right, scheduled one;
   r1084264694003797332 (15:27, the older partnership close) is the stale one. Deleting it needs the sponsor's yes.
5. How do you tag the new version so the learning loop can compare it with the current one later?
6. The writers' rules should read `pitch.md`. pitch.md is the sponsor's own text: propose changes to it, don't make them.

Drafts only, as always; the sponsor sends.
