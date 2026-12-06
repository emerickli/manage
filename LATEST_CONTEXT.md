# Latest Context: Ultra Production

Read this first. Only current rules and what's next. Update it when a decision changes.

_Last updated: 2026-12-05_

## Channel format
- Reddit story narration (mostly r/TalesFromTheFrontDesk) over muted gameplay (Dirt Rally).
- One story per video. Edit style: simple and cozy.
- Work folder: `~/Desktop/reddit_sample`. ChatCut project: `reddit_project`.

## Edit rules
- Gameplay audio muted. Music: CC0 from Freesound (credits in `music/CREDITS.txt`), sitting about 13 to 15 dB under the voice. Skip quiet track intros.
- `[management]` Music should feel light and "story time": guitar lofi or groovy beats. No piano-led or eerie tracks (viewer feedback). Story 1 uses only Seth_Makes_Sounds 691837 Easy Going, looped (preferred track).
- Cut menus, loading screens, pause menus, freezes and crash resets out of the gameplay.
- `[management]` Captions: big Montserrat Black (about 100px), white with thick black outline, no background, up to 2 lines, low on screen below the car, clear of the speedometer. Each word turns blue (#4DA8FF) when spoken with a faint pop. Captions stay up through pauses. (Arial rule dropped.)
- Title card: plain frosted Reddit card, plain fade in and out, no channel tag, Arial.
- Frost blur: subtle.
- Freeze cuts get a static "lag*" text slapped on: big, centered, no tilt, no animation, about 1 second.
- No em dashes or bullet points between words anywhere on screen.

## Voiceover files `[management]`
- Intro = story hook (first line) then the reusable channel intro ("Welcome to Ultra Production... Let's get into it.").
- Names in `~/Desktop/reddit_sample`: `reddit_<id>_hook.wav`, `reddit_<id>_narration.wav`, `channel_intro_tftfd.wav`, `channel_outro.wav`. Raw combined takes end in `_RAW`, replaced ones in `_OLD`.
- Rename Cartesia downloads (`cartesia_<timestamp>_...wav`) right away so takes don't get mixed up.

## Cartesia script rules
- `[management]` Voice: Kyle (Approachable Friend), sonic-3.6, WAV 44.1 kHz, speed 0.8 (0.7 felt too slow), volume 1.0, emotion angry (keeps Kyle's tone down; neutral/calm is too bright). Generated via API with `~/.api_keys/cartesia`.
- Each story `.md` has `## Original` (OP's raw post) and `## Cartesia version` (the TTS script).
- Rewrite from the Original. Stay true to OP's voice, jokes and phrasing.
- No dashes, bullet markers, markdown, asterisks or parentheses. Use periods, commas or ellipses for pauses.
- Spell out numbers, money and abbreviations ("two hundred dollars", "seven p.m.", "Do Not Disturb", "general manager").
- Fix typos. Split run-on sentences. Emphasis via short words with periods ("I. Wonder. Why.").
- Drop the TL;DR and any "Edit:" replies to Reddit comments.
- First line of the script is the cleaned title.

## Current status
- Story 1 `reddit_1y798im`: video edited in ChatCut (new hook plus channel intro, Easy Going music, big outlined captions). No outro yet.
- `[management]` Stories 2 to 4 dropped. Three new stories have rewritten scripts and narrations (`reddit_<id>_narration.wav`): `1y6z2yn` (1:27), `1y51i1i` (3:14), `1xxayp7` (6:30); generated at 0.7 then sped up to match 0.8 with sox, originals kept as `_speed07_OLD`.
- Save Story bookmarklet: source in `tools/save_story.src.js`, rebuild with `node tools/build_bookmarklet.js`. Reddit refuses its data request in Brave, so it reads the post off the page; open "Read more" first.

## Next
1. Write and voice the in-between story introductions.
2. Decide on the outro (`channel_outro.wav` exists, not placed yet).
3. Build the next video with the three new narrations, same template as story 1.
