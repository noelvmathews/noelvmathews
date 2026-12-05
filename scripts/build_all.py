"""Regenerates every static asset (hero + sections) and seeds the stats cards.

    python scripts/build_all.py

The live stats/activity cards are refreshed separately by update_stats.py (GitHub Action).
"""
import os
import build_hero
import build_sections
import seed_stats  # noqa: F401  (writes initial stats cards on import)

OUT = os.path.join(os.path.dirname(__file__), '..', 'assets')
open(os.path.join(OUT, 'hero.svg'), 'w', encoding='utf-8').write(build_hero.hero())
