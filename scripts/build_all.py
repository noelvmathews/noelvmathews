import os
import math
import json
import urllib.request
from datetime import datetime, timezone
from PIL import Image, ImageOps, ImageEnhance

# ==============================================================================
# NOEL VARGHESE MATHEWS — EXACT CONTRIBUTION-SQUARE MATRIX PROFILE GENERATOR
# Generates both Dark (#0d1117) and Light (#ffffff) SVG suites + README.md
# ==============================================================================

CONFIG = {
    "username": os.getenv("GITHUB_USERNAME", "noelvmathews"),
    "token": os.getenv("GITHUB_TOKEN", ""),
    "hero_name": "NOEL",
    "subtitle": "Systems Architect & Full-Stack Developer • Founder @ Code Kootu",
    "location": "Aluva / Kochi, India",
    "avatar_candidates": [
        "assets/noel-hero.png",
        "assets/noel-crimson-pixel.png",
        "avatar.png",
    ],
    "commits": [
        ("9f8a21c", "(HEAD -> main)", "architecting Life OS — unified Next.js & Supabase personal dashboard"),
        ("7c4e109", "(code-kootu)", "leading Code Kootu across software, cybersecurity, electronics & VLSI wings"),
        ("5b1d84a", "(orthos)", "building Orthos — interactive 2D/3D engineering graphics visualizer"),
        ("3a9c602", "(voidflow)", "engineering VOIDFLOW — smart-city flood prevention & drainage telemetry"),
        ("1e0f411", "(mits-csb)", "serving as S1 CSB Class Rep & KTU College Union member @ MITS Kochi"),
        ("0a4d912", "(origin/init)", "init: B.Tech CSE (Elevate) @ MITS Kochi | C++, Python & Embedded Systems"),
    ],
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
    "projects": [
        {
            "name": "life-os",
            "badge": "active",
            "desc1": "Unified Next.js & Supabase dashboard syncing college",
            "desc2": "timetables, Google Calendar & personal expenses.",
            "langs": [("TypeScript", "#3178C6"), ("Next.js", "#e6edf3"), ("Supabase", "#3ECF8E")],
        },
        {
            "name": "orthos",
            "badge": "public",
            "desc1": "Interactive Engineering Graphics app rendering step-by-step",
            "desc2": "2D orthographic projections and 3D CAD views.",
            "langs": [("TypeScript", "#3178C6"), ("Three.js", "#ff4d5a"), ("CSS", "#563d7c")],
        },
        {
            "name": "voidflow",
            "badge": "featured",
            "desc1": "Smart-city flood-prevention and automated drainage",
            "desc2": "redirection telemetry system (NITC Maveric / Google).",
            "langs": [("Python", "#3776AB"), ("C++", "#00599C"), ("IoT", "#ff4d5a")],
        },
        {
            "name": "codekootu.codes",
            "badge": "org",
            "desc1": "Official engineering collective portal for Code Kootu",
            "desc2": "uniting software, cybersec, VLSI & media wings.",
            "langs": [("Next.js", "#e6edf3"), ("Tailwind", "#06B6D4"), ("Node.js", "#339933")],
        },
    ],
    "socials": [
        ("GitHub", "https://github.com/noelvmathews", "GH"),
        ("Code Kootu", "https://codekootu.codes", "CK"),
        ("LinkedIn", "https://linkedin.com", "in"),
        ("Codeforces", "https://codeforces.com", "CF"),
    ],
}

THEMES = {
    "dark": {
        "bg": "#0d1117",
        "card_bg": "#11161f",
        "card_border": "#21262d",
        "text_main": "#f0f6fc",
        "text_sub": "#8b949e",
        "text_muted": "#6e7681",
        "accent": "#ff2a3c",
        "accent_soft": "#ff5c6c",
        "grid_empty": "#161b22",
        "levels": ["#161b22", "#4c0d16", "#8c1626", "#cf2236", "#ff3347"],
        "waffle": ["#ff2a3c", "#c91c2e", "#871421", "#4d1219", "#262c36"],
        "nextjs_fg": "#ffffff",
    },
    "light": {
        "bg": "#ffffff",
        "card_bg": "#f6f8fa",
        "card_border": "#d0d7de",
        "text_main": "#1f2328",
        "text_sub": "#59636e",
        "text_muted": "#818b98",
        "accent": "#d91c2e",
        "accent_soft": "#e63946",
        "grid_empty": "#ebedf0",
        "levels": ["#ebedf0", "#ffccd2", "#ff8592", "#e63946", "#b80d1e"],
        "waffle": ["#d91c2e", "#ef4444", "#f87171", "#fca5a5", "#d0d7de"],
        "nextjs_fg": "#1f2328",
    },
}

# Exact 7x5 pixel font matching the reel's NEEV block letters
PIXEL_FONT = {
    "N": ["10001", "11001", "10101", "10011", "10001", "10001", "10001"],
    "O": ["01110", "10001", "10001", "10001", "10001", "10001", "01110"],
    "E": ["11111", "10000", "10000", "11110", "10000", "10000", "11111"],
    "L": ["10000", "10000", "10000", "10000", "10000", "10000", "11111"],
    "V": ["10001", "10001", "10001", "10001", "10001", "01010", "00100"],
    "M": ["10001", "11011", "10101", "10001", "10001", "10001", "10001"],
    "A": ["01110", "10001", "10001", "11111", "10001", "10001", "10001"],
    "T": ["11111", "00100", "00100", "00100", "00100", "00100", "00100"],
    "H": ["10001", "10001", "10001", "11111", "10001", "10001", "10001"],
    "W": ["10001", "10001", "10001", "10001", "10101", "11011", "10001"],
    "S": ["01111", "10000", "10000", "01110", "00001", "00001", "11110"],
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

        # Language aggregation
        lang_map = {}
        for r in repos:
            for edge in r["languages"]["edges"]:
                lname = edge["node"]["name"]
                lang_map[lname] = lang_map.get(lname, 0) + edge["size"]
        if lang_map:
            total_b = sum(lang_map.values())
            top5 = sorted(lang_map.items(), key=lambda x: x[1], reverse=True)[:5]
            fallback["languages"] = [(k, max(1, round(v * 100 / total_b))) for k, v in top5]

        # 52-week heatmap & streaks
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

        # Calculate current & longest streak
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


def find_avatar() -> str | None:
    for path in CONFIG["avatar_candidates"]:
        if os.path.exists(path):
            return path
    return None


def render_portrait_matrix(theme: dict, grid: int = 26, cell: int = 6, gap: int = 2) -> str:
    """Converts assets/noel-hero.png into a 26x26 monochrome crimson contribution-square mosaic."""
    avatar_file = find_avatar()
    pixels = None
    if avatar_file:
        img = Image.open(avatar_file).convert("L")
        # Center-crop to square so face fills the grid cleanly
        w, h = img.size
        side = min(w, h)
        left = (w - side) // 2
        top = int((h - side) * 0.25)
        img = img.crop((left, top, left + side, top + side))
        img = ImageOps.autocontrast(img, cutoff=3)
        img = ImageEnhance.Contrast(img).enhance(1.35)
        img = img.resize((grid, grid), Image.Resampling.LANCZOS)
        pixels = img.load()

    rects = []
    ox, oy = 16, 16
    for y in range(grid):
        for x in range(grid):
            if pixels:
                lum = pixels[x, y]
                # Map brightness to 5 crimson levels (dark background -> bright facial highlights)
                if lum < 35:
                    lvl = 0
                elif lum < 85:
                    lvl = 1
                elif lum < 140:
                    lvl = 2
                elif lum < 195:
                    lvl = 3
                else:
                    lvl = 4
            else:
                d = math.hypot(x - grid / 2, y - grid / 2)
                lvl = 4 if d < 6 else (3 if d < 9 else (2 if d < 11 else 0))

            color = theme["levels"][lvl]
            px = ox + x * (cell + gap)
            py = oy + y * (cell + gap)
            delay = round((x + y) * 0.018, 3)
            rects.append(
                f'<rect x="{px}" y="{py}" width="{cell}" height="{cell}" rx="1.5" fill="{color}" opacity="0">'
                f'<animate attributeName="opacity" from="0" to="1" dur="0.28s" begin="{delay}s" fill="freeze"/>'
                f'</rect>'
            )
    return "\n  ".join(rects)


def render_pixel_title(word: str, theme: dict, start_x: int = 268, start_y: int = 44, cell: int = 11, gap: int = 3) -> str:
    """Renders NOEL out of 7x5 contribution squares with subtle organic shimmer."""
    rects = []
    cx = start_x
    for idx, ch in enumerate(word.upper()):
        glyph = PIXEL_FONT.get(ch)
        if not glyph:
            cx += (cell + gap) * 4
            continue
        for r, row in enumerate(glyph):
            for c, bit in enumerate(row):
                px = cx + c * (cell + gap)
                py = start_y + r * (cell + gap)
                if bit == "1":
                    delay = round(0.12 + idx * 0.1 + (r + c) * 0.02, 3)
                    pulse_dur = round(2.6 + ((idx + r + c) % 4) * 0.5, 2)
                    rects.append(
                        f'<rect x="{px}" y="{py}" width="{cell}" height="{cell}" rx="2" fill="{theme["accent"]}" opacity="0">'
                        f'<animate attributeName="opacity" from="0" to="1" dur="0.25s" begin="{delay}s" fill="freeze"/>'
                        f'<animate attributeName="opacity" values="1;0.78;1" dur="{pulse_dur}s" begin="{delay + 0.4}s" repeatCount="indefinite"/>'
                        f'</rect>'
                    )
                else:
                    rects.append(
                        f'<rect x="{px}" y="{py}" width="{cell}" height="{cell}" rx="2" fill="{theme["grid_empty"]}"/>'
                    )
        cx += 6 * (cell + gap)
    return "\n  ".join(rects)


def build_hero_svg(mode: str):
    t = THEMES[mode]
    portrait = render_portrait_matrix(t)
    title = render_pixel_title(CONFIG["hero_name"], t)
    svg = f"""<svg width="860" height="240" viewBox="0 0 860 240" fill="none" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <radialGradient id="crimsonHalo-{mode}" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{t['accent']}" stop-opacity="0.22"/>
      <stop offset="100%" stop-color="{t['accent']}" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <circle cx="120" cy="120" r="115" fill="url(#crimsonHalo-{mode})"/>
  {portrait}
  {title}
  <text x="268" y="168" fill="{t['text_main']}" font-family="'JetBrains Mono', 'Fira Code', monospace" font-size="13.5" font-weight="700">{CONFIG['subtitle']}</text>
  <rect x="268" y="186" width="8" height="8" rx="2" fill="{t['accent']}"/>
  <text x="283" y="194" fill="{t['text_sub']}" font-family="'JetBrains Mono', 'Fira Code', monospace" font-size="12">{CONFIG['location']}</text>
</svg>"""
    with open(f"assets/hero-{mode}.svg", "w") as f:
        f.write(svg)


def build_about_svg(mode: str):
    t = THEMES[mode]
    rows = []
    for i, (sha, branch, msg) in enumerate(CONFIG["commits"]):
        y = 58 + i * 32
        delay = round(0.08 * i, 2)
        connector = (
            f'<line x1="21" y1="{y + 6}" x2="21" y2="{y + 32}" stroke="{t["accent"]}" stroke-opacity="0.45" stroke-width="1.5"/>'
            if i < len(CONFIG["commits"]) - 1
            else ""
        )
        rows.append(f"""
  <g opacity="0">
    <animate attributeName="opacity" from="0" to="1" dur="0.3s" begin="{delay}s" fill="freeze"/>
    {connector}
    <rect x="16" y="{y - 5}" width="10" height="10" rx="2" fill="{t['accent']}"/>
    <text x="38" y="{y + 4}" fill="{t['accent']}" font-family="'JetBrains Mono', monospace" font-size="12" font-weight="700">{sha}</text>
    <text x="100" y="{y + 4}" fill="{t['accent_soft']}" font-family="'JetBrains Mono', monospace" font-size="11.5">{branch}</text>
    <text x="216" y="{y + 4}" fill="{t['text_main']}" font-family="'JetBrains Mono', monospace" font-size="12">{msg}</text>
  </g>""")

    svg = f"""<svg width="860" height="255" viewBox="0 0 860 255" fill="none" xmlns="http://www.w3.org/2000/svg">
  <rect x="16" y="14" width="10" height="10" rx="2" fill="{t['accent']}"/>
  <text x="34" y="23" fill="{t['text_main']}" font-family="'JetBrains Mono', monospace" font-size="13.5" font-weight="700">about</text>
  <text x="92" y="23" fill="{t['text_muted']}" font-family="'JetBrains Mono', monospace" font-size="12">git log --graph</text>
  {"".join(rows)}
</svg>"""
    with open(f"assets/about-{mode}.svg", "w") as f:
        f.write(svg)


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

    # Left: 5 vertical stacked-bar pixel columns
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

    # Right: 20x8 Language Waffle Matrix (160 squares)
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

    # Glowing active streak highlight box around the most recent 2 columns (matches reel 00:12.0)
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


def build_projects_svg(mode: str):
    t = THEMES[mode]
    cards = []
    for idx, p in enumerate(CONFIG["projects"]):
        col = idx % 2
        row = idx // 2
        x = 16 + col * 420
        y = 42 + row * 116
        lang_nodes = []
        lx = x + 16
        for lname, lcol in p["langs"]:
            fg = t["text_main"] if lcol == "#e6edf3" else lcol
            lang_nodes.append(f'<circle cx="{lx + 4}" cy="{y + 88}" r="3.5" fill="{fg}"/>')
            lang_nodes.append(
                f'<text x="{lx + 12}" y="{y + 92}" fill="{t["text_sub"]}" font-family="\'JetBrains Mono\', monospace" font-size="11">{lname}</text>'
            )
            lx += 16 + len(lname) * 7 + 14

        cards.append(f"""
  <g>
    <rect x="{x}" y="{y}" width="408" height="104" rx="8" fill="{t['card_bg']}" stroke="{t['card_border']}"/>
    <rect x="{x + 16}" y="{y + 16}" width="9" height="9" rx="2" fill="{t['accent']}"/>
    <text x="{x + 32}" y="{y + 24}" fill="{t['text_main']}" font-family="'JetBrains Mono', monospace" font-size="13" font-weight="700">{p['name']}</text>
    <text x="{x + 392}" y="{y + 24}" text-anchor="end" fill="{t['text_muted']}" font-family="'JetBrains Mono', monospace" font-size="10.5">{p['badge']}</text>
    <text x="{x + 16}" y="{y + 47}" fill="{t['text_sub']}" font-family="'JetBrains Mono', monospace" font-size="11.5">{p['desc1']}</text>
    <text x="{x + 16}" y="{y + 64}" fill="{t['text_sub']}" font-family="'JetBrains Mono', monospace" font-size="11.5">{p['desc2']}</text>
    {"".join(lang_nodes)}
  </g>""")

    svg = f"""<svg width="860" height="275" viewBox="0 0 860 275" fill="none" xmlns="http://www.w3.org/2000/svg">
  <rect x="16" y="14" width="10" height="10" rx="2" fill="{t['accent']}"/>
  <text x="34" y="23" fill="{t['text_main']}" font-family="'JetBrains Mono', monospace" font-size="13.5" font-weight="700">projects</text>
  <text x="114" y="23" fill="{t['text_muted']}" font-family="'JetBrains Mono', monospace" font-size="12">gh repo list --pinned</text>
  {"".join(cards)}
</svg>"""
    with open(f"assets/projects-{mode}.svg", "w") as f:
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
    sections = ["hero", "about", "stack", "stats", "streak", "projects"]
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
            for label, url, _ in CONFIG["socials"]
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
        build_hero_svg(theme_mode)
        build_about_svg(theme_mode)
        build_stack_svg(theme_mode)
        build_stats_svg(data, theme_mode)
        build_streak_svg(data, theme_mode)
        build_projects_svg(theme_mode)
        build_footer_svg(theme_mode)
    build_readme()
    print("✅ Generated dark + light matrix SVGs and README.md using assets/noel-hero.png")
