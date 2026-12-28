# Stage 5: Posts and repurposing

## Keyword playbook

One post, one search phrase. In `playbook.md` keep a table and add to it with every post:

| Keyword | Intent (learn, compare, buy) | Post | Hook type | Result vs usual |
|---|---|---|---|---|

- Seed it from what the user already published: read each piece and pair it with the phrase it should be found for. Two posts chasing one phrase compete; merge them or give one a new phrase.
- Take phrases from real places: the user's Search Console, on-platform search suggestions, questions customers ask. If you have no volume data, say so; never make a number up.
- "Write a post for <keyword>" then means: read `design.md`, the playbook and the two best past posts, and write in that pattern.

## Writing

- Open with the point. Use the phrase naturally in the title or first line, and in on-screen text for video, since platforms search all of them.
- Bring something only this brand has: a real test, picture, number or opinion. A post any competitor could publish is not worth publishing.
- Blog: answer the question in the first paragraph, then headings that match real questions, sources linked, title and description for search.
- Read it back against the Voice samples. Cut stock phrases, triple lists and hollow hype.

## One long piece into a week

1. Transcribe it, and list every moment that stands alone: a claim, story, how-to, surprising number, strong opinion. Note its time range.
2. Keep moments that make sense with no context and have a hook in their first sentence. Reorder a clip to open on its best line only if the meaning survives.
3. Assign each to **one** best format, then adapt. Five good pieces beat fifteen thin ones; if there are only three strong moments, say so and make three.
4. Spread them over the week in `calendar.md`, varied in type, strongest first. Do not post the same thing everywhere at the same minute.

| Format | Shape |
|---|---|
| Reels, TikTok, Shorts | One idea, 9:16, burned-in captions, 15 to 60 s; reframe on the speaker. Export clean: no other platform's watermark |
| Instagram carousel | Slide 1 is the hook, one idea a slide, last slide says what to do |
| Threads or X thread | Post 1 works alone; each reply adds one point; link in a reply |
| Facebook | A short story plus a question; fuller context than Threads |
| LinkedIn | A lesson from work, plain and specific |
| Blog | The full argument, with the video embedded |

Adapt means rewrite for how people read there, not trim to length.

## Files

One file per platform in `content/<slug>/posts/`: `threads.md`, `x.md`, `instagram.md`, `facebook.md`, `linkedin.md`, `tiktok.md`, `youtube.md`. The file holds only the text to be posted. Separate posts in a thread with a line holding only `---`. In `youtube.md` the first line is the title and the rest the description. Put media names, alt text and notes in `notes.md`, which the checker skips.

Write alt text for every picture. Then run `python3 scripts/pipeline.py check content/<slug>/posts`, fix what fails, and show the drafts.
