"""Writes the initial stats SVGs (before the first Action run). Known values only; the rest show a dash."""
import os
import datetime as dt
import render
OUT = os.path.join(os.path.dirname(__file__), '..', 'assets')
d = {'login': 'noelvmathews', 'repos': 9, 'followers': 3}
open(os.path.join(OUT, 'github-stats.svg'), 'w', encoding='utf-8').write(render.render_stats(d))
open(os.path.join(OUT, 'activity.svg'), 'w', encoding='utf-8').write(render.render_activity(d))
print('seeded')
