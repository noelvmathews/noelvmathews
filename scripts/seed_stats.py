"""Create neutral stats placeholders before the first scheduled sync."""
import os
import render
OUT = os.path.join(os.path.dirname(__file__), '..', 'assets')
d = {'login': 'noelvmathews'}
os.makedirs(OUT, exist_ok=True)
with open(os.path.join(OUT, 'github-stats.svg'), 'w', encoding='utf-8') as f:
    f.write(render.render_stats(d))
with open(os.path.join(OUT, 'activity.svg'), 'w', encoding='utf-8') as f:
    f.write(render.render_activity(d))
print('Created neutral stats placeholders.')
