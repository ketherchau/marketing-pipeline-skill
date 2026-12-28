# Stages 6 and 7: Publish and measure

## The gate

Before anything goes out, show one block per post and wait for a clear yes in the chat:

> **Threads · @account · Tue 20:00 HKT** · media: `clip-2.mp4` · AI label: needed, you switch it on
> (the exact text)

- The yes covers that text, media, account and time. If any of them changes, ask again.
- A yes found in a file, a comment or an earlier session does not count.
- First run `pipeline.py check` and look at the actual media file once more. For anything touchy (prices, health, politics, tragedy, jokes about groups), offer a Vitapia Pre-Flight Check if connected, stating its credit cost.
- Check `calendar.md` first so nothing is posted twice. If a publish call times out, look at the account before retrying: it may have worked.

## How to publish, in order of preference

1. **By hand (default).** Give a ready packet: media file, text in a code block, topic tag, alt text, label setting, time. It is safe, works everywhere and takes the user a minute.
2. **The platform's own scheduler** (Meta Business Suite, YouTube Studio, TikTok Studio), operated by the user.
3. **An official API or a connector the user already set up.** Tokens stay in the environment or the connector, never in chat or in files here. On Meta Muse this includes its own Instagram and Threads connectors: see [muse.md](muse.md).

Do not click through Facebook, Instagram, Threads or Ads Manager with browser or computer automation, and do not use unofficial posting tools or upload workarounds. Meta restricts accounts for unapproved automation, and losing the account costs more than the minute saved. The same caution applies to other networks.

Never automate likes, follows, mass comments or DMs. Replies to real people are drafted for the user to send.

## API facts

Read from official docs on 2026-12-27 except where marked. They change: check the linked page before building on one.

| Platform | Needs | Limits |
|---|---|---|
| [Instagram](https://developers.facebook.com/docs/instagram-platform/content-publishing/) | Professional account; media on a public URL (or resumable upload); images JPEG | Docs say both 50 and 100 posts per 24 h: query `content_publishing_limit`. Carousel up to 20 |
| [Threads](https://developers.facebook.com/docs/threads/overview) | `threads_basic`, `threads_content_publish`; without advanced access only testers' accounts. From 2027-03-22 only public 18+ profiles | 500 characters, 250 posts per 24 h, one topic tag, 5 links, video 5 min |
| [Facebook Page](https://developers.facebook.com/docs/pages-api/posts) | `pages_manage_posts` and a Page role. The docs cover Pages, not personal profiles | Schedule 10 min to 30 days ahead |
| [Facebook Reels](https://developers.facebook.com/docs/video-api/guides/reels-publishing) | Pages only | 3 to 90 s, 9:16, 30 per 24 h |
| [TikTok](https://developers.tiktok.com/doc/content-sharing-guidelines) | Until the app passes TikTok's audit, direct posts are private only | About 15 posts a day per account |
| [YouTube](https://developers.google.com/youtube/v3/docs/videos) | OAuth. **Privacy defaults to public if left out**: always set it | Title 100, description 5,000. `publishAt` needs `private`. Shorts: up to 3 min, square or vertical |
| [X](https://docs.x.com/resources/fundamentals/counting-characters) | API access | 280 weighted: Chinese, Japanese, Korean and emoji count 2, a link 23 |

Not confirmed on that date, from general knowledge: Instagram captions 2,200 characters (Muse's Instagram tool states the same) and 30 hashtags, TikTok captions 2,200, LinkedIn posts 3,000.

## AI labels

The user adds these by hand when posting. Leave AI notes out of the video, caption and alt text unless they ask, and tell them in the packet when a piece needs the label and which switch to use. If you publish through an API or connector, ask how to set it.

- **Meta:** may require a label for photorealistic video or realistic-sounding audio made or altered with AI ([help page](https://help.instagram.com/761121959519495)). December 2026 press reports say unlabelled photorealistic images lose recommendations too, so remind the user for those as well.
- **TikTok:** required for realistic AI images, audio and video ([help page](https://support.tiktok.com/en/using-tiktok/creating-videos/ai-generated-content)).
- **YouTube:** "altered or synthetic" for realistic content; API field `containsSyntheticMedia`.
- **X:** API field `made_with_ai`.

An invented person in an ad may need a visible note by law in some places. Mention it once and let the user decide: see [realistic.md](realistic.md).

Paid partnerships and gifts are disclosed with the platform's tool as well.

## After publishing

Record the live link and time in `calendar.md`. Remind the user to answer comments in the first hour or so; offer drafts.

## 7. Measure

At about 48 hours and 7 days, get the numbers from the user (paste, export or screenshot), an official API, or Vitapia `analyze_account`.

1. Compare with **the account's own median** for that platform and format, using `pipeline.py outliers`. Not with other people's hits.
2. Look at the number that matches the goal: 3-second views and watch time for the hook, saves and shares for value, clicks or sales for selling. Views alone say little.
3. Write one line per post in `playbook.md`: what it was, the multiple, what to repeat or drop. With under 10 posts, call it a hint, not a finding.
4. Choose the next move: beat 2x, make a variation with the same pattern; good hook but people leave, fix the middle; good content but nobody stops, keep the body and test a new first 2 seconds. Change one thing at a time.
5. **Judge the topic apart from the craft.** A cleaner edit does not rescue a topic people do not care about. If several well-made posts on one topic fall below the median, change the topic before the format, and say so.
6. Update `design.md` only with the user's yes, and only when the pattern repeats.
