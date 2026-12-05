"""Static-content sections of the profile (everything except live GitHub data and the hero)."""
import math
import random
from cine import *


def card_sweep(clip_id, x, y, w, h, r=14, delay=0.0, period=9):
    """A soft red light band that sweeps across one card, clipped to its rounded rect."""
    defs = f'<clipPath id="{clip_id}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}"/></clipPath>'
    body = (f'<g clip-path="url(#{clip_id})"><g class="sweep" style="--sw:{w + 420}px;animation-duration:{period}s;animation-delay:{delay}s">'
            f'<polygon points="{x - 300},{y} {x - 180},{y} {x - 250},{y + h} {x - 370},{y + h}" fill="url(#band)"/></g></g>')
    return defs, body


# ------------------------------------------------------------------ NUMBERS
def numbers():
    hb, hd, y0 = heading('00', 'THE NUMBERS', 'BOX OFFICE')
    LH = 96
    cyc = 12.0
    css = ''
    defs = hd
    body = hb
    cells = [
        ('20', '+', 'TEAM MEMBERS LED', 'CodeKootu student collective'),
        ('07', '', 'PROJECTS BUILT', 'backend, ML, embedded, infra'),
        ('07', '', 'LANGUAGES', 'Python, Go, C++, JS, SQL and more'),
        (None, '1ST', 'PLACE AT CONVERGE', 'real-time systems contest'),
    ]
    k = 0
    for i, (num, suf, lab, sub) in enumerate(cells):
        col, row = i % 2, i // 2
        x = 24 + col * 340
        y = y0 + row * 176
        w, h = 332, 164
        d, b = card_sweep(f'ns{i}', x, y, w, h, delay=i * .7)
        defs += d
        body += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="{PANEL}" stroke="{LINE}"/>' + b
        body += f'<rect x="{x}" y="{y + 28}" width="3" height="{h - 56}" fill="{RED}"/>'
        if num:
            ox = x + 26
            for j, ch in enumerate(num):
                tgt = int(ch) if not (j == 1 and ch == '0' and num == '20') else 10
                name = f'od{k}'
                k += 1
                css += kf(name, [(0, 'transform:translateY(0)'), (.3 + j * .25, 'transform:translateY(0)'), (2.6 + j * .3, f'transform:translateY({-LH * tgt}px)'),
                                 (cyc - .9, f'transform:translateY({-LH * tgt}px)'), (cyc - .3, 'transform:translateY(0)'), (cyc, 'transform:translateY(0)')], cyc)
                css += f'.{name}{{animation:{name} {cyc}s linear infinite both}}'
                cid = f'oc{name}'
                defs += f'<clipPath id="{cid}"><rect x="{ox + j * 52}" y="{y + 20}" width="52" height="{LH}"/></clipPath>'
                body += f'<g clip-path="url(#{cid})"><g class="{name}">'
                for n in list('0123456789') + ['0']:
                    pass
                for idx in range(11):
                    dgt = idx % 10
                    body += f'<text class="serif" x="{ox + j * 52 + 26}" y="{y + 20 + idx * LH + 76}" text-anchor="middle" font-size="86" fill="{BONE}">{dgt}</text>'
                body += '</g></g>'
            if suf:
                body += f'<text class="serif" x="{ox + len(num) * 52 + 4}" y="{y + 96}" font-size="62" fill="{HOT}">{suf}</text>'
        else:
            body += f'<text class="serif" x="{x + 26}" y="{y + 96}" font-size="86" fill="url(#chrome)">{suf}</text>'
            body += f'<text class="serif" x="{x + 26}" y="{y + 96}" font-size="86" fill="url(#sheenN)">{suf}</text>'
        body += f'<text class="m" x="{x + 26}" y="{y + 126}" font-size="15" letter-spacing="3" fill="{HOT}">{lab}</text>'
        body += f'<text x="{x + 26}" y="{y + 150}" font-size="16" fill="{MUTE}">{esc(sub)}</text>'
    defs += (f'<linearGradient id="sheenN" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="120" y2="0" gradientTransform="translate(-140 0)">'
             f'<stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".95"/><stop offset="1" stop-color="#fff" stop-opacity="0"/>'
             f'<animateTransform attributeName="gradientTransform" type="translate" values="360 0;640 0;640 0" keyTimes="0;.4;1" dur="5s" repeatCount="indefinite"/></linearGradient>')
    H = y0 + 2 * 176 + 12
    body += embers(W, H, 10, seed=11)
    body += corners(W, H) + vignette(W, H) + grain(W, H, .05)
    return svg(W, H, body, defs, css, 'The numbers: 20 plus team members led at CodeKootu, 7 projects, 7 languages, first place at CONVERGE.')


# ------------------------------------------------------------------ SYNOPSIS
def synopsis():
    hb, hd, y0 = heading('01', 'THE SYNOPSIS', 'LOGLINE')
    defs = hd + (f'<linearGradient id="sheenL" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="200" y2="0" gradientTransform="translate(-240 0)">'
                 f'<stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#FFD0D4" stop-opacity=".95"/><stop offset="1" stop-color="#fff" stop-opacity="0"/>'
                 f'<animateTransform attributeName="gradientTransform" type="translate" values="-240 0;760 0;760 0" keyTimes="0;.45;1" dur="8s" repeatCount="indefinite"/></linearGradient>')
    body = hb
    # ghost monogram
    body += f'<text class="serif" x="690" y="470" text-anchor="end" font-size="330" font-weight="700" fill="none" stroke="{RED}" stroke-opacity=".07" stroke-width="1.4">NM</text>'
    ly = y0 + 30
    lines = [[('A computer-science student who builds', BONE)],
             [('backend systems, ', BONE), ('breaks things', HOT), (' to learn', BONE)],
             [('security, and ', BONE), ('leads a team of twenty.', HOT)]]
    body += f'<rect x="36" y="{ly + 4}" width="3" height="128" fill="{RED}"/><rect class="pulse" x="36" y="{ly + 4}" width="3" height="128" fill="{HOT}"/>'
    for i, parts in enumerate(lines):
        for layer in ('base', 'sheen'):
            t = f'<text class="serif" x="62" y="{ly + 36 + i * 46}" font-size="31" font-style="italic">'
            for txt, col in parts:
                t += f'<tspan fill="{col if layer == "base" else "url(#sheenL)"}">{esc(txt)}</tspan>'
            body += t + '</text>'
    rows = [
        ('STUDYING', ['B.Tech CSE (Elevate cohort) at MITS Kochi,', 'plus the IIT Madras BS in Data Science.']),
        ('NOW', ["Building CodeKootu's platform and", 'distributed services in Go. Learning', 'full-stack and architecture at 100x School.']),
        ('LOOKING FOR', ['Internships and projects in backend,', 'security and machine learning.']),
    ]
    y = ly + 168
    for i, (lab, ls) in enumerate(rows):
        h = 34 + len(ls) * 28
        body += f'<rect x="36" y="{y - 20}" width="{W - 72}" height="1" fill="{LINE}"/>'
        body += f'<text class="m" x="36" y="{y + 12}" font-size="14" letter-spacing="4" fill="{HOT}">{lab}</text>'
        for j, ln in enumerate(ls):
            body += f'<text x="206" y="{y + 12 + j * 28}" font-size="21" fill="{BONE}">{esc(ln)}</text>'
        y += h + 12
    H = y + 8
    body += embers(W, H, 12, seed=5) + corners(W, H) + vignette(W, H) + grain(W, H, .05)
    # draw the ghost + embers first would be nicer; keep order simple
    return svg(W, H, body, defs, '', 'Synopsis: a computer science student at MITS Kochi who builds backend systems, learns security and leads the 20 plus member CodeKootu team.')


# ------------------------------------------------------------------ ENSEMBLE
def ensemble():
    hb, hd, y0 = heading('02', 'THE ENSEMBLE', 'CODEKOOTU · 20+ BUILDERS')
    css = '''
@keyframes ping{0%{r:14;opacity:.7}100%{r:62;opacity:0}}
.ping{animation:ping 3.6s ease-out infinite}
'''
    defs = hd
    body = hb
    cx, cy = 360, y0 + 150
    N1, N2 = 12, 8
    P = 48

    def orbit(n, rx, ry, dur_dir, rb, seed):
        out = ''
        rnd = random.Random(seed)
        for i in range(n):
            ph = 2 * math.pi * i / n + rnd.uniform(-.12, .12)
            xs, ys, rs, os_ = [], [], [], []
            for s in range(P + 1):
                a = ph + dur_dir * 2 * math.pi * s / P
                x = cx + rx * math.cos(a)
                y = cy - ry * math.sin(a) * 1.0
                d = (1 - math.sin(a)) / 2          # 0 far(top) .. 1 near(bottom)
                xs.append(f'{x:.1f}'); ys.append(f'{y:.1f}')
                rs.append(f'{rb * (.7 + .6 * d):.2f}'); os_.append(f'{.35 + .65 * d:.2f}')
            dur = 46 if rx > 200 else 30
            vx, vy, vr, vo = ';'.join(xs), ';'.join(ys), ';'.join(rs), ';'.join(os_)
            out += (f'<line stroke="{RED}" stroke-width="1" stroke-opacity=".28" x1="{cx}" y1="{cy}" x2="{xs[0]}" y2="{ys[0]}">'
                    f'<animate attributeName="x2" values="{vx}" dur="{dur}s" repeatCount="indefinite"/><animate attributeName="y2" values="{vy}" dur="{dur}s" repeatCount="indefinite"/></line>')
            out += (f'<circle fill="{BONE}" cx="{xs[0]}" cy="{ys[0]}" r="{rb}">'
                    f'<animate attributeName="cx" values="{vx}" dur="{dur}s" repeatCount="indefinite"/><animate attributeName="cy" values="{vy}" dur="{dur}s" repeatCount="indefinite"/>'
                    f'<animate attributeName="r" values="{vr}" dur="{dur}s" repeatCount="indefinite"/><animate attributeName="opacity" values="{vo}" dur="{dur}s" repeatCount="indefinite"/></circle>')
            out += (f'<circle fill="none" stroke="{HOT}" stroke-width="1.2" cx="{xs[0]}" cy="{ys[0]}" r="{rb + 4}" opacity=".5">'
                    f'<animate attributeName="cx" values="{vx}" dur="{dur}s" repeatCount="indefinite"/><animate attributeName="cy" values="{vy}" dur="{dur}s" repeatCount="indefinite"/></circle>')
        return out

    body += f'<ellipse cx="{cx}" cy="{cy}" rx="300" ry="118" fill="none" stroke="{DEEP}" stroke-dasharray="3 7"/>'
    body += f'<ellipse cx="{cx}" cy="{cy}" rx="170" ry="66" fill="none" stroke="{DEEP}" stroke-dasharray="3 7"/>'
    body += f'<circle cx="{cx}" cy="{cy}" r="150" fill="url(#glow)" opacity=".55"/>'
    body += orbit(N1, 300, 118, 1, 5.2, 2) + orbit(N2, 170, 66, -1, 4.4, 9)
    for k in range(3):
        body += f'<circle class="ping" cx="{cx}" cy="{cy}" r="14" fill="none" stroke="{HOT}" stroke-width="1.5" style="animation-delay:{k * 1.2}s"/>'
    body += f'<circle cx="{cx}" cy="{cy}" r="27" fill="{BG}" stroke="{HOT}" stroke-width="2"/><circle cx="{cx}" cy="{cy}" r="27" fill="url(#glow)"/>'
    body += f'<text class="serif" x="{cx}" y="{cy + 10}" text-anchor="middle" font-size="30" font-weight="700" fill="{BONE}">N</text>'
    body += f'<text class="m" x="{cx}" y="{cy + 50}" text-anchor="middle" font-size="12" letter-spacing="4" fill="{ROSE}">FOUNDER</text>'
    yy = cy + 182
    body += f'<text class="serif" x="36" y="{yy}" font-size="33" fill="{BONE}">I founded <tspan fill="{HOT}" font-style="italic">CodeKootu</tspan>,</text>'
    body += f'<text class="serif" x="36" y="{yy + 42}" font-size="33" fill="{BONE}">a student tech collective of 20+.</text>'
    items = [('MAKTAB', 'First client prototype: a mobile-first madrasa management app.'),
             ('OFFICIAL WEBSITE', 'Our public site, with an admin panel where new ideas get accepted.'),
             ('INFRASTRUCTURE', 'Custom DNS and email routing that follows dynamic client IPs.')]
    y = yy + 86
    for i, (t, d) in enumerate(items):
        body += f'<rect x="36" y="{y - 22}" width="{W - 72}" height="1" fill="{LINE}"/>'
        body += f'<polygon class="pulse" style="animation-delay:{i * .5}s" points="36,{y + 2} 48,{y + 10} 36,{y + 18}" fill="{HOT}"/>'
        body += f'<text class="m" x="62" y="{y + 15}" font-size="15" letter-spacing="4" fill="{HOT}">{t}</text>'
        body += f'<text x="62" y="{y + 44}" font-size="19" fill="{MUTE}">{esc(d)}</text>'
        y += 82
    H = y + 6
    body += embers(W, H, 10, seed=21) + corners(W, H) + vignette(W, H) + grain(W, H, .05)
    return svg(W, H, body, defs, css, 'CodeKootu: Noel founded and leads a student tech collective of more than 20 people. Projects include the MAKTAB prototype, the official website and custom DNS and email infrastructure.')


# ------------------------------------------------------------------ PROJECTS
PROJECTS = [
    ('GO / OPENAPI 3.0', 'BUILD-THE-INTERNET', ['4-node distributed microservices with Go DNS service', 'discovery. Zero hardcoded IPs, anti-hijack validation.']),
    ('PYTHON / MYSQL', 'CINEMA TICKETING SYSTEM', ['High-concurrency seat reservation with safe seat', 'locking and a transactional booking workflow.']),
    ('PYTHON', 'AUTONOMOUS DRONE NAVIGATION', ['Flight control logic, sensor telemetry and path', 'planning, built for a drone design competition.']),
    ('PYTHON / IIT MADRAS', 'LIFESTYLE HEALTH RISK ML', ['EDA, K-Means clustering and Decision Trees on how', 'lifestyle habits shape health risk.']),
    ('EMBEDDED SYSTEMS', 'VOIDFLOW', ['Flood and landslide prevention: auto shutters and live', 'water sensing divert runoff to underground storage.']),
    ('CODEKOOTU / PROTOTYPE', 'MAKTAB', ['First client prototype: a mobile-first madrasa student', 'platform with Salah tracking, Quran and Hifz tools.']),
    ('DNS / EMAIL ROUTING', 'CODEKOOTU INFRASTRUCTURE', ['Custom organisational email and DNS routing that', 'follows dynamic client IPs, no hardcoded endpoints.']),
]


def projects():
    hb, hd, y0 = heading('03', 'SELECTED WORK', f'{len(PROJECTS):02d} FEATURES')
    css = '@keyframes accent{0%,100%{opacity:.35}8%,20%{opacity:1}30%{opacity:.35}}.acc{animation:accent 10s ease-in-out infinite}'
    defs = hd
    body = hb
    rh, gap = 126, 12
    y = y0
    for i, (tag, title, desc) in enumerate(PROJECTS):
        x, w = 24, W - 48
        d, sw = card_sweep(f'ps{i}', x, y, w, rh, delay=i * .9, period=10)
        defs += d
        body += f'<rect x="{x}" y="{y}" width="{w}" height="{rh}" rx="14" fill="{PANEL}" stroke="{LINE}"/>' + sw
        body += f'<rect class="acc" style="animation-delay:{i * .9}s" x="{x}" y="{y + 22}" width="3" height="{rh - 44}" fill="{HOT}"/>'
        body += f'<text class="serif" x="{x + 26}" y="{y + 84}" font-size="62" fill="none" stroke="{ROSE}" stroke-opacity=".55" stroke-width="1.1">{i + 1:02d}</text>'
        body += f'<text class="m" x="{x + 132}" y="{y + 32}" font-size="13" letter-spacing="3" fill="{HOT}">{tag}</text>'
        body += f'<text class="serif" x="{x + 132}" y="{y + 62}" font-size="25" font-weight="700" fill="{BONE}">{title}</text>'
        for j, ln in enumerate(desc):
            body += f'<text x="{x + 132}" y="{y + 88 + j * 22}" font-size="17" fill="{MUTE}">{esc(ln)}</text>'
        y += rh + gap
    H = y + 6
    body += embers(W, H, 14, seed=33) + vignette(W, H) + grain(W, H, .04)
    return svg(W, H, body, defs, css, 'Selected work: ' + ', '.join(p[1].title() for p in PROJECTS))


# ------------------------------------------------------------------ TOOLKIT
LANGS = [('Py', 'Python'), ('Go', 'Go'), ('C++', 'C++'), ('JS', 'JavaScript'), ('</>', 'HTML / CSS'), ('>_', 'Shell'), ('SQL', 'MySQL'), ('+', 'Always learning')]
TOOLS1 = ['PYTHON', 'GO', 'C++', 'JAVASCRIPT', 'HTML / CSS', 'SHELL', 'MYSQL', 'OPENAPI']
TOOLS2 = ['STREAMLIT', 'OLLAMA', 'KALI LINUX', 'BURP SUITE', 'ARDUINO', 'GITHUB', 'VS CODE', 'CLINE', 'DAVINCI RESOLVE', 'CODEFORCES']
KNOW = [
    ('Distributed systems', 'Go, DNS service discovery, microservices'),
    ('Backend and databases', 'Concurrency, seat locking, MySQL transactions'),
    ('Cybersecurity', 'Kali Linux, Burp Suite, learning by breaking'),
    ('Machine learning', 'EDA, K-Means, Decision Trees, Ollama'),
    ('Embedded and drones', 'Arduino, sensors, flight control logic'),
    ('DNS and email infrastructure', 'Custom routing that follows dynamic IPs'),
    ('Competitive programming', 'Codeforces problems and contests'),
    ('Video editing', 'DaVinci Resolve'),
]


def toolkit():
    hb, hd, y0 = heading('04', 'THE TOOLKIT', 'LANGUAGES · TOOLS · KNOWLEDGE')
    css = '@keyframes tg{0%{opacity:0}3%{opacity:1}12%{opacity:0}100%{opacity:0}}.tg{animation:tg 10s ease-in-out infinite}'
    defs = hd
    body = hb
    y = y0 + 16
    body += f'<text class="m" x="36" y="{y}" font-size="14" letter-spacing="5" fill="{HOT}">LANGUAGES I WRITE</text>'
    y += 16
    tw, th, g = 156, 112, 12
    for i, (mono, name) in enumerate(LANGS):
        col, row = i % 4, i // 4
        x = 30 + col * (tw + g)
        yy = y + row * (th + g)
        last = i == len(LANGS) - 1
        body += f'<rect x="{x}" y="{yy}" width="{tw}" height="{th}" rx="14" fill="{PANEL}" stroke="{LINE}"/>'
        body += f'<rect class="tg" style="animation-delay:{i * 1.25}s" x="{x}" y="{yy}" width="{tw}" height="{th}" rx="14" fill="{RED}" fill-opacity=".18" stroke="{HOT}" stroke-width="1.5"/>'
        body += f'<text class="serif{" pulse" if last else ""}" x="{x + tw / 2}" y="{yy + 66}" text-anchor="middle" font-size="{44 if len(mono) < 3 else 38}" font-weight="700" fill="{BONE if not last else HOT}">{esc(mono)}</text>'
        body += f'<text class="m" x="{x + tw / 2}" y="{yy + 96}" text-anchor="middle" font-size="{14 if len(name) < 12 else 12}" letter-spacing="2" fill="{MUTE}">{esc(name.upper())}</text>'
    y += 2 * (th + g) + 20
    body += f'<text class="m" x="36" y="{y}" font-size="14" letter-spacing="5" fill="{HOT}">TOOLS OF THE TRADE</text>'
    y += 18
    # marquees
    fs, cw = 17, 11.2

    def marquee(items, yy, left, idx):
        s = '   /   '.join(items) + '   /   '
        L = len(s) * cw
        dur = L / 38
        name = f'mq{idx}'
        a, b = (0, -L) if left else (-L, 0)
        css_ = f'@keyframes {name}{{from{{transform:translateX({a:.0f}px)}}to{{transform:translateX({b:.0f}px)}}}}.{name}{{animation:{name} {dur:.0f}s linear infinite}}'
        out = f'<g mask="url(#mqm)"><g class="{name}">'
        for rep in range(3):
            out += f'<text class="m" x="{36 + rep * L:.0f}" y="{yy}" font-size="{fs}" letter-spacing="1" fill="{BONE if idx == 0 else ROSE}" textLength="{L:.0f}" lengthAdjust="spacing" xml:space="preserve">{esc(s)}</text>'
        return css_, out + '</g></g>'
    defs += (f'<linearGradient id="mqf" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#000"/><stop offset=".08" stop-color="#fff"/><stop offset=".92" stop-color="#fff"/><stop offset="1" stop-color="#000"/></linearGradient>'
             f'<mask id="mqm"><rect x="0" y="0" width="{W}" height="2000" fill="url(#mqf)"/></mask>')
    # mask gradient is objectBoundingBox on a tall rect -> use userSpace instead
    defs = defs.replace('<mask id="mqm"><rect x="0" y="0" width="720" height="2000" fill="url(#mqf)"/></mask>',
                        '<mask id="mqm" maskUnits="userSpaceOnUse" x="0" y="0" width="720" height="2000"><rect x="0" y="0" width="720" height="2000" fill="url(#mqf)"/></mask>')
    for idx, (items, left) in enumerate(((TOOLS1, True), (TOOLS2, False))):
        c, o = marquee(items, y + 22 + idx * 42, left, idx)
        css += c
        body += f'<rect x="24" y="{y + idx * 42}" width="{W - 48}" height="34" rx="8" fill="{PANEL}" stroke="{LINE}"/>' + o
    y += 2 * 42 + 38
    body += f'<text class="m" x="36" y="{y}" font-size="14" letter-spacing="5" fill="{HOT}">WHAT I KNOW</text>'
    y += 16
    for i, (t, d) in enumerate(KNOW):
        body += f'<rect x="36" y="{y}" width="{W - 72}" height="1" fill="{LINE}"/>'
        body += f'<rect class="pulse" style="animation-delay:{i * .35}s" x="36" y="{y + 20}" width="9" height="9" fill="{HOT}"/>'
        body += f'<text x="62" y="{y + 29}" font-size="21" font-weight="700" fill="{BONE}">{esc(t)}</text>'
        body += f'<text x="62" y="{y + 52}" font-size="17" fill="{MUTE}">{esc(d)}</text>'
        y += 66
    H = y + 14
    body += embers(W, H, 12, seed=44) + corners(W, H) + vignette(W, H) + grain(W, H, .04)
    return svg(W, H, body, defs, css, 'Toolkit. Languages: Python, Go, C++, JavaScript, HTML and CSS, Shell, MySQL. Tools: OpenAPI, Streamlit, Ollama, Kali Linux, Burp Suite, Arduino, GitHub, VS Code, Cline, DaVinci Resolve, Codeforces.')


# ------------------------------------------------------------------ CREDITS (interests)
CREDITS = [
    ('SYSTEMS', 'How complex things fit together'),
    ('BACKEND', 'Distributed services and seat-locking engines'),
    ('SECURITY', 'Breaking things to learn how to protect them'),
    ('MACHINE LEARNING', 'K-Means, decision trees and local LLMs'),
    ('HARDWARE', 'Drones, sensors and Arduino'),
    ('CARS', 'The spec sheet of a car'),
    ('FILM', 'Cutting video in DaVinci Resolve'),
    ('COMPETITION', 'Codeforces and real-time systems contests'),
    ('COMMUNITY', 'Leading 20+ builders at CodeKootu'),
]


def credits():
    hb, hd, y0 = heading('05', 'END CREDITS', 'INTERESTS')
    WIN = 380
    step = 86
    total = len(CREDITS) * step + 220
    dur = 30
    css = (f'@keyframes roll{{from{{transform:translateY({WIN}px)}}to{{transform:translateY({-total}px)}}}}.roll{{animation:roll {dur}s linear infinite;animation-delay:-7s}}'
           '@keyframes spr{from{transform:translateY(0)}to{transform:translateY(36px)}}.spr{animation:spr 1.4s linear infinite}')
    defs = hd + (f'<clipPath id="cwin"><rect x="0" y="{y0}" width="{W}" height="{WIN}"/></clipPath>'
                 f'<linearGradient id="fadeT" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{BG}"/><stop offset="1" stop-color="{BG}" stop-opacity="0"/></linearGradient>'
                 f'<linearGradient id="fadeB" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="{BG}"/><stop offset="1" stop-color="{BG}" stop-opacity="0"/></linearGradient>'
                 f'<clipPath id="strip"><rect x="0" y="{y0}" width="{W}" height="{WIN}"/></clipPath>')
    body = hb
    body += f'<rect x="24" y="{y0}" width="{W - 48}" height="{WIN}" fill="#070102"/>'
    body += f'<ellipse cx="{W / 2}" cy="{y0 + WIN / 2}" rx="300" ry="170" fill="url(#glow)" opacity=".5"/>'
    # sprocket holes
    body += '<g clip-path="url(#strip)">'
    for side in (30, W - 46):
        body += '<g class="spr">'
        for k in range(-1, int(WIN / 36) + 2):
            body += f'<rect x="{side}" y="{y0 + k * 36 + 8}" width="16" height="20" rx="4" fill="#000" stroke="{DEEP}"/>'
        body += '</g>'
    body += '</g>'
    body += '<g clip-path="url(#cwin)"><g class="roll">'
    y = y0 + 40
    for role, name in CREDITS:
        body += f'<text class="m" x="{W / 2}" y="{y}" text-anchor="middle" font-size="14" letter-spacing="7" fill="{HOT}">{role}</text>'
        body += f'<text class="serif" x="{W / 2}" y="{y + 34}" text-anchor="middle" font-size="25" fill="{BONE}">{esc(name)}</text>'
        y += step
    y += 20
    body += f'<text class="m" x="{W / 2}" y="{y}" text-anchor="middle" font-size="14" letter-spacing="7" fill="{HOT}">DIRECTED BY</text>'
    body += f'<text class="serif" x="{W / 2}" y="{y + 48}" text-anchor="middle" font-size="40" font-weight="700" fill="url(#chrome)">Noel Varghese Mathews</text>'
    body += f'<text class="m" x="{W / 2}" y="{y + 92}" text-anchor="middle" font-size="12" letter-spacing="3" fill="{DIM}">NO BUGS WERE HARMED IN THE MAKING OF THIS PROFILE.</text>'
    body += f'<text class="m" x="{W / 2}" y="{y + 114}" text-anchor="middle" font-size="12" letter-spacing="3" fill="{DIM}">SOME WERE FOUND.</text>'
    body += '</g></g>'
    body += f'<rect x="24" y="{y0}" width="{W - 48}" height="90" fill="url(#fadeT)"/><rect x="24" y="{y0 + WIN - 90}" width="{W - 48}" height="90" fill="url(#fadeB)"/>'
    body += f'<rect x="24" y="{y0}" width="{W - 48}" height="{WIN}" fill="none" stroke="{LINE}"/>'
    H = y0 + WIN + 26
    body += embers(W, H, 8, seed=55) + corners(W, H) + vignette(W, H) + grain(W, H, .05)
    alt = 'End credits of interests: ' + '; '.join(f'{r.title()}: {n}' for r, n in CREDITS)
    return svg(W, H, body, defs, css, alt)


# ------------------------------------------------------------------ FOOTER
def footer():
    H = 400
    css = '@keyframes hint{0%,100%{transform:translateY(0);opacity:.5}50%{transform:translateY(7px);opacity:1}}.hint{animation:hint 1.8s ease-in-out infinite}'
    defs = (f'<linearGradient id="sheenF" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="220" y2="0" gradientTransform="translate(-240 0)">'
            f'<stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".95"/><stop offset="1" stop-color="#fff" stop-opacity="0"/>'
            f'<animateTransform attributeName="gradientTransform" type="translate" values="-240 0;780 0;780 0" keyTimes="0;.4;1" dur="6s" repeatCount="indefinite"/></linearGradient>'
            f'<clipPath id="fc"><rect x="0" y="0" width="{W}" height="{H}" rx="16"/></clipPath>')
    body = f'<ellipse cx="360" cy="150" rx="380" ry="150" fill="url(#glow)" opacity=".7"/>'
    body += f'<ellipse cx="360" cy="184" rx="360" ry="2.6" fill="url(#flr2)"/>'
    defs += f'<radialGradient id="flr2" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fff"/><stop offset=".2" stop-color="{HOT}" stop-opacity=".9"/><stop offset=".7" stop-color="{RED}" stop-opacity=".2"/><stop offset="1" stop-color="{RED}" stop-opacity="0"/></radialGradient>'
    body += f'<text class="m" x="360" y="70" text-anchor="middle" font-size="14" letter-spacing="9" fill="{ROSE}">THE END?</text>'
    for fill in ('url(#chrome)', 'url(#sheenF)'):
        body += f'<text class="serif" x="360" y="160" text-anchor="middle" font-size="62" font-weight="700" letter-spacing="3" fill="{fill}">TO BE CONTINUED</text>'
    body += f'<text class="serif" x="360" y="214" text-anchor="middle" font-size="27" font-style="italic" fill="{BONE}">Let\'s make something together.</text>'
    body += f'<rect x="150" y="238" width="420" height="52" rx="26" fill="{RED}" fill-opacity=".12" stroke="{HOT}" stroke-opacity=".8"/>'
    body += f'<text class="m" x="360" y="271" text-anchor="middle" font-size="19" letter-spacing="1" fill="{BONE}">noelvmathews@gmail.com</text>'
    body += f'<text class="m" x="360" y="318" text-anchor="middle" font-size="13" letter-spacing="3" fill="{MUTE}">OPEN TO INTERNSHIPS · COLLABORATIONS · GOOD CONVERSATIONS</text>'
    body += f'<text class="m" x="360" y="346" text-anchor="middle" font-size="12" letter-spacing="3" fill="{DIM}">NOEL VARGHESE MATHEWS · KOCHI, KERALA · BUILT BY HAND</text>'
    body += f'<g class="hint"><text class="m" x="360" y="382" text-anchor="middle" font-size="12" letter-spacing="4" fill="{HOT}">▼ STAY FOR THE POST-CREDITS SCENE ▼</text></g>'
    body += embers(W, H, 16, seed=66) + corners(W, H) + vignette(W, H) + grain(W, H, .06)
    return svg(W, H, body, defs, css, 'To be continued. Let\'s make something together. noelvmathews@gmail.com')


# ------------------------------------------------------------------ POST-CREDITS (hidden)
def postcredits():
    H = 470
    CW = 10.2
    FS = 17
    cyc = 26.0
    lines = [
        ('cmd', 'whoami'),
        ('out', 'noel: founder, builder, breaker of things'),
        ('cmd', 'cat now.txt'),
        ('out', "building CodeKootu's platform in Go"),
        ('out', 'learning full-stack + architecture @ 100x School'),
        ('cmd', 'ls ./open-to'),
        ('out', 'internships/  collaborations/  good-conversations/'),
        ('cmd', './say-hello.sh'),
        ('out', '> noelvmathews@gmail.com'),
        ('out', '> inbox open. waiting for your message_'),
    ]
    LHT = 30
    x0, y0 = 40, 112
    css = ''
    body = f'<rect x="20" y="20" width="{W - 40}" height="{H - 40}" rx="14" fill="#080102" stroke="{DEEP}"/>'
    body += f'<rect x="20" y="20" width="{W - 40}" height="40" rx="14" fill="{PANEL}"/><rect x="20" y="46" width="{W - 40}" height="14" fill="{PANEL}"/>'
    for i, c in enumerate((RED, BLOOD, DEEP)):
        body += f'<circle cx="{44 + i * 22}" cy="40" r="6" fill="{c}"/>'
    body += f'<text class="m" x="{W / 2}" y="45" text-anchor="middle" font-size="13" letter-spacing="2" fill="{MUTE}">noel@kochi: ~/post-credits</text>'
    body += f'<text class="m" x="{x0}" y="{y0 - 28}" font-size="12" letter-spacing="4" fill="{DIM}">POST-CREDITS SCENE · YOU STAYED</text>'
    t = 1.0
    cur = []
    for i, (kind, txt) in enumerate(lines):
        y = y0 + i * LHT
        full = ('$ ' if kind == 'cmd' else '') + txt
        n = len(full)
        dur = n * .05 if kind == 'cmd' else n * .02
        col = BONE if kind == 'cmd' else ROSE
        # prompt + text
        if kind == 'cmd':
            body += f'<text class="m" x="{x0}" y="{y}" font-size="{FS}" fill="{HOT}" textLength="{2 * CW}" lengthAdjust="spacing">$ </text>'
            body += f'<text class="m" x="{x0 + 2 * CW}" y="{y}" font-size="{FS}" fill="{col}" textLength="{(n - 2) * CW:.1f}" lengthAdjust="spacing" xml:space="preserve">{esc(txt)}</text>'
        else:
            body += f'<text class="m" x="{x0}" y="{y}" font-size="{FS}" fill="{col}" textLength="{n * CW:.1f}" lengthAdjust="spacing" xml:space="preserve">{esc(txt)}</text>'
        cw_ = n * CW
        name = f'cv{i}'
        css += kf(name, [(0, 'transform:scaleX(1)'), (t, 'transform:scaleX(1)', f'steps({n},end)'), (t + dur, 'transform:scaleX(0)'), (cyc - 1.2, 'transform:scaleX(0)'), (cyc - .8, 'transform:scaleX(1)'), (cyc, 'transform:scaleX(1)')], cyc)
        css += f'.{name}{{transform-box:fill-box;transform-origin:100% 50%;animation:{name} {cyc}s linear infinite both}}'
        body += f'<rect class="{name}" x="{x0 - 2}" y="{y - 20}" width="{cw_ + 6:.1f}" height="28" fill="#080102"/>'
        cur.append((t, dur, x0, y, cw_, n))
        t += dur + (.55 if kind == 'cmd' else .3)
    # cursor
    steps = [(0, f'transform:translate({x0}px,{y0 - 20}px)')]
    for i, (ts, du, xx, yy, cw_, n) in enumerate(cur):
        steps.append((max(ts - .001, 0), f'transform:translate({xx}px,{yy - 20}px)', 'steps(1)'))
        steps.append((ts, f'transform:translate({xx}px,{yy - 20}px)', f'steps({n},end)'))
        steps.append((ts + du, f'transform:translate({xx + cw_:.1f}px,{yy - 20}px)', 'steps(1)'))
    steps.append((cyc - 1.2, steps[-1][1]))
    steps.append((cyc - .8, f'transform:translate({x0}px,{y0 - 20}px)'))
    steps.append((cyc, f'transform:translate({x0}px,{y0 - 20}px)'))
    css += kf('cur', steps, cyc) + f'.cur{{animation:cur {cyc}s linear infinite both}}'
    body += f'<g class="cur"><rect class="blink" width="{CW:.1f}" height="22" fill="{HOT}"/></g>'
    body += f'<text class="m pulse" x="{W / 2}" y="{H - 38}" text-anchor="middle" font-size="12" letter-spacing="4" fill="{DIM}">THANKS FOR STAYING.</text>'
    body += embers(W, H, 10, seed=77) + vignette(W, H) + grain(W, H, .06)
    return svg(W, H, body, '', css, 'Post-credits terminal: whoami, noel, founder builder breaker of things. Open to internships, collaborations and good conversations. noelvmathews@gmail.com')


if __name__ == "__main__":
    import os
    out = os.path.join(os.path.dirname(__file__), '..', 'assets')
    for name, fn in (('numbers', numbers), ('synopsis', synopsis), ('ensemble', ensemble), ('projects', projects),
                     ('toolkit', toolkit), ('credits', credits), ('footer', footer), ('postcredits', postcredits)):
        s = fn()
        open(os.path.join(out, f'{name}.svg'), 'w', encoding='utf-8').write(s)
        print(name, len(s))
