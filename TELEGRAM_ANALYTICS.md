# Telegram Bot Analytics (Free)

Analytics for GuammenBot and Affiliates27bot run entirely inside free tiers (D1 + bot commands). No external paid analytics services.

## GuammenBot analytics surface

### User-facing
- `/referstats` or `/refstats`
  - Tracked clicks
  - Conversion rates
  - Per-channel breakdown
  - Pending friends progress (0/3, 1/3, 2/3 polls)
  - Total referral points and milestone rewards

### Admin-only (requires numeric ID in `ADMIN_IDS`)
- `/stats` — users, onboarded count, poll answers, referrals, tracked clicks, pending redemptions, open fraud flags
- `/viral` or `/kfactor` — computes and records K-factor in `viral_metrics`
- `/flags` — open automated anti-fraud flags
- `/pending` — pending Digital Factory redemptions

### Underlying data (D1)
- `referral_clicks` — every tracked link click
- `referral_events` — reward events
- `fraud_flags` — velocity and timing anomalies
- `viral_metrics` — K-factor snapshots
- Standard user and poll tables for engagement metrics

## Affiliates27bot
- Provides its own points, leaderboard, and referral stats inside the bot.
- Same free-only constraint.

## How to analyze

1. Use the bot commands above for live numbers (no external dashboard required).
2. For deeper queries, run read-only SQL against the D1 database via `wrangler d1 execute` (free).
3. K-factor and fraud flags give early warning of growth quality and abuse.
4. All metrics stay inside the free Cloudflare Workers + D1 limits.

## Key free metrics to watch
- Tracked clicks vs. successful 3-poll completions (conversion)
- K-factor trend (`/viral`)
- Fraud flag volume
- Redemption rate
- Daily active users via poll/trivia activity

This keeps analytics fully free, private, and under your control.
