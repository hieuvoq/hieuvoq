# Profile cards

Run `python3 scripts/profile.py` from the repository root to render four SVGs in `dist/`. The script uses the Python standard library and reads GitHub’s public contribution calendars without authentication. Each account has its own 365-day total and active-day count. Each chart scales 12 weekly totals to its own peak. The snake hunts across the work account’s last 112 days. Four or five stars are visible at once. More active days attract food more often and pulse more brightly. A star disappears when the head reaches it, and another appears elsewhere after a short delay. The daily date seeds the same loop for all four cards. The animation uses only SVG and respects reduced motion.

Run `python3 -m unittest discover -s scripts` to check the chase logic.

The [workflow](../.github/workflows/profile.yml) runs daily at 23:23 UTC and can also run manually on main. It publishes only to `codex/profile-assets`. If calendar parsing fails, the previous cards stay in place.

The layout takes inspiration from [tuanha-98](https://github.com/tuanha-98/tuanha-98). Brand icons come from [Simple Icons 15.16.0](https://github.com/simple-icons/simple-icons/tree/15.16.0/icons) under [CC0](https://github.com/simple-icons/simple-icons/blob/15.16.0/LICENSE.md). Trademarks belong to their respective owners.
