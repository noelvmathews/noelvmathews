"""Renders the live GitHub stats card and the contribution heatmap as animated SVGs.

Used by update_stats.py (GitHub Action) and by the initial build.
Pure standard library. Palette: near-black base, ember red accent.
"""
import math
import datetime as dt

BG = '#05070A'
RED = '#D93A2E'
TXT = '#E8ECE8'
SOFT = '#C7CEC9'
MUTE = '#9AA3A3'
DIM = '#6C7676'
FONT = "'Helvetica Neue',Helvetica,Arial,sans-serif"
MONO = "'SF Mono',SFMono-Regular,Menlo,Consolas,'Courier New',monospace"
LANG_COLORS = ['#D93A2E', '#F07A5A', '#B3262B', '#E8ECE8', '#7B8584', '#8E1F22']
LEVELS = ['#121820', '#4A1518', '#7E1D20', '#B3262B', '#EC4A3C']

GLASS_DEFS = f'''
<linearGradient id="gf" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".09"/><stop offset="1" stop-color="#fff" stop-opacity=".015"/></linearGradient>
<linearGradient id="gs" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".38"/><stop offset=".35" stop-color="#fff" stop-opacity=".06"/><stop offset=".7" stop-color="{RED}" stop-opacity=".28"/><stop offset="1" stop-color="#fff" stop-opacity=".1"/></linearGradient>
<linearGradient id="gl" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".5"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<linearGradient id="gsh" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".11"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<radialGradient id="gbg"><stop offset="0" stop-color="{RED}" stop-opacity=".42"/><stop offset="1" stop-color="{RED}" stop-opacity="0"/></radialGradient>
<linearGradient id="sw" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{RED}" stop-opacity="0"/><stop offset=".5" stop-color="{RED}" stop-opacity="1"/><stop offset="1" stop-color="{RED}" stop-opacity="0"/></linearGradient>
'''

BASE_CSS = '''
@keyframes fu{from{opacity:0;transform:translateY(12px)}to{opacity:1;transform:none}}
@keyframes gshine{0%{transform:translateX(0)}50%,100%{transform:translateX(var(--d))}}
.gsh{animation:gshine 8s ease-in-out infinite}
.gb0{animation:gbl0 13s ease-in-out infinite alternate}
@keyframes gbl0{from{transform:translateX(-50px)}to{transform:translateX(70px)}}
.gb1{animation:gbl1 17s ease-in-out infinite alternate}
@keyframes gbl1{from{transform:translateX(60px)}to{transform:translateX(-60px)}}
@keyframes dp{0%,100%{opacity:.35}50%{opacity:1}}
'''


def svg(w, h, body, defs='', css='', title='', frame=True):
    fr = f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="18" fill="{BG}" stroke="#121821"/>' if frame else ''
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{title}">'
            f'<title>{title}</title><defs>{GLASS_DEFS}{defs}</defs>'
            f'<style>text{{font-family:{FONT}}}.m{{font-family:{MONO}}}{BASE_CSS}{css}</style>{fr}{body}</svg>')


def glass(idx, x, y, w, h, r=22, delay=0.0, blob=0):
    """Frosted-glass panel: dark translucent base, drifting red glow underneath,
    a sweeping specular band, a gradient rim and a top highlight."""
    s = h * 0.36
    x0 = x - 190
    defs = f'<clipPath id="gc{idx}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}"/></clipPath>'
    body = (
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="#0A0E13" fill-opacity=".82"/>'
        f'<g clip-path="url(#gc{idx})">'
        f'<ellipse class="gb{blob % 2}" cx="{x + w * .3:.0f}" cy="{y + h}" rx="{w * .4:.0f}" ry="{h * .55:.0f}" fill="url(#gbg)"/>'
        f'<g class="gsh" style="--d:{w + 340}px;animation-delay:{delay}s">'
        f'<polygon points="{x0 + s:.0f},{y} {x0 + s + 120:.0f},{y} {x0 + 120:.0f},{y + h} {x0:.0f},{y + h}" fill="url(#gsh)"/></g></g>'
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="url(#gf)" stroke="url(#gs)"/>'
        f'<rect x="{x + r}" y="{y + .6}" width="{w - 2 * r}" height="1" fill="url(#gl)"/>'
    )
    return defs, body


def fmt(v, suffix=''):
    if v is None:
        return '\u2014'
    return f'{v:,}{suffix}'


# ---------------------------------------------------------------- GLOBE
def globe(cx, cy, R, T=24.0, steps=24):
    """Wireframe globe turning on a tilted axis, with a Kochi pin (9.93N 76.27E)."""
    out = f'<circle cx="{cx}" cy="{cy}" r="{R + 14}" fill="url(#gbg)" opacity=".5"><animate attributeName="opacity" values=".35;.65;.35" dur="6s" repeatCount="indefinite"/></circle>'
    out += f'<g transform="rotate(-16 {cx} {cy})">'
    out += f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="url(#gsph)"/>'
    out += f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{SOFT}" stroke-opacity=".4"/>'
    for lat in (-60, -30, 0, 30, 60):
        a = math.radians(lat)
        out += f'<ellipse cx="{cx}" cy="{cy - R * math.sin(a):.1f}" rx="{R * math.cos(a):.1f}" ry="{R * math.cos(a) * .16:.1f}" fill="none" stroke="{SOFT}" stroke-opacity=".2"/>'
    for k in range(6):
        lon = math.radians(k * 30)
        vals = ';'.join(f'{R * abs(math.sin(2 * math.pi * i / steps + lon)):.1f}' for i in range(steps + 1))
        out += (f'<ellipse cx="{cx}" cy="{cy}" rx="{R * abs(math.sin(lon)):.1f}" ry="{R}" fill="none" stroke="{SOFT}" stroke-opacity=".26">'
                f'<animate attributeName="rx" values="{vals}" dur="{T}s" repeatCount="indefinite"/></ellipse>')
    lat = math.radians(9.93)
    py = cy - R * math.sin(lat)
    lam0 = 0.0
    xs = ';'.join(f'{cx + R * math.cos(lat) * math.sin(2 * math.pi * i / steps + lam0):.1f}' for i in range(steps + 1))
    ops = ';'.join(f'{max(0.0, math.cos(2 * math.pi * i / steps + lam0)):.2f}' for i in range(steps + 1))
    pin = (f'<circle cy="{py:.1f}" r="16" fill="url(#gbg)"><animate attributeName="cx" values="{xs}" dur="{T}s" repeatCount="indefinite"/>'
           f'<animate attributeName="opacity" values="{ops}" dur="{T}s" repeatCount="indefinite"/></circle>'
           f'<circle cy="{py:.1f}" r="4" fill="{RED}" stroke="#fff" stroke-width="1.2"><animate attributeName="cx" values="{xs}" dur="{T}s" repeatCount="indefinite"/>'
           f'<animate attributeName="opacity" values="{ops}" dur="{T}s" repeatCount="indefinite"/></circle>'
           f'<circle cy="{py:.1f}" fill="none" stroke="{RED}" stroke-width="1.4"><animate attributeName="cx" values="{xs}" dur="{T}s" repeatCount="indefinite"/>'
           f'<animate attributeName="r" values="4;20;4" keyTimes="0;.5;1" dur="2.4s" repeatCount="indefinite"/>'
           f'<animate attributeName="stroke-opacity" values=".9;0;.9" keyTimes="0;.5;1" dur="2.4s" repeatCount="indefinite"/></circle>')
    out += pin + '</g>'
    return out


# ---------------------------------------------------------------- STATS CARD
def render_stats(d):
    W, H = 1200, 400
    gd0, g0 = glass(0, 20, 20, 330, 360, delay=0.5, blob=0)
    gd1, g1 = glass(1, 370, 20, 810, 360, delay=2.0, blob=1)
    defs = gd0 + gd1 + f'<radialGradient id="gsph" cx=".4" cy=".35" r=".8"><stop offset="0" stop-color="{RED}" stop-opacity=".22"/><stop offset="1" stop-color="{RED}" stop-opacity=".02"/></radialGradient>'
    defs += '<clipPath id="barclip"><rect x="398" y="298" width="754" height="10" rx="5"/></clipPath>'
    css = '''
.n{opacity:0;animation:fu .9s cubic-bezier(.2,.7,.2,1) both}
.sd{transform-box:fill-box;transform-origin:left;transform:scaleX(0);animation:gx 1.4s cubic-bezier(.2,.7,.2,1) both}
@keyframes gx{to{transform:scaleX(1)}}
.scan{animation:sc 3.2s ease-in-out infinite}
@keyframes sc{0%{transform:translateX(-200px)}100%{transform:translateX(900px)}}
'''
    body = g0 + g1
    body += f'<text class="m" x="50" y="56" font-size="10" letter-spacing="4" fill="{DIM}">BASED IN</text>'
    body += globe(185, 190, 104)
    body += f'<text class="m" x="185" y="334" text-anchor="middle" font-size="12" letter-spacing="5" fill="{TXT}">KOCHI, KERALA</text>'
    body += f'<text class="m" x="185" y="352" text-anchor="middle" font-size="10" letter-spacing="3" fill="{DIM}">9.93 N / 76.27 E</text>'

    login = d.get('login', 'noelvmathews')
    upd_label = f"UPDATED {d['updated']}" if d.get('updated') else 'AWAITING FIRST SYNC'
    body += f'<circle cx="402" cy="52" r="3" fill="{RED}" style="animation:dp 2s ease-in-out infinite"/>'
    body += f'<text class="m" x="414" y="56" font-size="11" letter-spacing="4" fill="{SOFT}">GITHUB / @{login.upper()}</text>'
    body += f'<text class="m" x="1152" y="56" text-anchor="end" font-size="10" letter-spacing="3" fill="{DIM}">{upd_label}</text>'
    body += f'<rect x="398" y="72" width="754" height="1" fill="#1b232d"/>'
    items = [('REPOSITORIES', d.get('repos'), ''), ('FOLLOWERS', d.get('followers'), ''), ('STARS EARNED', d.get('stars'), ''), ('COMMITS / 12 MO', d.get('commits'), ''),
             ('PULL REQUESTS', d.get('prs'), ''), ('CURRENT STREAK', d.get('streak'), ' days'), ('LONGEST STREAK', d.get('longest'), ' days'), ('CONTRIBUTIONS / 12 MO', d.get('total_contrib'), '')]
    for i, (lab, val, suf) in enumerate(items):
        col, row = i % 4, i // 4
        x = 398 + col * 190
        y = 108 + row * 92
        delay = 0.3 + i * 0.12
        vtxt = fmt(val)
        sfx = f'<tspan font-size="14" fill="{DIM}">{suf if val != 1 else suf.rstrip("s")}</tspan>' if (suf and val is not None) else ''
        body += (f'<g class="n" style="animation-delay:{delay:.2f}s">'
                 f'<text class="m" x="{x}" y="{y}" font-size="9.5" letter-spacing="2.5" fill="{DIM}">{lab}</text>'
                 f'<text x="{x}" y="{y + 44}" font-size="40" font-weight="300" fill="{TXT if val is not None else DIM}">{vtxt}{sfx}</text></g>')
    body += f'<rect x="398" y="162" width="754" height="1" fill="#1b232d"/><rect x="398" y="254" width="754" height="1" fill="#1b232d"/>'

    langs = d.get('langs') or []
    body += f'<text class="m" x="398" y="284" font-size="10" letter-spacing="3" fill="{DIM}">TOP LANGUAGES</text>'
    body += f'<rect x="398" y="298" width="754" height="10" rx="5" fill="#121820"/>'
    if langs:
        x = 398.0
        seg = '<g clip-path="url(#barclip)">'
        total = sum(p for _, p in langs) or 1
        for i, (name, pct) in enumerate(langs):
            w = 754 * pct / total
            seg += f'<rect class="sd" x="{x:.1f}" y="298" width="{w:.1f}" height="10" fill="{LANG_COLORS[i % len(LANG_COLORS)]}" style="animation-delay:{.6 + i * .2:.1f}s"/>'
            x += w
        body += seg + '</g>'
        for i, (name, pct) in enumerate(langs[:5]):
            lx = 398 + i * 152
            body += (f'<circle cx="{lx + 4}" cy="336" r="4" fill="{LANG_COLORS[i % len(LANG_COLORS)]}"/>'
                     f'<text class="m" x="{lx + 14}" y="340" font-size="11" fill="{SOFT}">{name} <tspan fill="{DIM}">{pct:.0f}%</tspan></text>')
    else:
        body += f'<g clip-path="url(#barclip)"><rect class="scan" x="398" y="298" width="140" height="10" fill="url(#sw)"/></g>'
        body += f'<text class="m" x="398" y="340" font-size="10.5" letter-spacing="3" fill="{DIM}">AWAITING FIRST SYNC</text>'
    return svg(W, H, body, defs, css, f'GitHub stats for {login}')


# ---------------------------------------------------------------- ACTIVITY HEATMAP
def _level(c, mx):
    if c <= 0:
        return 0
    r = c / max(mx, 1)
    return 1 if r <= .25 else 2 if r <= .5 else 3 if r <= .75 else 4


def render_activity(d):
    W, H = 1200, 272
    gd, g = glass(0, 20, 20, 1160, 232, delay=1.0)
    weeks = d.get('weeks')
    if not weeks:
        end = dt.date.today()
        start = end - dt.timedelta(days=end.weekday() + 1 + 52 * 7) if end.weekday() != 6 else end - dt.timedelta(days=52 * 7)
        weeks = []
        cur = start
        for _ in range(53):
            weeks.append([(cur + dt.timedelta(days=k), None) for k in range(7)])
            cur += dt.timedelta(days=7)
        seeded = True
    else:
        weeks = weeks[-53:]
        seeded = False
    mx = max([c for wk in weeks for _, c in wk if c is not None] or [1])
    css = '''
.c{opacity:0;transform-box:fill-box;transform-origin:center;animation:ci .6s cubic-bezier(.2,.7,.2,1) both}
@keyframes ci{from{opacity:0;transform:scale(.3)}to{opacity:1;transform:none}}
.pl{animation:pw 6s ease-in-out infinite}
@keyframes pw{0%,100%{opacity:1}50%{opacity:.72}}
'''
    X0, Y0, S = 84, 106, 20
    cells = ''
    marks = []
    last_m = None
    for ci_, wk in enumerate(weeks):
        first = wk[0][0]
        if first.month != last_m:
            marks.append((ci_, first.strftime("%b").upper()))
        last_m = first.month
        for r, (day, c) in enumerate(wk):
            lvl = _level(c, mx) if c is not None else 0
            col = LEVELS[lvl]
            cells += (f'<rect class="c" x="{X0 + ci_ * S}" y="{Y0 + r * S}" width="16" height="16" rx="4" fill="{col}" '
                      f'style="animation-delay:{ci_ * .03 + r * .01:.2f}s"/>')
    months = ''
    for k, (ci_, name) in enumerate(marks):
        nxt = marks[k + 1][0] if k + 1 < len(marks) else 99
        if nxt - ci_ >= 3 and ci_ < 51:
            months += f'<text class="m" x="{X0 + ci_ * S}" y="92" font-size="9.5" letter-spacing="2" fill="{DIM}">{name}</text>'
    defs = gd + '<filter id="cg" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="0"/></filter>'
    total = d.get('total_contrib')
    body = g
    body += f'<circle cx="52" cy="56" r="3" fill="{RED}" style="animation:dp 2s ease-in-out infinite"/>'
    body += f'<text class="m" x="64" y="60" font-size="11" letter-spacing="4" fill="{SOFT}">CONTRIBUTION ACTIVITY</text>'
    body += f'<text class="m" x="1152" y="60" text-anchor="end" font-size="10" letter-spacing="3" fill="{DIM}">{(fmt(total) + ' CONTRIBUTIONS / LAST 12 MONTHS') if total is not None else 'AWAITING FIRST SYNC'}</text>'
    for r, lab in ((1, 'MON'), (3, 'WED'), (5, 'FRI')):
        body += f'<text class="m" x="48" y="{Y0 + r * S + 11}" font-size="8.5" letter-spacing="1.5" fill="{DIM}">{lab}</text>'
    body += months + f'<g class="pl">{cells}</g>'
    lx = 560
    body += f'<text class="m" x="{lx}" y="60" font-size="9" letter-spacing="2" fill="{DIM}" text-anchor="end" transform="translate(-6 0)">LESS</text>'
    for i, col in enumerate(LEVELS):
        body += f'<rect x="{lx + i * 14}" y="51" width="10" height="10" rx="3" fill="{col}"/>'
    body += f'<text class="m" x="{lx + 5 * 14 + 4}" y="60" font-size="9" letter-spacing="2" fill="{DIM}">MORE</text>'
    return svg(W, H, body, defs, css, 'GitHub contribution activity over the last 12 months')
