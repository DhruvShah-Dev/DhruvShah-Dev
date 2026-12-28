#!/usr/bin/env python3
"""Generates every SVG used by the profile README (no third-party render services).

  python scripts/build_assets.py           # static art: header, typing, project cards
  python scripts/build_assets.py --stats   # live stats + languages cards (needs GITHUB_TOKEN or `gh auth`)
"""
import json, os, subprocess, sys, urllib.request
from collections import Counter
from html import escape
from pathlib import Path

USER = "DhruvShah-Dev"
OUT = Path(__file__).resolve().parent.parent / "assets"
OUT.mkdir(exist_ok=True)

BG, PANEL, BORDER = "#0d1117", "#161b22", "#30363d"
TXT, MUTED = "#e6edf3", "#8b949e"
BLUE, TEAL, PURPLE, AMBER, PINK = "#58a6ff", "#2dd4bf", "#a78bfa", "#f5b942", "#f472b6"
FONT = "'Segoe UI','Ubuntu','Helvetica Neue',Arial,sans-serif"
MONO = "'SFMono-Regular',Consolas,'Liberation Mono',monospace"


def write(name, svg):
    (OUT / name).write_text(svg, encoding="utf-8")
    print("wrote", name)


# ---------------------------------------------------------------- header
def header():
    bars = []
    n, x0, gap, w = 34, 640, 16, 10
    import math
    for i in range(n):
        h = 40 + 90 * abs(math.sin(i * 0.55 + 0.6))
        h2 = 40 + 90 * abs(math.sin(i * 0.55 + 2.3))
        col = [BLUE, TEAL, PURPLE][i % 3]
        x = x0 + i * gap
        dur = 2.6 + (i % 5) * 0.4
        bars.append(
            f'<rect x="{x}" width="{w}" rx="5" fill="{col}" opacity="{0.25 + 0.5*(i/n):.2f}">'
            f'<animate attributeName="height" values="{h:.0f};{h2:.0f};{h:.0f}" dur="{dur}s" repeatCount="indefinite"/>'
            f'<animate attributeName="y" values="{250-h:.0f};{250-h2:.0f};{250-h:.0f}" dur="{dur}s" repeatCount="indefinite"/>'
            f'</rect>')
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="280" viewBox="0 0 1200 280" role="img" aria-label="Dhruv Shah, Data Analyst">
<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0b1220"/><stop offset="0.55" stop-color="#101a33"/><stop offset="1" stop-color="#1a1240"/></linearGradient>
  <linearGradient id="name" x1="0" x2="1"><stop offset="0" stop-color="{BLUE}"/><stop offset="0.5" stop-color="{TEAL}"/><stop offset="1" stop-color="{PURPLE}"><animate attributeName="stop-color" values="{PURPLE};{PINK};{PURPLE}" dur="6s" repeatCount="indefinite"/></stop></linearGradient>
  <pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse"><path d="M40 0H0V40" fill="none" stroke="#ffffff" stroke-opacity="0.04"/></pattern>
  <clipPath id="r"><rect width="1200" height="280" rx="18"/></clipPath>
</defs>
<g clip-path="url(#r)">
  <rect width="1200" height="280" fill="url(#bg)"/>
  <rect width="1200" height="280" fill="url(#grid)"/>
  <circle cx="1080" cy="-20" r="190" fill="{PURPLE}" opacity="0.10"><animate attributeName="r" values="170;215;170" dur="8s" repeatCount="indefinite"/></circle>
  <circle cx="90" cy="300" r="170" fill="{BLUE}" opacity="0.10"><animate attributeName="r" values="150;195;150" dur="9s" repeatCount="indefinite"/></circle>
  {''.join(bars)}
  <path d="M0 250H1200" stroke="#fff" stroke-opacity="0.08"/>
  <text x="64" y="112" font-family="{MONO}" font-size="20" fill="{TEAL}">&gt; hello, world. i&apos;m</text>
  <text x="62" y="182" font-family="{FONT}" font-size="76" font-weight="800" fill="url(#name)" letter-spacing="-1">Dhruv Shah</text>
  <text x="64" y="226" font-family="{FONT}" font-size="23" fill="{TXT}" opacity="0.9">Data Analyst &#183; BI Analyst &#183; SQL &#183; Python &#183; Power BI</text>
</g>
<rect x="0.5" y="0.5" width="1199" height="279" rx="18" fill="none" stroke="#fff" stroke-opacity="0.12"/>
</svg>'''
    write("header.svg", svg)


# ---------------------------------------------------------------- typing
def typing():
    lines = [
        "Turning messy data into decisions people can trust",
        "4.7M disputes modeled. 51 data-quality checks. Zero double counting.",
        "SQL + Python + Power BI, validated against the source",
        "Claude Code and Codex in the loop. I verify every number.",
        "M.S. Computer Science @ Binghamton, Dec 2026. Open to relocate.",
    ]
    per, W, H = 4.0, 760, 44
    total = per * len(lines)
    parts, clips = [], []
    for i, t in enumerate(lines):
        s, e = i * per / total, (i + 1) * per / total
        a, b, c = s, s + 0.45 * (e - s), s + 0.88 * (e - s)
        kt = [0, a, b, c, e, 1]
        kt = sorted(set(round(k, 5) for k in kt))
        # widths aligned with keyTimes
        vals = {0: 0, round(a, 5): 0, round(b, 5): W, round(c, 5): W, round(e, 5): 0, 1: 0}
        wv = ";".join(str(vals[k]) for k in kt)
        kv = ";".join(str(k) for k in kt)
        clips.append(f'<clipPath id="c{i}"><rect x="0" y="0" height="{H}" width="0"><animate attributeName="width" values="{wv}" keyTimes="{kv}" dur="{total}s" repeatCount="indefinite"/></rect></clipPath>')
        parts.append(f'<g clip-path="url(#c{i})"><text x="4" y="29" font-family="{MONO}" font-size="19" fill="{TXT}">{escape(t)}</text></g>')
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{escape(' | '.join(lines))}">
<defs>{''.join(clips)}</defs>
<text x="4" y="29" font-family="{MONO}" font-size="19" fill="{TEAL}" opacity="0">.</text>
{''.join(parts)}
</svg>'''
    write("typing.svg", svg)


# ---------------------------------------------------------------- project cards
CARDS = [
    ("card-iowa", "Iowa Spirits Reorder Analytics", "9.96M", "store purchase records", AMBER,
     ["Ranked call list for 52 independent brands", "2,623 overdue accounts, $2.7M in prior-year sales", "Warning points tested on a later year of data"],
     ["Python", "DuckDB", "Power BI", "Excel"]),
    ("card-plausibly", "Plausibly Wrong", "11.7% \u2192 0.6%", "wrong numbers shown, small model", TEAL,
     ["Tests checks on an AI analyst's SQL mistakes", "Metric definitions did more than the checks", "60 hidden questions on 5.7M CMS dispute records"],
     ["SQL", "Python", "DuckDB", "Claude"]),
    ("card-asof", "AsOf: Versioned Document Q&A", "78%", "correct vs 34% for standard RAG", PURPLE,
     ["Finds the policy or law version in force on a date", "Scored on 463 held-out UK law questions", "Runs locally and quotes the exact clause"],
     ["Python", "LangGraph", "ModernBERT", "SQLite"]),
    ("card-screening", "Screening Order Monitor", "80%", "anomalies caught and labeled right", BLUE,
     ["Claude agent, against 60% for fixed rules", "Tells business changes from data problems", "Simulated weekly orders, 40 planted anomalies"],
     ["SQL", "Python", "Claude", "Streamlit"]),
    ("card-disputes", "Healthcare Payment Disputes", "4.7M", "federal IDR disputes modeled", PINK,
     ["Providers won 85.76% of payment decisions", "$763.59 median offer gap across 1.7M records", "SQL totals reconciled to CMS, 41-record gap flagged"],
     ["Python", "SQL", "DuckDB", "Power BI"]),
    ("card-holiday", "NYC Holiday Transit Demand", "6.36%", "WAPE on 2025 subway entries", BLUE,
     ["8.67% WAPE on airport trips, 89% interval coverage", "7-day forecasts for 8 taxi and subway series", "ElasticNet and LightGBM, source-aware backtests"],
     ["Python", "LightGBM", "DuckDB", "React"]),
    ("card-transitpulse", "MTA TransitPulse", "51", "automated data-quality checks", TEAL,
     ["Reliability up from 83.88% to 85.40%", "2025 delays still cost 3.24B passenger minutes", "4 MTA datasets, 12 SQL scripts, 5 priority scenarios"],
     ["PostgreSQL", "SQL", "Python", "Power BI"]),
    ("card-olist", "Olist Delivery Intelligence", "94,702", "orders analyzed and validated", AMBER,
     ["6.87% late-delivery rate, KPIs checked in DuckDB", "When delays hit, where they cluster, review impact", "Reproducible analysis with interactive reports"],
     ["Python", "DuckDB", "SQL", "Looker"]),
    ("card-cms", "CMS Hospital Readmissions", "11,720", "hospital-condition records", PURPLE,
     ["Reusable SQL views and statistical comparisons", "Volume-aware opportunity scores per condition", "Tableau + Streamlit dashboards"],
     ["SQL", "Python", "SciPy", "Tableau"]),
    ("card-banking", "U.S. Banking Risk Analysis", "FDIC+FRED", "peer-relative risk scoring", BLUE,
     ["Profitability, credit risk, funding, capital strength", "Benchmarking and watchlists across peer groups", "Excel workbook, Power BI (DAX), Streamlit app"],
     ["SQL", "DuckDB", "Excel", "Power BI"]),
    ("card-abtesting", "A/B Testing, From First Principles", "SRM", "power, peeking, bootstrap, z-tests", TEAL,
     ["Sample size and power analysis, step by step", "Sample ratio mismatch and peeking pitfalls", "Applied to a real mobile game experiment"],
     ["Python", "statsmodels", "Jupyter"]),
    ("card-f1", "F1 InsightX", "LIVE", "race analytics web app", PINK,
     ["Predictions, telemetry, driver comparisons", "Race reports and championship insights", "Fan picks, deployed at f1insightx.live"],
     ["TypeScript", "React"]),
]


def cards():
    for fn, title, big, cap, col, bullets, tags in CARDS:
        chips, x = [], 28
        for t in tags:
            wd = 14 + len(t) * 7.4
            chips.append(f'<rect x="{x:.0f}" y="188" width="{wd:.0f}" height="24" rx="12" fill="{col}" fill-opacity="0.12" stroke="{col}" stroke-opacity="0.4"/>'
                         f'<text x="{x + wd/2:.0f}" y="204" text-anchor="middle" font-family="{FONT}" font-size="12" font-weight="600" fill="{col}">{escape(t)}</text>')
            x += wd + 8
        bl = "".join(f'<text x="44" y="{108 + i*24}" font-family="{FONT}" font-size="13.5" fill="{TXT}" opacity="0.88">{escape(b)}</text>'
                     f'<circle cx="32" cy="{104 + i*24}" r="3" fill="{col}"/>' for i, b in enumerate(bullets))
        bigsize = 34 if len(big) <= 6 else 26
        svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="480" height="240" viewBox="0 0 480 240" role="img" aria-label="{escape(title)}: {escape(big)} {escape(cap)}">
<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{PANEL}"/><stop offset="1" stop-color="{BG}"/></linearGradient>
<linearGradient id="a" x1="0" x2="1"><stop offset="0" stop-color="{col}"/><stop offset="1" stop-color="{col}" stop-opacity="0"/></linearGradient></defs>
<rect x="0.5" y="0.5" width="479" height="239" rx="14" fill="url(#g)" stroke="{BORDER}"/>
<rect x="0.5" y="0.5" width="479" height="4" rx="2" fill="url(#a)"/>
<text x="28" y="40" font-family="{FONT}" font-size="17" font-weight="700" fill="{TXT}">{escape(title)}</text>
<text x="452" y="46" text-anchor="end" font-family="{FONT}" font-size="{bigsize}" font-weight="800" fill="{col}">{escape(big)}</text>
<text x="452" y="66" text-anchor="end" font-family="{FONT}" font-size="11.5" fill="{MUTED}">{escape(cap)}</text>
<path d="M28 80H452" stroke="{BORDER}"/>
{bl}
{''.join(chips)}
</svg>'''
        write(fn + ".svg", svg)


# ---------------------------------------------------------------- live stats
def token():
    t = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if t:
        return t
    return subprocess.check_output(["gh", "auth", "token"], text=True).strip()


def api(path, tok, data=None):
    req = urllib.request.Request("https://api.github.com/" + path, headers={"Authorization": f"Bearer {tok}", "Accept": "application/vnd.github+json", "User-Agent": "profile-readme-builder"})
    if data is not None:
        req.data = json.dumps(data).encode()
    with urllib.request.urlopen(req) as r:
        return json.load(r)


LANG_COL = {"Python": "#3572A5", "TypeScript": "#3178c6", "JavaScript": "#f1e05a", "SQL": "#e38c00", "PLpgSQL": "#336790",
            "Shell": "#89e051", "DAX": "#2dd4bf", "Dockerfile": "#384d54", "CSS": "#a78bfa", "PowerShell": "#012456", "TSQL": "#e38c00"}
FALLBACK = [BLUE, TEAL, PURPLE, AMBER, PINK, "#94a3b8"]


def stats():
    tok = token()
    u = api(f"users/{USER}", tok)
    repos, page = [], 1
    while True:
        chunk = api(f"users/{USER}/repos?per_page=100&type=owner&page={page}", tok)
        repos += chunk
        if len(chunk) < 100:
            break
        page += 1
    own = [r for r in repos if not r["fork"]]
    stars = sum(r["stargazers_count"] for r in own)
    langs = Counter()
    for r in own:
        for k, v in api(f"repos/{USER}/{r['name']}/languages", tok).items():
            if k not in ("Jupyter Notebook", "HTML"):
                langs[k] += v
    q = """query($l:String!){user(login:$l){
      contributionsCollection{totalCommitContributions totalPullRequestContributions totalPullRequestReviewContributions}
      pullRequests(states:MERGED){totalCount}
      repositoriesContributedTo(first:1,contributionTypes:[COMMIT,PULL_REQUEST]){totalCount}}}"""
    d = api("graphql", tok, {"query": q, "variables": {"l": USER}})["data"]["user"]
    cc = d["contributionsCollection"]
    rows = [("Public repos", len(own), BLUE), ("Stars earned", stars, AMBER),
            ("Commits, past year", cc["totalCommitContributions"], TEAL),
            ("Pull requests merged", d["pullRequests"]["totalCount"], PURPLE),
            ("Code reviews", cc["totalPullRequestReviewContributions"], PINK),
            ("Repos contributed to", d["repositoriesContributedTo"]["totalCount"], BLUE)]
    cells = []
    for i, (lab, val, col) in enumerate(rows):
        cx, cy = 28 + (i % 3) * 154, 100 + (i // 3) * 64
        cells.append(f'<text x="{cx}" y="{cy}" font-family="{FONT}" font-size="32" font-weight="800" fill="{col}">{val:,}</text>'
                     f'<text x="{cx}" y="{cy+20}" font-family="{FONT}" font-size="11.5" fill="{MUTED}">{lab}</text>')
    write("stats.svg", f'''<svg xmlns="http://www.w3.org/2000/svg" width="480" height="240" viewBox="0 0 480 240" role="img" aria-label="GitHub stats">
<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{PANEL}"/><stop offset="1" stop-color="{BG}"/></linearGradient></defs>
<rect x="0.5" y="0.5" width="479" height="239" rx="14" fill="url(#g)" stroke="{BORDER}"/>
<text x="28" y="40" font-family="{FONT}" font-size="17" font-weight="700" fill="{TXT}">GitHub activity</text>
<circle cx="440" cy="34" r="5" fill="{TEAL}"><animate attributeName="opacity" values="1;0.25;1" dur="2s" repeatCount="indefinite"/></circle>
<path d="M28 54H452" stroke="{BORDER}"/>
{''.join(cells)}
<text x="28" y="222" font-family="{MONO}" font-size="10.5" fill="{MUTED}">auto-updated daily by GitHub Actions &#183; public activity only</text>
</svg>''')

    total = sum(langs.values()) or 1
    top = langs.most_common(6)
    bar, leg, x = [], [], 28
    for i, (k, v) in enumerate(top):
        col = LANG_COL.get(k, FALLBACK[i % len(FALLBACK)])
        w = max(4, 424 * v / total)
        bar.append(f'<rect x="{x:.1f}" y="64" width="{w:.1f}" height="14" fill="{col}"/>')
        x += w
        lx, ly = 28 + (i % 2) * 220, 112 + (i // 2) * 30
        leg.append(f'<circle cx="{lx+5}" cy="{ly-4}" r="5" fill="{col}"/><text x="{lx+18}" y="{ly}" font-family="{FONT}" font-size="13" fill="{TXT}">{escape(k)}</text>'
                   f'<text x="{lx+200}" y="{ly}" text-anchor="end" font-family="{FONT}" font-size="13" font-weight="700" fill="{MUTED}">{100*v/total:.1f}%</text>')
    write("languages.svg", f'''<svg xmlns="http://www.w3.org/2000/svg" width="480" height="240" viewBox="0 0 480 240" role="img" aria-label="Top languages">
<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{PANEL}"/><stop offset="1" stop-color="{BG}"/></linearGradient><clipPath id="b"><rect x="28" y="64" width="424" height="14" rx="7"/></clipPath></defs>
<rect x="0.5" y="0.5" width="479" height="239" rx="14" fill="url(#g)" stroke="{BORDER}"/>
<text x="28" y="40" font-family="{FONT}" font-size="17" font-weight="700" fill="{TXT}">Top languages</text>
<g clip-path="url(#b)">{''.join(bar)}</g>
{''.join(leg)}
<text x="28" y="222" font-family="{MONO}" font-size="10.5" fill="{MUTED}">by bytes across my own public repos &#183; notebooks excluded</text>
</svg>''')


if __name__ == "__main__":
    if "--stats" in sys.argv:
        stats()
    else:
        header(); typing(); cards()
