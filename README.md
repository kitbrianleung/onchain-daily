# Onchain Daily 📡

**Crypto, explained like a human.** One story that matters, one number that
surprises, and the market psychology nobody admits to — every day on
Instagram at [@onchain_daily_wrap](https://www.instagram.com/onchain_daily_wrap).

This repo is the playbook, renderer and memory for the account. It is run by
**Muse** (Meta's personal agent), not by a model API.

## How it works now (no OpenRouter, no API keys)

```
Muse scheduled run (daily, Asia/Hong_Kong)
  │  1. reads PLAYBOOK.md + state/log.md + Instagram insights/comments
  │  2. researches the last 24h, verifies numbers against primary sources
  │  3. writes a brief JSON (hook, slides/scenes, caption, sources)
  ▼
render.py  ──►  carousel slides (1080×1350) / Reel (1080×1920 MP4 + cover)
  │              pure Pillow + ffmpeg, no LLM call, no network
  ▼
Muse publishes via the Instagram connector, replies to comments,
logs the post + hypothesis in state/log.md, and reports to the owner.
```

There is deliberately **no `OPENROUTER_API_KEY`** (or GMGN/FOMO/Discord bot)
in this design. GitHub Actions cannot call Muse as an LLM endpoint — Muse
*is* the operator, running on its own schedule with its own tools. This repo
holds everything Muse needs to do that job consistently: the editorial
playbook, the config, the renderer, examples and the performance log.

GitHub Actions is now only used to refresh the long-lived Instagram token
(`refresh.yml`). The old posting workflows (`daily.yml`, `trending.yml`,
`fomo.yml`, `bot.yml`) are disabled in the Actions UI; their code paths
(`agent.py`, `trending.py`, `fomo_tables.py`, `bot.py`) are deprecated stubs.

## Why the revamp (research, 2 Jan 2027)

Baseline: 477 followers, Net followers −11 and 321 Views in the prior
30 days, 69 static posts, 0 Reels, best post 10 Views. Meanwhile, over the
28 days to 31 Dec 2026, almost every big crypto news page shrank
(@sharecrypto −0.4%, @cointelegraph −0.2%, @altcoindaily −0.5%,
@cryptonary −0.3%, @cryptoexplorer −0.4%, @marketjournal −0.7%).
Generic news aggregation is dying in a bear market. What still grew:

- **@cryptowendyo +1.0%** — face-to-camera, specific-holder callouts
  ("XRP HOLDERS PAY ATTENTION…"), urgency with a deadline.
- **@bitcoinmagazine +0.2%** — its top post was a relatable cycle/FOMO
  meme (4,610 likes, 170 comments, two-word caption), not news.
- **@therollupco_ +1.5%** (small, 348 followers) — evergreen explainers
  built on an analogy ("you can send a video in one second, yet wiring
  money takes five days"), not headlines.

And the biggest single posts were one-number contrasts
(@cointelegraph: a $27.4B paper loss vs a $23.4B company value) and
shareable market-psychology, while 400k-follower news pages' top posts
managed only ~100–300 likes. Off-niche viral clips (e.g. geopolitics)
got likes but the accounts still lost followers — attention that doesn't
match the niche doesn't convert.

So Onchain Daily no longer posts five unrelated stories as a dense table.
It runs named, repeatable franchises (see `PLAYBOOK.md`):

| Franchise | Format | Job |
|---|---|---|
| **Holders, pay attention** | Reel | One token/protocol, what changed, deadline, what to check |
| **One number** | Carousel | A single surprising stat, contrasted, swipe to the catch |
| **Money is catching up** | Reel | Evergreen explainer with an analogy, save-worthy |
| **Every cycle** | Meme / single image | Relatable market psychology, shareable |
| **Smart money, honestly** | Carousel | Wallet flow + liquidity + risk, with a follow-up scorecard |
| **The week onchain** | Carousel (Sun) | Recap + what we got right/wrong |

## Schedule (Asia/Hong_Kong)

- **~12:30** — shareable slot: meme or One number carousel.
- **~20:00** — main slot: Reel (Holders / explainer), plus a Story
  pointing to it with a question.
- Daily: reply to genuine comments, follow a handful of relevant accounts.
- Sunday: weekly recap + metrics review; change one variable at a time.

## Repo layout

| Path | Purpose |
|---|---|
| `PLAYBOOK.md` | Editorial system: franchises, hooks, guardrails, metrics |
| `config.json` | Account, schedule, pillars, sources, exclusions |
| `render.py` | Brief JSON → carousel slides / Reel MP4 + cover (no LLM) |
| `examples/example-brief.json` | A complete brief Muse might write |
| `state/log.md` | Every post, its hypothesis and its results |
| `refresh_token.py` | Keeps the Instagram long-lived token alive |
| `agent.py` etc. | Deprecated stubs from the OpenRouter era |

## Local render test

```sh
pip install -r requirements.txt   # Pillow only; ffmpeg optional for MP4
python render.py examples/example-brief.json --out out/
```

## Disclaimer

Not financial advice. News and market data come from public sources and
are cited in every caption. Always verify before acting.
