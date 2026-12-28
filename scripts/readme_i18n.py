"""Builds README.md and docs/README.<lang>.md from one layout and the words in readme_strings.py,
and the watch pages (index.html, watch/<lang>.html) from watch_page.py.

    python3 scripts/readme_i18n.py          # write all twenty files
    python3 scripts/readme_i18n.py --check  # exit 1 if a file differs from what would be written

To change the README, edit "en" in readme_strings.py, make the same change in every other
language, then run this. The tutorials in docs/ are edited by hand; this only checks that every
language has the same headings, steps, code blocks, pictures and links. It stops if a README
translation has a missing key or a different number of items.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

from readme_strings import T
from watch_page import SITE, W, build_watch, watch_file, watch_url

ROOT = Path(__file__).resolve().parent.parent
REPO = "ketherchau/marketing-pipeline-skill"
LANGS = [("en", "English"), ("zh-TW", "繁體中文"), ("zh-CN", "简体中文"), ("ja", "日本語"), ("ko", "한국어"),
         ("es", "Español"), ("fr", "Français"), ("de", "Deutsch"), ("pt-BR", "Português (Brasil)"), ("vi", "Tiếng Việt")]
REFS = [("Aaron Chew, Ai Made Simple", "https://www.facebook.com/reel/2817508855312720"),
        ("NVIDIA nano-code2video", "https://github.com/NVlabs/nanolize/tree/main/nano-code2video/skill"),
        ("Nano Code2Video, YouTube", "https://youtu.be/xcmsp6PqqwI"),
        ("Oil, My Pure AI Video Workflow", "https://book.oiloil.org/en/blog/ai-video-automation-framework")]
TOOLS = [("HyperFrames", "https://github.com/heygen-com/hyperframes"), ("video-use", "https://github.com/browser-use/video-use"),
         ("Klint", "https://tryklint.ai"), ("Vitapia", "https://www.vitapia.app")]
RUN = ["design.md", "content/burnt-green-tea/script.md", "content/burnt-green-tea/edit/index.html",
       "content/burnt-green-tea/posts", "README.md"]
REAL_RUN = ["script.md", "edit/index.html", "posts", "README.md"]
TUTORIAL_IDS = ["brand", "research", "week", "video", "publish", "muse"]
ZIP = f"https://github.com/{REPO}/archive/refs/heads/main.zip"


def table(head: list[str], rows: list[list[str]]) -> str:
    return "\n".join("| " + " | ".join(r) + " |" for r in [head, ["---"] * len(head), *rows])


def tutorial_file(code: str) -> str:
    return "tutorials.md" if code == "en" else f"tutorials.{code}.md"


def outline(text: str) -> list[str]:
    """The parts of a tutorial page that every language must share, in order."""
    text = re.sub(re.escape(SITE) + r"watch/[\w-]+\.html", SITE, text)
    found = re.findall(r'^#+ |^\d+\. |^- |^\||^> |^ *```\w*|<a id="\w+">|src="[^"]+"|`[^`\n]+`|\]\([^)]+\)', text, re.MULTILINE)
    return [re.sub(r"README\.[\w-]+\.md", "../README.md", x) for x in found if "](tutorials." not in x]


def build(code: str, t: dict) -> str:
    watch = watch_url(code)  # GitHub's own file page does not play the films
    docs, base = ("docs/", "") if code == "en" else ("", "../")
    tutorials = f"{docs}{tutorial_file(code)}"

    def href(other: str) -> str:
        return f"{base}README.md" if other == "en" else f"{docs}README.{other}.md"

    switch = " ·\n  ".join(f"<b>{name}</b>" if c == code else f'<a href="{href(c)}">{name}</a>' for c, name in LANGS)
    links = ["#quick-start", "#see-it-work", tutorials, f"{base}skills/marketing-pipeline/SKILL.md", "#limits"]
    nav = " ·\n  ".join(f'<a href="{u}">{n}</a>' for n, u in zip(t["nav"], links))
    bullets = {k: "\n".join(f"- {x}" for x in t[k]) for k in ("why", "control", "limits")}
    stages = table(t["stage_head"], [[f"{i}. **{a}**", b] for i, (a, b) in enumerate(t["stages"], 1)])
    starts = [f"`npx skills add {REPO}`", f"[{t['muse_link']}]({tutorials}#muse)", f"[{t['zip_link']}]({ZIP})",
              f"`git clone https://github.com/{REPO}.git`"]
    quick = table(t["quick_head"], [[f"**{a}**", b, c] for (a, b), c in zip(t["quick"], starts)])
    steps = "\n".join(f"{i}. **{a}** {b}" for i, (a, b) in enumerate(t["steps"], 1))
    talk = table(t["talk_head"], [list(r) for r in t["talk"]])
    tuts = "\n".join(f"{i}. [{n}]({tutorials}#{a})" for i, (n, a) in enumerate(zip(t["tutorials"], TUTORIAL_IDS), 1))
    refs = "\n".join(f"- [{n}]({u}): {d}" for (n, u), d in zip(REFS, t["refs"]))
    tools = "\n".join(f"- [{n}]({u}): {d}" for (n, u), d in zip(TOOLS, t["tools"]))
    example = f"{base}examples/kettle-and-fog/"
    film = ".zh-TW" if code == "zh-TW" else ""  # the sample run exists in English and 繁體中文
    run = " ·\n  ".join(f'<a href="{example}{u}">{n}</a>' for n, u in zip(t["run"], RUN))
    real = f"{base}examples/matcha/"
    real_run = " ·\n  ".join(f'<a href="{real}{u}">{n}</a>' for n, u in zip(t["run"][1:], REAL_RUN))
    flow = f"{base}examples/matcha-flow/"
    flow_run = real_run.replace(real, flow)
    five_run = real_run.replace(real, f"{base}examples/matcha-five/")
    if film:
        run = run.replace("index.html", "index.zh-TW.html").replace("/posts\"", "/posts/zh-TW\"")
    text = f'''<p align="center"><img src="{docs}banner.jpg" alt="{t["alt_banner"]}" width="860"></p>

<h1 align="center">Marketing Pipeline</h1>

<p align="center">
  {switch}
</p>

<p align="center"><b>{t["tagline"]}</b></p>

<p align="center">{t["intro"]}</p>

<p align="center">
  {nav}
</p>

<p align="center"><a href="{watch}#stages"><img src="{docs}hero.gif" alt="{t["alt_film"]}" width="720"></a></p>

## {t["h_why"]}

{t["why_intro"]}

{bullets["why"]}

## {t["h_stages"]}

{stages}

{t["stages_note"]}

<a id="quick-start"></a>
## {t["h_quick"]}

{quick}

{t["quick_note"]}

### {t["h_steps"]}

{steps}

{t["paste"]}

```text
{t["prompt"].replace("{URL}", f"https://github.com/{REPO}")}
```

## {t["h_talk"]}

{talk}

<a id="see-it-work"></a>
## {t["h_see"]}

{t["see_note"]} {t["run_note"]}

<p align="center">
  {run}
</p>

<p align="center"><a href="{watch}#tea{film.replace(".", "-")}"><img src="{docs}sample{film}.gif" alt="{t["alt_sample"]}" width="300"></a></p>
<p align="center"><sub>{t["cap_sample"]}</sub></p>

<p align="center"><img src="{example}content/burnt-green-tea/edit/sheet{film}.jpg" alt="{t["alt_check"]}" width="620"></p>
<p align="center"><sub>{t["cap_check"]}</sub></p>

{t["real_note"]}

<p align="center">
  {real_run}
</p>

<p align="center"><a href="{watch}#matcha"><img src="{docs}matcha.gif" alt="{t["alt_real"]}" width="300"></a></p>
<p align="center"><sub>{t["cap_real"]}</sub></p>

{t["flow_note"]}

<p align="center">
  {flow_run}
</p>

<p align="center"><a href="{watch}#matcha-flow"><img src="{docs}matcha-flow.webp" alt="{t["alt_flow"]}" width="300"></a></p>
<p align="center"><sub>{t["cap_flow"]}</sub></p>

{t["five_note"]}

<p align="center">
  {five_run}
</p>

<p align="center"><a href="{watch}#matcha-five"><img src="{docs}matcha-five.webp" alt="{t["alt_five"]}" width="300"></a></p>
<p align="center"><sub>{t["cap_five"]}</sub></p>

<p align="center"><img src="{docs}images/approval.png" alt="{t["alt_ok"]}" width="620"></p>
<p align="center"><sub>{t["cap_ok"]}</sub></p>

<p align="center"><img src="{docs}images/space.png" alt="{t["alt_space"]}" width="620"></p>
<p align="center"><sub>{t["cap_space"]}</sub></p>

## {t["h_tutorials"]}

{t["tut_note"]}

{tuts}

## {t["h_control"]}

{bullets["control"]}

<a id="limits"></a>
## {t["h_limits"]}

{bullets["limits"]}

## {t["h_refs"]}

{t["refs_note"]}

{refs}

{t["tools_note"]}

{tools}

## {t["h_licence"]}

[MIT]({base}LICENSE)

---

<p align="center"><sub>{t["footer"].replace("{SRC}", f"{docs}src")}</sub></p>
'''
    return text


def shape(v: object) -> object:
    return [shape(x) for x in v] if isinstance(v, (list, tuple)) else "s"


def main() -> int:
    want = {k: shape(v) for k, v in T["en"].items()}
    bad = False
    for code, _ in LANGS:
        got = {k: shape(v) for k, v in T[code].items()}
        for k in want.keys() | got.keys():
            if want.get(k) != got.get(k):
                print(f"{code}: '{k}' does not match English")
                bad = True
        if W[code].keys() != W["en"].keys() or any(
                shape(v) != shape(W["en"][k]) for k, v in W[code].items() if v is not None and W["en"][k] is not None):
            print(f"{code}: watch page words do not match English")
            bad = True
    if bad:
        return 1
    english = outline((ROOT / "docs/tutorials.md").read_text(encoding="utf-8"))
    for code, _ in LANGS:
        page = ROOT / "docs" / tutorial_file(code)
        if not page.exists() or outline(page.read_text(encoding="utf-8")) != english:
            print(f"{page.name} is missing or its structure differs from tutorials.md")
            bad = True
        path = ROOT / ("README.md" if code == "en" else f"docs/README.{code}.md")
        text = build(code, T[code])
        for link in re.findall(r'(?:href|src)="([^"#:]+)"|\]\(([^)#:]+)(?:#[^)]*)?\)', text):
            target = next(x for x in link if x)
            if not (path.parent / target).exists() and not target.startswith(("README.", "../README.")) and "docs/README." not in target:
                print(f"{path.name}: missing {target}")
                bad = True
        watch_path, watch = ROOT / watch_file(code), build_watch(code, LANGS)
        watch_path.parent.mkdir(exist_ok=True)  # the ../ links below resolve only if it exists
        for film in re.findall(r'<video[^>]* src="([^"#]+)', watch):
            if not (watch_path.parent / film).exists():
                print(f"{watch_path.name}: missing {film}")
                bad = True
        for url, anchor in re.findall(re.escape(SITE) + r"([^#\s\"]*)#([\w-]+)", text + page.read_text(encoding="utf-8")):
            if SITE + url != watch_url(code) or f'id="{anchor}"' not in watch:
                print(f"{code}: wrong film link {url}#{anchor}")
                bad = True
        for out, content in ((path, text), (watch_path, watch)):
            if "--check" not in sys.argv:
                out.write_text(content, encoding="utf-8")
            elif not out.exists() or out.read_text(encoding="utf-8") != content:
                print(f"{out.name} is out of date")
                bad = True
    print("problems found" if bad else "ok")
    return int(bad)


if __name__ == "__main__":
    sys.exit(main())
