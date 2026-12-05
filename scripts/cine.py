"""Shared design system for the profile: blood-red cinematic noir.

Pure standard library. Every asset is a self-contained SVG (GitHub renders them
through <img>, so: CSS + SMIL animation yes, scripts / external fonts no).

Design language: letterboxed film frames, serif title cards, mono "slate" labels,
embers, grain, light sweeps. One accent colour family: red.
"""
import random

W = 720                      # every section is 720 wide -> scales cleanly to phones

BG = '#050001'
PANEL = '#0D0204'
RED = '#E10D1F'
HOT = '#FF2D3F'
BLOOD = '#7A0710'
DEEP = '#3A0409'
ROSE = '#FF9AA2'
BONE = '#F6E9E6'
MUTE = '#B99496'
DIM = '#7D5659'
LINE = '#2A0A0E'

SERIF = "'Didot','Bodoni 72','Playfair Display',Georgia,'Times New Roman',serif"
SANS = "'Helvetica Neue',Helvetica,Arial,sans-serif"
MONO = "'SF Mono',SFMono-Regular,Menlo,Consolas,'Courier New',monospace"

EASE = 'cubic-bezier(.2,.7,.2,1)'


def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def kf(name, steps, total):
    """steps: [(seconds, 'css declarations'[, easing])] -> @keyframes over `total` seconds."""
    out = f'@keyframes {name}{{'
    for st in steps:
        t, css = st[0], st[1]
        ease = st[2] if len(st) > 2 else EASE
        out += f'{t / total * 100:.4f}%{{{css};animation-timing-function:{ease}}}'
    return out + '}'


def window(name, t0, t1, total, d=.5, rise=10, hold_css='opacity:1', hide_css='opacity:0'):
    """Hidden until t0, eased in over d, visible until t1, eased out over d, hidden afterwards."""
    a = f'{hide_css};transform:translateY({rise}px)'
    b = f'{hold_css};transform:none'
    steps = [(0, a), (max(t0 - .001, 0), a), (t0 + d, b), (max(t1, t0 + d), b), (t1 + d, a), (total, a)]
    return kf(name, steps, total)


DEFS_COMMON = f'''
<radialGradient id="vg" cx=".5" cy=".5" r=".75"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".78"/></radialGradient>
<radialGradient id="glow" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="{HOT}" stop-opacity=".55"/><stop offset=".5" stop-color="{RED}" stop-opacity=".18"/><stop offset="1" stop-color="{RED}" stop-opacity="0"/></radialGradient>
<linearGradient id="rule" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{RED}" stop-opacity="0"/><stop offset=".5" stop-color="{HOT}"/><stop offset="1" stop-color="{RED}" stop-opacity="0"/></linearGradient>
<linearGradient id="chrome" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".45" stop-color="#FFD5D8"/><stop offset=".55" stop-color="#E8707A"/><stop offset="1" stop-color="#A30C18"/></linearGradient>
<linearGradient id="shine" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".95"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<linearGradient id="band" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{HOT}" stop-opacity="0"/><stop offset=".5" stop-color="{HOT}" stop-opacity=".22"/><stop offset="1" stop-color="{HOT}" stop-opacity="0"/></linearGradient>
<filter id="grain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="1" seed="3"><animate attributeName="seed" values="1;5;2;8;4;7;3;6" dur="0.8s" calcMode="discrete" repeatCount="indefinite"/></feTurbulence><feColorMatrix type="matrix" values="0 0 0 0 1  0 0 0 0 .25  0 0 0 0 .25  0 0 0 .9 0"/></filter>
<filter id="blur8" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="8"/></filter>
<filter id="blur18" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="18"/></filter>
'''

BASE_CSS = f'''
text{{font-family:{SANS}}}
.serif{{font-family:{SERIF}}}
.m{{font-family:{MONO}}}
@keyframes rise{{0%{{transform:translate(0,0);opacity:0}}12%{{opacity:.95}}85%{{opacity:.5}}100%{{transform:translate(var(--dx),var(--dy));opacity:0}}}}
.em{{animation:rise var(--t) linear infinite;animation-delay:var(--d)}}
@keyframes pulse{{0%,100%{{opacity:.35}}50%{{opacity:1}}}}
.pulse{{animation:pulse 2.4s ease-in-out infinite}}
@keyframes blink{{0%,49%{{opacity:1}}50%,100%{{opacity:0}}}}
.blink{{animation:blink 1.1s steps(1) infinite}}
@keyframes sweep{{0%{{transform:translateX(-260px)}}45%,100%{{transform:translateX(var(--sw,900px))}}}}
.sweep{{animation:sweep 7s ease-in-out infinite}}
@keyframes rulerun{{0%{{transform:translateX(-120px);opacity:0}}15%{{opacity:1}}85%{{opacity:1}}100%{{transform:translateX(var(--rw,700px));opacity:0}}}}
.rulerun{{animation:rulerun 4.6s cubic-bezier(.5,0,.3,1) infinite}}
@keyframes fadein{{from{{opacity:0;transform:translateY(8px)}}to{{opacity:1;transform:none}}}}
.fi{{animation:fadein .9s {EASE} both}}
@media (prefers-reduced-motion:reduce){{.em,.sweep,.rulerun,.blink,.pulse{{animation:none}}}}
'''


def embers(w, h, n=14, seed=1, top=0, bottom=None):
    """Rising ember particles, pure CSS. Spread through the full height with negative delays."""
    rnd = random.Random(seed)
    bottom = h if bottom is None else bottom
    out = ''
    for _ in range(n):
        x = rnd.uniform(10, w - 10)
        r = rnd.choice([.9, 1.2, 1.6, 2.1, 2.6])
        t = rnd.uniform(7, 15)
        d = -rnd.uniform(0, t)
        dx = rnd.uniform(-50, 50)
        dy = -(bottom - top) * rnd.uniform(.5, .95)
        col = rnd.choice([HOT, RED, ROSE, '#FF5A66'])
        out += (f'<circle class="em" cx="{x:.0f}" cy="{bottom - 6}" r="{r}" fill="{col}" '
                f'style="--t:{t:.1f}s;--d:{d:.1f}s;--dx:{dx:.0f}px;--dy:{dy:.0f}px"/>')
    return out


def corners(w, h, pad=14, ln=16, col=DIM, op=.7):
    s = f'stroke="{col}" stroke-opacity="{op}" stroke-width="1.2" fill="none"'
    return (f'<path d="M{pad} {pad + ln}V{pad}H{pad + ln}" {s}/><path d="M{w - pad - ln} {pad}H{w - pad}V{pad + ln}" {s}/>'
            f'<path d="M{pad} {h - pad - ln}V{h - pad}H{pad + ln}" {s}/><path d="M{w - pad - ln} {h - pad}H{w - pad}V{h - pad - ln}" {s}/>')


def svg(w, h, body, defs='', css='', title='', frame=True):
    fr = (f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="16" fill="{BG}" stroke="{LINE}"/>' if frame else '')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{esc(title)}">'
            f'<title>{esc(title)}</title><defs>{DEFS_COMMON}{defs}</defs><style>{BASE_CSS}{css}</style>{fr}{body}</svg>')


def heading(num, title, sub, w=W, y=0):
    """Chapter title card used at the top of every section. Returns (body, height)."""
    b = f'<g transform="translate(0 {y})">'
    b += f'<text class="m" x="36" y="46" font-size="15" letter-spacing="6" fill="{HOT}">CHAPTER {num}</text>'
    b += f'<circle class="pulse" cx="20" cy="41" r="3.5" fill="{HOT}"/>'
    b += f'<text class="serif" x="34" y="92" font-size="46" letter-spacing="3" fill="{BONE}">{esc(title)}</text>'
    b += f'<text class="m" x="{w - 36}" y="46" text-anchor="end" font-size="13" letter-spacing="4" fill="{DIM}">{esc(sub)}</text>'
    b += f'<rect x="36" y="108" width="{w - 72}" height="1" fill="{LINE}"/>'
    b += f'<g clip-path="url(#hclip)"><rect class="rulerun" style="--rw:{w}px" x="0" y="107" width="140" height="3" fill="url(#rule)"/></g>'
    b += '</g>'
    defs = f'<clipPath id="hclip"><rect x="36" y="100" width="{w - 72}" height="20"/></clipPath>'
    return b, defs, 126


def vignette(w, h):
    return f'<rect width="{w}" height="{h}" rx="16" fill="url(#vg)" pointer-events="none"/>'


def grain(w, h, op=.07):
    return f'<rect width="{w}" height="{h}" rx="16" filter="url(#grain)" opacity="{op}"/>'
