#!/usr/bin/env python3
"""Generate an animated GitHub-streak SVG for the current calendar year
(squares light up one by one).
Works standalone; designed to run in a GitHub Action daily to stay live.
Usage: python generate_streak_svg.py [username] [output.svg]
"""
import sys, json, os, datetime, urllib.request

USER = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("GH_PROFILE_USER", "PrashantDes")
OUT  = sys.argv[2] if len(sys.argv) > 2 else "streak.svg"
ENV_YEAR = os.environ.get("GH_HEATMAP_YEAR")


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


def get_data(user):
    # prefer the snapshot fetch_contributions.py just scraped from github itself,
    # so this graph and stats.svg always agree on the numbers
    snap = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "contributions.json")
    if os.path.exists(snap):
        d = json.load(open(snap))
        if d.get("username", "").lower() == user.lower():
            cy = d.get("current_year")
            if cy and (not ENV_YEAR or int(ENV_YEAR) == cy.get("year")) and all("level" in x for x in cy.get("days", [])):
                year = int(cy["year"])
                days = pad_year_days(year, cy["days"])
                return {
                    "year": year,
                    "contributions": days,
                    "total": sum(x.get("count", 0) for x in days),
                }
            if d.get("days") and all("level" in x for x in d["days"]):
                year = int(ENV_YEAR) if ENV_YEAR else int(d["days"][-1]["date"][:4])
                days = pad_year_days(year, d["days"])
                return {
                    "year": year,
                    "contributions": days,
                    "total": sum(x.get("count", 0) for x in days),
                }

    year = int(ENV_YEAR) if ENV_YEAR else datetime.datetime.utcnow().year
    url = f"https://github-contributions-api.jogruber.de/v4/{user}?y={year}"
    try:
        with urllib.request.urlopen(url, timeout=25) as r:
            raw = json.loads(r.read().decode())
            days = pad_year_days(year, raw["contributions"])
            return {
                "year": year,
                "contributions": days,
                "total": raw.get("total", {}).get(str(year), sum(x.get("count", 0) for x in days)),
            }
    except Exception as e:
        # fallback to a local snapshot if the API is unreachable
        here = os.path.join(os.path.dirname(os.path.abspath(__file__)), "contrib.json")
        if os.path.exists(here):
            print("API failed (%s); using local contrib.json" % e)
            raw = json.load(open(here))
            days = pad_year_days(year, raw["contributions"])
            return {
                "year": year,
                "contributions": days,
                "total": sum(x.get("count", 0) for x in days),
            }
        raise


data = get_data(USER)
year = data["year"]
contribs = data["contributions"]
total = data["total"]

# ---- layout ----
CELL, GAP, RAD, LEFT, TOP = 13, 3, 2.5, 34, 24
COLORS = ["#161b22", "#0e4429", "#006d32", "#26a641", "#39d353"]
FLASH = "#b4ffaa"
GRAY = "#7d8590"
MONTHS = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]

sd = datetime.date.fromisoformat(contribs[0]["date"])
lead_pad = (sd.weekday() + 1) % 7  # Sunday=0 .. Saturday=6
n = len(contribs)
NW = (lead_pad + n + 6) // 7
W = LEFT + NW*(CELL+GAP) + 6
H = TOP + 7*(CELL+GAP) + 22

# timing (seconds)
REVEAL, DUR = 3.6, 0.55
maxorder = (NW-1) + 6*0.55

rects, labels = [], []
seen_months = set()
for name, r in [("Mon",1),("Wed",3),("Fri",5)]:
    labels.append(f'<text class="lbl" x="2" y="{TOP+r*(CELL+GAP)+CELL-2}">{name}</text>')

for i, c in enumerate(contribs):
    slot = lead_pad + i
    wk, row, lvl = slot // 7, slot % 7, c["level"]
    d = datetime.date.fromisoformat(c["date"])
    mkey = (d.year, d.month)
    if mkey not in seen_months and d.day == 1:
        seen_months.add(mkey)
        labels.append(f'<text class="lbl" x="{LEFT+wk*(CELL+GAP)}" y="{TOP-8}">{MONTHS[d.month-1]}</text>')
    x = LEFT + wk*(CELL+GAP); y = TOP + row*(CELL+GAP)
    delay = round((wk + row*0.55)/maxorder * REVEAL, 3)
    cls = "c g" if lvl >= 1 else "c e"
    cnt = c.get("count", 0)
    plural = "s" if cnt != 1 else ""
    rects.append(
        f'<rect class="{cls}" x="{x}" y="{y}" width="{CELL}" height="{CELL}" rx="{RAD}" '
        f'fill="{COLORS[lvl]}" style="animation-delay:{delay}s">'
        f'<title>{c["date"]}: {cnt} contribution{plural}</title></rect>'
    )

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="-apple-system,Segoe UI,Helvetica,Arial,sans-serif">
<style>
  text.lbl {{ fill:{GRAY}; font-size:13px; font-weight:600; }}
  text.total {{ fill:#e6edf3; font-size:15px; font-weight:700; }}
  .c {{ transform-box:fill-box; transform-origin:center; opacity:0; animation:pop {DUR}s ease-out both; }}
  .g {{ animation:pop {DUR}s ease-out both, flash {DUR+0.15}s ease-out both; }}
  @keyframes pop {{ 0%{{opacity:0;transform:scale(.2)}} 60%{{opacity:1;transform:scale(1.1)}} 100%{{opacity:1;transform:scale(1)}} }}
  @keyframes flash {{ 0%{{filter:brightness(2.4)}} 45%{{filter:brightness(2.4)}} 100%{{filter:brightness(1)}} }}
  @media (prefers-reduced-motion: reduce) {{ .c {{ opacity:1 !important; animation:none !important; }} }}
</style>
<rect width="{W}" height="{H}" fill="none"/>
{''.join(labels)}
{''.join(rects)}
<text class="total" x="{LEFT}" y="{H-6}">{total:,} contributions in {year}</text>
</svg>'''

open(OUT, "w").write(svg)
print(f"Wrote {OUT}: {year}, {n} days, {total:,} contributions, {len(svg)//1024} KB")
