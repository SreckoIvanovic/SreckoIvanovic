"""Generate the SVG cards used by the profile README.

Runs in GitHub Actions (daily) with the repository's GITHUB_TOKEN and writes:
  dist/stats.svg, dist/languages.svg, dist/activity.svg, dist/repo-<name>.svg
Only the Python standard library is used.
"""
import datetime as dt
import html
import json
import math
import os
import sys
import urllib.request

LOGIN = os.environ.get("PROFILE_LOGIN", "SreckoIvanovic")
TOKEN = os.environ["GITHUB_TOKEN"]
OUT = sys.argv[1] if len(sys.argv) > 1 else "dist"
FEATURED = [
    "NotchWin",
    "stm32-computer-systems-design",
    "computer-graphics-blender-unity-ar",
    "parallel-distributed-computing-mpi",
    "rain-photo-app",
    "linux-systems-programming",
    "algorithms-and-data-compression-cpp",
]
# team projects hosted by a teammate: (owner, repo, description shown on the card)
TEAM = [
    ("TimotejZavski", "projektne_naloge",
     "Team of 3: Blazor app, React + Node web app, Linux sysadmin & MQTT, YOLOv8 basketball detection"),
]
IGNORED_LANGS = {"Makefile", "Batchfile", "Hack", "Dockerfile", "CMake", "Shell", "Handlebars"}

# ---------- theme ----------
BG_TOP, BG_BOTTOM = "#141b2d", "#0b0f1a"
BORDER = "#ffffff22"
TEXT, DIM = "#e6edf3", "#8b949e"
ACCENT_A, ACCENT_B, ACCENT_C = "#22d3ee", "#6366f1", "#a855f7"
FONT = "'Segoe UI', Ubuntu, 'Helvetica Neue', Arial, sans-serif"


def gql(query, variables):
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": query, "variables": variables}).encode(),
        headers={"Authorization": f"bearer {TOKEN}", "User-Agent": "profile-cards"},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        payload = json.load(r)
    if "errors" in payload:
        raise RuntimeError(payload["errors"])
    return payload["data"]


QUERY = """
query($login: String!) {
  user(login: $login) {
    name login createdAt
    followers { totalCount }
    repositories(ownerAffiliations: OWNER, isFork: false, privacy: PUBLIC, first: 100) {
      totalCount
      nodes {
        name description stargazerCount forkCount url pushedAt
        primaryLanguage { name color }
        languages(first: 20, orderBy: {field: SIZE, direction: DESC}) { edges { size node { name color } } }
      }
    }
    contributionsCollection {
      totalCommitContributions totalPullRequestContributions totalIssueContributions totalRepositoryContributions
      contributionCalendar { totalContributions weeks { contributionDays { date contributionCount } } }
    }
  }
}
"""


def esc(s):
    return html.escape(s or "", quote=True)


def frame(w, h, body, extra_defs=""):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none">
<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{BG_TOP}"/><stop offset="1" stop-color="{BG_BOTTOM}"/></linearGradient>
  <linearGradient id="accent" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{ACCENT_A}"/><stop offset="0.5" stop-color="{ACCENT_B}"/><stop offset="1" stop-color="{ACCENT_C}"/></linearGradient>
  <radialGradient id="glow" cx="0.85" cy="0" r="0.9"><stop offset="0" stop-color="{ACCENT_B}" stop-opacity="0.28"/><stop offset="1" stop-color="{ACCENT_B}" stop-opacity="0"/></radialGradient>
  {extra_defs}
</defs>
<style>
  text {{ font-family: {FONT}; }}
  .title {{ font-size: 17px; font-weight: 700; fill: {TEXT}; }}
  .label {{ font-size: 12.5px; fill: {DIM}; }}
  .value {{ font-size: 22px; font-weight: 700; fill: {TEXT}; }}
  .small {{ font-size: 12px; fill: {DIM}; }}
  .fade {{ opacity: 0; animation: fade .6s ease-out forwards; }}
  @keyframes fade {{ from {{ opacity: 0; transform: translateY(6px); }} to {{ opacity: 1; transform: translateY(0); }} }}
  @keyframes grow {{ from {{ transform: scaleX(0); }} to {{ transform: scaleX(1); }} }}
  @keyframes draw {{ to {{ stroke-dashoffset: 0; }} }}
</style>
<rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="16" fill="url(#bg)" stroke="{BORDER}"/>
<rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="16" fill="url(#glow)"/>
<rect x="24" y="0.5" width="{w-48}" height="2" rx="1" fill="url(#accent)" opacity="0.9"/>
{body}
</svg>
"""


# ---------- cards ----------
def streaks(days):
    counts = [d["contributionCount"] for d in days]
    longest = cur = 0
    for c in counts:
        cur = cur + 1 if c > 0 else 0
        longest = max(longest, cur)
    current = 0
    i = len(counts) - 1
    if i >= 0 and counts[i] == 0:  # today not counted yet: streak may still be alive
        i -= 1
    while i >= 0 and counts[i] > 0:
        current += 1
        i -= 1
    return current, longest


def stats_card(user, days):
    cc = user["contributionsCollection"]
    repos = user["repositories"]["nodes"]
    stars = sum(r["stargazerCount"] for r in repos)
    current, longest = streaks(days)
    items = [
        ("Contributions (last year)", cc["contributionCalendar"]["totalContributions"], "M3 12h4l3-8 4 16 3-8h4"),
        ("Commits (last year)", cc["totalCommitContributions"], "M12 8a4 4 0 1 0 0 8 4 4 0 0 0 0-8zM2 12h6M16 12h6"),
        ("Public repositories", user["repositories"]["totalCount"], "M4 5a2 2 0 0 1 2-2h11v16H6a2 2 0 0 0-2 2zM4 19a2 2 0 0 1 2-2h11"),
        (("Stars earned", stars, "M12 3l2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1-4.4-4.3 6.1-.9z") if stars >= 5 else
         ("Languages used", len({e["node"]["name"] for r in repos for e in r["languages"]["edges"]} - IGNORED_LANGS),
          "M8 6l-6 6 6 6M16 6l6 6-6 6M14 4l-4 16")),
        ("Current streak", f"{current} d", "M12 2c1 4 5 5 5 10a5 5 0 0 1-10 0c0-3 2-4 2-7 1 1 2 2 3-3z"),
        ("Longest streak", f"{longest} d", "M8 21h8M12 17v4M7 4h10v5a5 5 0 0 1-10 0zM7 6H4a3 3 0 0 0 3 4M17 6h3a3 3 0 0 1-3 4"),
    ]
    w, h = 480, 230
    body = [f'<text class="title fade" x="24" y="40">{esc(user["name"] or user["login"])} · GitHub stats</text>']
    for i, (label, value, icon) in enumerate(items):
        col, row = i % 2, i // 2
        x, y = 24 + col * 226, 70 + row * 52
        delay = 0.1 + i * 0.08
        body.append(f'''<g class="fade" style="animation-delay:{delay:.2f}s">
  <rect x="{x}" y="{y}" width="212" height="44" rx="12" fill="#ffffff0d" stroke="#ffffff14"/>
  <g transform="translate({x+12},{y+10}) scale(1)"><rect width="24" height="24" rx="7" fill="url(#accent)" opacity="0.18"/>
    <path d="{icon}" transform="translate(3,3) scale(0.75)" stroke="url(#accent)" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" fill="none"/></g>
  <text class="label" x="{x+46}" y="{y+19}">{esc(label)}</text>
  <text x="{x+46}" y="{y+36}" style="font-size:16px;font-weight:700;fill:{TEXT}">{esc(str(value))}</text>
</g>''')
    return frame(w, h, "\n".join(body))


def languages_card(repos):
    totals = {}
    colors = {}
    for r in repos:
        for e in r["languages"]["edges"]:
            n = e["node"]["name"]
            if n in IGNORED_LANGS:
                continue
            totals[n] = totals.get(n, 0) + e["size"]
            colors[n] = e["node"]["color"] or "#8b949e"
    top = sorted(totals.items(), key=lambda kv: kv[1], reverse=True)[:8]
    total = sum(v for _, v in top) or 1
    w, h = 480, 230
    body = ['<text class="title fade" x="24" y="40">Most used languages</text>',
            '<clipPath id="barclip"><rect x="24" y="60" width="432" height="10" rx="5"/></clipPath>',
            '<g clip-path="url(#barclip)">']
    x = 24.0
    for i, (n, v) in enumerate(top):
        seg = 432 * v / total
        body.append(f'<rect x="{x:.2f}" y="60" width="{seg + 0.5:.2f}" height="10" fill="{colors[n]}" '
                    f'style="transform-origin:24px 65px;animation:grow .9s cubic-bezier(.2,.8,.2,1) both;animation-delay:{i*0.05:.2f}s"/>')
        x += seg
    body.append("</g>")
    for i, (n, v) in enumerate(top):
        col, row = i % 2, i // 2
        lx, ly = 24 + col * 226, 100 + row * 30
        pct = 100 * v / total
        body.append(f'''<g class="fade" style="animation-delay:{0.3 + i*0.06:.2f}s">
  <circle cx="{lx+6}" cy="{ly-4}" r="6" fill="{colors[n]}"/>
  <text x="{lx+20}" y="{ly}" style="font-size:13.5px;font-weight:600;fill:{TEXT}">{esc(n)}</text>
  <text x="{lx+206}" y="{ly}" text-anchor="end" class="small">{pct:.1f}%</text>
</g>''')
    return frame(w, h, "\n".join(body))


def activity_card(days):
    last = days[-31:]
    w, h = 980, 260
    left, right, top, bottom = 56, 24, 64, 46
    pw, ph = w - left - right, h - top - bottom
    peak = max([d["contributionCount"] for d in last] + [1])
    nice = max(4, int(math.ceil(peak / 4.0)) * 4)
    pts = []
    for i, d in enumerate(last):
        x = left + pw * i / (len(last) - 1)
        y = top + ph - ph * d["contributionCount"] / nice
        pts.append((x, y))
    # smooth path (Catmull-Rom -> Bezier)
    path = f"M{pts[0][0]:.1f},{pts[0][1]:.1f}"
    for i in range(len(pts) - 1):
        p0 = pts[i - 1] if i > 0 else pts[i]
        p1, p2 = pts[i], pts[i + 1]
        p3 = pts[i + 2] if i + 2 < len(pts) else p2
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        c1 = (c1[0], min(c1[1], top + ph)); c2 = (c2[0], min(c2[1], top + ph))
        path += f" C{c1[0]:.1f},{c1[1]:.1f} {c2[0]:.1f},{c2[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}"
    area = path + f" L{pts[-1][0]:.1f},{top+ph} L{pts[0][0]:.1f},{top+ph} Z"
    defs = f'''<linearGradient id="area" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{ACCENT_B}" stop-opacity="0.45"/><stop offset="1" stop-color="{ACCENT_B}" stop-opacity="0"/></linearGradient>'''
    total = sum(d["contributionCount"] for d in last)
    body = [f'<text class="title fade" x="24" y="40">Contribution activity · last 31 days</text>',
            f'<text class="small fade" x="{w-24}" y="40" text-anchor="end">{total} contributions</text>']
    for k in range(5):
        y = top + ph - ph * k / 4
        body.append(f'<line x1="{left}" x2="{w-right}" y1="{y:.1f}" y2="{y:.1f}" stroke="#ffffff12"/>')
        body.append(f'<text x="{left-10}" y="{y+4:.1f}" text-anchor="end" class="small">{int(nice*k/4)}</text>')
    for i, d in enumerate(last):
        if i % 5 == 0 or i == len(last) - 1:
            day = dt.date.fromisoformat(d["date"])
            body.append(f'<text x="{pts[i][0]:.1f}" y="{h-18}" text-anchor="middle" class="small">{day.strftime("%b %d")}</text>')
    body.append(f'<path d="{area}" fill="url(#area)" class="fade" style="animation-delay:.5s"/>')
    body.append(f'<path d="{path}" stroke="url(#accent)" stroke-width="3" fill="none" stroke-linecap="round" '
                f'stroke-dasharray="3000" stroke-dashoffset="3000" style="animation:draw 2s ease-out forwards"/>')
    for i, (x, y) in enumerate(pts):
        if last[i]["contributionCount"] > 0:
            body.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.5" fill="{BG_BOTTOM}" stroke="{ACCENT_A}" stroke-width="2" '
                        f'class="fade" style="animation-delay:{1.2 + i*0.02:.2f}s"/>')
    return frame(w, h, "\n".join(body), defs)


def wrap(text, width):
    words, lines, cur = (text or "").split(), [], ""
    for wd in words:
        if len(cur) + len(wd) + 1 > width:
            lines.append(cur); cur = wd
        else:
            cur = (cur + " " + wd).strip()
    if cur:
        lines.append(cur)
    if len(lines) > 2:
        lines = lines[:2]
        lines[1] = lines[1][: width - 1].rstrip() + "…"
    return lines


def rest(path):
    req = urllib.request.Request("https://api.github.com/" + path,
                                 headers={"Authorization": f"bearer {TOKEN}", "User-Agent": "profile-cards"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def team_card(owner, name, desc):
    r = gql("""query($o:String!,$n:String!){ repository(owner:$o,name:$n){ name description stargazerCount url pushedAt
              primaryLanguage{ name color } } }""", {"o": owner, "n": name})["repository"]
    r["description"] = desc
    mine = next((c["contributions"] for c in rest(f"repos/{owner}/{name}/contributors") if c["login"].lower() == LOGIN.lower()), 0)
    return repo_card(r, badge=f"Team project · {mine} commits by me")


def repo_card(r, badge=None):
    w, h = 480, 150
    lang = r["primaryLanguage"] or {"name": "", "color": DIM}
    updated = dt.datetime.fromisoformat(r["pushedAt"].replace("Z", "+00:00")).strftime("%b %Y")
    star = "" if r["stargazerCount"] == 0 else (
        f'<path d="M12 3l2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1-4.4-4.3 6.1-.9z" transform="translate(150,{h-39}) scale(0.62)" '
        f'stroke="{DIM}" stroke-width="2" fill="none"/><text x="170" y="{h-24}" class="small">{r["stargazerCount"]}</text>')
    body = [f'''<g class="fade">
  <path d="M4 5a2 2 0 0 1 2-2h11v16H6a2 2 0 0 0-2 2zM4 19a2 2 0 0 1 2-2h11" transform="translate(24,24) scale(0.9)" stroke="url(#accent)" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
  <text x="52" y="41" style="font-size:16.5px;font-weight:700;fill:#79c0ff">{esc(r["name"])}</text>
</g>''']
    if badge:
        bw = 14 + 6.6 * len(badge)
        body.append(f'''<g class="fade" style="animation-delay:.1s">
  <rect x="{w-24-bw:.0f}" y="25" width="{bw:.0f}" height="22" rx="11" fill="url(#accent)" opacity="0.22" stroke="{ACCENT_C}" stroke-opacity="0.5"/>
  <text x="{w-24-bw/2:.0f}" y="40" text-anchor="middle" style="font-size:11.5px;font-weight:700;fill:#e9d5ff">{esc(badge)}</text>
</g>''')
    for i, line in enumerate(wrap(r["description"] or "No description.", 58)):
        body.append(f'<text class="label fade" style="animation-delay:.15s" x="24" y="{72 + i*19}">{esc(line)}</text>')
    body.append(f'''<g class="fade" style="animation-delay:.3s">
  <circle cx="30" cy="{h-28}" r="6" fill="{lang["color"] or DIM}"/>
  <text x="44" y="{h-24}" style="font-size:12.5px;fill:{TEXT}">{esc(lang["name"] or "—")}</text>
  {star}
  <text x="{w-24}" y="{h-24}" text-anchor="end" class="small">updated {esc(updated)}</text>
</g>''')
    return frame(w, h, "\n".join(body))


def wave_banner(w, h, title=None, subtitle=None, flip=False):
    """Animated gradient banner with layered waves (header / footer)."""
    def wave(y, amp, phase):
        # filled from the top down to a wavy bottom edge (drawn 80px wider so it can sway)
        xs = range(w + 80, -81, -20)
        pts = " ".join(f"{x:.0f},{y + amp * math.sin((x / w) * 2 * math.pi * 1.4 + phase):.1f}" for x in xs)
        return f"M-80,0 L{w+80},0 L{pts} Z"
    t = "scale(1,-1) translate(0,-%d)" % h if flip else ""
    texts = ""
    if title:
        texts = f'''<text x="{w/2}" y="{h*0.42:.0f}" text-anchor="middle" class="fade" style="font-size:56px;font-weight:800;fill:#ffffff;letter-spacing:1px">{esc(title)}</text>
<text x="{w/2}" y="{h*0.42+40:.0f}" text-anchor="middle" class="fade" style="animation-delay:.25s;font-size:19px;font-weight:500;fill:#ffffffcc;letter-spacing:.5px">{esc(subtitle)}</text>'''
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
<defs>
  <linearGradient id="g" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{ACCENT_A}"/><stop offset="0.5" stop-color="{ACCENT_B}"/><stop offset="1" stop-color="{ACCENT_C}"/></linearGradient>
</defs>
<style>
  text {{ font-family: {FONT}; }}
  .fade {{ opacity: 0; animation: fade 1s ease-out forwards; }}
  .w1 {{ animation: sway 9s ease-in-out infinite alternate; }}
  .w2 {{ animation: sway 12s ease-in-out infinite alternate-reverse; }}
  @keyframes fade {{ to {{ opacity: 1; }} }}
  @keyframes sway {{ from {{ transform: translateX(-40px); }} to {{ transform: translateX(40px); }} }}
</style>
<g transform="{t}">
  <path class="w2" d="{wave(h*0.86, 16, 2.2)}" fill="url(#g)" opacity="0.30"/>
  <path class="w1" d="{wave(h*0.80, 14, 1.0)}" fill="url(#g)" opacity="0.50"/>
  <path d="{wave(h*0.72, 12, 0)}" fill="url(#g)"/>
</g>
{texts}
</svg>
"""


def main():
    user = gql(QUERY, {"login": LOGIN})["user"]
    days = [d for wk in user["contributionsCollection"]["contributionCalendar"]["weeks"] for d in wk["contributionDays"]]
    repos = user["repositories"]["nodes"]
    os.makedirs(OUT, exist_ok=True)
    files = {
        "stats.svg": stats_card(user, days),
        "languages.svg": languages_card(repos),
        "activity.svg": activity_card(days),
        "header.svg": wave_banner(1000, 240, "Srećko Ivanović", "Computer Science & IT student  •  FERI Maribor"),
        "footer.svg": wave_banner(1000, 110, flip=True),
    }
    by_name = {r["name"]: r for r in repos}
    for name in FEATURED:
        if name in by_name:
            files[f"repo-{name}.svg"] = repo_card(by_name[name])
    for owner, name, desc in TEAM:
        try:
            files[f"repo-{name}.svg"] = team_card(owner, name, desc)
        except Exception as e:  # a teammate's repo may move; don't break the whole run
            print("team card failed:", name, e)
    for name, svg in files.items():
        if os.environ.get("STATIC"):  # local preview without animations
            import re
            svg = re.sub(r"animation(-delay)?:[^;\"]*;?", "", svg).replace("opacity: 0;", "")
            svg = svg.replace('stroke-dashoffset="3000"', "")
        with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
            f.write(svg)
        print("wrote", name)


if __name__ == "__main__":
    main()
