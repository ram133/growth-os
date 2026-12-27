# Referral Conversion Optimization (Free)

Current GuammenBot flow: tracked link → user starts bot → completes 3 polls → referrer +3 / new user +2 points. `/referstats` already shows clicks, conversion, and pending progress.

## Free levers to raise conversion

### 1. Reduce friction for the first 3 polls
- After a referred `/start`, immediately surface the next poll with a clear "complete 3 polls to unlock referral bonus" message.
- Make the first poll especially short and relevant (Guam/Pacific youth topic).
- Show a progress bar or simple "1/3, 2/3, 3/3" after each poll answer.

### 2. Improve the share message
- `/refer` should output a ready-to-paste message that includes:
  - What the bot does in one sentence
  - The tracked link
  - The exact reward ("you and your friend both get points after 3 polls")
- Add a one-tap share button that pre-fills the message.

### 3. Nudge pending users
- When a referred user has 1 or 2 polls done, send a lightweight reminder (or show it on next interaction) with remaining count.
- `/referstats` already lists pending progress — make sure referrers see it clearly so they can follow up personally.

### 4. Channel-specific tracking
- Use the existing `/r/:code/:channel` format for every place you share (reddit, telegram-group, showhn, etc.).
- Review per-channel conversion in `/referstats` and double down on the channels that convert.

### 5. Milestone visibility
- Surface the next milestone (3 / 5 / 10 referrals) in `/refer` and `/referstats` so users know the bigger rewards are close.

## Measurement (already free)
- Tracked clicks vs. 3-poll completions = conversion rate
- `/referstats` and admin `/stats` + `/viral` for K-factor
- No external analytics required

## Quick free actions
1. Update the `/refer` response text to be more specific about the 3-poll reward.
2. Ensure new referred users see a clear first poll + progress indicator.
3. Share only via tracked channel links and check which channels convert best.
4. Keep daily activity and README cross-links so more people reach the bot in the first place.

All of the above stays inside the existing free Cloudflare Workers + D1 setup.
