"""Fetch live GitHub data and regenerate assets/github-stats.svg and assets/activity.svg.

Runs inside the GitHub Action (.github/workflows/update-stats.yml) using the
built-in GITHUB_TOKEN. Standard library only.

Local run:  GH_TOKEN=<token> GH_USER=noelvmathews python scripts/update_stats.py
"""
import datetime as dt
import json
import os
import sys
import urllib.request

sys.path.insert(0, os.path.dirname(__file__))
import render  # noqa: E402

USER = os.environ.get('GH_USER', 'noelvmathews')
TOKEN = os.environ.get('GH_TOKEN') or os.environ.get('GITHUB_TOKEN')
OUT = os.path.join(os.path.dirname(__file__), '..', 'assets')

QUERY = """
query($login: String!) {
  user(login: $login) {
    followers { totalCount }
    pullRequests { totalCount }
    repositories(ownerAffiliations: OWNER, isFork: false, privacy: PUBLIC, first: 100) {
      totalCount
      nodes {
        stargazerCount
        languages(first: 10, orderBy: {field: SIZE, direction: DESC}) { edges { size node { name } } }
      }
    }
    contributionsCollection {
      totalCommitContributions
      contributionCalendar {
        totalContributions
        weeks { contributionDays { date contributionCount } }
      }
    }
  }
}
"""


def fetch():
    if not TOKEN:
        sys.exit('No GH_TOKEN / GITHUB_TOKEN available')
    req = urllib.request.Request(
        'https://api.github.com/graphql',
        data=json.dumps({'query': QUERY, 'variables': {'login': USER}}).encode(),
        headers={'Authorization': f'bearer {TOKEN}', 'Content-Type': 'application/json', 'User-Agent': 'profile-stats'},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        payload = json.load(r)
    if 'errors' in payload or not payload.get('data', {}).get('user'):
        sys.exit(f'GraphQL error: {payload.get("errors")}')
    return payload['data']['user']


def streaks(days):
    days = sorted(days)
    longest = run = 0
    for _, c in days:
        run = run + 1 if c > 0 else 0
        longest = max(longest, run)
    cur = 0
    it = list(reversed(days))
    if it and it[0][1] == 0:  # today may not have a contribution yet
        it = it[1:]
    for _, c in it:
        if c > 0:
            cur += 1
        else:
            break
    return cur, longest


def main():
    u = fetch()
    cal = u['contributionsCollection']['contributionCalendar']
    weeks = [[(dt.date.fromisoformat(d['date']), d['contributionCount']) for d in w['contributionDays']] for w in cal['weeks']]
    flat = [(day, c) for wk in weeks for day, c in wk]
    cur, longest = streaks(flat)

    sizes = {}
    stars = 0
    for repo in u['repositories']['nodes']:
        stars += repo['stargazerCount']
        for e in repo['languages']['edges']:
            sizes[e['node']['name']] = sizes.get(e['node']['name'], 0) + e['size']
    total = sum(sizes.values()) or 1
    langs = [(n, s * 100 / total) for n, s in sorted(sizes.items(), key=lambda kv: -kv[1])[:5]]

    data = {
        'login': USER,
        'updated': dt.date.today().isoformat(),
        'repos': u['repositories']['totalCount'],
        'followers': u['followers']['totalCount'],
        'stars': stars,
        'commits': u['contributionsCollection']['totalCommitContributions'],
        'prs': u['pullRequests']['totalCount'],
        'streak': cur,
        'longest': longest,
        'total_contrib': cal['totalContributions'],
        'langs': langs,
        'weeks': weeks,
    }
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, 'github-stats.svg'), 'w', encoding='utf-8') as f:
        f.write(render.render_stats(data))
    with open(os.path.join(OUT, 'activity.svg'), 'w', encoding='utf-8') as f:
        f.write(render.render_activity(data))
    print('updated', {k: v for k, v in data.items() if k not in ('weeks', 'langs')})


if __name__ == '__main__':
    main()
