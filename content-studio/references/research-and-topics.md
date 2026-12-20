<!-- freshness: verified=2026-12-09 ttl=120 topic=research-and-topics -->
# Research and topics: how to search ANY content, verify it, and turn it into reel ideas (2026-12-09)

Use this before writing any topical / news / "what should I post" script. It decides WHAT is true and current;
`value-scripting.md` decides the angle, `script-craft.md` builds the script, `social-copy-playbook.md` §10 packages it.
Distilled (not copied) from the installed Ootto skills `trend-spotter`, `content-research`, `hashtag-keyword-research`,
`social-listening`, `competitor-teardown`, plus what worked in the Dec 2026 tech + ecommerce reel batches.

---

## 1. Pick the research type first
| The user wants | Research type | Go to |
|---|---|---|
| "current news / hot topics / ongoing trends" for scripts | **News scan** | §2 + §4 |
| "what's working in my niche / for @creator" | **Outlier study** (formats, not news) | §5 |
| "is this trend worth doing" | **Trend fit** | §6 |
| "what are people asking / complaining about" | **Audience listening** (comments, DMs, reviews, Reddit) | `social-listening`, `comment-mining` skills |
| "how do I get found" | **Search / keyword research** | §7 |
| a fact inside a script the user wrote | **Fact check** | §3 |

Always confirm TODAY's date first (session env) and treat "current" as **the last 7-14 days**. Older = say so.

## 2. Search ladder (cheap -> deep), what actually works on this setup
1. **WebSearch, mode "standard"** - default. Several queries in ONE turn, each a different angle:
   `"<sector> news <exact date>"`, `"<sector> news this week <month year>"`, `"<company> <event> <month year>"`,
   India angle (`"India D2C / quick commerce news <month year>"`), plus the sector you are NOT focused on (to stay broad).
2. **WebSearch, mode "extended"** - only for thin/outdated results, niche facts, very recent events, multi-step research.
3. **Chrome (claude-in-chrome MCP)** - load all tools in ONE ToolSearch call, `tabs_context_mcp` first, own new tab,
   close it at the end. Pages that worked:
   - **Techmeme** `techmeme.com` - today's top tech stories + which X accounts are posting about each (the best X proxy).
   - **Google Trends** `trends.google.com/trending?geo=IN&hours=168&category=18` (India, 7 days, Technology; swap
     `geo=US`, `category=` as needed) - real search volume, shows what people actually type.
   - Trade roundups: Practical Ecommerce "New Ecommerce Tools <date>", Retail Insider daily synopsis, Agile Brand Guide
     daily MarTech news, ppc.land, Search Engine Land/Journal, Inc42 / Entrackr / Moneycontrol (India).
   - `get_page_text` is enough for text pages; screenshots are rarely needed.
4. **X (Twitter)** - x.com loads BLANK in Chrome unless the user is logged in there; `agent-reach` (X, Reddit, YouTube,
   LinkedIn search) is NOT installed on the laptop (`agent-reach: command not found`). Options, in order: Techmeme's X
   column; `WebSearch` with `allowed_domains: ["x.com"]`; ask the user to log into X in Chrome; single public posts via
   `cdn.syndication.twimg.com/tweet-result?id=<id>&token=4` (production-lessons). Don't install agent-reach without asking.
5. **Primary source last, always** - the company newsroom / filing / official blog for every number you will SAY.

## 3. Verification rules (blocking)
- Every spoken number or claim: **2 independent sources, or 1 primary source**. Single secondary source = say "reportedly"
  in chat and avoid it in the VO, or drop it.
- **Date check:** aggregators mislabel ages (a "Dec 8" item can be 3 years old). If the newest source is months old,
  the topic is NOT current - say so and replace it (user: "are these topics on current news... change if not").
- **Name check:** if search can't find a product name the aggregator used (e.g. a new launch), find the launch post itself
  before using the name; otherwise describe it without the name.
- Drop anything you can't confirm and list it under "Dropped (couldn't verify)" so the user sees the filter worked.
- Scripts may simplify ("Europe") only where the source supports it; keep the exact figures (21% -> 2%).
- Sources go to the USER in chat (references list at the end). **Never into the posted copy** (social-copy §10).

## 4. Topical reel ideation (the format the user approved, Dec 2026)
1. Research broad first (tech, ecommerce, AI, India, marketing platforms, payments, logistics, creator economy) - the
   user complained when every idea was AI. Then narrow to what they asked ("tech + ecommerce").
2. Never repeat a topic already in a delivered batch (check the last Excel/txt on the Desktop).
3. Present **ideas only** (the number they asked for, + 2 backups), as points:
   - **Title + news date**
   - **What happened** (2-3 lines, real numbers)
   - **Hook** (spoken, frame 0, <= 12 words)
   - **Funny beat** (ONE line, true)
   - **Lesson** for a founder / marketer / D2C seller (value-first, non-technical)
   - flag time-sensitive ones ("post before Dec 14")
   then "Dropped (couldn't verify)", then **References** with links at the end.
4. **Wait for "yes"** before scripts / Excel (user rule). Then build with `script-craft.md` §10 and package with
   `social-copy-playbook.md` §10 (Excel via `scripts/copy_pack_xlsx.py`).

Good topical angles (each maps news -> a business lesson): record numbers (when/why it happened), a giant leaving or
entering a channel (what it means for your ad costs), a new AI tool (what changes + the platform rule that bites),
friction removed (fewer steps = more buyers), cost blow-ups (price your features), naming a moment (owned events).

## 5. Outlier study (from `content-research` / `competitor-teardown`)
1. Get 15-30 recent posts with view counts (user-pasted list, Composio Instagram, or sandcastles.ai if connected).
2. Ratio each post to the account's **median**; >= 2-3x median = outlier.
3. For each outlier: hook (first 2 s), format/structure, pacing, retention device -> hand to `reel-analyzer` for
   frame-by-frame when a file/link exists.
4. Output: the spikes (x median), why they worked, the repeatable pattern, 3 ORIGINAL ideas for the user's niche.
   Never clone the reference's look or words (feedback: no literal copying).

## 6. Trend fit (from `trend-spotter`)
For each recurring format seen in 10-20 real recent examples: the emotional job it does (relief, status, FOMO, proof) ->
mark **TAKE IT / ADAPT IT / SIT IT OUT** for this brand with a reason -> for TAKE IT write the hook + opening shot ->
list what is **fading** (past peak). Rank by fit, not views. No real examples = no trend; say so.
Trend videos: the trend's look is a costume, map a real mechanic to a real feature (production-lessons, GTA 6 rule).

## 7. Search keywords (from `hashtag-keyword-research`)
Captions, on-screen text (OCR) and the spoken transcript are all indexed. Per reel decide:
1. **The search to win** - the phrase a real person types ("what is green monday", "temu google ads").
2. **Spoken keyword** - say that phrase in the VO once.
3. **Caption keyword** - in the first caption line / YouTube title.
4. Tags: core set (reused every post in the series) vs rotating set (per topic); tiered broad / mid / niche;
   no banned, spammy or off-fit tags; relevance beats volume. Use Google Trends (§2.3) to pick between two phrasings.
