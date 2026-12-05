"""Opening sequence: film-leader countdown -> iris flash -> title reveal. 18 s loop."""
import math
import random
from cine import *

T = 18.0
H = 500
BAR = 52
CX, CY = 360, 250


def hero():
    css = ''
    # ---------- keyframes
    css += kf('allfade', [(0, 'opacity:1'), (17.1, 'opacity:1'), (17.8, 'opacity:0'), (T, 'opacity:0')], T)
    css += '.all{animation:allfade 18s linear infinite both}'
    # leader visible 0 -> 2.45
    css += kf('ldr', [(0, 'opacity:1'), (2.4, 'opacity:1'), (2.5, 'opacity:0'), (T, 'opacity:0')], T)
    css += '.ldr{animation:ldr 18s linear infinite both}'
    # main scene visible from 2.55
    css += kf('main', [(0, 'opacity:0'), (2.54, 'opacity:0'), (2.56, 'opacity:1'), (T, 'opacity:1')], T)
    css += '.main{animation:main 18s linear infinite both}'
    # slow camera push on the title block
    css += kf('push', [(0, 'transform:scale(1.0)'), (2.6, 'transform:scale(1.0)'), (17.6, 'transform:scale(1.045)')], T)
    css += '.push{transform-origin:360px 250px;animation:push 18s linear infinite both}'
    # countdown numbers
    for i, (a, b) in enumerate(((0.25, 0.95), (0.95, 1.65), (1.65, 2.35))):
        css += kf(f'n{i}', [(0, 'opacity:0;transform:scale(1.15)'), (max(a - .001, 0), 'opacity:0;transform:scale(1.15)'),
                            (a + .12, 'opacity:1;transform:scale(1)'), (b - .05, 'opacity:1;transform:scale(1)'),
                            (b, 'opacity:0;transform:scale(.96)'), (T, 'opacity:0')], T)
        css += f'.n{i}{{transform-origin:360px 290px;animation:n{i} 18s linear infinite both}}'
    # clock wipe sweeps
    steps = [(0, 'transform:rotate(0deg)')]
    for a in (0.25, 0.95, 1.65):
        steps += [(a, 'transform:rotate(0deg)', 'linear'), (a + .69, 'transform:rotate(360deg)', 'linear'), (a + .70, 'transform:rotate(0deg)', 'linear')]
    steps += [(T, 'transform:rotate(0deg)')]
    css += kf('wipe', steps, T) + '.wipe{transform-origin:360px 250px;animation:wipe 18s linear infinite both}'
    # iris flash
    css += kf('flash', [(0, 'opacity:0'), (2.3, 'opacity:0', 'ease-in'), (2.46, 'opacity:.95'), (2.8, 'opacity:0'), (T, 'opacity:0')], T)
    css += '.flash{animation:flash 18s linear infinite both}'
    # letterbox bars: slam closed at 2.4, reopen
    css += kf('barT', [(0, 'transform:translateY(0)'), (2.3, 'transform:translateY(0)', 'cubic-bezier(.7,0,.9,.4)'),
                       (2.52, 'transform:translateY(198px)'), (2.9, 'transform:translateY(198px)'),
                       (3.9, 'transform:translateY(0)'), (T, 'transform:translateY(0)')], T)
    css += kf('barB', [(0, 'transform:translateY(0)'), (2.3, 'transform:translateY(0)', 'cubic-bezier(.7,0,.9,.4)'),
                       (2.52, 'transform:translateY(-198px)'), (2.9, 'transform:translateY(-198px)'),
                       (3.9, 'transform:translateY(0)'), (T, 'transform:translateY(0)')], T)
    css += '.barT{animation:barT 18s linear infinite both}.barB{animation:barB 18s linear infinite both}'
    css += kf('barfx', [(0, 'opacity:1'), (2.25, 'opacity:1'), (2.4, 'opacity:0'), (3.7, 'opacity:0'), (4.1, 'opacity:1'), (T, 'opacity:1')], T)
    css += '.barfx{animation:barfx 18s linear infinite both}'

    # title entrance
    def enter(name, t0, d=1.7, spacing0=38, spacing1=10):
        return kf(name, [(0, f'opacity:0;letter-spacing:{spacing0}px'), (t0, f'opacity:0;letter-spacing:{spacing0}px'),
                         (t0 + d, f'opacity:1;letter-spacing:{spacing1}px'), (T, f'opacity:1;letter-spacing:{spacing1 - 4}px')], T)
    css += enter('t1', 3.3, 1.9, 40, 12) + enter('t2', 3.9, 1.9, 34, 11)
    css += '.t1{animation:t1 18s linear infinite both}.t2{animation:t2 18s linear infinite both}'
    css += kf('capIn', [(0, 'opacity:0;letter-spacing:22px'), (4.6, 'opacity:0;letter-spacing:22px'), (6.0, 'opacity:1;letter-spacing:9px'), (T, 'opacity:1;letter-spacing:10px')], T)
    css += '.cap{animation:capIn 18s linear infinite both}'
    css += kf('roleIn', [(0, 'opacity:0;transform:translateY(10px)'), (5.6, 'opacity:0;transform:translateY(10px)'), (6.8, 'opacity:1;transform:none'), (T, 'opacity:1')], T)
    css += '.role{animation:roleIn 18s linear infinite both}'
    css += kf('ruleIn', [(0, 'transform:scaleX(0)'), (5.2, 'transform:scaleX(0)'), (6.6, 'transform:scaleX(1)'), (T, 'transform:scaleX(1)')], T)
    css += '.ruleIn{transform-origin:360px 392px;animation:ruleIn 18s linear infinite both}'
    # anamorphic flare
    css += kf('flareIn', [(0, 'transform:scaleX(0);opacity:0'), (2.6, 'transform:scaleX(0);opacity:0'), (3.1, 'transform:scaleX(1);opacity:1'),
                          (5.5, 'transform:scaleX(1);opacity:.55'), (9, 'transform:scaleX(.9);opacity:.85'), (13, 'transform:scaleX(1);opacity:.5'), (T, 'transform:scaleX(.92);opacity:.7')], T)
    css += '.flare{transform-origin:360px 250px;animation:flareIn 18s ease-in-out infinite both}'
    # subtitles
    subs = [(4.4, 8.2), (8.6, 12.4), (12.8, 16.6)]
    for i, (a, b) in enumerate(subs):
        css += window(f'sub{i}', a, b, T, d=.5, rise=8) + f'.sub{i}{{animation:sub{i} 18s linear infinite both}}'
    # glitch pops + hidden message
    css += kf('gl', [(0, 'opacity:0'), (7.0, 'opacity:0', 'steps(1)'), (7.04, 'opacity:.9', 'steps(1)'), (7.1, 'opacity:0', 'steps(1)'), (7.14, 'opacity:.9', 'steps(1)'),
                     (7.22, 'opacity:0', 'steps(1)'), (13.2, 'opacity:0', 'steps(1)'), (13.24, 'opacity:.9', 'steps(1)'), (13.36, 'opacity:0', 'steps(1)'), (T, 'opacity:0')], T)
    css += '.gl{animation:gl 18s linear infinite both}'
    css += kf('gl2', [(0, 'transform:translateX(0)'), (7.0, 'transform:translateX(0)', 'steps(1)'), (7.05, 'transform:translateX(-7px)', 'steps(1)'),
                      (7.1, 'transform:translateX(6px)', 'steps(1)'), (7.15, 'transform:translateX(-3px)', 'steps(1)'), (7.22, 'transform:translateX(0)'), (T, 'transform:translateX(0)')], T)
    css += '.gl2{animation:gl2 18s linear infinite both}'
    css += kf('secret', [(0, 'opacity:0'), (13.2, 'opacity:0', 'steps(1)'), (13.24, 'opacity:1', 'steps(1)'), (13.5, 'opacity:0', 'steps(1)'), (T, 'opacity:0')], T)
    css += '.secret{animation:secret 18s linear infinite both}'
    # drifting light leaks
    css += '@keyframes leakA{0%{transform:translate(-60px,0)}100%{transform:translate(120px,20px)}}@keyframes leakB{0%{transform:translate(80px,0)}100%{transform:translate(-120px,-20px)}}'
    css += '.leakA{animation:leakA 11s ease-in-out infinite alternate}.leakB{animation:leakB 14s ease-in-out infinite alternate}'
    # scratches
    css += '@keyframes scr{0%{opacity:0}4%{opacity:.5}8%{opacity:0}100%{opacity:0}}'
    # odometers
    LH = 22
    css += f'@keyframes odoF{{to{{transform:translateY({-LH * 10}px)}}}}@keyframes odoT{{to{{transform:translateY({-LH * 3}px)}}}}@keyframes odoS{{to{{transform:translateY({-LH * 10}px)}}}}'
    css += '.oF{animation:odoF .42s steps(10) infinite}.oT{animation:odoT 1s steps(3) infinite}.oS{animation:odoS 10s steps(10) infinite}'
    # reduced motion: skip the leader, show the title
    css += '@media (prefers-reduced-motion:reduce){.ldr,.flash{display:none}.main,.all,.t1,.t2,.cap,.role,.sub0,.ruleIn,.flare,.barT,.barB,.barfx{animation:none;opacity:1;transform:none}.sub1,.sub2,.gl,.secret{display:none}}'
    # count-up for countdown ring pulses
    css += '@keyframes ringp{0%,100%{opacity:.35}50%{opacity:.9}}.ringp{animation:ringp 0.7s ease-in-out infinite}'

    defs = f'''
<filter id="tb" x="-20%" y="-30%" width="140%" height="160%"><feGaussianBlur stdDeviation="22"><animate attributeName="stdDeviation" values="24;24;0;0" keyTimes="0;{3.3 / T:.4f};{5.4 / T:.4f};1" dur="{T}s" repeatCount="indefinite"/></feGaussianBlur></filter>
<linearGradient id="sheen" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="260" y2="0" gradientTransform="translate(-300 0)">
 <stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".9"/><stop offset="1" stop-color="#fff" stop-opacity="0"/>
 <animateTransform attributeName="gradientTransform" type="translate" values="-320 0;-320 0;760 0;760 0" keyTimes="0;.28;.5;1" dur="{T}s" repeatCount="indefinite"/>
</linearGradient>
<radialGradient id="flr" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fff" stop-opacity="1"/><stop offset=".18" stop-color="{HOT}" stop-opacity=".85"/><stop offset=".6" stop-color="{RED}" stop-opacity=".2"/><stop offset="1" stop-color="{RED}" stop-opacity="0"/></radialGradient>
<linearGradient id="wedge" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{HOT}" stop-opacity=".0"/><stop offset="1" stop-color="{HOT}" stop-opacity=".5"/></linearGradient>
<radialGradient id="flashg" cx=".5" cy=".5" r=".6"><stop offset="0" stop-color="#fff"/><stop offset=".5" stop-color="#FFB3B9"/><stop offset="1" stop-color="{HOT}"/></radialGradient>
<clipPath id="odoclip"><rect x="0" y="0" width="11" height="{LH}"/></clipPath>
<clipPath id="frame"><rect x="0" y="{BAR}" width="{W}" height="{H - 2 * BAR}"/></clipPath>
'''

    b = ''
    # ===== leader
    r = 128
    wx = CX + r * math.sin(math.radians(70))
    wy = CY - r * math.cos(math.radians(70))
    leader = f'<g class="ldr">'
    leader += f'<rect width="{W}" height="{H}" fill="#0A0102"/>'
    leader += f'<circle cx="{CX}" cy="{CY}" r="{r}" fill="none" stroke="{RED}" stroke-width="2" class="ringp"/>'
    leader += f'<circle cx="{CX}" cy="{CY}" r="{r - 30}" fill="none" stroke="{DIM}" stroke-width="1"/>'
    leader += f'<path class="wipe" d="M{CX} {CY}L{CX} {CY - r}A{r} {r} 0 0 1 {wx:.1f} {wy:.1f}Z" fill="url(#wedge)"/>'
    leader += f'<path d="M0 {CY}H{W}M{CX} {BAR}V{H - BAR}" stroke="{DEEP}" stroke-width="1"/>'
    leader += f'<path d="M{CX - r - 22} {CY}H{CX - r + 18}M{CX + r - 18} {CY}H{CX + r + 22}M{CX} {CY - r - 22}V{CY - r + 18}M{CX} {CY + r - 18}V{CY + r + 22}" stroke="{HOT}" stroke-width="2"/>'
    for i, n in enumerate((3, 2, 1)):
        leader += f'<text class="serif n{i}" x="{CX}" y="{CY + 52}" text-anchor="middle" font-size="150" fill="{BONE}">{n}</text>'
    leader += f'<text class="m" x="{CX}" y="{BAR + 44}" text-anchor="middle" font-size="15" letter-spacing="7" fill="{MUTE}">REEL 01 · SYNC</text>'
    leader += f'<text class="m pulse" x="{CX}" y="{H - BAR - 28}" text-anchor="middle" font-size="15" letter-spacing="7" fill="{HOT}">PICTURE START</text>'
    leader += '</g>'

    # ===== main scene
    main = '<g class="main"><g class="push">'
    main += f'<rect width="{W}" height="{H}" fill="#060102"/>'
    main += f'<g clip-path="url(#frame)">'
    main += f'<ellipse class="leakA" cx="120" cy="{H}" rx="320" ry="190" fill="url(#glow)" opacity=".75"/>'
    main += f'<ellipse class="leakB" cx="640" cy="40" rx="300" ry="170" fill="url(#glow)" opacity=".55"/>'
    # horizon glow behind the title
    main += f'<ellipse cx="{CX}" cy="{CY}" rx="420" ry="120" fill="url(#glow)" opacity=".5"/>'
    # flare
    main += f'<g class="flare"><ellipse cx="{CX}" cy="{CY}" rx="380" ry="3.2" fill="url(#flr)"/><ellipse cx="{CX}" cy="{CY}" rx="300" ry="26" fill="url(#flr)" opacity=".22"/></g>'
    # caption
    main += f'<text class="m cap" x="{CX}" y="148" text-anchor="middle" font-size="15" fill="{ROSE}">FOUNDER · CODEKOOTU</text>'
    # title block (blurred in via filter)
    def title(txt, y, size, cls):
        s = ''
        s += f'<text class="serif {cls}" x="{CX}" y="{y}" text-anchor="middle" font-size="{size}" font-weight="700" fill="{RED}" opacity=".7" filter="url(#blur18)">{txt}</text>'
        s += f'<g class="gl"><g class="gl2"><text class="serif {cls}" x="{CX}" y="{y}" text-anchor="middle" font-size="{size}" font-weight="700" fill="{HOT}">{txt}</text></g></g>'
        s += f'<text class="serif {cls}" x="{CX}" y="{y}" text-anchor="middle" font-size="{size}" font-weight="700" fill="url(#chrome)">{txt}</text>'
        s += f'<text class="serif {cls}" x="{CX}" y="{y}" text-anchor="middle" font-size="{size}" font-weight="700" fill="url(#sheen)">{txt}</text>'
        return s
    main += '<g filter="url(#tb)">' + title('NOEL', 262, 128, 't1') + title('MATHEWS', 352, 92, 't2') + '</g>'
    main += f'<rect class="ruleIn" x="{CX - 150}" y="391" width="300" height="1.5" fill="url(#rule)"/>'
    main += f'<text class="m role" x="{CX}" y="420" text-anchor="middle" font-size="15" letter-spacing="6" fill="{MUTE}">BACKEND  /  SECURITY  /  ML</text>'
    main += f'<text class="m secret" x="{CX}" y="{BAR + 24}" text-anchor="middle" font-size="13" letter-spacing="4" fill="{HOT}">▼ STAY FOR THE POST-CREDITS SCENE</text>'
    main += embers(W, H, 26, seed=7, top=BAR, bottom=H - BAR)
    # film scratches
    rnd = random.Random(4)
    for i in range(3):
        x = rnd.randint(60, 660)
        main += f'<rect x="{x}" y="{BAR}" width="1.2" height="{H - 2 * BAR}" fill="#fff" opacity="0" style="animation:scr {rnd.uniform(2.1, 4.4):.1f}s steps(1) infinite;animation-delay:-{rnd.uniform(0, 3):.1f}s"/>'
    main += '</g></g></g>'

    # ===== bars
    bars = f'<rect class="barT" x="0" y="-300" width="{W}" height="{300 + BAR}" fill="#000"/><rect class="barB" x="0" y="{H - BAR}" width="{W}" height="{300 + BAR}" fill="#000"/>'
    # bar content
    fx = '<g class="barfx">'
    fx += f'<circle class="blink" cx="30" cy="{BAR / 2 + 1}" r="5" fill="{HOT}"/>'
    fx += f'<text class="m" x="44" y="{BAR / 2 + 6}" font-size="15" letter-spacing="4" fill="{BONE}">REC</text>'
    fx += f'<text class="m" x="{CX}" y="{BAR / 2 + 6}" text-anchor="middle" font-size="13" letter-spacing="5" fill="{DIM}">KOCHI · INDIA</text>'
    # timecode odometer  00:0S:FF
    def col(x, cls, digits):
        g = f'<g transform="translate({x} {BAR / 2 - 11})"><g clip-path="url(#odoclip)"><g class="{cls}">'
        for i, d in enumerate(digits):
            g += f'<text class="m" x="5.5" y="{i * LH + 17}" text-anchor="middle" font-size="18" fill="{BONE}">{d}</text>'
        return g + '</g></g></g>'
    x0 = W - 30 - 86
    fx += f'<text class="m" x="{x0}" y="{BAR / 2 + 6}" font-size="18" fill="{BONE}">00:0</text>'
    fx += col(x0 + 43, 'oS', '01234567890')
    fx += f'<text class="m" x="{x0 + 54}" y="{BAR / 2 + 6}" font-size="18" fill="{BONE}">:</text>'
    fx += col(x0 + 65, 'oT', '0120')
    fx += col(x0 + 76, 'oF', '01234567890')
    fx += f'<text class="m" x="{x0 - 34}" y="{BAR / 2 + 5}" font-size="13" letter-spacing="3" fill="{DIM}">TC</text>'
    # subtitles
    lines = ['Founder of CodeKootu, a team of 20+ student builders.',
             'Backend systems. Cybersecurity. Machine learning.',
             'I break things to learn. Then I build them better.']
    for i, ln in enumerate(lines):
        fx += f'<text class="sub{i}" x="{CX}" y="{H - BAR / 2 + 7}" text-anchor="middle" font-size="19" fill="{BONE}">{esc(ln)}</text>'
    fx += '</g>'

    over = f'<rect class="flash" width="{W}" height="{H}" fill="url(#flashg)"/>'
    top = vignette(W, H) + grain(W, H, .1)
    body = f'<g class="all">{leader}{main}{bars}{fx}{over}</g>{top}'
    return svg(W, H, body, defs, css, 'Noel Mathews. Founder of CodeKootu. Backend, security and machine learning.')


if __name__ == '__main__':
    import sys
    open(sys.argv[1] if len(sys.argv) > 1 else '../assets/hero.svg', 'w').write(hero())
