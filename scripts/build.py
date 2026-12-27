#!/usr/bin/env python3
"""Build the README graphics and the data behind docs/index.html. Standard library only.

    python3 scripts/build.py            redraw from the saved assets/code.json
    python3 scripts/build.py --fetch    refresh assets/code.json from the GitHub API first
"""
import json
import os
import pathlib
import sys
import urllib.request
from html import escape

USER = "yuumaadbro"
ROOT = pathlib.Path(__file__).parent.parent
ASSETS, DOCS = ROOT / "assets", ROOT / "docs"

BG, BAR, LINE = "#12191c", "#1c262a", "#2f3d43"
INK, MUTED, AMBER, EMBER = "#ebe3d8", "#93a1a6", "#dba062", "#e8694e"
SERIES = [("C#", "#d9593f"), ("Python", "#2f9bd0"), ("Other", "#c98a2e")]
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,'DejaVu Sans Mono',monospace"

INFO = [
    ("Role", ".NET Developer, API Engineer"),
    ("Builds", "Scalable APIs, web apps, backends"),
    ("Studies", "IAM, OIDC and JWT security"),
    None,
    ("Languages", "C#, JavaScript, TypeScript"),
    ("Frameworks", ".NET 10, ASP.NET Core"),
    ("Frontend", "Blazor, Angular, HTML, CSS"),
    ("Data", "SQL Server, MongoDB"),
    ("Tools", "Visual Studio, Git, Postman, Swagger"),
    ("Hosting", "Docker, IIS, Azure"),
    None,
    ("Also", "Trains and evaluates AI code models"),
]


def api(path):
    headers = {"Accept": "application/vnd.github+json"}
    if os.environ.get("GITHUB_TOKEN"):
        headers["Authorization"] = "Bearer " + os.environ["GITHUB_TOKEN"]
    req = urllib.request.Request("https://api.github.com" + path, headers=headers)
    with urllib.request.urlopen(req, timeout=30) as res:
        return json.load(res)


def fetch():
    """Bytes of code per language for every public, non-fork repo."""
    repos = {}
    for repo in api(f"/users/{USER}/repos?per_page=100"):
        if repo["fork"] or repo["private"] or repo["name"] == USER:
            continue
        langs = api(f"/repos/{USER}/{repo['name']}/languages")
        if langs:
            repos[repo["name"]] = langs
    if not repos:
        sys.exit("GitHub returned no repos with code; keeping the previous data.")
    return dict(sorted(repos.items()))


def split(langs):
    named = {name: langs.get(name, 0) for name, _ in SERIES[:-1]}
    return {**named, "Other": sum(langs.values()) - sum(named.values())}


def kb(n):
    return f"{n / 1000:.1f} kB" if n < 10_000 else f"{n / 1000:.0f} kB"


def window(width, height, title, style, body, label):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" role="img" aria-label="{escape(label)}">
<style>
text{{font-family:{MONO};white-space:pre}}
{style}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}
</style>
<rect x=".5" y=".5" width="{width - 1}" height="{height - 1}" rx="10" fill="{BG}" stroke="{LINE}"/>
<path d="M1 34V11A10 10 0 0 1 11 1H{width - 11}A10 10 0 0 1 {width - 1} 11V34Z" fill="{BAR}"/>
<circle cx="20" cy="17.5" r="5" fill="#d9593f"/><circle cx="38" cy="17.5" r="5" fill="#dba062"/><circle cx="56" cy="17.5" r="5" fill="#5f7f87"/>
<text x="{width / 2}" y="22" text-anchor="middle" font-size="12" fill="{MUTED}">{escape(title)}</text>
{body}
</svg>
"""


def terminal(portrait):
    cw, lh, top = 5, 9.4, 58
    out = []
    for y, row in enumerate(portrait):
        x, spans = 0, []
        for text, colour in row:
            if text.strip():
                # Pinning x and textLength keeps the grid exact whatever font the viewer has.
                spans.append(
                    f'<tspan x="{24 + x * cw}" textLength="{len(text) * cw}" fill="{colour}">{escape(text)}</tspan>'
                )
            x += len(text)
        if spans:
            out.append(
                f'<text class="r" y="{top + y * lh:.1f}" font-size="8.3" font-weight="700" '
                f'style="animation-delay:{y * 0.045:.2f}s">{"".join(spans)}</text>'
            )
    x0, y, delay = 436, 78, 0.5
    out.append(
        f'<text class="r" x="{x0}" y="{y}" font-size="19" font-weight="700" fill="{AMBER}" '
        f'style="animation-delay:{delay}s">yuma<tspan fill="{MUTED}">@</tspan>github</text>'
    )
    out.append(f'<path class="r" d="M{x0} {y + 14}H856" stroke="{LINE}" style="animation-delay:{delay}s"/>')
    y += 40
    for item in INFO:
        if item is None:
            y += 12
            continue
        delay += 0.13
        out.append(
            f'<text class="r" y="{y}" font-size="13" style="animation-delay:{delay:.2f}s">'
            f'<tspan x="{x0}" fill="{EMBER}" font-weight="700">{item[0]}</tspan>'
            f'<tspan x="{x0 + 94}" fill="{INK}">{escape(item[1])}</tspan></text>'
        )
        y += 23
    y += 6
    swatches = ["#25323a", "#5f7f87", "#2f9bd0", "#86352a", "#d9593f", "#c98a2e", "#dba062", "#ebe3d8"]
    for i, c in enumerate(swatches):
        out.append(
            f'<rect class="r" x="{x0 + i * 26}" y="{y}" width="26" height="14" fill="{c}" '
            f'style="animation-delay:{delay + 0.2 + i * 0.05:.2f}s"/>'
        )
    y += 46
    out.append(f'<text class="r" x="{x0}" y="{y}" font-size="13" fill="{AMBER}" style="animation-delay:{delay + 0.8:.2f}s">$</text>')
    out.append(f'<rect class="cur" x="{x0 + 16}" y="{y - 11}" width="8" height="14" fill="{INK}"/>')
    style = """.r{animation:in .35s ease-out both}
.cur{animation:blink 1.1s steps(1) infinite}
@keyframes in{from{opacity:0;transform:translateX(-6px)}}
@keyframes blink{50%{opacity:0}}"""
    label = "ASCII portrait of Yuma. " + " ".join(f"{i[0]}: {i[1]}." for i in INFO if i)
    return window(880, 452, "yuma@github: ~", style, "\n".join(out), label)


def chart(repos):
    rows = sorted(repos.items(), key=lambda r: -sum(r[1].values()))
    peak = sum(rows[0][1].values())
    x0, full, out = 28, 740, []
    lx = x0
    for name, colour in SERIES:
        out.append(
            f'<rect x="{lx}" y="56" width="10" height="10" rx="2" fill="{colour}"/>'
            f'<text x="{lx + 16}" y="65" font-size="12" fill="{MUTED}">{name}</text>'
        )
        lx += 40 + len(name) * 8
    y = 100
    for i, (repo, langs) in enumerate(rows):
        out.append(f'<text x="{x0}" y="{y}" font-size="13" fill="{INK}">{escape(repo)}</text>')
        amounts = split(langs)
        parts = [(colour, amounts[name]) for name, colour in SERIES if amounts[name]]
        x, bars = x0, []
        for j, (colour, n) in enumerate(parts):
            last = j == len(parts) - 1
            w = max(2, n / peak * full - (0 if last else 2))
            if last:  # round only the data end
                r = min(4, w / 2)
                bars.append(
                    f'<path d="M{x:.1f} {y + 10}h{w - r:.1f}a{r:.1f} {r:.1f} 0 0 1 {r:.1f} {r:.1f}v{16 - 2 * r:.1f}'
                    f'a{r:.1f} {r:.1f} 0 0 1 -{r:.1f} {r:.1f}h-{w - r:.1f}z" fill="{colour}"/>'
                )
            else:
                bars.append(f'<rect x="{x:.1f}" y="{y + 10}" width="{w:.1f}" height="16" fill="{colour}"/>')
            x += w + 2
        out.append(f'<g class="b" style="animation-delay:{0.2 + i * 0.18:.2f}s">{"".join(bars)}</g>')
        out.append(f'<text x="{x + 8:.1f}" y="{y + 23}" font-size="13" fill="{MUTED}">{kb(sum(langs.values()))}</text>')
        y += 58
    style = f""".b{{transform-origin:{x0}px 0;animation:grow .9s cubic-bezier(.2,.8,.2,1) both}}
@keyframes grow{{from{{transform:scaleX(0)}}}}"""
    label = "Code in my public repos. " + " ".join(f"{r}: {kb(sum(l.values()))}." for r, l in rows)
    return window(880, y - 6, "code in my public repos, by language", style, "\n".join(out), label)


def button(text, primary=False):
    w = len(text) * 8.5 + 40
    fill, ink = (EMBER, BG) if primary else (BAR, INK)
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:g} 36" width="{w:g}" height="36" role="img" aria-label="{escape(text)}">'
        f'<rect x=".5" y=".5" width="{w - 1:g}" height="35" rx="6" fill="{fill}" stroke="{EMBER if primary else LINE}"/>'
        f'<text x="{w / 2:g}" y="23" text-anchor="middle" font-family="{MONO}" font-size="14" font-weight="700" fill="{ink}">{escape(text)}</text></svg>\n'
    )


def main():
    code = ASSETS / "code.json"
    if "--fetch" in sys.argv:
        code.write_text(json.dumps(fetch(), indent=2) + "\n")
    repos = json.loads(code.read_text())
    portrait = json.loads((ASSETS / "ascii.json").read_text())
    (ASSETS / "terminal.svg").write_text(terminal(portrait))
    (ASSETS / "code.svg").write_text(chart(repos))
    (ASSETS / "btn-play.svg").write_text(button("Open the interactive version", True))
    (ASSETS / "btn-linkedin.svg").write_text(button("LinkedIn"))
    data = json.dumps({"user": USER, "repos": repos, "ascii": portrait}, separators=(",", ":"))
    (DOCS / "data.js").write_text(f"window.DATA={data};\n")


if __name__ == "__main__":
    main()
