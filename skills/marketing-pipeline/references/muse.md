# Running on Meta Muse

Read this first when you are Muse, before any other reference. It says where files go, how to build the Space, and how each stage changes. Everything else in the skill still applies.

## Contents

1. Set up, in order
2. The Space: what to build
3. Who writes what
4. Build prompt
5. The stages on Muse
6. Scheduled runs
7. Sharing
8. Test before handing over
9. What this rests on

## 1. Set up, in order

1. **Keep the skill.** If it arrived as a zip or a link, read `SKILL.md` and the script first, then save the whole folder, `references/` and `scripts/` included, as a workspace skill: `~/workspace/skills/marketing-pipeline/`. If you cannot save skills there, keep the folder in your workspace and save its path to memory with "use this for marketing work".
2. **Prove the helper runs:** `python3 ~/workspace/skills/marketing-pipeline/scripts/pipeline.py selftest`. If it cannot run, count characters with your own code using the platform rules in the script; never by eye.
3. **Make the brand folder** at `~/workspace/your_files/marketing/<brand>/`, so the user finds the files in their Library. Use this path wherever the skill says `marketing/<brand>/`.
4. **Check connections without posting.** List which Instagram, Threads and Facebook accounts are connected, and ask which one belongs to this brand. Personal and brand accounts often sit side by side, and posting to the wrong one is the costliest mistake here.
5. **Do one useful thing first:** a short `design.md` from the user's site or past posts. An empty dashboard helps nobody.
6. **Build the Space** (below), fill it from the files, test it, and tell the user in one line what to tap first.

## 2. The Space: what to build

One interactive Space per brand, named **<Brand> Marketing**, with a backend so entries are saved. Look for an existing one before creating another.

| Screen | Shows | The user can |
|---|---|---|
| **Today** (opens first) | What needs them now, the next post, one suggested step | Open the item |
| **Ideas** | Outliers with link and multiple, scripts on offer, your pick and why | Pick, pass, add an idea |
| **Calendar** | Posts by day with platform and status | Move a date, filter by platform |
| **Post** | Exact text per platform, media preview, alt text, length result, AI label | Copy text, edit, mark ready, ask for a change, mark posted by hand with the link |
| **Results** | Each post against the account's own median, and playbook lines | Enter numbers by hand |
| **Brand** | Colours, type, voice, approved claims from `design.md` | Ask for a change |

### Data

| Table | Fields |
|---|---|
| `posts` | id, slug, platform, account, text, text_version, media, alt_text, ai_label, check_result, ready, publish_at, timezone, status, link, updated_at |
| `ideas` | id, title, source_link, multiple, hook, status (new, picked, passed) |
| `results` | id, post_id, taken_at, views, saves, shares, clicks, source |
| `requests` | id, kind, target_id, note, text_version, status (new, running, done, failed), error, created_at |

- `posts.status` uses the same words as `calendar.md`: idea, drafted, approved, scheduled, published, measured. `ready` is a separate yes/no the user taps; `approved` is set only after the publishing yes in section 5.
- Show unknown numbers as "not yet", never as 0. Show times in the audience's timezone and name it.
- Never store passwords, tokens, cookies, account ids, or the names of commenters and followers.

### Look

Use `design.md` for colour and type, keep text contrast at 4.5:1 or more, and never show status by colour alone. Buttons at least 44 px high, no sideways scrolling at 375 px, light and dark, in the user's language. Give every screen an empty, loading and error state. Show captions, comments and source text as plain text, never as markup.

## 3. Who writes what

The files are the record; the Space is the window onto them.

- **The user's taps and edits** land in the Space. At the start of every session or run, read new `requests` and edits first, copy them into the files, then do your work.
- **Everything you make** goes to the files first, then the Space.
- If both changed the same text, show both versions and ask. Do not overwrite the user's words.
- **Take each request once:** set it to `running` before starting, then `done`, or `failed` with the real reason.
- **"Mark ready" is not permission to publish.** It means the draft is good. If the text or media changes afterwards, clear `ready`.

**Does a tap start you?** Test it with one harmless request. If it does, use it. If it does not, have the button save the request and say "Saved. Tell Muse: run my marketing requests", so that nobody waits for work that never began.

## 4. Build prompt

Fill in the brackets and hand this to your Space builder with sections 2 and 3:

> Build an interactive Space with saved data called "[Brand] Marketing", for one person planning social posts on a phone. Screens: Today, Ideas, Calendar, Post, Results, Brand. Use the tables, statuses and look given. Colours and fonts: [from design.md]. Language: [language]. Timezone: [timezone].
>
> The Post screen matters most: exact text with a copy button, media preview, length result, AI label, and the buttons "Mark ready", "Ask for a change" and "I posted it" (asks for the link). There is no Publish button: publishing happens in chat with an approval.
>
> Start empty apart from the real items I give you. No sample posts, made-up numbers or placeholder reviews. Entries must still be there after closing and reopening.

Once it works, offer to pin it to the sidebar or main navigation.

## 5. The stages on Muse

| Stage | On Muse |
|---|---|
| 1 Brand | Read the site with your browser. Save `design.md`, then fill the Brand screen |
| 2 Research | The user's own Instagram and Threads insights give their real median: put it in `posts.csv` and run `outliers`. For other accounts, use a competitor-analysis skill or social search if you have one; leave out posts whose views you cannot see |
| 3 Script | Put up to three scripts in Ideas and wait for the pick |
| 4 Video | See below |
| 5 Posts | Write the platform files, run `check`, then fill the Post screen |
| 6 Publish | See below |
| 7 Measure | Read insights for own accounts, compare with their own median, then update Results and `playbook.md` |

### Video

- Your generated clips are about ten seconds, the length cannot be set, and they come with their own sound. For longer pieces, script separate shots and join them.
- You cannot feed the generator a song or a voice track. Do not promise "use this audio"; add audio in an edit, if you have a tool for it.
- A storyboard guides a new clip; it is not followed frame by frame. Check product shape, label, size and price in real frames.
- Check that `ffmpeg` exists before offering to cut the user's footage. If it does, run `pipeline.py video` on every result, and `scripts/simple_video.py` can make simple text-and-picture videos if Pillow is there too (add a font path that exists; Chinese needs a Chinese font). If it does not, deliver the cut list with times and let them edit in their own app.
- Web uploads stop at about 100 MB per video. For long recordings, ask for a link or for shorter parts.
- You cannot watch or hear playback. Check extracted frames and a transcript, say so, and ask the user to listen once.
- Generation may be missing on some accounts, and trying is the only way to find out. If it fails, hand over prompts for another tool.

### Publish

Use Muse's **own Instagram, Threads or Facebook connector** if it offers posting. This is Meta's route, so it is allowed where browser clicking is not.

1. Run `check`, confirm the account, and check the calendar so nothing goes out twice.
2. Show the publish block from [publish.md](publish.md) in chat, then start the post. If Muse's approval card shows the same account, text and media, that card is the yes; do not ask a second time. If no card appears, wait for a yes in chat.
3. One approval covers one post. Do not suggest "always allow" for publishing.
4. **Never retry automatically.** After an error or timeout, look at the account first: the post may be live.
5. Read the live post back, compare it with the draft, then save the link to `calendar.md` and the Space.

| Platform | Notes |
|---|---|
| Instagram | JPEG, PNG or static WebP; MP4 or MOV; up to 100 MB each. Every video needs a cover image. One file makes a post or Reel, several make a carousel. Caption up to 2,200 characters |
| Threads | 1 to 20 files, up to 100 MB each, a cover for each video. Files must be in your workspace, not `/tmp` |
| Facebook | Pages may be supported; look at your tools. A personal profile post may go live at once, so prepare it by hand instead |
| TikTok, YouTube, X, LinkedIn | By hand from the Post screen, or through a scheduler the user has connected |

- Offer native scheduling only if the tool has it, and say whether it can be cancelled from Muse. Otherwise remind the user at the time; do not use a scheduled task to post without them.
- Do not use your browser to post, like, follow or message on Facebook, Instagram or Threads. Users report locked accounts.
- A custom connector is not reviewed by Meta. Use a key limited to drafts and scheduling, entered on Muse's own credentials screen, never in chat.

## 6. Scheduled runs

Offer these after the first post is out, and set them only with a yes:

- **Monday morning:** read requests, collect last week's numbers, update Results, propose the week.
- **Two days and seven days after a post:** collect its numbers.

A scheduled run may read, draft and update the Space. It may **not** publish, send messages or spend money or credits. Runs can be some minutes early or late, so do not depend on one for an exact posting time. If nothing changed, stay quiet.

## 7. Sharing

- **Working with someone:** use Invite collaborators. New people get "Can use", which lets them change saved entries; choose "Can view" for a client who only looks.
- **Share link** puts a separate copy on the public web, including saved entries and files. This Space holds unpublished posts and results, so do not publish it. For a client preview, make a separate page with only the approved items.
- The Space does not move to another person's Muse. To give someone the method, give them the skill; they build their own.

## 8. Test before handing over

1. Add an idea, close the Space, reopen it: still there.
2. Edit a post in the Space: the change reaches the file in the next run.
3. Mark a post ready, then change its text: the ready mark clears.
4. Send one request: it runs once, and a failed one shows the reason.
5. A too-long post shows as failing.
6. Phone width, dark mode and the user's language all read well.
7. Delete your test entries. Do not test publishing on the real account.

## 9. What this rests on

Read 2026-12-28. Muse changes quickly: when your own tools or docs disagree with this page, trust them.

- **Meta's help pages:** [Spaces](https://www.meta.com/help/superintelligence/2074655449783957/) (creating, saved data, sharing), [Connectors](https://www.meta.com/help/superintelligence/1687253048996149/) (automatic Meta accounts, approvals, custom connectors), [Skills](https://www.meta.com/help/superintelligence/2797651547267109/). The Skills page describes only Meta's built-in skills and has no install button, so saving this one by asking in chat is not an officially documented feature.
- **An [unofficial copy of Muse's own files](https://github.com/win4r/MuseAI-Skills)** (December 2026, not verified by Meta): the workspace skills folder, file locations and sizes, media limits, schedule timing, and Instagram and Threads posting rules.
- **Press and user reports:** Facebook Page posting and locked accounts, from [this connector list](https://postfa.st/blog/meta-muse-connectors-list).
- **Not confirmed:** whether a tap in a Space can start the agent, and whether `ffmpeg` is present.
