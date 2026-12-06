# Latest Context: Ultra Production

Read this first. Only current rules and what's next. Update it when a decision changes.

_Last updated: 2026-12-05_

## Channel format
- Reddit story narration (mostly r/TalesFromTheFrontDesk) over muted gameplay (Dirt Rally).
- One story per video, or `[management]` several stories per video (Video 2 has three). Edit style: simple and cozy.
- Work folder: `~/Desktop/reddit_sample`. ChatCut project: `reddit_project`.

## Edit rules
- Gameplay audio muted. Music: CC0 from Freesound (credits in `music/CREDITS.txt`), sitting about 13 to 15 dB under the voice. Skip quiet track intros.
- `[management]` Music should feel light and "story time": guitar lofi or groovy beats. No piano-led or eerie tracks (viewer feedback). Story 1 uses only Seth_Makes_Sounds 691837 Easy Going, looped (preferred track).
- Cut menus, loading screens, pause menus, freezes and crash resets out of the gameplay.
- `[management]` Never reuse a gameplay clip across videos. Any jump in the footage (cut, run change, different game mode) gets a cross dissolve (15f, 24f for a mode change).
- `[management]` Captions: big Montserrat Black (about 100px), white with thick black outline, no background, up to 2 lines, low on screen below the car, clear of the speedometer. Each word turns blue (#4DA8FF) when spoken with a faint pop. Captions stay up through pauses. (Arial rule dropped.)
- Title card: plain frosted Reddit card, plain fade in and out, no channel tag, Arial.
- Frost blur: subtle.
- Freeze cuts get a static "lag*" text slapped on: big, centered, no tilt, no animation, about 1 second.
- No em dashes or bullet points between words anywhere on screen.

## Voiceover files `[management]`
- Intro = story hook (first line) then the reusable channel intro ("Welcome to Ultra Production... Let's get into it.").
- Names in `~/Desktop/reddit_sample`: `reddit_<id>_hook.wav`, `reddit_<id>_narration.wav`, `channel_intro_tftfd.wav`, `channel_outro.wav`. Raw combined takes end in `_RAW`, replaced ones in `_OLD`.
- `[management]` Multi-story videos: first story's title read, then `channel_intro_tftfd_multi.wav` ("Today's stories were posted in..."), then the story. Later stories get a lead-in line before their title read, alternating `leadin_alright_next_story.wav` and `leadin_next_up.wav`. A title card plus blur covers lead-in and title read; captions hidden under it.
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
- Story 1 `reddit_1y798im`: timeline "Timeline" in ChatCut. No outro yet.
- `[management]` Video 2 built: timeline "Video 2: three stories" (11:26), order `1y51i1i` mouse, `1y6z2yn` lazy, `1xxayp7` Mr. Mask. Footage: Dirt Rally run 1 (897 to 1044s), run 2 story 1 ranges plus 1376 to 1546.8s (crash at 1477.5 to 1485.5 cut), rallycross 662 to 782s. Waiting on QC review.
- `[management]` Unused clean footage left: rallycross 782 to 840s only. Next video needs new gameplay.
- Save Story bookmarklet: source in `tools/save_story.src.js`, rebuild with `node tools/build_bookmarklet.js`. Reddit refuses its data request in Brave, so it reads the post off the page; open "Read more" first.

## Next
1. QC feedback on Video 2, then export.
2. Decide on the outro (`channel_outro.wav` exists, not placed in either video).
3. Record new gameplay for the next video.
