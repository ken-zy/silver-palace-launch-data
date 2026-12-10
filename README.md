# silver-palace-launch-data

Community-maintained JSON datasets for **Silver Palace** (Pre-download: Dec 11, 2026 | Global Launch: Dec 14, 2026), sourced strictly from official broadcasts, store listings, and verified community checks. Used by **[Silver Palace Lab](https://silverpalacelab.com/)** (an independent, ad-free web toolkit).

## What's in This Repository

- `data/device-tiers.json` — PC, Android, iOS, PS5, and Apple Silicon Mac baseline specs & chipset tiers.
- `data/pity-and-f2p-1.0.json` — Official Dec 5 preview stream 50/80/100 banner parameters and Version 1.0 confirmed launch rewards.
- `scripts/validate_data.py` — Lightweight validator checking pull totals, crystal math (160/pull), storage buffer arithmetic, and JSON integrity.

### Quick Validation

```bash
python3 scripts/validate_data.py
```

## Interactive Web Pages (`silverpalacelab.com`)

| Route | Purpose |
| :--- | :--- |
| `/` | Launch countdown & hub (`https://silverpalacelab.com/`) |
| `/pre-download-guide/` | Dec 11 preload, launcher vs. Epic, storage buffer (`https://silverpalacelab.com/pre-download-guide/`) |
| `/device-checker/` | PC / mobile / Mac specs & storage checker (`https://silverpalacelab.com/device-checker/`) |
| `/pity-calculator/` | 50/80/100 pity & 1.0 F2P pull planner (`https://silverpalacelab.com/pity-calculator/`) |
| `/banners/` | 1.0 Cinderella vs. Red Rose banner overview (`https://silverpalacelab.com/banners/`) |
| `/reroll-guide/` | Reroll odds & time estimate (`https://silverpalacelab.com/reroll-guide/`) |
| `/redeem-codes/` | Verified codes including `SILVERPALACE1214` (`https://silverpalacelab.com/redeem-codes/`) |
| `/web-event-guide/` | Mystery Unveiled web event guide (`https://silverpalacelab.com/web-event-guide/`) |
| `/ko/specs/` & `/ko/bm-calculator/` | Korean specs & BM calculators (`https://silverpalacelab.com/ko/specs/`, `https://silverpalacelab.com/ko/bm-calculator/`) |

## Reference Notes

- [Silver Palace 1.0 Launch Math (Substack)](https://silverpalacelab.substack.com/p/silver-palace-10-launch-math-can) — Breakdown of confirmed Dec 5 launch rewards vs. exploration estimates.
- [Modeling Hardware Compatibility & Multi-Threshold Pity Math with Static JSON (DEV)](https://dev.to/silverpalacelab/modeling-hardware-compatibility-multi-threshold-pity-math-with-static-json-3aaf) — Implementation notes on the JSON tiers and validator.

## Data Policy

*Disclaimer: Unofficial fan-maintained dataset. Not affiliated with Elementa or Silver Studio. All figures come from official announcements, store pages, or verified post-release testing. No datamined files are accepted.*
