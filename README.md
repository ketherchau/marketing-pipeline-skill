# Marketing Pipeline

**One skill, from brand rules to published posts, and back round with what you learned.**

An agent skill for Claude Code, Codex, Cursor, Meta Muse and other assistants that read `SKILL.md`. It holds instructions and two small Python scripts. It has no server, account or tracking of its own.

| Stage | You get |
|---|---|
| 1. Brand | `design.md`: colours, type, voice and approved claims that every later step follows |
| 2. Research | Posts that beat their own account's usual views, and why |
| 3. Script | Up to three scripts in your voice, with a shot list |
| 4. Video | Your footage edited, or a clip generated, then checked frame by frame |
| 5. Posts | One keyword per post, and one long video turned into a week of content |
| 6. Publish | A ready-to-post packet. Nothing goes out without your yes |
| 7. Measure | Results against your own median, saved to a playbook for the next round |

## Install

Clone it, then copy or link `skills/marketing-pipeline` into your assistant's skills folder:

```bash
git clone https://github.com/ketherchau/marketing-pipeline-skill.git
cd marketing-pipeline-skill
ln -s "$PWD/skills/marketing-pipeline" ~/.claude/skills/marketing-pipeline
```

### Meta Muse

Muse has no install button for skills, so you hand it over in chat:

1. Make a zip, from the cloned folder:

   ```bash
   (cd skills && zip -r ../marketing-pipeline.zip marketing-pipeline -x '*/__pycache__/*' '*/.DS_Store')
   ```

2. Attach `marketing-pipeline.zip` to a Muse chat and send:

   > Unpack this and read SKILL.md and references/muse.md. Save the whole folder as a workspace skill called marketing-pipeline. Then set it up for my brand, [name and website], and build the marketing Space it describes. Don't publish anything.

3. Open the Space, add an idea, close it and open it again to check that it saved.

After that, say "use my marketing-pipeline skill" in any chat. Muse asks for approval before each post. Details: [references/muse.md](skills/marketing-pipeline/references/muse.md).

## Just ask

| You say | It does |
|---|---|
| "Read my site and write my design.md" | Stage 1 |
| "Find what's working in home coffee and give me three scripts" | Stages 2 and 3 |
| "Edit the clips in raw/ into a 45 second Reel" | Stage 4 |
| "Turn this podcast into a week of posts" | Stage 5 |
| "Here are last week's numbers. What next?" | Stage 7 |

You can enter at any stage.

## Works better with

All optional; the skill has a fallback for each: [Klint](https://tryklint.ai) (outlier research), [video-use](https://github.com/browser-use/video-use) (editing), [HyperFrames](https://github.com/heygen-com/hyperframes) (motion graphics and captions), [Vitapia](https://www.vitapia.app) (audience tests and posting times). Some of these cost money or need their own account.

## Limits

- It does not post to Facebook, Instagram or Threads by browser automation, because Meta restricts accounts for it. You post by hand, or use an official API or connector you have set up, such as Muse's own.
- An assistant cannot hear audio; listen to every video once before it goes out.
- The video checks need `ffmpeg`; the backup renderer also needs Pillow. They find technical faults, not dull videos.
- Platform limits in `references/publish.md` were read on 2026-12-27 and will change.
- It cannot promise reach.

## Test the script

```bash
python3 skills/marketing-pipeline/scripts/pipeline.py selftest
```

The five making stages were informed by a public reel by Aaron Chew (Ai Made Simple) on AI marketing skills; the wording, publishing and measuring stages are this skill's own. The single shot table and one-picture frame review follow ideas in NVIDIA's [nano-code2video](https://github.com/NVlabs/nanolize/tree/main/nano-code2video/skill). Voice before pictures, reusable shots and judging the topic apart from the craft follow [Oil's account of an AI video workflow](https://book.oiloil.org/en/blog/ai-video-automation-framework). No code or text was copied from either.

## Licence

[MIT](LICENSE)
