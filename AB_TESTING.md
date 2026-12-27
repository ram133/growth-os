# Free A/B Testing for Share Messages

Implemented in GuammenBot (`src/index.js` → `showRefer`).

## How it works (zero cost)

- Stable variant per user: `Number(user_id) % 2 === 0` → variant **A**, else **B**.
- Variant is tagged in the tracked channel (`tg-a` or `tg-b`).
- Existing `/referstats` and click tables already break out by channel, so conversion by variant appears automatically.

## Current variants

- **A**: Original longer message (polls, trivia, streaks, Digital Factory credit, island voice).
- **B**: Shorter direct message (quick free polls, both get bonus points after 3).

## How to read results

1. Users run `/refer` — they see their variant.
2. Check `/referstats` (or admin stats) for channels `tg-a` vs `tg-b`.
3. Compare clicks → joins → 3-poll completions for each variant.
4. Keep the better one, or add more variants later the same way.

No new tables, no external analytics, no paid services. Fully inside the free Workers + D1 setup.
