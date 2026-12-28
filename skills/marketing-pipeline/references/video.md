# Stages 2 to 4: Research, script, video

## 2. Research: find outliers, not big accounts

A million views on a huge account can be an average day. What matters is a post that beat **its own account's usual views**, because then the idea did the work.

- With Klint: ask for the niche, platform, time window, account size and bar, e.g. "short videos about home coffee, last 60 days, accounts under 50K, at least 3x their usual views". A request takes minutes and uses the user's credits.
- Without it: collect `account,url,views` (plus `date`, `format` if known) into `research/posts.csv` from exports or numbers the user gives you, about 10 or more recent posts per account, ordinary ones included. Then run `pipeline.py outliers`. Never fill in missing view counts.
- Do not scrape platforms with the user's login or cookies.
- Posts from the last couple of days are still collecting views; judge them later. A paid boost or giveaway is not an idea that worked.

For the best 3 to 5, write in `outliers.md`: link, multiple, **hook** (the first line and first image), **promise**, **structure** beat by beat with seconds, **proof**, **call to action**, and one sentence on why it probably worked. If you could not watch it, say so and do not describe it.

## 3. Script

Take the pattern, bring your own substance: the user's experience, product, numbers or opinion. If a reader could match lines side by side with the source, rewrite.

```markdown
# <slug>
Pattern from: <link, multiple> · Platform/length: … · Goal: <one action>
| # | Time | Say | Starts on the word | Show | On-screen text | Sound |
|---|---|---|---|---|---|---|
| 1 | 0-2s | HOOK … | (first) | | | |
| 2 | … | one point per beat | | | | |
| 3 | end | call to action | | | | |
Shot list: … · Alternative hooks: 2 …
```

- **This table is the only place timing lives.** Shots, captions and sound all read from it. Change it first, then the edit, or they drift apart.
- The hook states a result, tension or question at once. No greetings, no logo opener.
- Write as the brand speaks; read it aloud. Roughly 2.5 English words or 4 Chinese characters a second, so check the script against its length.
- Edit out machine-sounding writing before showing it: "not X, but Y" more than once, strings of long sentences, lists of three everywhere, hype with no fact behind it.
- It should make sense muted: on-screen text carries the point.
- **To explain a feature with several parts**, ask one question and let each part answer it in the same shape and length, with a small progress mark, then join them in one result. End by asking which one the viewer would pick.
- **Check each line against the product itself**, its code, screens or manual, not only the sales text. Put conditions that do not fit on screen in the caption, and never show a sample score or result that could pass for a real one.
- **To loop:** make the last picture the same as the first. If the opening shot changes as it plays, end on its first frame, held still.
- One call to action, and only one the user can honour. "Comment X and I'll send it" means someone must really send it.

Offer up to three scripts, name your pick, and wait for the choice.

## 4. Video

| Source | Route |
|---|---|
| User films | Give them the shot list and script; wait for the files; edit |
| Existing long video or podcast | Pick moments, then edit (stage 5 decides which pieces) |
| Realistic people, a real-looking place, product shots | [realistic.md](realistic.md): what must be filmed, what may be generated, prompts and checks |
| Explainer, app or data | `hyperframes`, with real screens rather than drawn ones |
| Simple text-and-picture video, no framework | `scripts/simple_video.py`: copy it into `edit/`, fill in its shot table (needs ffmpeg and Pillow) |

### With a voiceover

1. Lock the script, then record or generate the voice **before** the pictures.
2. Get the time of each word: many voice tools return it, otherwise transcribe the recording.
3. Start each shot on its word from the table, not at a guessed second. If the script changes, re-record and look the words up again; the shots themselves can stay.

### Making it with code

- Show an app or site by recording the real page being clicked, typed in and scrolled, not by drawing boxes on a screenshot. Use a demo account with no private data.
- Vary the shots: push-in, side by side, real screen, big number, close-up. The same move every time, or a picture that stands still, loses people.
- Save shots that worked as parts to reuse, and list them in the Video section of `design.md`. Filling in a known shot is quicker and safer than drawing each one again.

### Editing footage

1. Put originals in `raw/` and never write over them. Everything made goes in `edit/`.
2. `ffprobe` each file, then get a **word-level** transcript, once per file. Correct names and mixed-language words; speech recognition is weak on Cantonese, so have the user check anything that will be a caption.
3. Read the transcript, mark retakes, slips and dead air, and propose the cut in a few plain sentences: length, order, what goes, caption style. Wait for a yes.
4. Cut between words with 30 to 200 ms of padding and 30 ms audio fades, or cuts will click. Cuts must not change what the speaker meant.
5. Add graphics, then captions **last** so nothing covers them. Colours and fonts from `design.md`.
6. Music under speech, licensed for commercial use. A platform's trending sounds are often not cleared for business accounts.

### Check the render before showing it

Do this for every video, filmed, generated or coded. Look at real frames, not the plan.

```bash
python3 <skill folder>/scripts/pipeline.py video final.mp4 --len 30 --sheet edit/sheet.jpg
```

It fails on the wrong length, sound and picture of different lengths, and silent or clipping sound. It notes black or motionless parts, which may be intended. It also puts 8 frames in **one picture**: open that instead of many single frames. Check a rough cut this way before the slow full render, then use `--at 0.3,4.1,9` for the first second, both sides of each cut, and the end. A sheet cannot show flicker or bad timing, so step through any part that moves fast.


- Hook visible and readable in the first second, on a phone-sized view
- Captions correct, in sync, clear of the platform's buttons (keep roughly the bottom fifth and right edge free)
- Product, price and name exactly right; no warped hands, text or logos
- Colours and type match `design.md`
- No screen full of small text, and no shot that outstays its point
- Sound around -14 LUFS with true peak under -1 dB is a good default; the command prints both when they are off

You cannot hear it. Say so, report the numbers, and ask the user to listen once. After three rounds of fixing the same fault, show it and say what is still wrong.

When the user spots a fault you missed, add it to the Video section of `design.md` as a rule, so that it is checked every time.
