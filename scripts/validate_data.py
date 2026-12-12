#!/usr/bin/env python3
"""Lightweight validator for silver-palace-launch-data JSON datasets."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def load_json(rel_path: str) -> dict:
    path = ROOT / rel_path
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def validate_device_tiers(data: dict) -> None:
    pc = data["platforms"]["windows_pc"]
    storage = pc["storage"]
    expected_peak = storage["installed_gb"] + storage["unpack_buffer_gb"]
    assert storage["peak_required_gb"] == expected_peak == 115, (
        f"PC peak storage mismatch: {storage['peak_required_gb']} != {expected_peak} (expected 115)"
    )
    assert storage["verified_preload_download_gb"] == 41.66, (
        f"PC verified preload download mismatch: {storage['verified_preload_download_gb']}"
    )
    assert pc["minimum"]["ram_gb"] == 12, "PC minimum RAM should be 12 GB (Dec 11 official FAQ)"
    assert data["platforms"]["android"]["minimum"]["ram_gb"] == 8, (
        "Android minimum RAM should be 8 GB"
    )
    assert data["platforms"]["android"]["storage"]["free_required_safe_gb"] == 35, (
        "Android recommended free storage should be 35 GB"
    )
    assert data["platforms"]["ios_ipados"]["minimum"]["os"] == "iOS 16+", (
        "iOS minimum OS should be iOS 16+ (Dec 11 official FAQ)"
    )
    assert data["platforms"]["ios_ipados"]["storage"]["free_required_safe_gb"] == 40, (
        "iOS recommended free storage should be 40 GB (Dec 11 official FAQ)"
    )
    assert data["platforms"]["ps5"]["storage_estimated_gb"] == 75, (
        "PS5 recommended storage should be 75 GB (Dec 11 official FAQ)"
    )
    assert data["platforms"]["macos"]["native_support"] is False, (
        "macOS should be marked unsupported (confirmed Dec 11)"
    )
    assert len(data["mobile_soc_tiers"]) >= 10, "Expected mobile SoC tiers list"
    assert len(data["pc_gpu_tiers"]) >= 8, "Expected PC GPU tiers list"

    mobile_ids = [item["id"] for item in data["mobile_soc_tiers"]]
    gpu_ids = [item["id"] for item in data["pc_gpu_tiers"]]
    assert len(mobile_ids) == len(set(mobile_ids)), "Duplicate mobile SoC IDs"
    assert len(gpu_ids) == len(set(gpu_ids)), "Duplicate PC GPU IDs"


def validate_pity_and_f2p(data: dict) -> dict[str, float]:
    cost = data["currency"]["cost_per_pull"]
    assert cost == 160, f"Expected 160 crystals per pull, got {cost}"

    rules = data["pity_rules"]
    assert rules["novice_beginner_banner"]["hard_pity"] == 50
    assert rules["standard_character_banner"]["hard_pity"] == 80
    assert rules["motive_weapon_banner"]["hard_pity"] == 80
    assert rules["motive_weapon_banner"]["base_five_star_rate"] == 0.004
    assert rules["motive_weapon_banner"]["consolidated_rate_with_pity"] == 0.015
    assert rules["limited_character_banner"]["hard_pity"] == 100
    assert rules["limited_character_banner"]["base_five_star_rate"] == 0.004
    assert rules["limited_character_banner"]["consolidated_rate_with_pity"] == 0.014
    assert rules["cosmetic_pool"]["first_draw_free"] is True
    assert rules["cosmetic_pool"]["combat_stats"] is False
    assert data["server_resets"]["daily"] == "04:00 server time"
    assert data["server_resets"]["weekly"] == "Monday 04:00 server time"

    rewards = data["confirmed_launch_rewards"]
    confirmed_crystals = rewards["event_crystals"] + rewards["redeem_code"]["crystals"]
    confirmed_limited_pulls = rewards["limited_tickets"] + (confirmed_crystals / cost)
    assert abs(confirmed_limited_pulls - 46.25) < 1e-9, (
        f"Expected 46.25 confirmed limited pulls, got {confirmed_limited_pulls}"
    )

    est = data["exploration_estimates_default"]
    default_est_crystals = (
        est["launch_act_story_and_cases_crystals"]
        + est["silvernia_open_world_exploration_crystals"]
    )
    default_total_limited = confirmed_limited_pulls + (default_est_crystals / cost)
    assert abs(default_total_limited - 96.25) < 1e-9, (
        f"Expected 96.25 default total limited pulls, got {default_total_limited}"
    )

    return {
        "confirmed_limited_pulls": confirmed_limited_pulls,
        "default_total_limited_pulls": default_total_limited,
        "standard_pulls": float(rewards["standard_pulls"]),
    }


def validate_events_calendar(data: dict) -> None:
    assert data["server_resets"]["daily"] == "04:00 server time"
    assert data["server_resets"]["weekly"] == "Monday 04:00 server time"
    calendars = data["interactive_calendars"]
    expected = {
        "en": "https://silverpalacelab.com/events/",
        "ko": "https://silverpalacelab.com/ko/events/",
        "ja": "https://silverpalacelab.com/ja/events/",
        "zh-tw": "https://silverpalacelab.com/zh-tw/events/",
    }
    assert calendars == expected, f"Interactive calendar URL mismatch: {calendars}"
    event_ids = {item["id"] for item in data["events"]}
    required_ids = {
        "mystery-unveiled-web-predraw",
        "global-launch-and-login-events",
        "redeem-code-silverpalace1214",
        "banner-1-0-phase-1-cinderella",
        "banner-1-0-phase-2-red-rose",
        "starlight-gleaning-cosmetic",
        "truthfinders-warrant-battle-pass",
        "version-1-1-launch",
    }
    assert required_ids.issubset(event_ids), f"Missing event IDs: {required_ids - event_ids}"


def main() -> int:
    devices = load_json("data/device-tiers.json")
    pity = load_json("data/pity-and-f2p-1.0.json")
    events = load_json("data/events-calendar-1.0.json")

    validate_device_tiers(devices)
    summary = validate_pity_and_f2p(pity)
    validate_events_calendar(events)

    print("OK: data/device-tiers.json validated.")
    print(
        f"OK: data/pity-and-f2p-1.0.json validated "
        f"(confirmed limited={summary['confirmed_limited_pulls']:.2f} pulls, "
        f"default total={summary['default_total_limited_pulls']:.2f} pulls, "
        f"standard={summary['standard_pulls']:.0f} pulls)."
    )
    print(f"OK: data/events-calendar-1.0.json validated ({len(events['events'])} events, 4 locales).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
