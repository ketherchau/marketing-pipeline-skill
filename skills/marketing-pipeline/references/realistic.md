# Realistic video: people, places and products

Read this when the user wants something that looks filmed. Decide **what has to be real** first, then how to make the rest.

## 1. Pick the route, shot by shot

A 20-second ad can mix all three. The usual best mix is a real product close-up plus a generated scene around it.

| Route | Use it for | Cost |
|---|---|---|
| **A. Film it** with a phone | the product, hands using it, the owner, the shop, real customers | an hour of the user's time |
| **B. Real photo, generated motion** | the product in a room, a season or a place the user cannot get to | credits; one or two retakes a shot |
| **C. Fully generated** | mood shots, extras in the background, a scene with no product in it | credits; most likely to look fake |

**Always real (route A, or real photos shown as photos):**

- Anything the buyer judges the purchase by: food as served, the hotel room, the flat, fit, colour, size, screen contents.
- Results: before and after, tests, demonstrations.
- Reviews and customers. A generated person may appear in a scene; they may not say they bought it, used it or liked it.
- A named place presented as itself.

If the user has no camera, no photo and only route C is left for one of these, say so and offer to write the shot list instead.

## 2. Route A: a phone shot list that works

Give the user this, filled in for their product. Vertical, rear camera, 4K or 1080p at 30 fps, lens wiped, one window to the side, room lights off. Hold each shot 5 seconds.

1. **Hook:** the product already moving or being used, close, no intro.
2. **Texture:** as near as it stays sharp, sliding slowly sideways.
3. **Hands:** one real action, start to finish.
4. **Scale:** next to something everyone knows, such as a mug, a hand or keys.
5. **Place:** two steps back, the product where it lives.
6. **Person:** the owner or a consenting customer saying one true sentence.
7. **End:** the product still, with empty space above it for text.

Then edit as in [video.md](video.md).

## 3. Routes B and C: before generating

Write these down. Missing ones are the usual cause of a bad take:

- **Reference photos** the user owns: front, side and in a hand, on a plain background, sharp.
- **True facts:** size in cm, colour, material, what is written on it, and parts it does **not** have.
- **Size anchor:** a known object that stays beside it in frame.
- **Place:** one specific, ordinary place, with two or three bits of real clutter.
- **People:** age range, clothes, what their hands do. Adults, invented, resembling nobody. A real person only with their written consent for this use.

**Gate:** name the tool, the number of clips and retakes, and the price from the vendor's own page today; wait for a yes. Models and prices change monthly, so do not quote one from memory. Use a tool the user already has. If you have none you can run, hand over the finished prompts and reference photos.

**Still first, then motion.** If the tool can animate a picture, generate the still, fix it, and only then pay for video. Stills are often much cheaper: in Google Flow on 28 Dec 2026 they cost 0 credits and an 8-second clip cost 24. In the still, check:

- the face, hands and objects, at full size
- no stray print, such as a newspaper, menu or sign; it tends to come out garbled, so edit it out. The product's own label must match the photos
- a phone shows its back, never its screen; add a real screen capture in the edit, or a drawn one that shows only what the product really does
- the top 40% is plain wall or sky, and heads start below it, so captions never cover a face
- it reads as what you meant to someone who has not seen the prompt. Two streams of green tea looked like plant stalks; a new idea at the still stage cost nothing

Animate the **same still** for every shot of that person in that place. Face, clothes and room then match.

## 4. Prompt for "filmed", not "generated"

Generated video gives itself away by being too perfect. One place and one camera position per prompt, 4 to 8 seconds, small actions one after another:

```text
Vertical phone video, [N] seconds, handheld at eye level, slight shake, framing a little off-centre.
Ordinary [window / kitchen] light, true colours, light grain. No slow motion, no lens flare, no blur-heavy background.
PLACE: [specific room or street], with [clutter 1], [clutter 2].
PRODUCT: exactly the object in the reference photos, about [N] cm, always beside [anchor]. It has no [parts it lacks].
PERSON: [age range, clothes], natural skin with pores, five fingers on each hand, not looking at the camera.
ACTION: 0-2 s [cause and effect]. 2-5 s [cause and effect]. Nothing moves unless someone or something moves it.
No text, no logos, no speech. Sound: [two real room sounds].
```

- Leave out *cinematic, epic, perfect, 8K, hyper-detailed*: they pull towards the glossy look.
- Avoid talking. Generated speech is weakest outside English. Put words on screen, or have a real person speak.
- Fewer things, fewer faults: no people is safest, then hands, then one person. Crowds and two people touching are the hardest.
- Generate without text, then add the name, price and captions in the edit, where they can be exact.
- **Steam, smoke and mist come out too strong.** "Thin steam" gave thick curls like incense. "A very faint, almost invisible haze just above the bowl, no plume, no curls, no rings" worked.
- **Ask for more seconds than you need.** Put two or three small actions in one 8-second clip, timed, and cut it into two or three shots.
- **Longer than one clip:** same reference photos and the same PLACE, PRODUCT and PERSON lines in every prompt. If the tool takes a first frame, give it the last frame of the shot before. Cut on movement, and put a real close-up between two generated shots to hide a mismatch.

### No people: objects that stand for an idea

Good for a feature nobody can film, such as a score or a comparison. Seven clips made this way needed no retakes, against one in five for the film with people. That is one film, not a rule.

- **One object, one small event with an ending**, such as a flame put out or blocks clicking into line. Say what happens in each second, and end with "and nothing moves" so there is a clean place to cut.
- **State counts in both prompts**, still and motion: "exactly nine blocks", then "always exactly nine blocks, none leaves the tray". Objects otherwise tend to multiply or vanish.
- **Lock the rest:** camera completely still; table, wall and every other object stay exactly the same.
- **Make them a set:** same table, wall, light and camera angle in every still, so separate clips look like one film.
- **Buy the shortest clip that holds the event.** A 4-second clip gives a 2.4-second shot and room to skip a bad second; here one block looked bent in the first.
- The object is a picture of the idea, not proof of it. Do not let it look like a real result, reading or test.

## 5. Check every take

Take 8 to 10 frames with `pipeline.py video take.mp4 --at ...`, then look closely at hands, faces and the product. Reject it if:

- [ ] the product's size, shape, colour, label or parts differ from the photos in any frame
- [ ] something moves, opens or appears with no cause
- [ ] hands, teeth, eyes, ears or reflections are wrong, or a face changes between shots
- [ ] a person passes through an object, or liquid and cloth move oddly
- [ ] garbled writing or a stray logo shows, or skin looks like plastic
- [ ] it promises something the product does not do
- [ ] the number of objects changes between the first and last frame
- [ ] steam, smoke, hair or cloth draws the eye more than the subject

**Export at the clips' own frame rate.** Generated clips are often 24 frames a second; exporting them at 30 repeats every fifth frame and the motion stutters. Check with `ffprobe`, and use the highest resolution the tool includes.

Check again after the edit, since a caption can cover a forehead that was clear in the take. If a tool prepares the download, stay on the page until the file has arrived. If later downloads silently do nothing, reload the page before each one; Chrome did this with Flow after the first file.

After two or three retakes of one idea, stop. Show the best one, name its fault, and offer route A for that shot.

## 6. Honesty and law

- **Labels are the user's to add.** Put no AI note in the film or caption unless they ask. Realistic generated media is what the platforms' AI labels are for, so remind them at the publish step; the switches are in [publish.md](publish.md). If it is a paid ad with an invented person, mention the New York rule below.
- **New York** has required ads to disclose "synthetic performers" clearly since 9 June 2026, and that can cover ads shown there by advertisers elsewhere ([summary by Cooley](https://www.cooley.com/news/insight/2026/2026-01-29-new-york-enacts-synthetic-performer-disclosure-law-for-advertisements-including-those-using-generative-ai)).
- **United States:** FTC rules ban reviews and testimonials from people who do not exist, which covers AI-generated ones ([16 CFR 465.2](https://www.law.cornell.edu/cfr/text/16/465.2)).
- Other places have their own rules. This is a reminder to check, not legal advice.
- Never a celebrity, a lookalike, a real person without consent, a minor, or another brand's ad, character or shop.
- Record in `notes.md` which shots are filmed, which are generated and with what, plus each consent.

## Worked examples

[matcha-flow](https://github.com/ketherchau/marketing-pipeline-skill/tree/main/examples/matcha-flow): four clips cut into eight shots, 27.6 seconds, with the prompts, the cost and the one retake.

[matcha-five](https://github.com/ketherchau/marketing-pipeline-skill/tree/main/examples/matcha-five): seven clips of objects, no people, 23.4 seconds, looping, with the prompts and the cost.
