#!/usr/bin/env python3
"""
Scrape real daily contribution counts from GitHub's public, unauthenticated
contributions endpoint (the same fragment the profile page itself uses) and
write data/contributions.json with the raw days, derived stats
(current streak, longest streak, best day, monthly totals), and the current
calendar year's days for the profile heatmap.

No token, no auth, no GraphQL -- just the public HTML GitHub already serves.
Run daily by .github/workflows/update-profile-art.yml.
"""
import datetime
import json
import os
import re
import sys

import requests
from bs4 import BeautifulSoup

USERNAME = os.environ.get("GH_PROFILE_USER", "PrashantDes")
URL = f"https://github.com/users/{USERNAME}/contributions"
OUT_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "contributions.json")


def fetch_days(year=None):
    url = URL if year is None else f"{URL}?from={year}-01-01&to={year}-12-31"
    resp = requests.get(url, headers={"User-Agent": "profile-readme-bot/1.0"}, timeout=30)
    resp.raise_for_status()
    soup = BeautifulSoup(resp.text, "html.parser")

    cells = soup.select("td.ContributionCalendar-day")
    if not cells:
        raise RuntimeError("no calendar cells found -- github markup may have changed")

    days = []
    for td in cells:
        date = td.get("data-date")
        if not date:
            continue
        if year is not None and not date.startswith(f"{year}-"):
            continue
        td_id = td.get("id")
        tooltip_el = soup.find("tool-tip", attrs={"for": td_id}) if td_id else None
        text = tooltip_el.get_text(strip=True) if tooltip_el else ""
        if re.search(r"no contributions", text, re.I):
            count = 0
        else:
            m = re.match(r"(\d+)", text)
            count = int(m.group(1)) if m else 0
        days.append({"date": date, "count": count, "level": int(td.get("data-level") or 0)})

    days.sort(key=lambda d: d["date"])
    return days


def pad_year_days(year, days):
    by_date = {d["date"]: d for d in days if d["date"].startswith(f"{year}-")}
    cur = datetime.date(year, 1, 1)
    end = datetime.date(year, 12, 31)
    full = []
    while cur <= end:
        iso = cur.isoformat()
        full.append(by_date.get(iso, {"date": iso, "count": 0, "level": 0}))
        cur += datetime.timedelta(days=1)
    return full


def compute_current_streak(days):
    idx = len(days) - 1
    if days[idx]["count"] == 0:
        idx -= 1  # today isn't over yet -- don't break the streak on it
    streak = 0
    end_idx = idx
    while idx >= 0 and days[idx]["count"] > 0:
        streak += 1
        idx -= 1
    start_idx = idx + 1
    if streak == 0:
        return 0, None, None
    return streak, days[start_idx]["date"], days[end_idx]["date"]


def compute_longest_streak(days):
    longest = run = 0
    longest_start = longest_end = None
    run_start_idx = None
    for i, d in enumerate(days):
        if d["count"] > 0:
            if run == 0:
                run_start_idx = i
            run += 1
            if run > longest:
                longest = run
                longest_start = days[run_start_idx]["date"]
                longest_end = days[i]["date"]
        else:
            run = 0
    return longest, longest_start, longest_end


def build_data(days, year=None, year_days=None):
    total = sum(d["count"] for d in days)
    active_days = sum(1 for d in days if d["count"] > 0)
    best = max(days, key=lambda d: d["count"])
    cur_len, cur_start, cur_end = compute_current_streak(days)
    long_len, long_start, long_end = compute_longest_streak(days)

    monthly = {}
    for d in days:
        key = d["date"][:7]
        monthly[key] = monthly.get(key, 0) + d["count"]
    monthly_list = [{"month": k, "total": v} for k, v in sorted(monthly.items())]

    data = {
        "username": USERNAME,
        "generated_at": datetime.datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%SZ"),
        "range": {"start": days[0]["date"], "end": days[-1]["date"]},
        "total_contributions": total,
        "active_days": active_days,
        "avg_per_active_day": round(total / active_days, 1) if active_days else 0,
        "current_streak": {"length": cur_len, "start": cur_start, "end": cur_end},
        "longest_streak": {"length": long_len, "start": long_start, "end": long_end},
        "best_day": {"date": best["date"], "count": best["count"]},
        "monthly": monthly_list,
        "days": days,
    }
    if year is not None and year_days is not None:
        data["current_year"] = {
            "year": year,
            "range": {"start": year_days[0]["date"], "end": year_days[-1]["date"]},
            "total_contributions": sum(d["count"] for d in year_days),
            "days": year_days,
        }
    return data


if __name__ == "__main__":
    try:
        days = fetch_days()
    except RuntimeError as e:
        print(str(e), file=sys.stderr)
        sys.exit(1)

    year = int(os.environ.get("GH_HEATMAP_YEAR") or days[-1]["date"][:4])
    try:
        year_days = pad_year_days(year, fetch_days(year=year))
    except Exception as e:
        print(f"year {year} scrape failed ({e}); deriving from rolling days", file=sys.stderr)
        year_days = pad_year_days(year, days)

    data = build_data(days, year=year, year_days=year_days)
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w") as f:
        json.dump(data, f, indent=2)
    print(f"wrote {OUT_PATH}: {data['total_contributions']} contributions (last year), "
          f"{data['current_year']['total_contributions']} in {year}, "
          f"current streak {data['current_streak']['length']}, "
          f"longest streak {data['longest_streak']['length']}")
