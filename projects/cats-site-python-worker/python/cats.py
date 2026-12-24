"""Facts about Captain and Starz, and the photo of the day.

This file is ordinary Python. It does not import Cloudflare. Run the
tests with:

    python3 test/test_cats.py

entry.py is the Worker that serves these functions over HTTP.
"""

from __future__ import annotations

from datetime import date, datetime, timezone


def utc_today() -> date:
    # Workers run on UTC clocks. Using UTC means every visitor shares
    # one "today", instead of each laptop's local midnight.
    return datetime.now(timezone.utc).date()


def age_years(birthday: date, today: date) -> int:
    """Whole years, the way people count a birthday."""
    years = today.year - birthday.year
    if (today.month, today.day) < (birthday.month, birthday.day):
        years -= 1
    return years


def stable_index(key: str, count: int) -> int:
    """Pick a slot that stays put for a given key.

    FNV-1a is a small hash. The same UTC date always lands on the same
    photo, so the site does not have to store the choice.
    """
    if count <= 0:
        raise ValueError("count must be positive")
    hash_value = 2166136261
    for byte in key.encode("utf-8"):
        hash_value ^= byte
        hash_value = (hash_value * 16777619) & 0xFFFFFFFF
    return hash_value % count


# Captain is a 6-year-old as of December 2026. The exact day was not in
# the project notes. 1 January 2020 is a year-only stand-in: age_years()
# then returns 6 for the rest of 2026. It is not his real birthday.
# When you know the day, change birthday and set birthday_precision to "day".
#
# Starz is about 3 as of December 2026. The exact day is not known.
# 1 January 2023 is a year-only stand-in: age_years() then returns 3
# for the rest of 2026. It is not her real birthday.
# When you know the day, change birthday and set birthday_precision to "day".
CATS: list[dict] = [
    {
        "id": "captain",
        "name": "Captain",
        "nickname": "Cappy",
        "birthday": "2020-01-01",
        "birthday_precision": "year",
        "statuses": [
            "FLOPPY",
            "PRO NAPPER",
            "CREAM PUFF",
            "DEEP SLEEP",
            "SUNBEAM SEEKER",
            "ROYAL FLOOF",
            "COZY MODE",
            "SILENT JUDGE",
        ],
        "facts": [
            "Polydactyl Ragdoll. Extra toes, extra authority.",
            "Cream-colored diplomat of deep sleep.",
            "Occupies furniture and judges silently from the highest perch.",
            "Also answers to Cappy.",
        ],
    },
    {
        "id": "starz",
        "name": "Starz",
        "nickname": "Starz",
        "birthday": "2023-01-01",
        "birthday_precision": "year",
        "statuses": [
            "FLOOFY",
            "SUPERVISOR",
            "BOX KING",
            "CHAIR LORD",
            "STRIPE BOSS",
            "TREAT HUNTER",
            "LOUNGE MODE",
            "NAP READY",
        ],
        "facts": [
            "Striped overlord of the cardboard empire.",
            "Claims every sunbeam.",
            "Approves or rejects human activity with a single blink.",
            "Chair lord. Full living-room coverage.",
        ],
    },
]

# Portrait photos only, so the daily frame can stay a steady 3:4 box.
# The landscape keyboard cat stays in the hero. Paths match public/.
PHOTOS: list[dict] = [
    {
        "src": "/IMG_0698.jpeg",
        "alt": "Starz in full supervisor mode",
        "cat": "starz",
        "title": "Supervisor",
        "caption": "Striped overlord of the cardboard empire.",
        "width": 1050,
        "height": 1400,
    },
    {
        "src": "/IMG_0600.jpg",
        "alt": "Captain in royal floof mode",
        "cat": "captain",
        "title": "Royal floof",
        "caption": "Cream-colored diplomat of deep sleep.",
        "width": 1050,
        "height": 1400,
    },
    {
        "src": "/IMG_0712.jpeg",
        "alt": "Starz in deep loaf mode",
        "cat": "starz",
        "title": "Paw Protocol",
        "caption": "Eyes closed. Paw raised. The supervisor is offline for maintenance.",
        "width": 1050,
        "height": 1400,
    },
    {
        "src": "/IMG_0722.jpeg",
        "alt": "Captain upside-down on the tower",
        "cat": "captain",
        "title": "Inverted Authority",
        "caption": "Gravity is optional. Cream floof claims the high ground from below.",
        "width": 1050,
        "height": 1400,
    },
    {
        "src": "/IMG_0718.jpeg",
        "alt": "Starz on the cat tree, Captain below",
        "cat": "starz",
        "title": "Dual Frequency",
        "caption": "High perch secured. Second signal confirmed on the lower shelf.",
        "width": 1050,
        "height": 1400,
    },
    {
        "src": "/IMG_3262.jpg",
        "alt": "Starz claiming the box",
        "cat": "starz",
        "title": "Architecture Online",
        "caption": "Cardboard fortress established. All entrants must present treats.",
        "width": 1050,
        "height": 1400,
    },
    {
        "src": "/cat_sleep.jpg",
        "alt": "Captain deep sleep",
        "cat": "captain",
        "title": "Silent Judgment",
        "caption": "Eyes closed. Ears open. Every human movement catalogued for later review.",
        "width": 1050,
        "height": 1400,
    },
    {
        "src": "/cat_back.jpg",
        "alt": "Starz on the chair",
        "cat": "starz",
        "title": "Surveillance Mode",
        "caption": "Elevated vantage secured. Full living-room coverage active.",
        "width": 1050,
        "height": 1400,
    },
]


def _public_cat(cat: dict, today: date) -> dict:
    birthday = cat["birthday"]
    years = None
    if birthday:
        years = age_years(date.fromisoformat(birthday), today)
    status_key = f"{today.isoformat()}:{cat['id']}:status"
    status = cat["statuses"][stable_index(status_key, len(cat["statuses"]))]
    return {
        "id": cat["id"],
        "name": cat["name"],
        "nickname": cat["nickname"],
        "birthday": birthday,
        "birthday_precision": cat["birthday_precision"],
        "birthday_is_exact": cat["birthday_precision"] == "day",
        "age_years": years,
        "status": status,
        "facts": list(cat["facts"]),
    }


def daily_photo(today: date | None = None) -> dict:
    today = today or utc_today()
    photo = PHOTOS[stable_index(f"{today.isoformat()}:photo", len(PHOTOS))]
    return {**photo, "date": today.isoformat()}


def encyclopedia(today: date | None = None) -> dict:
    today = today or utc_today()
    return {
        "today": today.isoformat(),
        "cats": [_public_cat(cat, today) for cat in CATS],
        "daily_photo": daily_photo(today),
    }
