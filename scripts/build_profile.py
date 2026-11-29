"""Render the profile README's SVG assets from live GitHub data.

Run locally with `GITHUB_TOKEN=$(gh auth token) python scripts/build_profile.py`,
or let .github/workflows/profile.yml run it on a schedule.
"""

import base64
import datetime as dt
import json
import os
import re
import urllib.request
from html import escape
from pathlib import Path

USER = os.environ.get("PROFILE_USER", "xuilen")
ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "generated"
README = ROOT / "README.md"

SANS = "'Inter','Segoe UI',-apple-system,'PingFang SC','Microsoft YaHei',sans-serif"
MONO = "'JetBrains Mono','SFMono-Regular',Consolas,monospace"

THEMES = {
    "light": dict(
        bg="#FBF9F4", panel="#FFFFFF", border="#E7E3D9", ink="#17323F", muted="#6A7A80",
        faint="#A9B3B4", accent="#D9703F", sage="#4F8A7C", gold="#C9A04E", grid="#17323F",
        grid_op=".045", glow="#F3D9C4", glow2="#D7E6DC", term="#17323F", term_ink="#C9D6D4",
        term_border="#2C4654", spark="#D9703F", chip="#F3EFE6",
    ),
    "dark": dict(
        bg="#0E141B", panel="#131B24", border="#243140", ink="#E9EEF1", muted="#8E9DA8",
        faint="#53626E", accent="#F08A5D", sage="#7CC4AE", gold="#E2BE72", grid="#FFFFFF",
        grid_op=".035", glow="#3A2418", glow2="#16332D", term="#0A0F14", term_ink="#B9C7CC",
        term_border="#22303C", spark="#F08A5D", chip="#1A2430",
    ),
}

FEATURED = [
    dict(repo="multiwork", name="multiwork", no="01",
         tagline="一个本地工作台，放下多个 AI Agent",
         desc="原生 AI CLI 与模型 API 同屏协作：并发回答、顺序接力、自动讨论，Token 用量一目了然。",
         tags=["Electron", "Vue", "Local-first"]),
    dict(repo="OpenDot", name="OpenDot", no="02",
         tagline="能对话，也能持续接受委托的助手",
         desc="可自托管的个人 AI 助手与团队工作台：工作区记忆检索、每周任务编排、执行审批。",
         tags=["TypeScript", "React", "SQLite"]),
    dict(repo="scenecraft", name="一幕成戏 SceneCraft", no="03",
         tagline="从一句话点子，到一场可打磨的戏",
         desc="单场戏创作工作台：选冲突、生成初稿、局部精修、对比后接受，支持撤销与稿件导出。",
         tags=["Next.js", "React", "Zustand"]),
    dict(repo="Multi-speaker-speech-synthesis", name="多角色有声书工坊", no="04",
         tagline="让小说里的每个角色，有自己的声音",
         desc="TXT / EPUB 长篇小说：对白提取、角色音色配置、TTS 合成与导出，网页工坊加命令行。",
         tags=["Python", "LLM", "TTS"]),
]

QUERY = """
query($login: String!, $q: String!) {
  user(login: $login) {
    contributionsCollection {
      contributionCalendar {
        totalContributions
        weeks { contributionDays { contributionCount } }
      }
    }
    repositories(ownerAffiliations: OWNER, isFork: false, privacy: PUBLIC, first: 100) {
      nodes { name stargazerCount forkCount pushedAt primaryLanguage { name color } }
    }
  }
  search(query: $q, type: ISSUE, first: 100) {
    issueCount
    nodes {
      ... on PullRequest {
        title url number state merged mergedAt createdAt
        repository { nameWithOwner stargazerCount owner { login avatarUrl } }
      }
    }
  }
}
"""


def graphql(token):
    body = json.dumps({"query": QUERY, "variables": {
        "login": USER, "q": f"is:pr author:{USER} -user:{USER} sort:created-desc"}}).encode()
    req = urllib.request.Request("https://api.github.com/graphql", data=body, headers={
        "Authorization": f"bearer {token}", "User-Agent": f"{USER}-profile"})
    data = json.load(urllib.request.urlopen(req, timeout=60))
    if "errors" in data:
        raise SystemExit(f"GraphQL error: {data['errors']}")
    return data["data"]


def avatar_data_uri(url):
    sep = "&" if "?" in url else "?"
    req = urllib.request.Request(f"{url}{sep}s=80", headers={"User-Agent": f"{USER}-profile"})
    with urllib.request.urlopen(req, timeout=30) as r:
        mime = r.headers.get_content_type() or "image/png"
        return f"data:{mime};base64,{base64.b64encode(r.read()).decode()}"


def text_width(s, size, mono=False):
    w = 0.0
    for ch in s:
        if ord(ch) > 0x2E80:
            w += size
        elif mono:
            w += size * 0.6
        elif ch in "il.,:;|!'· ":
            w += size * 0.3
        elif ch.isupper() or ch in "mwMW@":
            w += size * 0.68
        else:
            w += size * 0.54
    return w


def wrap(s, size, width, max_lines=2):
    lines, cur = [], ""
    for ch in s:
        if text_width(cur + ch, size) > width and ch not in "，。、：；！？）,.;:!?)":
            lines.append(cur)
            cur = ch.lstrip()
        else:
            cur += ch
    lines.append(cur)
    if len(lines) > max_lines:
        lines = lines[:max_lines]
        lines[-1] = lines[-1][:-1] + "…"
    return lines


def compact(n):
    if n >= 1000:
        return f"{n / 1000:.1f}k".replace(".0k", "k")
    return str(n)


def svg(w, h, title, body, t, extra_defs=""):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" role="img" aria-label="{escape(title)}">
<title>{escape(title)}</title>
<defs>
  <pattern id="grid" width="24" height="24" patternUnits="userSpaceOnUse"><path d="M24 0H0V24" stroke="{t['grid']}" stroke-opacity="{t['grid_op']}"/></pattern>
  {extra_defs}
</defs>
<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="16" fill="{t['bg']}" stroke="{t['border']}"/>
{body}
</svg>
"""


def header(t):
    w, h = 960, 330
    defs = f"""
  <radialGradient id="g1" cx="0" cy="0" r="1" gradientUnits="userSpaceOnUse" gradientTransform="translate(720 150) rotate(90) scale(220 300)"><stop stop-color="{t['glow']}"/><stop offset="1" stop-color="{t['glow']}" stop-opacity="0"/></radialGradient>
  <radialGradient id="g2" cx="0" cy="0" r="1" gradientUnits="userSpaceOnUse" gradientTransform="translate(120 330) rotate(90) scale(200 340)"><stop stop-color="{t['glow2']}"/><stop offset="1" stop-color="{t['glow2']}" stop-opacity="0"/></radialGradient>
  <clipPath id="frame"><rect width="{w}" height="{h}" rx="16"/></clipPath>
  <style>
    .blink {{ animation: blink 1.1s steps(1) infinite; }}
    @keyframes blink {{ 50% {{ opacity: 0; }} }}
    .bar {{ transform-box: fill-box; transform-origin: center; animation: wave 1.6s ease-in-out infinite; }}
    @keyframes wave {{ 0%,100% {{ transform: scaleY(.35); }} 50% {{ transform: scaleY(1); }} }}

    .pulse {{ animation: pulse 2.4s ease-in-out infinite; }}
    @keyframes pulse {{ 0%,100% {{ opacity: .35; }} 50% {{ opacity: 1; }} }}
    @media (prefers-reduced-motion: reduce) {{ .blink,.bar,.pulse {{ animation: none; opacity: 1; }} }}
  </style>"""
    bars = "".join(
        f'<rect class="bar" x="{742 + i * 7}" y="{205 - hh / 2}" width="3" height="{hh}" rx="1.5" fill="{t["accent"]}" style="animation-delay:{i * 0.09:.2f}s"/>'
        for i, hh in enumerate([8, 14, 22, 12, 18, 26, 16, 10, 20, 14, 8]))
    tx, ty = 560, 72
    rows = [
        (f'<tspan fill="{t["sage"]}">$</tspan> workshop run --together', t["term_ink"]),
        (f'<tspan fill="{t["accent"]}">●</tspan> agent/planner   <tspan fill="{t["faint"]}">drafting the plan…</tspan>', t["term_ink"]),
        (f'<tspan fill="{t["gold"]}">●</tspan> agent/coder     <tspan fill="{t["faint"]}">writing patches…</tspan>', t["term_ink"]),
        (f'<tspan fill="{t["sage"]}">●</tspan> voice/narrator  ', t["term_ink"]),
        (f'<tspan fill="{t["sage"]}">✓</tspan> PR merged <tspan fill="{t["faint"]}">→ upstream</tspan>', t["term_ink"]),
    ]
    term_rows = "".join(
        f'<text x="{tx + 22}" y="{ty + 62 + i * 27}" fill="{c}" font-family="{MONO}" font-size="13.5" xml:space="preserve">{r}</text>'
        for i, (r, c) in enumerate(rows))
    pills = ""
    px = 48
    for label in ["AI 工作台", "个人助手", "创作工具", "开源贡献"]:
        pw = text_width(label, 13) + 26
        pills += f'<rect x="{px}" y="262" width="{pw:.0f}" height="28" rx="14" fill="{t["chip"]}" stroke="{t["border"]}"/><text x="{px + pw / 2:.0f}" y="281" text-anchor="middle" fill="{t["ink"]}" font-family="{SANS}" font-size="13">{label}</text>'
        px += pw + 8
    body = f"""<g clip-path="url(#frame)">
  <rect width="{w}" height="{h}" fill="url(#grid)"/>
  <rect width="{w}" height="{h}" fill="url(#g1)"/>
  <rect width="{w}" height="{h}" fill="url(#g2)"/>
</g>
<circle cx="56" cy="38" r="4" fill="{t['accent']}" class="pulse"/>
<text x="70" y="42.5" fill="{t['muted']}" font-family="{MONO}" font-size="12" letter-spacing="2.4">PERSONAL WORKSHOP</text>
<text x="48" y="104" fill="{t['sage']}" font-family="{MONO}" font-size="16">hello, world — i'm</text>
<text x="44" y="182" fill="{t['ink']}" font-family="{SANS}" font-size="84" font-weight="800" letter-spacing="-4">xuilen<tspan fill="{t['accent']}">.</tspan></text>
<text x="48" y="222" fill="{t['ink']}" font-family="{SANS}" font-size="21" font-weight="600">把想法做成工具，把改进带回开源。</text>
<text x="48" y="246" fill="{t['muted']}" font-family="{SANS}" font-size="14.5">Building useful things — and contributing back upstream.</text>
{pills}
<rect x="{tx + 6}" y="{ty + 8}" width="352" height="214" rx="14" fill="{t['border']}" opacity=".6"/>
<rect x="{tx}" y="{ty}" width="352" height="214" rx="14" fill="{t['term']}" stroke="{t['term_border']}"/>
<path d="M{tx} {ty + 34}H{tx + 352}" stroke="{t['term_border']}"/>
<circle cx="{tx + 20}" cy="{ty + 17}" r="4.5" fill="#E8826A"/><circle cx="{tx + 36}" cy="{ty + 17}" r="4.5" fill="#E4C27A"/><circle cx="{tx + 52}" cy="{ty + 17}" r="4.5" fill="#7FB59E"/>
<text x="{tx + 332}" y="{ty + 21.5}" text-anchor="end" fill="{t['faint']}" font-family="{MONO}" font-size="11">~/workshop</text>
{term_rows}
<g>{bars}</g>
<text x="{tx + 22}" y="{ty + 197}" fill="{t['sage']}" font-family="{MONO}" font-size="13.5">$</text><rect class="blink" x="{tx + 38}" y="{ty + 185}" width="8" height="15" fill="{t['accent']}"/>
<text x="{w - 40}" y="{h - 30}" text-anchor="end" fill="{t['faint']}" font-family="{MONO}" font-size="11.5">code · create · contribute</text>
"""
    return svg(w, h, "xuilen — 把想法做成工具，把改进带回开源。", body, t, defs)


def project_card(p, repo, t):
    w, h = 420, 214
    lang = (repo or {}).get("primaryLanguage") or {}
    stars = (repo or {}).get("stargazerCount", 0)
    desc = "".join(
        f'<text x="24" y="{116 + i * 21}" fill="{t["muted"]}" font-family="{SANS}" font-size="13">{escape(line)}</text>'
        for i, line in enumerate(wrap(p["desc"], 13, w - 48)))
    chips, cx = "", 24
    for tag in p["tags"]:
        cw = text_width(tag, 11.5, mono=True) + 18
        chips += f'<rect x="{cx}" y="166" width="{cw:.0f}" height="24" rx="7" fill="{t["chip"]}" stroke="{t["border"]}"/><text x="{cx + cw / 2:.0f}" y="182" text-anchor="middle" fill="{t["ink"]}" font-family="{MONO}" font-size="11.5">{escape(tag)}</text>'
        cx += cw + 6
    lx = w - 24 - text_width(f"★ {stars}", 11.5, mono=True) - 16 - text_width(lang.get("name") or "", 11.5, mono=True)
    meta = f'<circle cx="{lx - 10:.0f}" cy="37" r="5" fill="{lang.get("color") or t["faint"]}"/><text x="{lx:.0f}" y="41.5" fill="{t["muted"]}" font-family="{MONO}" font-size="11.5">{escape(lang.get("name") or "—")}</text>' if lang else ""
    body = f"""<text x="24" y="42" fill="{t['accent']}" font-family="{MONO}" font-size="12" letter-spacing="1.5">{p['no']}</text>
<path d="M48 37.5H64" stroke="{t['faint']}"/>
{meta}
<text x="{w - 24}" y="41.5" text-anchor="end" fill="{t['muted']}" font-family="{MONO}" font-size="11.5">★ {stars}</text>
<text x="24" y="76" fill="{t['ink']}" font-family="{SANS}" font-size="21" font-weight="750">{escape(p['name'])}</text>
<text x="24" y="96" fill="{t['ink']}" font-family="{SANS}" font-size="13.5" font-weight="600" opacity=".85">{escape(p['tagline'])}</text>
{desc}
{chips}
<text x="{w - 24}" y="182" text-anchor="end" fill="{t['accent']}" font-family="{SANS}" font-size="13" font-weight="600">查看 ↗</text>
"""
    return svg(w, h, f"{p['name']} — {p['tagline']}", body, t)


def stats_card(s, t):
    w, h = 860, 176
    metrics = [
        (s["merged"], "已合并 PR", "merged upstream"),
        (s["open"], "审核中 PR", "in review"),
        (s["projects"], "参与的上游项目", "upstream projects"),
        (s["contrib"], "近一年贡献", "contributions / yr"),
    ]
    blocks = ""
    for i, (n, zh, en) in enumerate(metrics):
        x = 28 + i * 132
        blocks += f"""<text x="{x}" y="98" fill="{t['ink']}" font-family="{SANS}" font-size="34" font-weight="750" letter-spacing="-1">{n}</text>
<text x="{x}" y="122" fill="{t['ink']}" font-family="{SANS}" font-size="13" font-weight="600">{zh}</text>
<text x="{x}" y="140" fill="{t['muted']}" font-family="{MONO}" font-size="10.5">{en}</text>"""
        if i:
            blocks += f'<path d="M{x - 16} 72V144" stroke="{t["border"]}"/>'
    weeks = s["weeks"][-52:]
    peak = max(weeks) or 1
    sx, sy, sw, sh = 580, 62, 252, 78
    step = sw / max(len(weeks) - 1, 1)
    pts = [(sx + i * step, sy + sh - (v / peak) * sh) for i, v in enumerate(weeks)]
    line = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    area = f"{line} L{sx + sw:.1f} {sy + sh} L{sx} {sy + sh} Z"
    defs = f'<linearGradient id="fill" x1="0" y1="{sy}" x2="0" y2="{sy + sh}" gradientUnits="userSpaceOnUse"><stop stop-color="{t["spark"]}" stop-opacity=".28"/><stop offset="1" stop-color="{t["spark"]}" stop-opacity="0"/></linearGradient>'
    body = f"""<text x="28" y="40" fill="{t['ink']}" font-family="{SANS}" font-size="15" font-weight="700">开源足迹</text>
<text x="96" y="40" fill="{t['muted']}" font-family="{MONO}" font-size="11.5">open-source footprint</text>
<text x="{w - 28}" y="40" text-anchor="end" fill="{t['faint']}" font-family="{MONO}" font-size="10.5">auto-updated {s['date']}</text>
{blocks}
<path d="{area}" fill="url(#fill)"/>
<path d="{line}" stroke="{t['spark']}" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/>
<circle cx="{pts[-1][0]:.1f}" cy="{pts[-1][1]:.1f}" r="3.5" fill="{t['spark']}"/>
<text x="{sx}" y="{sy + sh + 18}" fill="{t['muted']}" font-family="{MONO}" font-size="10.5">52 周贡献趋势</text>
<text x="{sx + sw}" y="{sy + sh + 18}" text-anchor="end" fill="{t['muted']}" font-family="{MONO}" font-size="10.5">now</text>
"""
    return svg(w, h, f"开源足迹：{s['merged']} 个已合并 PR，{s['open']} 个审核中，参与 {s['projects']} 个上游项目", body, t, defs)


def upstream_card(repos, avatars, t, total):
    cols, cw, ch = 3, 268, 60
    rows = (len(repos) + cols - 1) // cols
    w, h = 860, 64 + rows * ch + 16
    cells = ""
    for i, r in enumerate(repos):
        x = 24 + (i % cols) * (cw + 8)
        y = 60 + (i // cols) * ch
        owner, name = r["name"].split("/")
        status = []
        if r["merged"]:
            status.append(f'<tspan fill="{t["sage"]}">{r["merged"]} merged</tspan>')
        if r["open"]:
            status.append(f'<tspan fill="{t["gold"]}">{r["open"]} in review</tspan>')
        label = name if text_width(name, 13.5) < cw - 110 else name[:16] + "…"
        cells += f"""<rect x="{x}" y="{y}" width="{cw}" height="{ch - 8}" rx="11" fill="{t['panel']}" stroke="{t['border']}"/>
<clipPath id="a{i}"><circle cx="{x + 28}" cy="{y + 26}" r="14"/></clipPath>
<image href="{avatars[owner]}" x="{x + 14}" y="{y + 12}" width="28" height="28" clip-path="url(#a{i})"/>
<text x="{x + 52}" y="{y + 22}" fill="{t['ink']}" font-family="{SANS}" font-size="13.5" font-weight="650">{escape(label)}</text>
<text x="{x + 52}" y="{y + 39}" fill="{t['muted']}" font-family="{MONO}" font-size="10.5">{escape(owner)} · ★ {compact(r['stars'])}</text>
<text x="{x + cw - 12}" y="{y + 22}" text-anchor="end" font-family="{MONO}" font-size="10.5">{' · '.join(status)}</text>"""
    body = f"""<text x="28" y="38" fill="{t['ink']}" font-family="{SANS}" font-size="15" font-weight="700">我参与过的上游项目</text>
<text x="{28 + text_width('我参与过的上游项目', 15) + 10:.0f}" y="38" fill="{t['muted']}" font-family="{MONO}" font-size="11.5">pull requests to upstream</text>
<text x="{w - 28}" y="38" text-anchor="end" fill="{t['faint']}" font-family="{MONO}" font-size="10.5">{len(repos)} of {total} projects</text>
{cells}"""
    return svg(w, h, "参与过的上游开源项目", body, t)


def md(s):
    return escape(s).replace("|", "\\|")


def footprint_markdown(prs):
    merged = sorted((p for p in prs if p["merged"]), key=lambda p: p["mergedAt"], reverse=True)
    review = [p for p in prs if p["state"] == "OPEN"]
    rows = "\n".join(
        f"| **{p['repository']['nameWithOwner']}** | {md(p['title'])} | [#{p['number']}]({p['url']}) | {p['mergedAt'][:10]} |"
        for p in merged)
    open_rows = "\n".join(
        f"- **{p['repository']['nameWithOwner']}** · [{md(p['title'])}]({p['url']})" for p in review[:12])
    more = f"\n- …以及另外 {len(review) - 12} 个，[查看全部](https://github.com/search?q=is%3Apr+author%3A{USER}+is%3Aopen+-user%3A{USER}&type=pullrequests)" if len(review) > 12 else ""
    return f"""| 项目 | 已合并的改进 | PR | 合并日期 |
| :--- | :--- | :--- | :--- |
{rows}

<details>
<summary><b>正在审核中的 {len(review)} 个 PR</b>（点击展开）</summary>
<br />

{open_rows}{more}

</details>"""


def main():
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if not token:
        raise SystemExit("GITHUB_TOKEN is required")
    data = graphql(token)
    user = data["user"]
    prs = [n for n in data["search"]["nodes"] if n]
    own = {r["name"]: r for r in user["repositories"]["nodes"]}

    agg = {}
    for p in prs:
        repo = p["repository"]
        a = agg.setdefault(repo["nameWithOwner"], dict(
            name=repo["nameWithOwner"], stars=repo["stargazerCount"], merged=0, open=0,
            avatar=repo["owner"]["avatarUrl"]))
        a["merged"] += bool(p["merged"])
        a["open"] += p["state"] == "OPEN"
    active = sorted((a for a in agg.values() if a["merged"] or a["open"]),
                    key=lambda a: (-a["merged"], -a["open"], -a["stars"]))
    shown = active[:15]
    avatars = {a["name"].split("/")[0]: avatar_data_uri(a["avatar"]) for a in shown}

    cal = user["contributionsCollection"]["contributionCalendar"]
    stats = dict(
        merged=sum(a["merged"] for a in active),
        open=sum(a["open"] for a in active),
        projects=len(active),
        contrib=cal["totalContributions"],
        weeks=[sum(d["contributionCount"] for d in wk["contributionDays"]) for wk in cal["weeks"]],
        date=dt.date.today().isoformat(),
    )

    OUT.mkdir(parents=True, exist_ok=True)
    for mode, t in THEMES.items():
        (OUT / f"header-{mode}.svg").write_text(header(t), encoding="utf-8")
        (OUT / f"stats-{mode}.svg").write_text(stats_card(stats, t), encoding="utf-8")
        (OUT / f"upstream-{mode}.svg").write_text(upstream_card(shown, avatars, t, len(active)), encoding="utf-8")
        for p in FEATURED:
            (OUT / f"card-{p['repo'].lower()}-{mode}.svg").write_text(
                project_card(p, own.get(p["repo"]), t), encoding="utf-8")

    text = README.read_text(encoding="utf-8")
    text = re.sub(r"(<!-- FOOTPRINT:START -->).*?(<!-- FOOTPRINT:END -->)",
                  lambda m: f"{m.group(1)}\n{footprint_markdown(prs)}\n{m.group(2)}", text, flags=re.S)
    README.write_text(text, encoding="utf-8")
    print(json.dumps({k: v for k, v in stats.items() if k != "weeks"}, ensure_ascii=False))


if __name__ == "__main__":
    main()
