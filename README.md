# silver-palace-launch-data

Community-maintained JSON datasets for **Silver Palace** (Pre-download: Live Dec 11, 2026 | Global Launch: Dec 14, 2026 at 11:00 UTC+8), sourced strictly from official broadcasts, Dec 11 Global Launch & PS5 FAQs, Dec 12 4-language Version 1.0 Calendar & probability notices, live store pages, and hands-on pre-download checks. Used by **[Silver Palace Lab](https://silverpalacelab.com/)** (an independent, free, no-login, no pop-up ads web toolkit). Studio updates: [@GachaToolLab](https://x.com/GachaToolLab).

## Dec 12 Official Version 1.0 Calendar, Resets & Rates

- **Server Resets**: Daily at **`04:00` server time**; Weekly on **Monday `04:00` server time** (confirmed via *Truthfinder's Warrant* official notice).
- **1.0 Limited 5★ Rates**: **`0.4%` base**; consolidated rate with pity: **`1.4%`** on Limited Character banners (100 hard pity, carries over, off-banner 5★ does not reset) and **`1.5%`** on Limited Motive banners (80 hard pity).

| Window (UTC+8 unless noted) | Milestone / Event | Key Notes |
| :--- | :--- | :--- |
| Ends **Dec 13, 23:59** | *Mystery Unveiled* Web Pre-Draw | Drawing ends Dec 13; two-step web inventory claim open **Dec 14 11:00 – Dec 29 10:00**. |
| **Dec 14, 11:00** (`12:00 KST/JST`) | Global Launch + *Opening Sign In* + *Fortnight of Deduction* | 10 limited pulls from Opening Sign In; free 5★ **Cynthia II** + signature Motive over 14 days. |
| **Dec 14 – Dec 21, 23:59** | Redeem Code `SILVERPALACE1214` | `1,600` Reactor Crystals (10 pulls) + bonus items; still the only valid universal code after Dec 12 JP pre-launch stream. |
| **Dec 14 – Jan 4, 11:59** | 1.0 Phase 1: *The Ant's Revenge* (**Cinderella**) | Limited Character (100 hard pity) + *The Burning Stone Mystery* Motive (80 hard pity). |
| **Jan 4, 12:00 – Jan 25, 05:59** | 1.0 Phase 2: *The Rose Upon the Rood of Blood* (**Red Rose**) | Limited Character (100 hard pity) + *The Bloodbath Mystery* Motive (80 hard pity). |
| **Dec 14 – Jan 25, 05:59** | *Starlight Gleaning* (Cosmetic Pool) | **First draw FREE**, zero combat stats (F2P: claim the free draw and stop). |
| **Dec 14 – Feb 17, 03:59:59** | *Truthfinder's Warrant* (Battle Pass) | Paid unlock closes at `02:59:59` server time on Feb 17. |
| **Jan 25, 2027** | Version 1.1: *Of Bygone Dreams and First Snow* | Debuts new 5★ **Bunsen** (`분젠` / `ブンゼン` / `絆生`). |

## Dec 14 Launch-Day Checks

- **160 Crystals/pull is the 1.0 rate (not CBT2 360).** Older Dichotomy Beta charts quote 360 Crystals per pull (36,000 for 100 pity). Version 1.0 uses **160 Reactor Crystals per pull** (16,000 for the 100-pull limited guarantee). An off-banner 5★ on the limited character banner does not reset that 100-pull counter.
- **PC Dec 13 pre-launch patch:** about **13 GB** on top of the Dec 11 `41.66 GB` base client. Re-open the official launcher before servers go live. Unpack peak is still **115 GB** free SSD.
- **Local Pull Tracker & Day-3 Updates (238 indexable pages across EN/KO/JA/ZH-TW):** free, no-login, 4-banner history in the browser (`localStorage` + JSON backup), plus **36 verified fixed safe passwords** (`9999` Act IV Tiger's Lair & `9742` South Church Sewer) and the **240 Vitality + 300 Free-Time Schedule** dual reset timer.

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
- `data/pity-and-f2p-1.0.json` — Official 50/80/100 banner parameters, Dec 12 disclosed rates (`0.4%` base / `1.4%` char / `1.5%` motive), server resets (`04:00`), and Version 1.0 confirmed launch rewards.
- `data/events-calendar-1.0.json` — Dec 12 official 4-language Version 1.0 event deadlines, banner cutover schedule, *Starlight Gleaning* free first draw, *Truthfinder's Warrant*, and Version 1.1 (*Bunsen*) date.
- `scripts/validate_data.py` — Lightweight validator checking pull totals, crystal math (160/pull), disclosed rates, calendar integrity, and storage buffer arithmetic.

### Quick Validation

```bash
python3 scripts/validate_data.py
```

## Interactive Web Pages (`silverpalacelab.com`)

| Route | Purpose |
| :--- | :--- |
| `/` | Launch countdown & hub (`https://silverpalacelab.com/`) |
| `/pull-tracker/` | Local 4-banner pull tracker, no login (`https://silverpalacelab.com/pull-tracker/`) |
| `/ko/pull-tracker/` | Korean pull tracker (`https://silverpalacelab.com/ko/pull-tracker/`) |
| `/ja/pull-tracker/` | Japanese pull tracker (`https://silverpalacelab.com/ja/pull-tracker/`) |
| `/zh-tw/pull-tracker/` | Traditional Chinese pull tracker (`https://silverpalacelab.com/zh-tw/pull-tracker/`) |
| `/events/` | 1.0 Official Events Calendar with local timezone conversion & `.ics` export (`https://silverpalacelab.com/events/`) |
| `/pre-download-guide/` | Dec 11 verified sizes, official download links, PS5 FAQ (`https://silverpalacelab.com/pre-download-guide/`) |
| `/device-checker/` | PC / Android / iOS / PS5 specs & storage checker (`https://silverpalacelab.com/device-checker/`) |
| `/pity-calculator/` | 50/80/100 pity & 1.0 F2P pull planner (`https://silverpalacelab.com/pity-calculator/`) |
| `/banners/` | 1.0 Cinderella vs. Red Rose banner overview (`https://silverpalacelab.com/banners/`) |
| `/reroll-guide/` | Reroll odds & time estimate (`https://silverpalacelab.com/reroll-guide/`) |
| `/redeem-codes/` | Verified codes including `SILVERPALACE1214` (`https://silverpalacelab.com/redeem-codes/`) |
| `/vitality-timer/` | [Client-side 4-timezone daily reset & vitality recovery timer](https://silverpalacelab.com/vitality-timer/) |
| `/cases/safe-codes/` | [Spoiler-free 36-safe password lookup index for Silvernia (incl. Act IV `9999` & Sewer `9742`)](https://silverpalacelab.com/cases/safe-codes/) |
| `/web-event-guide/` | Mystery Unveiled web event guide (`https://silverpalacelab.com/web-event-guide/`) |
| `/ko/codes/` & `/ko/reroll-guide/` | Korean [live redeem codes](https://silverpalacelab.com/ko/codes/) & [reroll guide](https://silverpalacelab.com/ko/reroll-guide/) |
| `/ko/events/`, `/ko/specs/`, `/ko/bm-calculator/` | Korean events calendar, specs & BM calculators (`https://silverpalacelab.com/ko/events/`, `https://silverpalacelab.com/ko/specs/`, `https://silverpalacelab.com/ko/bm-calculator/`) |
| `/ja/`, `/ja/codes/`, `/ja/vitality-timer/` & `/ja/events/` | Japanese hub (`https://silverpalacelab.com/ja/`), [redeem codes](https://silverpalacelab.com/ja/codes/), [vitality & reset timer](https://silverpalacelab.com/ja/vitality-timer/) & 1.0 events calendar (`https://silverpalacelab.com/ja/events/`) |
| `/zh-tw/` & `/zh-tw/events/` | Traditional Chinese hub & 1.0 events calendar (`https://silverpalacelab.com/zh-tw/`, `https://silverpalacelab.com/zh-tw/events/`) |
| `/banner-roadmap/` | Version 1.0–1.1 banner schedule & Bunsen archive (`https://silverpalacelab.com/banner-roadmap/`) |
| `/motives-weapons/` | Official 5★ & 4★ Motives & weapon-category reference (`https://silverpalacelab.com/motives-weapons/`) |
| `/cloud-mac-linux/` | GeForce NOW, Mac & Linux cloud play status (`https://silverpalacelab.com/cloud-mac-linux/`) |
| `/crash-fix-troubleshooting/` | Launch crash, shader compile & UE5 troubleshooting (`https://silverpalacelab.com/crash-fix-troubleshooting/`) |
| `/gacha-unlock-rewards/` | First-30-minute gacha unlock milestone & early crystal claims (`https://silverpalacelab.com/gacha-unlock-rewards/`) |
| `/ko/` | Korean hub (`https://silverpalacelab.com/ko/`) |

## Related Companion Mirrors & Technical Notes

- [`gacha-pity-math` on npm](https://www.npmjs.com/package/gacha-pity-math) — Zero-dependency JS/TS library implementing the 50/80/100 pity carry-over and off-banner rules modeled in this dataset.
- [Launch-Day Survival Guide (beehiiv)](https://gachatoollab.beehiiv.com/p/silver-palace-launch-day-survival-guide-13-gb-pc-patch-ps5-login-rules-160-vs-360-fact-check-local-p) — Compact field note covering the 13 GB PC pre-launch patch, PS5 login rules, and the 160 vs. 360 crystal rate check.
- [Launch Utility Kit Notes (beehiiv)](https://gachatoollab.beehiiv.com/p/silver-palace-launch-utility-kit-ps5-glossary-tierlist-pegasus) — Summary of PS5 account binding steps, 1.0 terminology glossary, tier list maker, and Pegasus movement tips.
- [GachaToolLab Public Channel (Telegram)](https://t.me/s/GachaToolLab) — Short release-window change logs when live codes, timers, or banner notices update.

## Reference Notes

- [Silver Palace 1.0 Launch Math (Substack)](https://silverpalacelab.substack.com/p/silver-palace-10-launch-math-can) — Breakdown of confirmed Dec 5 launch rewards vs. exploration estimates.
- [Modeling Hardware Compatibility & Multi-Threshold Pity Math with Static JSON (DEV)](https://dev.to/silverpalacelab/modeling-hardware-compatibility-multi-threshold-pity-math-with-static-json-3aaf) — Implementation notes on the JSON tiers and validator.

## Data Policy

*Disclaimer: Unofficial fan-maintained dataset. Not affiliated with Elementa or Silver Studio. All figures come from official announcements, store pages, or verified post-release testing. No datamined files are accepted.*
