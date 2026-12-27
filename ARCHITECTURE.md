# Digital Factory Growth OS — Architecture

**Zero-cost, free-tier only.** Designed to attract interest and generate revenue through organic discovery, referrals, and compounding activity.

## High-level flow

```
Free Content & Tools (NEWS, bots, kits, repos)
        ↓
Organic Discovery (GitHub search, topics, READMEs, activity)
        ↓
Referral Capture (Telegram bots with tracked links)
        ↓
Points / Rewards / Affiliate commissions
        ↓
Compounding (more stars, more shares, more activity)
```

## Layers (all free)

### 1. Attraction Layer
- **NEWS** repo + GitHub Pages: daily high-signal content via free Actions (6 AM ChST).
- **Improved READMEs + topics** across ram133 repos for GitHub search.
- **Daily activity workflows** (timestamp commits) on key repos.
- **Cross-links** from every major README back to this Growth OS hub.

### 2. Capture Layer
- **GuammenBot** (Cloudflare Workers + D1 free): polls, points, referral tracking (`/r/:code/:channel`).
- **Affiliates27bot**: affiliate/referral system with points and leaderboards.
- Tracked links that log clicks without paid services.

### 3. Conversion Layer
- Point redemption for Digital Factory products.
- Affiliate commissions flowing through the bots.
- Soft paths to GitHub Sponsors or $1/min sessions (optional, not required).

### 4. Compounding Layer
- Consistent free activity keeps repos visible.
- Stars + Watchers create free notification loops.
- Cross-posting free content (via existing cross-post-automation patterns).
- This growth-os repo as the single index that everything points to.

## Current components (live)

| Component | Status | Free stack |
|-----------|--------|------------|
| growth-os hub | Live | GitHub README |
| NEWS | Live | GitHub Actions + Pages |
| GuammenBot | Live | Cloudflare Workers + D1 |
| Affiliates27bot | Live | Telegram + free backend |
| OpenClaw fork | Live | Local + daily workflow |
| digital_factory | Live | GitHub Pages catalog |
| Daily activity workflows | Active on select repos | GitHub Actions |

## Extension points (still free)

- Add more daily activity workflows to additional ram133 repos.
- Standardize a short "Growth OS" footer on more READMEs.
- Simple free GitHub Pages version of this hub if desired.
- Lightweight free content syndication using existing cross-post tools.

**Prime directive preserved:** every piece uses only free tiers and open infrastructure.
