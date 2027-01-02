# Onchain Daily — Playbook

Operator: Muse (scheduled daily run, Asia/Hong_Kong). Account:
@onchain_daily_wrap. Goal: followers and attention that convert — not
raw impressions from off-niche virality.

## Positioning

"Crypto, explained like a human." A small, opinionated desk that picks
**one** thing a day and makes it impossible to misunderstand. We are not
a wire service, not a signals group, and not a hype page.

Voice: direct, dry, specific. Numbers before adjectives. Admit uncertainty.
A little humour about market psychology; none about people's losses.

## The franchises

Rotate these; every post belongs to exactly one. Name the franchise on
the cover/first frame so returning viewers recognise the series.

1. **Holders, pay attention** (Reel, main slot, 3×/week)
   One token/protocol. Hook names the holder and the surprise/deadline in
   the first 2 seconds ("$X holders: the vote you ignored ends Friday").
   Then: what changed → why it matters → what to check → the catch.
2. **One number** (carousel, midday slot, 2×/week)
   A single surprising stat on slide 1, contrast on slide 2, mechanism
   on slide 3, "so what" + question on the last slide. Save-worthy.
3. **Money is catching up** (Reel, main slot, 1–2×/week)
   Evergreen explainer with a real-world analogy (wires vs video calls,
   approvals vs house keys). No news peg required; built to be saved
   and found via search months later.
4. **Every cycle** (meme/single image, midday slot, 1–2×/week)
   Original, relatable market-psychology humour. Short caption.
   This is the share engine; never punch down, never recycle others' memes.
5. **Smart money, honestly** (carousel, replaces a One number slot)
   Wallet/trending flow **with** liquidity, holder concentration and
   exit risk, plus a dated follow-up scorecard on last time's call.
   No token with unverifiable liquidity or a >1,000% move presented
   without that context. This replaces the old FOMO tables.
6. **The week onchain** (carousel, Sunday)
   The week's 5 moments, one per slide, plus "what we got wrong".

## Hooks that work here

- Name the audience: "$TAO holders…", "If you lend on Aave…"
- A deadline or a reversal: "wasn't supposed to happen until 2028"
- One number, contrasted: "$27.4B paper loss. $23.4B company."
- An analogy gap: "Video: 1 second. Your money: 5 business days."
- A confession: "Every cycle 😭" — identity beats information for shares.

Cover/first-frame text: 6–8 words maximum, readable at thumbnail size.
Caption: hook line, 3 takeaways, one genuine question, sources,
not-financial-advice note, 3–5 specific hashtags. Tag a project only
after verifying its handle.

## Daily run checklist

1. Read this playbook, `config.json`, `state/log.md`; check Instagram
   insights (7/30 days), recent posts, notifications, genuine comments.
2. Reply specifically to genuine comments (max 10); hide spam/scams.
   Follow at most 5 relevant, active accounts. No churn, no bait.
3. Research the last 24h (The Block, The Defiant, PANews, BlockBeats,
   primary protocol/exchange posts). Verify every number. Don't repeat
   a story from the last 48h without a material update.
4. Pick the franchise by weekday/slot; write the brief JSON; render with
   `render.py`; eyeball the cover at small size.
5. Publish midday item ~12:30 and main Reel ~20:00 HKT (schedule the
   Reel if the run is earlier), plus one Story with a question.
6. Log date, franchise, hook, URL, hypothesis in `state/log.md`.
   Report to the owner: links, yesterday's metrics, one learning.

## Editorial rules

- Focus: altcoins, DeFi, onchain data, market structure. Prefer
  smaller-but-growing stories when they're real; big caps only when the
  angle is genuinely new. Exclude stories mainly about USDT/USDC/XRP/TRON
  unless the mechanism is the story.
- Polymarket/Kalshi have no tokens: never $POLY/$KALSHI.
- No price predictions, guaranteed returns, "100x" framing, engagement
  bait, bought followers, DM spam, or copying other pages' content.
- Hacks/scams: lead with what users should do (revoke, withdraw, check),
  not with fear. Verify exploit numbers from primary/security sources.
- English only, unless a token name itself is Chinese.

## Metrics & iteration

Baseline (2 Jan 2027): 477 followers; 30d Views 321, Profile Visits 8,
Net followers −11, Shares 0, best post 10 Views.

Weekly (Sunday), compare against baseline and the prior week:
median Views/post by franchise, non-follower share of Views, Saves,
Shares, Profile Visits, Net followers. Kill or fix a franchise after
4 posts if its median Views and Saves/Shares both trail the account
median. Change **one** variable a week (hook style, slot time, length,
topic mix) so results are attributable. Bear-market context: most large
crypto pages shrank 0.2–0.7% in the 28 days to 31 Dec 2026, so flat is
beating the market; growth comes from franchises, not volume.

## Cadence verdict (2 Jan 2027): keep 2/day, as a 14-day test

Old cadence was already ~2.3 posts/day (69 in 30 days) for 321 Views —
about 4.7 Views/post, best post 10, Net followers -11, Shares 0. Volume
was never the constraint; format was. So 2/day is not "more", it is the
same volume reallocated: midday is a shareability lottery ticket
(meme / One number), evening Reel is the main event. Growers post at
least this often (@cryptowendyo ~4 Reels/day in Dec; @therollupco_
near-daily), while shrinking news pages post rarely or generically.

Keep both slots until 16 Jan 2027, then judge on data, not vibes:
- Keep 2/day if median Views/post >= 15 (~3x old) and Net followers >= 0.
- If midday median trails evening by >50% with no Saves/Shares edge,
  cut midday to Mon/Wed/Fri and spend the effort on Reel quality.
- If evening Reels trail midday, flip the slots (shareable at 20:00).
- Kill any franchise after 4 posts if Views and Saves/Shares both trail.

Known weaknesses to fix as we go:
1. No face/personality. Mitigate with voiceover narration on Reels
   (not silent text slides), a consistent radar visual identity, and
   first-person captions ("we checked", "we got this wrong").
2. Audience is PH/MX/IN/SG, not HK (0.4%). 12:30/20:00 HKT serves
   Asia well and Mexico badly; if non-follower Views skew Americas,
   move the evening slot later and test.
3. Following was 0. Follow the pages we learn from and the projects
   we cover (max 5/day); tag verified project handles and invite
   collabs on explainer Reels where the project benefits.
4. No Highlights yet. Once franchises have 3+ posts each, pin the best
   and build Highlights per franchise if the tooling allows.

## Approval-card budget

Instagram write actions are Ask-or-Decline only; there is no global
Allow, and the owner should not be clicking through batches of cards.
So: no routine following (only projects we cover/collab with, max
2/week, inside scheduled runs), replies batched into the scheduled
runs, and publishes kept to the two daily slots. Every card the owner
sees should be for something that actually moves the account.
