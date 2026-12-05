"""Live GitHub stats card + contribution heatmap, in the same red cinematic language.

Used by update_stats.py (GitHub Action) and by the initial build. Standard library only.
"""
import math
import datetime as dt
from cine import *

LANG_COLORS = [HOT, '#B80F1F', ROSE, BONE, '#7A0710', '#8C5A5E']
LEVELS = ['#16070B', '#4A0A12', '#7A0710', '#B80F1F', '#FF2D3F']


def fmt(v, suffix=''):
    if v is None:
        return '\u2014'
    return f'{v:,}{suffix}'


def globe(cx, cy, R, T=24.0, steps=24):
    """Wireframe globe turning on a tilted axis with a Kochi pin (9.93N 76.27E)."""
    out = f'<circle cx="{cx}" cy="{cy}" r="{R + 22}" fill="url(#glow)" opacity=".6"><animate attributeName="opacity" values=".4;.75;.4" dur="6s" repeatCount="indefinite"/></circle>'
    out += f'<g transform="rotate(-16 {cx} {cy})">'
    out += f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="url(#gsph)"/><circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{ROSE}" stroke-opacity=".45"/>'
    for lat in (-60, -30, 0, 30, 60):
        a = math.radians(lat)
        out += f'<ellipse cx="{cx}" cy="{cy - R * math.sin(a):.1f}" rx="{R * math.cos(a):.1f}" ry="{R * math.cos(a) * .16:.1f}" fill="none" stroke="{ROSE}" stroke-opacity=".22"/>'
    for k in range(6):
        lon = math.radians(k * 30)
        vals = ';'.join(f'{R * abs(math.sin(2 * math.pi * i / steps + lon)):.1f}' for i in range(steps + 1))
        out += (f'<ellipse cx="{cx}" cy="{cy}" rx="{R * abs(math.sin(lon)):.1f}" ry="{R}" fill="none" stroke="{ROSE}" stroke-opacity=".3">'
                f'<animate attributeName="rx" values="{vals}" dur="{T}s" repeatCount="indefinite"/></ellipse>')
    lat = math.radians(9.93)
    py = cy - R * math.sin(lat)
    xs = ';'.join(f'{cx + R * math.cos(lat) * math.sin(2 * math.pi * i / steps):.1f}' for i in range(steps + 1))
    ops = ';'.join(f'{max(0.0, math.cos(2 * math.pi * i / steps)):.2f}' for i in range(steps + 1))
    out += (f'<circle cy="{py:.1f}" r="16" fill="url(#glow)"><animate attributeName="cx" values="{xs}" dur="{T}s" repeatCount="indefinite"/><animate attributeName="opacity" values="{ops}" dur="{T}s" repeatCount="indefinite"/></circle>'
            f'<circle cy="{py:.1f}" r="4.5" fill="{HOT}" stroke="#fff" stroke-width="1.2"><animate attributeName="cx" values="{xs}" dur="{T}s" repeatCount="indefinite"/><animate attributeName="opacity" values="{ops}" dur="{T}s" repeatCount="indefinite"/></circle>'
            f'<circle cy="{py:.1f}" fill="none" stroke="{HOT}" stroke-width="1.4"><animate attributeName="cx" values="{xs}" dur="{T}s" repeatCount="indefinite"/>'
            f'<animate attributeName="r" values="4;22;4" keyTimes="0;.5;1" dur="2.4s" repeatCount="indefinite"/><animate attributeName="stroke-opacity" values=".9;0;.9" keyTimes="0;.5;1" dur="2.4s" repeatCount="indefinite"/></circle>')
    return out + '</g>'


def render_stats(d):
    H = 616
    css = '''
.n{opacity:0;animation:fu .9s cubic-bezier(.2,.7,.2,1) both}
@keyframes fu{from{opacity:0;transform:translateY(10px)}to{opacity:1;transform:none}}
.sd{transform-box:fill-box;transform-origin:left;transform:scaleX(0);animation:gx 1.4s cubic-bezier(.2,.7,.2,1) both}
@keyframes gx{to{transform:scaleX(1)}}
.scan{animation:sc 3.2s ease-in-out infinite}
@keyframes sc{0%{transform:translateX(-200px)}100%{transform:translateX(720px)}}
'''
    defs = (f'<radialGradient id="gsph" cx=".4" cy=".35" r=".8"><stop offset="0" stop-color="{RED}" stop-opacity=".3"/><stop offset="1" stop-color="{RED}" stop-opacity=".03"/></radialGradient>'
            f'<clipPath id="barclip"><rect x="36" y="530" width="648" height="10" rx="5"/></clipPath>')
    login = d.get('login', 'noelvmathews')
    upd = f"UPDATED {d['updated']}" if d.get('updated') else 'AWAITING FIRST SYNC'
    b = f'<circle class="pulse" cx="42" cy="44" r="4" fill="{HOT}"/>'
    b += f'<text class="m" x="56" y="49" font-size="14" letter-spacing="4" fill="{BONE}">GITHUB / @{login.upper()}</text>'
    b += f'<text class="m" x="684" y="49" text-anchor="end" font-size="12" letter-spacing="3" fill="{DIM}">{upd}</text>'
    b += f'<rect x="36" y="68" width="648" height="1" fill="{LINE}"/>'
    b += f'<ellipse cx="130" cy="186" rx="150" ry="110" fill="url(#glow)" opacity=".35"/>'
    b += globe(130, 182, 72)
    b += f'<text class="m" x="250" y="146" font-size="13" letter-spacing="5" fill="{HOT}">BASED IN</text>'
    b += f'<text class="serif" x="250" y="200" font-size="54" fill="{BONE}">Kochi</text>'
    b += f'<text class="m" x="252" y="228" font-size="15" letter-spacing="4" fill="{MUTE}">KERALA, INDIA</text>'
    b += f'<text class="m" x="252" y="254" font-size="13" letter-spacing="3" fill="{DIM}">9.93 N / 76.27 E</text>'
    b += f'<rect x="36" y="290" width="648" height="1" fill="{LINE}"/>'
    items = [('REPOS', d.get('repos'), ''), ('FOLLOWERS', d.get('followers'), ''), ('STARS', d.get('stars'), ''), ('COMMITS / 12M', d.get('commits'), ''),
             ('PULL REQUESTS', d.get('prs'), ''), ('STREAK', d.get('streak'), 'd'), ('BEST STREAK', d.get('longest'), 'd'), ('CONTRIBS / 12M', d.get('total_contrib'), '')]
    for i, (lab, val, suf) in enumerate(items):
        col, row = i % 4, i // 4
        x = 36 + col * 162
        y = 318 + row * 100
        sfx = f'<tspan font-size="20" fill="{DIM}">{suf}</tspan>' if (suf and val is not None) else ''
        b += (f'<g class="n" style="animation-delay:{.3 + i * .12:.2f}s"><text class="m" x="{x}" y="{y}" font-size="12" letter-spacing="2.5" fill="{HOT}">{lab}</text>'
              f'<text class="serif" x="{x}" y="{y + 50}" font-size="46" fill="{BONE if val is not None else DIM}">{fmt(val)}{sfx}</text></g>')
    b += f'<rect x="36" y="402" width="648" height="1" fill="{LINE}"/><rect x="36" y="502" width="648" height="1" fill="{LINE}"/>'
    langs = d.get('langs') or []
    b += f'<text class="m" x="36" y="526" font-size="13" letter-spacing="4" fill="{HOT}" dy="-4">TOP LANGUAGES</text>'
    b += f'<rect x="36" y="540" width="648" height="10" rx="5" fill="#16070B"/>'
    if langs:
        x = 36.0
        total = sum(p for _, p in langs) or 1
        b += '<g clip-path="url(#barclip)">'
        for i, (name, pct) in enumerate(langs):
            w = 648 * pct / total
            b += f'<rect class="sd" x="{x:.1f}" y="540" width="{w:.1f}" height="10" fill="{LANG_COLORS[i % len(LANG_COLORS)]}" style="animation-delay:{.6 + i * .2:.1f}s"/>'
            x += w
        b += '</g>'
        lx = 36.0
        for i, (name, pct) in enumerate(langs[:5]):
            b += (f'<circle cx="{lx + 4}" cy="578" r="4.5" fill="{LANG_COLORS[i % len(LANG_COLORS)]}"/>'
                  f'<text class="m" x="{lx + 15}" y="583" font-size="13" fill="{BONE}">{name} <tspan fill="{DIM}">{pct:.0f}%</tspan></text>')
            lx += (len(name) + 5) * 8.2 + 30
    else:
        b += f'<g clip-path="url(#barclip)"><rect class="scan" x="36" y="540" width="140" height="10" fill="url(#rule)"/></g>'
        b += f'<text class="m" x="36" y="582" font-size="12" letter-spacing="3" fill="{DIM}">AWAITING FIRST SYNC</text>'
    b += embers(W, H, 10, seed=3) + corners(W, H) + vignette(W, H) + grain(W, H, .05)
    return svg(W, H, b, defs, css, f'GitHub stats for {login}')


def _level(c, mx):
    if c <= 0:
        return 0
    r = c / max(mx, 1)
    return 1 if r <= .25 else 2 if r <= .5 else 3 if r <= .75 else 4


def render_activity(d):
    H = 246
    weeks = d.get('weeks')
    if not weeks:
        end = dt.date.today()
        start = end - dt.timedelta(days=end.weekday() + 1 + 52 * 7) if end.weekday() != 6 else end - dt.timedelta(days=52 * 7)
        weeks, cur = [], start
        for _ in range(53):
            weeks.append([(cur + dt.timedelta(days=k), None) for k in range(7)])
            cur += dt.timedelta(days=7)
    else:
        weeks = weeks[-53:]
    mx = max([c for wk in weeks for _, c in wk if c is not None] or [1])
    css = '''
.c{opacity:0;transform-box:fill-box;transform-origin:center;animation:ci .6s cubic-bezier(.2,.7,.2,1) both}
@keyframes ci{from{opacity:0;transform:scale(.3)}to{opacity:1;transform:none}}
.pl{animation:pw 6s ease-in-out infinite}
@keyframes pw{0%,100%{opacity:1}50%{opacity:.78}}
@keyframes scn{0%{transform:translateX(-60px)}60%,100%{transform:translateX(720px)}}
.scn{animation:scn 7s ease-in-out infinite}
'''
    X0, Y0, S = 34, 104, 12.5
    cells, marks, last_m = '', [], None
    for ci_, wk in enumerate(weeks):
        first = wk[0][0]
        if first.month != last_m:
            marks.append((ci_, first.strftime('%b').upper()))
        last_m = first.month
        for r, (day, c) in enumerate(wk):
            lvl = _level(c, mx) if c is not None else 0
            cells += (f'<rect class="c" x="{X0 + ci_ * S:.1f}" y="{Y0 + r * S:.1f}" width="10" height="10" rx="2.5" fill="{LEVELS[lvl]}" '
                      f'style="animation-delay:{ci_ * .03 + r * .01:.2f}s"/>')
    months = ''
    for k, (ci_, name) in enumerate(marks):
        nxt = marks[k + 1][0] if k + 1 < len(marks) else 99
        if nxt - ci_ >= 3 and ci_ < 51:
            months += f'<text class="m" x="{X0 + ci_ * S:.1f}" y="92" font-size="10" letter-spacing="1.5" fill="{DIM}">{name}</text>'
    total = d.get('total_contrib')
    defs = f'<clipPath id="hm"><rect x="{X0 - 2}" y="{Y0 - 2}" width="{53 * S + 4}" height="{7 * S + 4}"/></clipPath>'
    b = f'<circle class="pulse" cx="42" cy="44" r="4" fill="{HOT}"/>'
    b += f'<text class="m" x="56" y="49" font-size="14" letter-spacing="4" fill="{BONE}">CONTRIBUTION ACTIVITY</text>'
    b += f'<text class="m" x="684" y="49" text-anchor="end" font-size="12" letter-spacing="2" fill="{DIM}">{(fmt(total) + " IN 12 MONTHS") if total is not None else "AWAITING FIRST SYNC"}</text>'
    b += f'<rect x="36" y="68" width="648" height="1" fill="{LINE}"/>'
    b += months + f'<g class="pl">{cells}</g>'
    b += f'<g clip-path="url(#hm)"><g class="scn"><rect x="0" y="{Y0 - 4}" width="80" height="{7 * S + 8}" fill="url(#band)"/></g></g>'
    lx = 500
    b += f'<text class="m" x="{lx - 8}" y="{H - 28}" text-anchor="end" font-size="10" letter-spacing="2" fill="{DIM}">LESS</text>'
    for i, col in enumerate(LEVELS):
        b += f'<rect x="{lx + i * 15}" y="{H - 37}" width="11" height="11" rx="3" fill="{col}"/>'
    b += f'<text class="m" x="{lx + 5 * 15 + 4}" y="{H - 28}" font-size="10" letter-spacing="2" fill="{DIM}">MORE</text>'
    b += embers(W, H, 6, seed=9) + corners(W, H) + vignette(W, H) + grain(W, H, .04)
    return svg(W, H, b, defs, css, 'GitHub contribution activity over the last 12 months')
