import os
import math
import json
import urllib.request
from datetime import datetime, timezone
from PIL import Image, ImageOps, ImageEnhance

# ==============================================================================
# NOEL VARGHESE MATHEWS — COMPLETE CONTRIBUTION-SQUARE MATRIX PROFILE
# Sections: HERO (32x32 portrait + NOEL) • ABOUT • STACK • STATS • STREAK • PROJECTS • FOOTER
# ==============================================================================

CONFIG = {
    "username": os.getenv("GITHUB_USERNAME", "noelvmathews"),
    "token": os.getenv("GITHUB_TOKEN", ""),
    "hero_name": "NOEL",
    "subtitle": "Systems Architect &amp; Full-Stack Developer • Founder @ Code Kootu",
    "education": "B.Tech CSE Student (MITS Kochi)",
    "location": "Aluva / Kochi, India",
    "avatar_candidates": [
        "assets/avatar.png",
        "assets/avatar.jpg",
        "avatar.png",
        "avatar.jpg",
    ],
    "commits": [
        ("9f8a21c", "(HEAD -&gt; main)", "architecting Life OS — unified Next.js &amp; Supabase personal dashboard"),
        ("7c4e109", "(code-kootu)", "leading Code Kootu across software, cybersecurity, electronics &amp; VLSI wings"),
        ("5b1d84a", "(orthos)", "building Orthos — interactive 2D/3D engineering graphics visualizer"),
        ("3a9c602", "(voidflow)", "engineering VOIDFLOW — smart-city flood prevention &amp; drainage telemetry"),
        ("1e0f411", "(mits-csb)", "serving as S1 CSB Class Rep &amp; KTU College Union member @ MITS Kochi"),
        ("0a4d912", "(origin/init)", "init: B.Tech CSE (Elevate) @ MITS Kochi | C++, Python &amp; Embedded Systems"),
    ],
    "projects": [
        {
            "name": "life-os",
            "badge": "active",
            "desc1": "Unified Next.js &amp; Supabase dashboard syncing college",
            "desc2": "timetables, Google Calendar &amp; personal expenses.",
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
            "desc2": "uniting software, cybersec, VLSI &amp; media wings.",
            "langs": [("Next.js", "#e6edf3"), ("Tailwind", "#06B6D4"), ("Node.js", "#339933")],
        },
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
        "mono": "#ffffff",
    },
    "light": {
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
        "mono": "#1f2328",
    },
}

PIXEL_FONT = {
    "N": ["10001", "11001", "10101", "10011", "10001", "10001", "10001"],
    "O": ["01110", "10001", "10001", "10001", "10001", "10001", "01110"],
    "E": ["11111", "10000", "10000", "11110", "10000", "10000", "11111"],
    "L": ["10000", "10000", "10000", "10000", "10000", "10000", "11111"],
}


def fetch_github_data(username: str, token: str) -> dict:
    fallback = {
        "commits": 52,
        "prs": 64,
        "issues": 89,
        "stars": 12,
        "repos": 18,
        "total_contribs": 240,
        "current_streak": 4,
        "longest_streak": 14,
        "languages": [
            ("TypeScript", 45),
            ("Python", 28),
            ("C++", 15),
            ("JavaScript", 8),
            ("HTML/CSS", 4),
        ],
        "months": ["May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec", "Jan", "Feb", "Mar", "Apr"],
        "heatmap": [[0 for _ in range(7)] for _ in range(52)],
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

        fallback["commits"] = cc["totalCommitContributions"]
        fallback["prs"] = cc["totalPullRequestContributions"]
        fallback["issues"] = cc["totalIssueContributions"]
        fallback["repos"] = user["repositories"]["totalCount"]
        fallback["stars"] = sum(r["stargazerCount"] for r in repos)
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
        print(f"[info] Using seeded stats: {exc}")

    return fallback


def find_avatar():
    for path in CONFIG["avatar_candidates"]:
        if os.path.exists(path):
            return path
    return None


def render_portrait_matrix(theme: dict, grid: int = 32, cell: int = 5, gap: int = 1.5) -> str:
    """High-detail 32x32 contribution-square portrait with sharpness & gamma curve."""
    avatar_file = find_avatar()
    pixels = None
    if avatar_file:
        img = Image.open(avatar_file).convert("L")
        w, h = img.size
        side = int(min(w, h) * 0.88)
        left = (w - side) // 2
        top = int((h - side) * 0.18)
        img = img.crop((left, top, left + side, top + side))

        img = ImageOps.autocontrast(img, cutoff=2)
        img = ImageEnhance.Sharpness(img).enhance(1.6)
        img = ImageEnhance.Contrast(img).enhance(1.45)
        img = img.resize((grid, grid), Image.Resampling.LANCZOS)
        pixels = img.load()

    rects = []
    ox, oy = 18, 18
    step = cell + gap

    for y in range(grid):
        for x in range(grid):
            if pixels:
                lum = (pixels[x, y] / 255.0) ** 0.9 * 255.0
                if lum < 38:
                    lvl = 0
                elif lum < 88:
                    lvl = 1
                elif lum < 142:
                    lvl = 2
                elif lum < 196:
                    lvl = 3
                else:
                    lvl = 4
            else:
                d = math.hypot(x - grid / 2, y - grid / 2)
                lvl = 4 if d < 7 else (3 if d < 11 else (2 if d < 14 else 0))

            color = theme["levels"][lvl]
            px = round(ox + x * step, 1)
            py = round(oy + y * step, 1)
            delay = round((x + y) * 0.015, 3)
            target_op = "0.55" if lvl == 0 else "1"

            rects.append(
                f'<rect x="{px}" y="{py}" width="{cell}" height="{cell}" rx="1.2" fill="{color}" opacity="0">'
                f'<animate attributeName="opacity" from="0" to="{target_op}" dur="0.25s" begin="{delay}s" fill="freeze"/>'
                f'</rect>'
            )
    return "\n  ".join(rects)


def render_pixel_title(word: str, theme: dict, start_x: int = 268, start_y: int = 44, cell: int = 11, gap: int = 3) -> str:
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
  <circle cx="122" cy="122" r="118" fill="url(#crimsonHalo-{mode})"/>
  {portrait}
  {title}
  <text x="268" y="162" fill="{t['text_main']}" font-family="monospace" font-size="13.5" font-weight="700">{CONFIG['subtitle']}</text>
  <text x="268" y="184" fill="{t['accent_soft']}" font-family="monospace" font-size="12.5" font-weight="600">{CONFIG['education']}</text>
  <rect x="268" y="200" width="8" height="8" rx="2" fill="{t['accent']}"/>
  <text x="283" y="208" fill="{t['text_sub']}" font-family="monospace" font-size="12">{CONFIG['location']}</text>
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
    <text x="38" y="{y + 4}" fill="{t['accent']}" font-family="monospace" font-size="12" font-weight="700">{sha}</text>
    <text x="100" y="{y + 4}" fill="{t['accent_soft']}" font-family="monospace" font-size="11.5">{branch}</text>
    <text x="216" y="{y + 4}" fill="{t['text_main']}" font-family="monospace" font-size="12">{msg}</text>
  </g>""")

    svg = f"""<svg width="860" height="255" viewBox="0 0 860 255" fill="none" xmlns="http://www.w3.org/2000/svg">
  <rect x="16" y="14" width="10" height="10" rx="2" fill="{t['accent']}"/>
  <text x="34" y="23" fill="{t['text_main']}" font-family="monospace" font-size="13.5" font-weight="700">about</text>
  <text x="92" y="23" fill="{t['text_muted']}" font-family="monospace" font-size="12">git log --graph</text>
  {"".join(rows)}
</svg>"""
    with open(f"assets/about-{mode}.svg", "w") as f:
        f.write(svg)


def render_stack_icon(name: str, cx: int, cy: int, mono: str) -> str:
    if name == "JavaScript":
        return (
            f'<rect x="{cx-16}" y="{cy-16}" width="32" height="32" rx="5" fill="#F7DF1E"/>'
            f'<text x="{cx+2}" y="{cy+10}" text-anchor="middle" fill="#000000" font-family="sans-serif" font-size="15" font-weight="900">JS</text>'
        )
    if name == "TypeScript":
        return (
            f'<rect x="{cx-16}" y="{cy-16}" width="32" height="32" rx="5" fill="#3178C6"/>'
            f'<text x="{cx+1}" y="{cy+10}" text-anchor="middle" fill="#FFFFFF" font-family="sans-serif" font-size="15" font-weight="900">TS</text>'
        )
    if name == "React":
        return (
            f'<circle cx="{cx}" cy="{cy}" r="3" fill="#61DAFB"/>'
            f'<ellipse cx="{cx}" cy="{cy}" rx="15" ry="6" stroke="#61DAFB" stroke-width="1.6" fill="none"/>'
            f'<ellipse cx="{cx}" cy="{cy}" rx="15" ry="6" stroke="#61DAFB" stroke-width="1.6" fill="none" transform="rotate(60 {cx} {cy})"/>'
            f'<ellipse cx="{cx}" cy="{cy}" rx="15" ry="6" stroke="#61DAFB" stroke-width="1.6" fill="none" transform="rotate(120 {cx} {cy})"/>'
        )
    if name == "Next.js":
        return (
            f'<circle cx="{cx}" cy="{cy}" r="16" stroke="{mono}" stroke-width="1.8" fill="none"/>'
            f'<path d="M{cx-6} {cy+7}V{cy-7}L{cx+7} {cy+9}M{cx+6} {cy-7}V{cy+2}" stroke="{mono}" stroke-width="2" stroke-linecap="round"/>'
        )
    if name == "Node.js":
        return (
            f'<polygon points="{cx},{cy-17} {cx+15},{cy-8} {cx+15},{cy+8} {cx},{cy+17} {cx-15},{cy+8} {cx-15},{cy-8}" fill="#339933"/>'
            f'<text x="{cx}" y="{cy+4}" text-anchor="middle" fill="#FFFFFF" font-family="monospace" font-size="10" font-weight="800">JS</text>'
        )
    if name == "Python":
        return (
            f'<rect x="{cx-13}" y="{cy-14}" width="18" height="14" rx="5" fill="#3776AB"/>'
            f'<rect x="{cx-5}" y="{cy}" width="18" height="14" rx="5" fill="#FFD43B"/>'
            f'<circle cx="{cx-7}" cy="{cy-9}" r="1.5" fill="#FFFFFF"/>'
            f'<circle cx="{cx+7}" cy="{cy+9}" r="1.5" fill="#3776AB"/>'
        )
    if name == "C++":
        return (
            f'<polygon points="{cx},{cy-17} {cx+15},{cy-8} {cx+15},{cy+8} {cx},{cy+17} {cx-15},{cy+8} {cx-15},{cy-8}" fill="#00599C"/>'
            f'<text x="{cx}" y="{cy+4}" text-anchor="middle" fill="#FFFFFF" font-family="sans-serif" font-size="10.5" font-weight="800">C++</text>'
        )
    if name == "MySQL":
        return (
            f'<ellipse cx="{cx}" cy="{cy-9}" rx="13" ry="5" stroke="#4479A1" stroke-width="1.8" fill="none"/>'
            f'<path d="M{cx-13} {cy-9}V{cy+9}C{cx-13} {cy+12} {cx+13} {cy+12} {cx+13} {cy+9}V{cy-9}" stroke="#4479A1" stroke-width="1.8" fill="none"/>'
            f'<path d="M{cx-13} {cy}C{cx-13} {cy+3} {cx+13} {cy+3} {cx+13} {cy}" stroke="#F29111" stroke-width="1.8" fill="none"/>'
        )
    if name == "Supabase":
        return (
            f'<polygon points="{cx+2},{cy-16} {cx-12},{cy+2} {cx},{cy+2} {cx-2},{cy+16} {cx+12},{cy-2} {cx},{cy-2}" fill="#3ECF8E"/>'
        )
    if name == "Kali Linux":
        return (
            f'<rect x="{cx-15}" y="{cy-15}" width="30" height="30" rx="6" fill="#268BD2" fill-opacity="0.18" stroke="#268BD2" stroke-width="1.5"/>'
            f'<text x="{cx}" y="{cy+4}" text-anchor="middle" fill="#38BDF8" font-family="monospace" font-size="11" font-weight="800">&gt;_</text>'
        )
    if name == "Arduino":
        return (
            f'<circle cx="{cx-7}" cy="{cy}" r="7.5" stroke="#00979D" stroke-width="2.2" fill="none"/>'
            f'<circle cx="{cx+7}" cy="{cy}" r="7.5" stroke="#00979D" stroke-width="2.2" fill="none"/>'
            f'<path d="M{cx-9} {cy}H{cx-5}M{cx+5} {cy}H{cx+9}M{cx+7} {cy-2}V{cy+2}" stroke="#00979D" stroke-width="1.6"/>'
        )
    if name == "Tailwind":
        return (
            f'<path d="M{cx-14} {cy-3}C{cx-11} {cy-10} {cx-4} {cy-10} {cx} {cy-3}C{cx+4} {cy+4} {cx+11} {cy+4} {cx+14} {cy-3}" stroke="#38BDF8" stroke-width="2.4" stroke-linecap="round" fill="none"/>'
            f'<path d="M{cx-14} {cy+6}C{cx-11} {cy-1} {cx-4} {cy-1} {cx} {cy+6}C{cx+4} {cy+13} {cx+11} {cy+13} {cx+14} {cy+6}" stroke="#38BDF8" stroke-width="2.4" stroke-linecap="round" fill="none"/>'
        )
    if name == "Git":
        return (
            f'<rect x="{cx-11}" y="{cy-11}" width="22" height="22" rx="4" fill="#F05032" transform="rotate(45 {cx} {cy})"/>'
            f'<circle cx="{cx}" cy="{cy-5}" r="2.2" fill="#FFFFFF"/>'
            f'<circle cx="{cx}" cy="{cy+5}" r="2.2" fill="#FFFFFF"/>'
            f'<circle cx="{cx+5}" cy="{cy}" r="2.2" fill="#FFFFFF"/>'
            f'<line x1="{cx}" y1="{cy-5}" x2="{cx}" y2="{cy+5}" stroke="#FFFFFF" stroke-width="1.8"/>'
        )
    return (
        f'<rect x="{cx-13}" y="{cy-2}" width="26" height="11" rx="3" fill="#2496ED"/>'
        f'<rect x="{cx-9}" y="{cy-7}" width="4" height="4" fill="#2496ED"/>'
        f'<rect x="{cx-4}" y="{cy-7}" width="4" height="4" fill="#2496ED"/>'
        f'<rect x="{cx+1}" y="{cy-7}" width="4" height="4" fill="#2496ED"/>'
        f'<rect x="{cx-4}" y="{cy-12}" width="4" height="4" fill="#2496ED"/>'
    )


def build_stack_svg(mode: str):
    t = THEMES[mode]
    stack_list = [
        "JavaScript", "TypeScript", "React", "Next.js", "Node.js", "Python", "C++",
        "MySQL", "Supabase", "Kali Linux", "Arduino", "Tailwind", "Git", "Docker",
    ]
    items = []
    for i, label in enumerate(stack_list):
        col = i % 7
        row = i // 7
        cx = 64 + col * 120
        cy = 68 + row * 78
        delay = round(i * 0.04, 2)
        icon_svg = render_stack_icon(label, cx, cy, t["mono"])
        items.append(f"""
  <g opacity="0">
    <animate attributeName="opacity" from="0" to="1" dur="0.28s" begin="{delay}s" fill="freeze"/>
    {icon_svg}
    <text x="{cx}" y="{cy + 34}" text-anchor="middle" fill="{t['text_sub']}" font-family="monospace" font-size="11">{label}</text>
  </g>""")

    svg = f"""<svg width="860" height="205" viewBox="0 0 860 205" fill="none" xmlns="http://www.w3.org/2000/svg">
  <rect x="16" y="14" width="10" height="10" rx="2" fill="{t['accent']}"/>
  <text x="34" y="23" fill="{t['text_main']}" font-family="monospace" font-size="13.5" font-weight="700">stack</text>
  <text x="92" y="23" fill="{t['text_muted']}" font-family="monospace" font-size="12">ls ~/stack -la</text>
  {"".join(items)}
</svg>"""
    with open(f"assets/stack-{mode}.svg", "w") as f:
        f.write(svg)


def build_stats_svg(stats: dict, mode: str):
    t = THEMES[mode]

    cols_meta = [
        ("commits", stats["commits"], max(100, stats["commits"])),
        ("PRs", stats["prs"], max(80, stats["prs"])),
        ("issues", stats["issues"], max(100, stats["issues"])),
        ("stars", stats["stars"], max(50, stats["stars"])),
        ("repos", stats["repos"], max(40, stats["repos"])),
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
            f'<text x="{bx + 24}" y="{top_y}" text-anchor="middle" fill="{t["text_main"]}" font-family="monospace" font-size="12" font-weight="700">{val_str}</text>'
        )
        bars.append(
            f'<text x="{bx + 24}" y="204" text-anchor="middle" fill="{t["text_sub"]}" font-family="monospace" font-size="11">{lbl}</text>'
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
            f'<text x="{lx + 10}" y="{ly}" fill="{t["text_sub"]}" font-family="monospace" font-size="11">{lang} {pct}%</text>'
        )

    svg = f"""<svg width="860" height="220" viewBox="0 0 860 220" fill="none" xmlns="http://www.w3.org/2000/svg">
  <rect x="16" y="14" width="10" height="10" rx="2" fill="{t['accent']}"/>
  <text x="34" y="23" fill="{t['text_main']}" font-family="monospace" font-size="13.5" font-weight="700">stats</text>
  <rect x="445" y="14" width="10" height="10" rx="2" fill="{t['accent']}"/>
  <text x="463" y="23" fill="{t['text_main']}" font-family="monospace" font-size="13.5" font-weight="700">languages</text>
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
            f'<text x="{mx}" y="48" fill="{t["text_muted"]}" font-family="monospace" font-size="10">{m}</text>'
        )

    days_svg = [
        f'<text x="16" y="72" fill="{t["text_muted"]}" font-family="monospace" font-size="9.5">Mon</text>',
        f'<text x="16" y="98" fill="{t["text_muted"]}" font-family="monospace" font-size="9.5">Wed</text>',
        f'<text x="16" y="124" fill="{t["text_muted"]}" font-family="monospace" font-size="9.5">Fri</text>',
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
    cur_label = "1 day" if stats["current_streak"] == 1 else f"{stats['current_streak']} days"
    long_label = "1 day" if stats["longest_streak"] == 1 else f"{stats['longest_streak']} days"
    svg = f"""<svg width="860" height="165" viewBox="0 0 860 165" fill="none" xmlns="http://www.w3.org/2000/svg">
  <rect x="16" y="12" width="10" height="10" rx="2" fill="{t['accent']}"/>
  <text x="34" y="21" fill="{t['text_main']}" font-family="monospace" font-size="13.5" font-weight="700">streak</text>
  {"".join(months_svg)}
  {"".join(days_svg)}
  {"".join(cells)}
  {streak_box}
  <text x="735" y="72" fill="{t['accent']}" font-family="monospace" font-size="17" font-weight="800">{total_str}</text>
  <text x="735" y="86" fill="{t['text_muted']}" font-family="monospace" font-size="10">total contributions</text>
  <text x="735" y="110" fill="{t['text_main']}" font-family="monospace" font-size="13" font-weight="700">{cur_label}</text>
  <text x="735" y="123" fill="{t['text_muted']}" font-family="monospace" font-size="10">current streak</text>
  <text x="735" y="144" fill="{t['text_main']}" font-family="monospace" font-size="13" font-weight="700">{long_label}</text>
  <text x="735" y="157" fill="{t['text_muted']}" font-family="monospace" font-size="10">longest streak</text>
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
                f'<text x="{lx + 12}" y="{y + 92}" fill="{t["text_sub"]}" font-family="monospace" font-size="11">{lname}</text>'
            )
            lx += 16 + len(lname) * 7 + 14

        cards.append(f"""
  <g>
    <rect x="{x}" y="{y}" width="408" height="104" rx="8" fill="{t['card_bg']}" stroke="{t['card_border']}"/>
    <rect x="{x + 16}" y="{y + 16}" width="9" height="9" rx="2" fill="{t['accent']}"/>
    <text x="{x + 32}" y="{y + 24}" fill="{t['text_main']}" font-family="monospace" font-size="13" font-weight="700">{p['name']}</text>
    <text x="{x + 392}" y="{y + 24}" text-anchor="end" fill="{t['text_muted']}" font-family="monospace" font-size="10.5">{p['badge']}</text>
    <text x="{x + 16}" y="{y + 47}" fill="{t['text_sub']}" font-family="monospace" font-size="11.5">{p['desc1']}</text>
    <text x="{x + 16}" y="{y + 64}" fill="{t['text_sub']}" font-family="monospace" font-size="11.5">{p['desc2']}</text>
    {"".join(lang_nodes)}
  </g>""")

    svg = f"""<svg width="860" height="275" viewBox="0 0 860 275" fill="none" xmlns="http://www.w3.org/2000/svg">
  <rect x="16" y="14" width="10" height="10" rx="2" fill="{t['accent']}"/>
  <text x="34" y="23" fill="{t['text_main']}" font-family="monospace" font-size="13.5" font-weight="700">projects</text>
  <text x="114" y="23" fill="{t['text_muted']}" font-family="monospace" font-size="12">gh repo list --pinned</text>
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
  <text x="16" y="20" fill="{t['accent']}" font-family="monospace" font-size="12" font-weight="700">$ git push origin main</text>
  <text x="195" y="20" fill="{t['text_muted']}" font-family="monospace" font-size="11.5">Writing objects: 100% (51/51), synced {ts}</text>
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
            f'<a href="{url}"><img src="https://img.shields.io/badge/{label.replace(" ", "%20")}-11161f?style=for-the-badge&amp;logoColor=ff2a3c" alt="{label}" /></a>'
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
        build_hero_svg(theme_mode)
        build_about_svg(theme_mode)
        build_stack_svg(theme_mode)
        build_stats_svg(data, theme_mode)
        build_streak_svg(data, theme_mode)
        build_projects_svg(theme_mode)
        build_footer_svg(theme_mode)
    build_readme()
    print("Generated all dark + light SVGs (hero, about, stack, stats, streak, projects, footer).")
