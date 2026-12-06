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
- Each story `.md` has `## Original` (OP's raw post) and `## Cartesia version` (the TTS script).
- Rewrite from the Original. Stay true to OP's voice, jokes and phrasing.
- No dashes, bullet markers, markdown, asterisks or parentheses. Use periods, commas or ellipses for pauses.
- Spell out numbers, money and abbreviations ("two hundred dollars", "seven p.m.", "Do Not Disturb", "general manager").
- Fix typos. Split run-on sentences. Emphasis via short words with periods ("I. Wonder. Why.").
- Drop the TL;DR and any "Edit:" replies to Reddit comments.
- First line of the script is the cleaned title.

## Current status
- Story 1 `reddit_1y798im`: video edited in ChatCut (new hook plus channel intro, Easy Going music, big outlined captions). No outro yet.
- `[management]` Stories 2 to 4 (`1y3fp1e`, `1y59yt4`, `1yb0uq1`) dropped. Queue is now three new stories, Cartesia versions are only the Save Story tool's first pass:
  - `reddit_1y51i1i`: Guest's company paid for her room, she wanted compensation in cash
  - `reddit_1y6z2yn`: Maybe I'm just lazy but I'm not paid to do other peoples jobs
  - `reddit_1xxayp7`: Guest did not want to show me his face, so I guess I'm racist now
- Save Story bookmarklet: source in `tools/save_story.src.js`, rebuild with `node tools/build_bookmarklet.js`. Reddit refuses its data request in Brave, so it reads the post off the page; open "Read more" first.

## Next
1. Rewrite the three new Cartesia scripts by the rules above, then generate voiceovers (hook line plus story).
2. Decide on the outro for story 1 (`channel_outro.wav` exists, not placed yet).
3. Build the next videos with the same template as story 1.
