# Tutorials

**English** · [繁體中文](tutorials.zh-TW.md) · [简体中文](tutorials.zh-CN.md) · [日本語](tutorials.ja.md) · [한국어](tutorials.ko.md) · [Español](tutorials.es.md) · [Français](tutorials.fr.md) · [Deutsch](tutorials.de.md) · [Português (Brasil)](tutorials.pt-BR.md) · [Tiếng Việt](tutorials.vi.md)

[Back to the README](../README.md)

Six short walkthroughs. Do the first one first; after that, take them in any order. "Kettle & Fog" is a made-up tea shop, and its numbers are samples.

1. [Set up your brand](#brand)
2. [Turn a hit into your own script](#research)
3. [Turn one long recording into a week of posts](#week)
4. [Make a short video and check it](#video)
5. [Publish, then learn from it](#publish)
6. [Run it in Meta Muse](#muse)

<a id="brand"></a>
## 1. Set up your brand

**You need:** your website, or five to ten past posts you like.

1. Say: "Read my site and write my design.md. My site is ..."
2. Your assistant takes colours and fonts from the site's own code, and your voice from your own sentences.
3. It asks only what it cannot find: who it is for, the one thing to remember, which claims are approved, and what you never want to say.
4. Read the result. Change anything that feels wrong, then say yes. Every later step obeys this file.

A useful rule is one that can be broken. "Never say detox" works. "Be friendly" does not.

**You get:** `marketing/<brand>/design.md`.

<a id="research"></a>
## 2. Turn a hit into your own script

A big account's million views may be an ordinary day. Look for posts that beat **their own account's** usual views.

1. Collect about ten recent posts per account, ordinary ones included, in a file called `posts.csv`:

   ```csv
   account,url,views
   teashop,p5,980
   teashop,p6,4700
   teashop,p7,1000
   ```

2. Say: "Find the outliers in posts.csv and give me three scripts." With ten posts from the sample shop, the check prints:

   ```text
     4.5x       4,700 vs usual 1,035  teashop  p6
   ```

3. Your assistant explains why that post probably worked: its first line, its promise, its order.
4. It offers up to three scripts that borrow the pattern, not the words. Pick one.

| Time | Say | Starts on the word | On-screen text |
|---|---|---|---|
| 0-2s | You're burning your green tea. | You're | Burning your tea? |
| 2-9s | Boiling water turns it bitter. | Boiling | Too hot = bitter |
| 9-16s | Kettle off. Wait three minutes, then pour. | Kettle | Wait 3 minutes |
| end | Try it tonight. | Try | Tonight |

**You get:** `content/<name>/script.md`. This table is the only place timing lives, so pictures, captions and sound stay together.

<a id="week"></a>
## 3. Turn one long recording into a week of posts

**You need:** a podcast, talk, live stream or long video, or its transcript.

1. Say: "Turn this into a week of posts."
2. Your assistant lists the moments that make sense on their own, with their times.
3. Each moment gets **one** best format: a short video, a carousel, a thread, a blog post. If only three moments are strong, you get three pieces, not fifteen.
4. Every piece is rewritten for how people read in that place, then checked for length:

   ```text
   ok   threads.md [58]
   ok   x.md [58]
   ```

5. The week goes into `calendar.md`, strongest first.

Counting by eye goes wrong: on X, a Chinese character counts as two and a link as 23.

<a id="video"></a>
## 4. Make a short video and check it

Three ways in:

- **You film.** Your assistant gives you a shot list, then proposes the cut and waits for your yes.
- **Your assistant writes it as code,** best with [HyperFrames](https://github.com/heygen-com/hyperframes).
- **Text and pictures only.** The skill includes a small backup tool. It needs `ffmpeg` and the Python package Pillow.

[Watch the example video](https://ketherchau.github.io/marketing-pipeline-skill/#backup) (11 seconds, no sound). It came from the backup tool with these four lines:

```python
SHOTS = [                         # seconds, headline, smaller line, picture or None
    (2.5, "You're burning your green tea", "", None),
    (3.0, "Boiling water turns it bitter", "", None),
    (3.0, "Kettle off. Wait 3 minutes.", "Then pour", None),
    (2.5, "Try it tonight", "Kettle & Fog", None),
]
```

Every video then goes through one check:

```text
ok   final.mp4 1080x1920 30/1 fps 11.00s
     note: no sound track
     look at sheet.jpg, left to right: 0.5s, 1.9s, 3.4s, 4.8s, 6.2s, 7.6s, 9.1s, 10.5s
```

<img src="images/video-check.jpg" alt="Eight frames of the example video in one picture" width="620">

It fails on the wrong length, sound that does not match the picture, and silent or clipping sound. The single picture is for judging what a number cannot: is the hook readable, are the captions clear, does it look like your brand? Your assistant cannot hear, so listen once yourself.

<a id="publish"></a>
## 5. Publish, then learn from it

<img src="images/approval.png" alt="A chat where the assistant shows a finished post and waits for a yes" width="620">

1. Say: "Get the tea post ready." You see the exact text, media, account, time and AI label.
2. Say yes, or ask for a change. If anything changes, you are asked again.
3. Post it by hand, or through an official connection you have already set up. The skill never clicks through Facebook, Instagram or Threads for you, because accounts get restricted for that.
4. About two days later, and again after a week, say: "Here are the numbers."
5. Your assistant compares each post with **your own** usual, writes one line in `playbook.md`, and suggests one thing to change next.

If well-made posts on a topic keep falling flat, change the topic before you change the editing.

<a id="muse"></a>
## 6. Run it in Meta Muse

> The Muse guide is new and has not been tested inside Muse yet. If something does not work, please [open an issue](https://github.com/ketherchau/marketing-pipeline-skill/issues).

Muse has no install button for skills, so you hand it over in chat.

1. Send Muse this, with your brand filled in:

   ```text
   Read https://github.com/ketherchau/marketing-pipeline-skill, including skills/marketing-pipeline/SKILL.md and references/muse.md. Save the skills/marketing-pipeline folder as a workspace skill called marketing-pipeline. Then set it up for my brand, [name and website], and build the marketing Space it describes. Don't publish anything.
   ```

   If Muse cannot open the link, [download the zip](https://github.com/ketherchau/marketing-pipeline-skill/archive/refs/heads/main.zip) and attach it.

2. Open the Space. Add an idea, close it, and open it again to check that it saved.
3. From then on, say "use my marketing-pipeline skill" in any chat.

<img src="images/space.png" alt="Two phone screens: today's list, and one post with its text, length and buttons" width="620">

This picture is a sketch of the plan the skill gives Muse. Yours will look different.

- "Mark ready" means the draft is good. It does not publish anything.
- To show someone the Space, invite them privately. A public link would also copy your unpublished posts.

The full guide is in [muse.md](../skills/marketing-pipeline/references/muse.md).
