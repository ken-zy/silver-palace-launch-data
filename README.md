# silver-palace-launch-data

Community-maintained JSON datasets for **Silver Palace** (Pre-download: Live Dec 11, 2026 | Global Launch: Dec 14, 2026 at 11:00 UTC+8), sourced strictly from official broadcasts, Dec 11 Global Launch & PS5 FAQs, live store pages, and hands-on pre-download checks. Used by **[Silver Palace Lab](https://silverpalacelab.com/)** (an independent, ad-free web toolkit).

## Dec 11 Verified Pre-Download & Storage Summary

| Platform | Verified Download Size | Official FAQ Recommended Free Space | Key Notes |
| :--- | :--- | :--- | :--- |
| **Windows PC** | `233.14 MB` launcher + **`41.66 GB`** client (`v1.0.0.0`) | **`115 GB` SSD** | Official Launcher, Epic Games Store & Google Play Games on PC (no Steam). Launcher checks NVIDIA `596.49+`. Uninstall Dichotomy Beta first. |
| **Android** | `477 MB` Play Store + **`19.59 GB`** in-app | **`35 GB`** | Official min: `Android 12+`, `Snapdragon 8 Gen 1 / Dimensity 9000`, `8 GB RAM`. |
| **iOS / iPadOS** | `3.43 GB` App Store (`v1.0.2`) + **`19.27 GB`** in-app | **`40 GB`** | Official min: `iOS 16+`, `iPhone 13 Pro / A15+ iPad`, `6 GB+ RAM`. |
| **PlayStation 5** | Native PS5 Store pre-download | **`75 GB` SSD** | Link an email to your Elementa Account before linking PSN (Google/Facebook SSO cannot sign into PS5 directly; PSN unlink allowed once). |
| **macOS** | — | **Not supported** | Confirmed Dec 11: no native macOS or Mac App Store build (App Store listing is iOS/iPadOS only). |

## What's in This Repository

- `data/device-tiers.json` — Dec 11 official FAQ specs, hands-on preload sizes, and PC / Android / iOS chipset tiers (Windows PC, Android, iOS/iPadOS, PS5; macOS marked unsupported).
- `data/pity-and-f2p-1.0.json` — Official Dec 5 preview stream 50/80/100 banner parameters and Version 1.0 confirmed launch rewards (35M pre-registration milestone unlocked).
- `scripts/validate_data.py` — Lightweight validator checking pull totals, crystal math (160/pull), storage buffer arithmetic, and JSON integrity.

### Quick Validation

```bash
python3 scripts/validate_data.py
```

## Interactive Web Pages (`silverpalacelab.com`)

| Route | Purpose |
| :--- | :--- |
| `/` | Launch countdown & hub (`https://silverpalacelab.com/`) |
| `/pre-download-guide/` | Dec 11 verified sizes, official download links, PS5 FAQ (`https://silverpalacelab.com/pre-download-guide/`) |
| `/device-checker/` | PC / Android / iOS / PS5 specs & storage checker (`https://silverpalacelab.com/device-checker/`) |
| `/pity-calculator/` | 50/80/100 pity & 1.0 F2P pull planner (`https://silverpalacelab.com/pity-calculator/`) |
| `/banners/` | 1.0 Cinderella vs. Red Rose banner overview (`https://silverpalacelab.com/banners/`) |
| `/reroll-guide/` | Reroll odds & time estimate (`https://silverpalacelab.com/reroll-guide/`) |
| `/redeem-codes/` | Verified codes including `SILVERPALACE1214` (`https://silverpalacelab.com/redeem-codes/`) |
| `/web-event-guide/` | Mystery Unveiled web event guide (`https://silverpalacelab.com/web-event-guide/`) |
| `/ko/specs/` & `/ko/bm-calculator/` | Korean specs & BM calculators (`https://silverpalacelab.com/ko/specs/`, `https://silverpalacelab.com/ko/bm-calculator/`) |
| `/ja/` & `/zh-tw/` | Japanese & Traditional Chinese hubs (`https://silverpalacelab.com/ja/`, `https://silverpalacelab.com/zh-tw/`) |

## Reference Notes

- [Silver Palace 1.0 Launch Math (Substack)](https://silverpalacelab.substack.com/p/silver-palace-10-launch-math-can) — Breakdown of confirmed Dec 5 launch rewards vs. exploration estimates.
- [Modeling Hardware Compatibility & Multi-Threshold Pity Math with Static JSON (DEV)](https://dev.to/silverpalacelab/modeling-hardware-compatibility-multi-threshold-pity-math-with-static-json-3aaf) — Implementation notes on the JSON tiers and validator.

## Data Policy

*Disclaimer: Unofficial fan-maintained dataset. Not affiliated with Elementa or Silver Studio. All figures come from official announcements, store pages, or verified post-release testing. No datamined files are accepted.*
