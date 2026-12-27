# Conversion Layer — Detailed Design

The Conversion Layer turns points and referral activity into real value while staying 100% free-tier.

## Primary paths

### 1. Point Redemption (GuammenBot)
- Users accumulate points from polls, streaks, referrals, and milestones.
- `/redeem` command: spend points for Digital Factory credit (minimum 5 points / 5 polls).
- Generates a redemption code stored in the `redemptions` table.
- Admin commands: `/pending` to list, `/fulfill <code>` to mark complete and notify the user.
- `/myrewards` lets users see their codes.
- All stored and processed inside D1 free tier — no external payment processors required for the point side.

### 2. Affiliate / Referral Commissions (Affiliates27bot + GuammenBot)
- Users share tracked referral links.
- Successful referrals earn points (or direct affiliate credit depending on the bot).
- Points or commissions can be redeemed for digital products, deals catalog items, or tracked for later payout.
- Leaderboards and stats encourage continued sharing.

### 3. Soft optional paths (not required for the free core)
- GitHub Sponsors link present in READMEs.
- $1/min live sessions via the services repo (optional upsell).
- These are secondary; the primary engine works without them.

## Data flow

1. Capture Layer issues points for qualifying actions.
2. User reaches redemption threshold or affiliate milestone.
3. Bot generates a code or records the conversion.
4. Admin (or automated free process) fulfills with a Digital Factory product, template, credit, or affiliate deal.
5. User receives value → more likely to share again → feeds back into Attraction and Capture.

## Free-tier characteristics
- No paid payment gateways required for the core point/redemption loop.
- Redemption records live in D1.
- Digital Factory products themselves are free or open-source items hosted on GitHub.
- Affiliate deals can point to free offers or partner programs that pay commissions externally.

## Current status
- GuammenBot redemption flow (`/redeem`, `/myrewards`, admin fulfill) is implemented and documented.
- Affiliates27bot provides the parallel affiliate conversion path.
- Both are linked from the growth-os hub and key project READMEs.
- Digital Factory catalog supplies the actual free/paid-ready products that points can unlock.

The Conversion Layer closes the free loop: interest becomes points, points become value, value drives more sharing — all without leaving free infrastructure.
