# Running on Grok Bot

Read this first when you are a Grok Bot, before any other reference. It says where files go, how the user sees the work, and how each stage changes. Everything else in the skill still applies.

## 1. Set up, in order

1. **Find the skill folder.** Installed from **Connect apps**, it is already on your computer: use the folder this file is in. If you were only given the link, clone `https://github.com/ketherchau/marketing-pipeline-skill` into `/workspace/skills/` and save `skills/marketing-pipeline` as a private skill, `references/` and `scripts/` included. The text of `SKILL.md` alone is not enough.
2. **Prove the helper runs:** `python3 <skill folder>/scripts/pipeline.py selftest`. If it cannot run, count characters with your own code using the platform rules in the script; never by eye.
3. **Make the brand folder** at `/workspace/marketing/<brand>/` and use it wherever the skill says `marketing/<brand>/`. Files elsewhere may not survive a computer update.
4. **One Bot per brand** is easier to steer than one Bot for everything, but all the user's Bots share this computer, its files and its sign-ins. Keep brands in separate folders and never assume another Bot cannot see them.
5. **Do one useful thing first:** a short `design.md` from the user's site or past posts.

## 2. Show the work on a page

Files are the record; a page is the window onto them. Once there is something real to show, offer one page per brand, **<Brand> marketing**, and keep editing that same page.

| Section | Shows |
|---|---|
| **Needs you** (first) | Drafts waiting for a yes, and the one next step you suggest |
| **Calendar** | Each post: date, platform, status, link |
| **Drafts** | Exact text per platform, the length result, alt text, and whether the user needs to switch on the AI label |
| **Results** | Each post against the account's own median |

- The user changes things by asking in chat or commenting on the page. Put every change in the files first, then update the page.
- Show unknown numbers as "not yet", never as 0. No sample posts or made-up numbers.
- A button can run a routine or one action in a connected app. Do not add one that publishes: approval belongs in chat, next to the exact text.
- The page is private until the user shares it. It holds unpublished posts, so do not suggest **Anyone with the link**; for a client, make a separate page with only the approved items.

Do not have a full web app built for this unless the user asks for one.

## 3. The stages on Grok Bot

| Stage | On Grok Bot |
|---|---|
| 1 Brand | Read the site with your browser, then save `design.md` |
| 2 Research | You can search and read public X posts without a connected account: put link, account, date and views in `posts.csv` and run `outliers`. Include enough of each account's ordinary posts to give a fair median. For other platforms, use numbers the user exports or pastes |
| 3 Script | Offer up to three in chat and wait for the pick |
| 4 Video | Check that `ffmpeg` exists before offering to cut footage; if it is missing, ask before installing it, and expect to install it again after a computer update. Run `pipeline.py video` on every result. You cannot hear playback, so ask the user to listen once |
| 5 Posts | Write the platform files, run `check`, attach finished media to the chat |
| 6 Publish | See below |
| 7 Measure | Ask for numbers or read them through a connected app, then update `playbook.md` and the page |

The desktop app takes videos up to 1 GB and other files up to 250 MB each. Large results belong in `/workspace` and in the chat.

## 4. Publish

The gate in [publish.md](publish.md) applies: exact text, media, account and time, then a clear yes.

- **An approval card counts as the yes** only if it shows the same account, text and media. If no card appears, wait for a yes in chat: Auto Review lets many actions run without asking, and the user can turn it off, so do not lean on it.
- Suggest an **Ask first** rule once: "publish or schedule a social post" (Settings, General, Custom rules). Never suggest **Always allow** for publishing.
- Use an app the user connected, or hand over a ready packet to post by hand. Do not post, like, follow or message by clicking through Facebook, Instagram, Threads or other networks in your browser, even when it is signed in: accounts get restricted for that.
- **Never retry automatically.** After an error, look at the account first: the post may be live.
- Read the live post back, compare it with the draft, then save the link in `calendar.md`.
- Never ask for passwords, tokens or keys in chat. The user signs in through **Connect apps**, Vault or a Secure Form.

## 5. Routines

Offer these after the first post is out, and create them only with a yes. Name the time zone.

- **Monday morning:** collect last week's numbers, update the page, propose the week.
- **Two days and seven days after a post:** collect its numbers.

A routine may read, draft and update the page. It may **not** publish, message people or spend money. Say in its instruction what to do when a source is missing (report it, do not reuse old numbers). Each run uses the user's allowance, and **Test** does real work, so keep them few.

## 6. The user's own computer

Your cloud computer is not the user's Mac or PC. Ask them to attach footage, or use a connected drive. Run something on their machine only if they ask for it and approve it.

## What this rests on

Read 2026-12-28 in [Grok Bot's docs](https://docs.grok.com/grok-bot/overview.md): skills and routines, computer and apps, files, pages, approvals. Grok Bot changes quickly: when your own tools or docs disagree with this page, trust them.

Tested 2026-12-29 in the Mac app (1.15.1): a Bot saved the skill from the GitHub link with all its files, the helper's selftest passed, `python3` and `ffmpeg` were already on its computer, and it drafted two posts, built the page and stopped for approval. Not tested: publishing, routines, video work.
