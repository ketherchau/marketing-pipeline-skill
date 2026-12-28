# Example: Kettle & Fog

One run of the skill, from brand file to finished drafts. The tea shop and its view counts are made up. Nothing here was published.

| Stage | File |
|---|---|
| 1 Brand | [design.md](design.md) |
| 2 Research | [research/posts.csv](research/posts.csv), sample numbers |
| 3 Script | [script.md](content/burnt-green-tea/script.md) |
| 4 Video | [Watch it](https://ketherchau.github.io/marketing-pipeline-skill/#tea), [final.mp4](content/burnt-green-tea/final.mp4) and [繁體中文](content/burnt-green-tea/final.zh-TW.mp4), its [source](content/burnt-green-tea/edit/index.html), [sound](content/burnt-green-tea/edit/sound.py) and [eight-frame check](content/burnt-green-tea/edit/sheet.jpg) |
| 5 Posts | [Threads](content/burnt-green-tea/posts/threads.md), [X](content/burnt-green-tea/posts/x.md), [Instagram](content/burnt-green-tea/posts/instagram.md), and in 繁體中文: [Threads](content/burnt-green-tea/posts/zh-TW/threads.md), [X](content/burnt-green-tea/posts/zh-TW/x.md), [Instagram](content/burnt-green-tea/posts/zh-TW/instagram.md) |
| 6 Publish | [calendar.md](calendar.md), stopped at "drafted" |

Claude Code did the work with the [HyperFrames](https://github.com/heygen-com/hyperframes) skill. Because the brand is invented, Claude also made the choices the skill normally leaves to you: the brand rules and the script. The sound is made by a short Python script, so there is no music licence to clear.

What the skill's checks printed:

```text
  4.5x       4,700 vs usual 1,035  teashop  p6
ok   final.mp4 1080x1920 30/1 fps 15.00s
ok   instagram.md [214]
ok   threads.md [196]
ok   x.md [110]
```

To render it again, start a HyperFrames project, copy in `index.html` and `sound.py`, put [Bricolage Grotesque](https://fonts.google.com/specimen/Bricolage+Grotesque) at `assets/fonts/Bric.ttf`, run `python3 sound.py`, then `npx hyperframes render`. For the 繁體中文 version, use `index.zh-TW.html` as `index.html` and add [Noto Sans TC](https://fonts.google.com/noto/specimen/Noto+Sans+TC) at `assets/fonts/NotoTC.ttf`.
The sound in `final.mp4` was also levelled to about -14 LUFS with ffmpeg's `loudnorm` filter before rendering.
