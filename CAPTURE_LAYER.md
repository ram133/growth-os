# Capture Layer — Detailed Design

The Capture Layer turns organic interest into measurable, rewardable actions using only free infrastructure.

## Primary mechanisms

### 1. GuammenBot (Cloudflare Workers + D1 free tier)
- **Tracked referral links**: `GET /r/:code/:channel`
  - Logs non-PII click data (code, referrer, channel, short UA hash) to `referral_clicks` table.
  - Immediately 302-redirects to `https://t.me/<bot>?start=ref_<CODE>_<channel>`.
- **Reward logic**:
  - After a referred user completes 3 polls, referrer gets +3 points, new user gets +2 points.
  - Bypasses daily point cap so referral rewards are never lost.
  - One-time milestones: 3 referrals (+5), 5 (+10 + freeze), 10 (+20 + freeze).
- **Anti-fraud** (free, local):
  - Daily rewarded-referral velocity cap (5 per ChST day).
  - Fast-completion timing check (< 30s from join to 3 polls) → flag for admin review.
  - Self-referral blocks.
- **User-facing commands**: `/refer`, `/referstats` (shows clicks, conversion, pending progress).
- **Storage**: D1 tables `users`, `referral_events`, `referral_clicks`, `fraud_flags` with indexes for free-tier efficiency.

### 2. Affiliates27bot
- Open-source Telegram affiliate/referral system.
- Users get personal referral links.
- Points, leaderboards, and deal catalog.
- Same free-tier philosophy (no paid external services).

### 3. Cross-linking from Attraction Layer
- READMEs and growth-os hub point users to the bots.
- Daily content (NEWS) and activity keep traffic flowing into the capture points.

## Data flow (free only)

1. User clicks tracked link or uses `/refer` inside bot.
2. Click logged in D1 (or equivalent free store).
3. User starts bot with referral code.
4. After qualifying actions (e.g. 3 polls), rewards issued.
5. Stats available via bot commands or admin tools.
6. Points can later be redeemed in the Conversion Layer.

## Free-tier guardrails
- Cloudflare Workers: 100k requests/day.
- D1: 5M reads, 100k writes/day, 5 GB storage.
- Telegram rate limits respected with spacing and retries.
- No external paid analytics or tracking services.

## Current status
- GuammenBot referral system (including click tracking and milestones) is implemented and documented in its README.
- Affiliates27bot provides a parallel affiliate path.
- Both are linked from the growth-os hub and key READMEs.

This layer stays fully inside free infrastructure while giving clear, trackable paths from interest to rewards.
