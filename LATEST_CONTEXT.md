# Latest Context: Ultra Production

Read this first. Only current rules and what's next. Update it when a decision changes.

_Last updated: 2026-12-05_

## Channel format
- Reddit story narration (mostly r/TalesFromTheFrontDesk) over muted gameplay (Dirt Rally).
- `[management]` Several stories per video. Current one: five stories, about 21 minutes. Edit style: simple and cozy.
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
- `[management]` Multi-story videos: first story's hook, then `channel_intro_tftfd_multi_calm.wav` ("Today's stories were posted in..."). Its "Welcome... to Ultra Production" and "Let's... get into it" are spliced from the calmer take `reddit_1y798im_hook_plus_intro_RAW2.wav` (small pauses after "Welcome" and "Let's"); the plain multi take sounded too enthusiastic, then the story. Later stories get a lead-in line before their title read, alternating `leadin_alright_next_story.wav` and `leadin_next_up.wav` (reuse these, keep it simple). A title card plus blur covers lead-in and title read; captions hidden under it.
- `[management]` Outro: `channel_outro.wav` ("Well, that's it from us... Like and sub for more.") right after the last story, then 10 seconds of heavily blurred gameplay (Gaussian blur radius 250 on the clip, fades in) for YouTube's end screen. Old outro kept as `channel_outro_OLD.wav`.
- `[management]` The Dirt Rally recording has capture freezes (picture stops, game keeps running), worst at 676-725, 737-799 and 813-828s. These were cut from the five-story video and the gap filled by reusing rally stage 1280-1373 and 1386-1418.5s (also in story 1), approved by the user to ship. Before using new gameplay, scan it: `ffmpeg -i in.mp4 -an -vf scale=160:90,freezedetect=n=0.002:d=0.25 -f null -` (ffmpeg now installed via Homebrew). Next recording: lower capture load (30fps or hardware encoder).
- `[management]` Blur radius scale is 0 to 500: 50 is subtle (title cards), 250 is fully frosted.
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
- `[management]` Main video: timeline "Full video: five stories" (21:45 with outro and end screen). Order: `1y798im` (story 1 with its hook), `1y51i1i` mouse, `1y6z2yn` lazy, `1xxayp7` Mr. Mask, `1xreax4` Mr. Waffle breakfast, `1rp2duv` wrong Spanbridge. Older "Timeline" and "Video 2: three stories" kept as backups only.
- `[management]` Footage after story 1 plays at 95% speed so the whole recording is used once with no repeats: rally run 2 back half, rally run 1, rallycross races 1 to 3 (race 1 spin at 238.5 to 246.5s cut). The Dirt Rally recording is now fully used. Next video needs new gameplay.
- Save Story bookmarklet: source in `tools/save_story.src.js`, rebuild with `node tools/build_bookmarklet.js`. Reddit refuses its data request in Brave, so it reads the post off the page; open "Read more" first.

## Next
1. QC review of "Full video: five stories", then export.
2. Record new gameplay before the next video.
