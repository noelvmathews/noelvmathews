#!/usr/bin/env python3
# Generate terminal-style profile SVG assets from profile_config.json.
import json
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[1]
CFG = json.loads((ROOT / "scripts/profile_config.json").read_text(encoding="utf-8"))
ASSETS = ROOT / "assets"
ASSETS.mkdir(exist_ok=True)
BG, GRID, PANEL = "#09090B", "#17171C", "#0E0E12"
LINE, RED, DIM, TEXT, MUTED = "#29232A", "#FF2A3C", "#85818A", "#F4F1F2", "#B4ADB3"
MONO = "SFMono-Regular,Consolas,Liberation Mono,monospace"

def start(w, h, title):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(title)}">'
        f'<title>{escape(title)}</title><defs><pattern id="grid" width="20" height="20" patternUnits="userSpaceOnUse">'
        f'<path d="M20 0H0V20" fill="none" stroke="{GRID}" stroke-width="1"/></pattern></defs>'
        f'<rect width="100%" height="100%" rx="12" fill="{BG}"/><rect width="100%" height="100%" rx="12" fill="url(#grid)"/>'
        f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="12" fill="none" stroke="{LINE}"/>'
    )

def banner():
    w, h = 900, 250
    glyphs = {
        "N": ["10001","11001","11001","10101","10011","10011","10001"],
        "O": ["01110","10001","10001","10001","10001","10001","01110"],
        "E": ["11111","10000","10000","11110","10000","10000","11111"],
        "L": ["10000","10000","10000","10000","10000","10000","11111"]
    }
    out = start(w, h, "NOEL — terminal profile banner")
    out += f'<text x="34" y="34" font-family="{MONO}" font-size="12" letter-spacing="3" fill="{RED}">NOEL@GITHUB:~$ ./profile --identity</text>'
    out += f'<text x="866" y="34" text-anchor="end" font-family="{MONO}" font-size="11" fill="{DIM}">PROFILE.SYS // 001</text>'
    for ci, ch in enumerate("NOEL"):
        for ry, row in enumerate(glyphs[ch]):
            for rx, on in enumerate(row):
                if on == "1":
                    x, y = 250 + ci * 112 + rx * 11, 63 + ry * 11
                    out += f'<rect x="{x}" y="{y}" width="8" height="8" rx="1" fill="{RED}"/>'
    out += f'<text x="450" y="174" text-anchor="middle" font-family="{MONO}" font-size="19" letter-spacing="5" fill="{TEXT}">NOEL</text>'
    out += f'<text x="450" y="202" text-anchor="middle" font-family="{MONO}" font-size="12" letter-spacing="1.3" fill="{MUTED}">{escape(CFG["tagline"])}</text>'
    out += f'<path d="M34 222H866" stroke="{LINE}"/><path d="M34 222H290" stroke="{RED}" stroke-width="2"/>'
    out += f'<text x="34" y="240" font-family="{MONO}" font-size="10" fill="{DIM}">SYSTEM ONLINE</text>'
    out += f'<text x="866" y="240" text-anchor="end" font-family="{MONO}" font-size="10" fill="{DIM}">{escape(CFG["location"].upper())}</text></svg>'
    (ASSETS / "terminal.svg").write_text(out, encoding="utf-8")

def skills():
    skills = CFG["skills"]
    cols, cw, ch, gap = 4, 207, 52, 10
    rows = (len(skills) + cols - 1) // cols
    w, h = 900, 75 + rows * ch + (rows - 1) * gap + 22
    out = start(w, h, "Technology stack badges")
    out += f'<text x="30" y="38" font-family="{MONO}" font-size="13" letter-spacing="3" fill="{RED}">01 // TOOLCHAIN</text>'
    for i, (short, label) in enumerate(skills):
        x, y = 30 + (i % cols) * (cw + gap), 58 + (i // cols) * (ch + gap)
        out += f'<rect x="{x}" y="{y}" width="{cw}" height="{ch}" rx="7" fill="{PANEL}" stroke="{LINE}"/>'
        out += f'<rect x="{x}" y="{y}" width="4" height="{ch}" rx="2" fill="{RED}"/>'
        out += f'<text x="{x+17}" y="{y+21}" font-family="{MONO}" font-size="10" letter-spacing="1.2" fill="{RED}">{escape(short)}</text>'
        out += f'<text x="{x+17}" y="{y+39}" font-family="{MONO}" font-size="13" fill="{TEXT}">{escape(label)}</text>'
    out += "</svg>"
    (ASSETS / "skills-grid.svg").write_text(out, encoding="utf-8")

if __name__ == "__main__":
    banner()
    skills()
    print("Generated terminal.svg and skills-grid.svg")
