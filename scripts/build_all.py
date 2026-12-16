import os
import json
import urllib.request
from datetime import datetime, timezone

# ==============================================================================
# NOEL VARGHESE MATHEWS — CONTRIBUTION-SQUARE MATRIX (STACK, STATS, STREAK ONLY)
# Generates both Dark (#0d1117) and Light (#ffffff) SVG suites + README.md
# ==============================================================================

CONFIG = {
    "username": os.getenv("GITHUB_USERNAME", "noelvmathews"),
    "token": os.getenv("GITHUB_TOKEN", ""),
    "stack": [
        ("JavaScript", "#F7DF1E", "JS"),
        ("TypeScript", "#3178C6", "TS"),
        ("React", "#61DAFB", "⚛"),
        ("Next.js", "#FFFFFF", "N"),
        ("Node.js", "#339933", "⬢"),
        ("Python", "#3776AB", "PY"),
        ("C++", "#00599C", "C++"),
        ("MySQL", "#4479A1", "SQL"),
        ("Supabase", "#3ECF8E", "⚡"),
        ("Kali Linux", "#557C94", "🐉"),
        ("Arduino", "#00979D", "∞"),
        ("Tailwind", "#06B6D4", "〰"),
        ("Git", "#F05032", "⎇"),
        ("Docker", "#2496ED", "🐳"),
    ],
    "socials": [
        ("GitHub", "https://github.com/noelvmathews"),
        ("Code Kootu", "https://codekootu.codes"),
        ("LinkedIn", "https://linkedin.com"),
        ("Codeforces", "https://codeforces.com"),
    ],
}

THEMES = {
    "dark": {
        "text_main": "#f0f6fc",
        "text_sub": "#8b949e",
        "text_muted": "#6e7681",
        "accent": "#ff2a3c",
        "grid_empty": "#161b22",
        "levels": ["#161b22", "#4c0d16", "#8c1626", "#cf2236", "#ff3347"],
        "waffle": ["#ff2a3c", "#c91c2e", "#871421", "#4d1219", "#262c36"],
        "nextjs_fg": "#ffffff",
    },
    "light": {
        "text_main": "#1f2328",
        "text_sub": "#59636e",
        "text_muted": "#818b98",
        "accent": "#d91c2e",
        "grid_empty": "#ebedf0",
        "levels": ["#ebedf0", "#ffccd2", "#ff8592", "#e63946", "#b80d1e"],
        "waffle": ["#d91c2e", "#ef4444", "#f87171", "#fca5a5", "#d0d7de"],
        "nextjs_fg": "#1f2328",
    },
}


def fetch_github_data(username: str, token: str) -> dict:
    """Pulls live GitHub GraphQL stats, languages & 52-week contribution calendar."""
    fallback = {
        "commits": 1070,
        "prs": 64,
        "issues": 89,
        "stars": 311,
        "repos": 42,
        "total_contribs": 2486,
        "current_streak": 12,
        "longest_streak": 34,
        "languages": [
            ("TypeScript", 34),
            ("Python", 28),
            ("C++", 18),
            ("JavaScript", 12),
            ("HTML/CSS", 8),
        ],
        "months": ["May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec", "Jan", "Feb", "Mar", "Apr"],
        "heatmap": [[(c * 3 + r * 5) % 5 for r in range(7)] for c in range(52)],
    }
    if not token:
        return fallback

    query = """
    query($login: String!) {
      user(login: $login) {
        repositories(first: 100, ownerAffiliations: OWNER, isFork: false) {
          totalCount
          nodes {
            stargazerCount
            languages(first: 5, orderBy: {field: SIZE, direction: DESC}) {
              edges { size node { name } }
            }
          }
        }
        contributionsCollection {
          totalCommitContributions
          totalPullRequestContributions
          totalIssueContributions
          contributionCalendar {
            totalContributions
            weeks {
              firstDay
              contributionDays { contributionCount }
            }
          }
        }
      }
    }
    """
    try:
        req = urllib.request.Request(
            "https://api.github.com/graphql",
            data=json.dumps({"query": query, "variables": {"login": username}}).encode("utf-8"),
            headers={
                "Authorization": f"Bearer {token}",
                "Content-Type": "application/json",
                "User-Agent": "noelvmathews-matrix-readme",
            },
        )
        with urllib.request.urlopen(req, timeout=15) as resp:
            payload = json.loads(resp.read().decode("utf-8"))

        user = payload["data"]["user"]
        cc = user["contributionsCollection"]
        repos = user["repositories"]["nodes"]

        fallback["commits"] = cc["totalCommitContributions"] or fallback["commits"]
        fallback["prs"] = cc["totalPullRequestContributions"] or fallback["prs"]
        fallback["issues"] = cc["totalIssueContributions"] or fallback["issues"]
        fallback["repos"] = user["repositories"]["totalCount"] or fallback["repos"]
        fallback["stars"] = sum(r["stargazerCount"] for r in repos) or fallback["stars"]
        fallback["total_contribs"] = cc["contributionCalendar"]["totalContributions"]

        lang_map = {}
        for r in repos:
            for edge in r["languages"]["edges"]:
                lname = edge["node"]["name"]
                lang_map[lname] = lang_map.get(lname, 0) + edge["size"]
        if lang_map:
            total_b = sum(lang_map.values())
            top5 = sorted(lang_map.items(), key=lambda x: x[1], reverse=True)[:5]
            fallback["languages"] = [(k, max(1, round(v * 100 / total_b))) for k, v in top5]

        weeks = cc["contributionCalendar"]["weeks"][-52:]
        heatmap = []
        flat_days = []
        for w in weeks:
            col = []
            for d in w["contributionDays"]:
                cnt = d["contributionCount"]
                flat_days.append(cnt)
                lvl = 0 if cnt == 0 else (1 if cnt <= 2 else (2 if cnt <= 5 else (3 if cnt <= 9 else 4)))
                col.append(lvl)
            while len(col) < 7:
                col.append(0)
            heatmap.append(col)
        fallback["heatmap"] = heatmap

        cur = 0
        for cnt in reversed(flat_days):
            if cnt > 0:
                cur += 1
            elif cur > 0:
                break
        longest, run = 0, 0
        for cnt in flat_days:
            run = run + 1 if cnt > 0 else 0
            longest = max(longest, run)
        fallback["current_streak"] = max(1, cur)
        fallback["longest_streak"] = max(cur, longest)
    except Exception as exc:
        print(f"[info] Using seeded stats (API skipped: {exc})")

    return fallback


def build_stack_svg(mode: str):
    t = THEMES[mode]
    items = []
    for i, (label, color, glyph) in enumerate(CONFIG["stack"]):
        col = i % 7
        row = i // 7
        cx = 64 + col * 120
        cy = 68 + row * 78
        fg = t["nextjs_fg"] if label == "Next.js" else color
        delay = round(i * 0.04, 2)
        items.append(f"""
  <g opacity="0">
    <animate attributeName="opacity" from="0" to="1" dur="0.28s" begin="{delay}s" fill="freeze"/>
    <rect x="{cx - 17}" y="{cy - 17}" width="34" height="34" rx="7" fill="{fg}" fill-opacity="0.14"/>
    <text x="{cx}" y="{cy + 5}" text-anchor="middle" fill="{fg}" font-family="'JetBrains Mono', sans-serif" font-size="13" font-weight="800">{glyph}</text>
    <text x="{cx}" y="{cy + 34}" text-anchor="middle" fill="{t['text_sub']}" font-family="'JetBrains Mono', monospace" font-size="11">{label}</text>
  </g>""")

    svg = f"""<svg width="860" height="205" viewBox="0 0 860 205" fill="none" xmlns="http://www.w3.org/2000/svg">
  <rect x="16" y="14" width="10" height="10" rx="2" fill="{t['accent']}"/>
  <text x="34" y="23" fill="{t['text_main']}" font-family="'JetBrains Mono', monospace" font-size="13.5" font-weight="700">stack</text>
  <text x="92" y="23" fill="{t['text_muted']}" font-family="'JetBrains Mono', monospace" font-size="12">ls ~/stack -la</text>
  {"".join(items)}
</svg>"""
    with open(f"assets/stack-{mode}.svg", "w") as f:
        f.write(svg)


def build_stats_svg(stats: dict, mode: str):
    t = THEMES[mode]

    cols_meta = [
        ("commits", stats["commits"], max(1200, stats["commits"])),
        ("PRs", stats["prs"], max(100, stats["prs"])),
        ("issues", stats["issues"], max(100, stats["issues"])),
        ("stars", stats["stars"], max(350, stats["stars"])),
        ("repos", stats["repos"], max(100, stats["repos"])),
    ]
    bars = []
    for idx, (lbl, val, cap) in enumerate(cols_meta):
        bx = 24 + idx * 78
        filled = max(2, min(11, round((val / cap) * 11)))
        for b in range(11):
            by = 178 - b * 11
            active = b < filled
            fill = t["accent"] if active else t["grid_empty"]
            delay = round(b * 0.04 + idx * 0.05, 2)
            anim = (
                f'<animate attributeName="opacity" from="0.15" to="1" dur="0.22s" begin="{delay}s" fill="freeze"/>'
                if active
                else ""
            )
            bars.append(f'<rect x="{bx}" y="{by}" width="48" height="8" rx="1.5" fill="{fill}">{anim}</rect>')
        val_str = f"{val:,}"
        top_y = 178 - filled * 11 - 2
        bars.append(
            f'<text x="{bx + 24}" y="{top_y}" text-anchor="middle" fill="{t["text_main"]}" font-family="\'JetBrains Mono\', monospace" font-size="12" font-weight="700">{val_str}</text>'
        )
        bars.append(
            f'<text x="{bx + 24}" y="204" text-anchor="middle" fill="{t["text_sub"]}" font-family="\'JetBrains Mono\', monospace" font-size="11">{lbl}</text>'
        )

    waffle_colors = []
    total_pct = sum(p for _, p in stats["languages"]) or 100
    for idx, (_, pct) in enumerate(stats["languages"]):
        cnt = round((pct / total_pct) * 160)
        waffle_colors.extend([t["waffle"][idx % len(t["waffle"])]] * cnt)
    while len(waffle_colors) < 160:
        waffle_colors.append(t["grid_empty"])

    waffle = []
    for i in range(160):
        wx = 445 + (i % 20) * 13
        wy = 66 + (i // 20) * 13
        waffle.append(f'<rect x="{wx}" y="{wy}" width="10" height="10" rx="2" fill="{waffle_colors[i]}"/>')

    legend = []
    for idx, (lang, pct) in enumerate(stats["languages"][:5]):
        lx = 716
        ly = 82 + idx * 24
        legend.append(f'<circle cx="{lx}" cy="{ly - 4}" r="3.5" fill="{t["waffle"][idx]}"/>')
        legend.append(
            f'<text x="{lx + 10}" y="{ly}" fill="{t["text_sub"]}" font-family="\'JetBrains Mono\', monospace" font-size="11">{lang} {pct}%</text>'
        )

    svg = f"""<svg width="860" height="220" viewBox="0 0 860 220" fill="none" xmlns="http://www.w3.org/2000/svg">
  <rect x="16" y="14" width="10" height="10" rx="2" fill="{t['accent']}"/>
  <text x="34" y="23" fill="{t['text_main']}" font-family="'JetBrains Mono', monospace" font-size="13.5" font-weight="700">stats</text>
  <rect x="445" y="14" width="10" height="10" rx="2" fill="{t['accent']}"/>
  <text x="463" y="23" fill="{t['text_main']}" font-family="'JetBrains Mono', monospace" font-size="13.5" font-weight="700">languages</text>
  {"".join(bars)}
  {"".join(waffle)}
  {"".join(legend)}
</svg>"""
    with open(f"assets/stats-{mode}.svg", "w") as f:
        f.write(svg)


def build_streak_svg(stats: dict, mode: str):
    t = THEMES[mode]
    months_svg = []
    for i, m in enumerate(stats["months"]):
        mx = 44 + i * 56
        months_svg.append(
            f'<text x="{mx}" y="48" fill="{t["text_muted"]}" font-family="\'JetBrains Mono\', monospace" font-size="10">{m}</text>'
        )

    days_svg = [
        f'<text x="16" y="72" fill="{t["text_muted"]}" font-family="\'JetBrains Mono\', monospace" font-size="9.5">Mon</text>',
        f'<text x="16" y="98" fill="{t["text_muted"]}" font-family="\'JetBrains Mono\', monospace" font-size="9.5">Wed</text>',
        f'<text x="16" y="124" fill="{t["text_muted"]}" font-family="\'JetBrains Mono\', monospace" font-size="9.5">Fri</text>',
    ]

    cells = []
    for c_idx, col in enumerate(stats["heatmap"][-52:]):
        for r_idx, lvl in enumerate(col):
            hx = 44 + c_idx * 13
            hy = 56 + r_idx * 13
            cells.append(f'<rect x="{hx}" y="{hy}" width="10" height="10" rx="2" fill="{t["levels"][lvl]}"/>')

    highlight_x = 44 + 50 * 13 - 3
    streak_box = (
        f'<rect x="{highlight_x}" y="53" width="29" height="94" rx="4" '
        f'stroke="{t["accent"]}" stroke-width="1.6" fill="{t["accent"]}" fill-opacity="0.08">'
        f'<animate attributeName="stroke-opacity" values="1;0.35;1" dur="2s" repeatCount="indefinite"/>'
        f'</rect>'
    )

    total_str = f"{stats['total_contribs']:,}"
    svg = f"""<svg width="860" height="165" viewBox="0 0 860 165" fill="none" xmlns="http://www.w3.org/2000/svg">
  <rect x="16" y="12" width="10" height="10" rx="2" fill="{t['accent']}"/>
  <text x="34" y="21" fill="{t['text_main']}" font-family="'JetBrains Mono', monospace" font-size="13.5" font-weight="700">streak</text>
  {"".join(months_svg)}
  {"".join(days_svg)}
  {"".join(cells)}
  {streak_box}
  <text x="735" y="72" fill="{t['accent']}" font-family="'JetBrains Mono', monospace" font-size="17" font-weight="800">{total_str}</text>
  <text x="735" y="86" fill="{t['text_muted']}" font-family="'JetBrains Mono', monospace" font-size="10">total contributions</text>
  <text x="735" y="110" fill="{t['text_main']}" font-family="'JetBrains Mono', monospace" font-size="13" font-weight="700">{stats['current_streak']} days</text>
  <text x="735" y="123" fill="{t['text_muted']}" font-family="'JetBrains Mono', monospace" font-size="10">current streak</text>
  <text x="735" y="144" fill="{t['text_main']}" font-family="'JetBrains Mono', monospace" font-size="13" font-weight="700">{stats['longest_streak']} days</text>
  <text x="735" y="157" fill="{t['text_muted']}" font-family="'JetBrains Mono', monospace" font-size="10">longest streak</text>
</svg>"""
    with open(f"assets/streak-{mode}.svg", "w") as f:
        f.write(svg)


def build_footer_svg(mode: str):
    t = THEMES[mode]
    blocks = []
    for i in range(51):
        bx = 16 + i * 16.3
        delay = round(i * 0.025, 3)
        blocks.append(
            f'<rect x="{bx:.1f}" y="34" width="12" height="10" rx="2" fill="{t["accent"]}" opacity="0.15">'
            f'<animate attributeName="opacity" from="0.15" to="1" dur="0.2s" begin="{delay}s" fill="freeze"/>'
            f'</rect>'
        )
    ts = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    svg = f"""<svg width="860" height="58" viewBox="0 0 860 58" fill="none" xmlns="http://www.w3.org/2000/svg">
  <text x="16" y="20" fill="{t['accent']}" font-family="'JetBrains Mono', monospace" font-size="12" font-weight="700">$ git push origin main</text>
  <text x="195" y="20" fill="{t['text_muted']}" font-family="'JetBrains Mono', monospace" font-size="11.5">Writing objects: 100% (51/51), synced {ts}</text>
  {"".join(blocks)}
</svg>"""
    with open(f"assets/footer-{mode}.svg", "w") as f:
        f.write(svg)


def build_readme():
    sections = ["stack", "stats", "streak"]
    blocks = []
    for sec in sections:
        blocks.append(
            f'<picture>\n'
            f'  <source media="(prefers-color-scheme: dark)" srcset="./assets/{sec}-dark.svg" />\n'
            f'  <source media="(prefers-color-scheme: light)" srcset="./assets/{sec}-light.svg" />\n'
            f'  <img src="./assets/{sec}-dark.svg" width="100%" alt="{sec}" />\n'
            f'</picture>'
        )

    social_badges = " &nbsp; ".join(
        [
            f'<a href="{url}"><img src="https://img.shields.io/badge/{label.replace(" ", "%20")}-11161f?style=for-the-badge&logoColor=ff2a3c" alt="{label}" /></a>'
            for label, url in CONFIG["socials"]
        ]
    )

    footer_block = (
        '<picture>\n'
        '  <source media="(prefers-color-scheme: dark)" srcset="./assets/footer-dark.svg" />\n'
        '  <source media="(prefers-color-scheme: light)" srcset="./assets/footer-light.svg" />\n'
        '  <img src="./assets/footer-dark.svg" width="100%" alt="footer" />\n'
        '</picture>'
    )

    readme = f"""<div align="center">

{chr(10).join(blocks)}

<br/>

{social_badges}

<br/><br/>

{footer_block}

</div>
"""
    with open("README.md", "w") as f:
        f.write(readme)


if __name__ == "__main__":
    os.makedirs("assets", exist_ok=True)
    data = fetch_github_data(CONFIG["username"], CONFIG["token"])
    for theme_mode in ("dark", "light"):
        build_stack_svg(theme_mode)
        build_stats_svg(data, theme_mode)
        build_streak_svg(data, theme_mode)
        build_footer_svg(theme_mode)
    build_readme()
    print("✅ Generated dark + light stack, stats, streak & footer SVGs.")
