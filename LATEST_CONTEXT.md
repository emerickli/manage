# Latest Context: Ultra Production

Read this first. Only current rules and what's next. Update it when a decision changes.

`[management]` How-to for the whole process (apps, tools, settings, scripts): `skills/ultra-production-reddit-video/SKILL.md`. Copy that folder into `~/.claude/skills/` to use it as a skill. Update it and its "Last changed" date whenever the process changes.

_Last updated: 2026-12-13_

## Channel format
- Reddit story narration (mostly r/TalesFromTheFrontDesk) over muted gameplay (Dirt Rally).
- `[management]` Several stories per video. Current one: five stories, about 21 minutes. Edit style: simple and cozy.
- Work folder: `~/Desktop/reddit_sample`. ChatCut project: `reddit_project`.
- `[management]` Video 2 work folder: `~/Desktop/reddit_two`.

## Edit rules
- Gameplay audio muted. Music: CC0 from Freesound (credits in `music/CREDITS.txt`), sitting about 13 to 15 dB under the voice. Skip quiet track intros.
- `[management]` Music should feel light and "story time": guitar lofi or groovy beats. No piano-led or eerie tracks (viewer feedback). Each video gets new music: never reuse a track from an earlier video (video 1 used Seth_Makes_Sounds 691837 Easy Going and the other tracks in `reddit_sample/music/`).
- Cut menus, loading screens, pause menus, freezes and crash resets out of the gameplay.
- `[management]` Scan new gameplay for capture freezes before editing (picture stops while the game keeps running; easy to miss in stills): `ffmpeg -i in.mp4 -an -vf scale=160:90,freezedetect=n=0.002:d=0.25 -f null -` (ffmpeg installed via Homebrew). A still car on the starting grid also shows up; that is fine. When recording, lower the capture load (30fps or hardware encoder).
- `[management]` Never reuse a gameplay clip across videos. Any jump in the footage (cut, run change, different game mode) gets a cross dissolve (15f, 24f for a mode change).
- `[management]` Captions: big Montserrat Black (about 100px), white with thick black outline, no background, up to 2 lines, low on screen below the car, clear of the speedometer. Each word turns blue (#4DA8FF) when spoken with a faint pop. Captions stay up through pauses: when the voice breaks, the last caption stays on screen until the next one starts, it never disappears early. (Arial rule dropped.) Captions show full punctuation (track style `punctuationMode: all`), quotes included, matching the Cartesia script; fix any punctuation speech recognition got wrong.
- Title card: plain frosted Reddit card, plain fade in and out, no channel tag, Arial.
- Frost blur: subtle.
- `[management]` Blur radius scale is 0 to 500: 50 is subtle (title cards), 250 is fully frosted.
- Freeze cuts get a static "lag*" text slapped on: big, centered, no tilt, no animation, about 1 second.
- No em dashes or bullet points between words anywhere on screen.

## Voiceover files `[management]`
- Intro = story hook (first line) then the reusable channel intro ("Welcome to Ultra Production... Let's get into it.").
- Names (in the video's work folder): `reddit_<id>_hook.wav`, `reddit_<id>_narration.wav`, `channel_intro_tftfd.wav`, `channel_outro.wav`. Raw combined takes end in `_RAW`, replaced ones in `_OLD`.
- `[management]` Each video gets a freshly generated channel intro and new lead-in lines; never reuse them from an earlier video. Only `channel_outro.wav` carries over. The notes below describe video 1's versions as a reference for tone and structure.
- `[management]` Multi-story videos: first story's hook, then `channel_intro_tftfd_multi_calm.wav` ("Today's stories were posted in..."). Its "Welcome... to Ultra Production" and "Let's... get into it" are spliced from the calmer take `reddit_1y798im_hook_plus_intro_RAW2.wav` (small pauses after "Welcome" and "Let's"); the plain multi take sounded too enthusiastic, then the story. Later stories get a lead-in line before their title read, alternating `leadin_alright_next_story.wav` and `leadin_next_up.wav` within the video (keep it simple). A title card plus blur covers lead-in and title read; captions hidden under it.
- `[management]` Outro: `channel_outro.wav` ("Well, that's it from us... Like and sub for more.") right after the last story, then 10 seconds of heavily blurred gameplay (Gaussian blur radius 250 on the clip, fades in) for YouTube's end screen. Old outro kept as `channel_outro_OLD.wav`.
- Rename Cartesia downloads (`cartesia_<timestamp>_...wav`) right away so takes don't get mixed up.

## Cartesia script rules
- `[management]` Voice: Kyle (Approachable Friend), sonic-3.6, WAV 44.1 kHz, speed 0.8 (0.7 felt too slow), volume 1.0, emotion angry (keeps Kyle's tone down; neutral/calm is too bright). Generated via API with `~/.api_keys/cartesia`.
- Each story `.md` has `## Original` (OP's raw post) and `## Cartesia version` (the TTS script).
- Rewrite from the Original. Stay true to OP's voice, jokes and phrasing.
- No dashes, bullet markers, markdown, asterisks or parentheses. Use periods, commas or ellipses for pauses.
- `[management]` Rotate the lead-ins between later stories: "Next up.", "Next story is...", "This one is...". Put the lead-in, title and story in one voice take.
- `[management]` Pacing between stories: about 2.25s of silence before each lead-in and before the outro, then about 1.2s between the end of the title and the first line of the story. The title card stays up through that second pause. Split the voice clip in the silence after the title to set it.
- `[management]` When a story is told by a woman, say so once in a few plain words before it starts ("This first one is from the wife's side."). Keep it quick and don't make a thing of it.
- `[management]` Say a "/" in the post as the word "slash" ("pregnant/postpartum" is "pregnant slash postpartum"). Never swap it for "and" or "or".
- `[management]` Keep age and gender tags from the post title, they are uniquely Reddit. The card shows them as posted ("34F"); the script spells them out so Kyle says them: "My wife, thirty four F, has been cheating on me, thirty four M".
- Spell out numbers, money and abbreviations ("two hundred dollars", "seven p.m.", "Do Not Disturb", "general manager").
- Fix typos. Split run-on sentences. Emphasis via short words with periods ("I. Wonder. Why.").
- Drop the TL;DR and any "Edit:" replies to Reddit comments.
- First line of the script is the cleaned title.

## Current status
- `[management]` Main video: timeline "Full video: five stories" (21:45 with outro and end screen). Order: `1y798im` (story 1 with its hook), `1y51i1i` mouse, `1y6z2yn` lazy, `1xxayp7` Mr. Mask, `1xreax4` Mr. Waffle breakfast, `1rp2duv` wrong Spanbridge. Older "Timeline" and "Video 2: three stories" kept as backups only.
- `[management]` Footage after story 1 plays at 95% speed: rally run 2 back half, rally run 1, rallycross races 1 to 3 (race 1 spin at 238.5 to 246.5s cut). The last race had about 2 minutes of capture freezes (676-725, 737-799, 813-828s), so those were cut and about 2:12 near the end (from about 19:23) reuses rally stage 1280-1373 and 1386-1418.5s from story 1. One-time exception to the no-repeat rule, approved to ship. The Dirt Rally recording is used up.
- `[management]` QC previews were shared on Vimeo (480p, 24fps); local preview files deleted. Final export: `Ultra_Production_Five_Stories_FINAL_1080p60.mp4` in the work folder (1080p, 60fps, H.264, about 3.2 GB). 60fps export gives true 60fps motion from the 60fps gameplay even though the timeline is 30fps.
- Save Story bookmarklet: source in `tools/save_story.src.js`, rebuild with `node tools/build_bookmarklet.js`. Reddit refuses its data request in Brave, so it reads the post off the page; open "Read more" first.

- `[management]` Shorts: Jasper (`1y798im`) split into two vertical Shorts (1080x1920, 60fps) in `~/Desktop/reddit_sample/shorts/`: `Jasper_Short_Part1.mp4` (2:24, ends on "he didn't need to know that" then "Follow for part two") and `Jasper_Short_Part2.mp4` (1:18, opens with the same title card and title narration, no recap, ends "Follow for more stories like this"). Voice is 1.4x faster with pitch raised 1.25x (`ffmpeg -af "asetrate=44100*1.25,aresample=44100,atempo=1.12"`). Music quieter than the main video (about -27 to -37 dB). Gameplay is the story 1 opening footage, center-cropped to fill; title card at 90% near the top with captions hidden under it; captions use CaptionPop at 96px, 13 characters per line, above the car (top 640). Check caption cards for ASR splits (e.g. "CamperTime" became "Um"). Ask before exporting. Timelines "Short: Jasper part 1" and "Short: Jasper part 2". Mascot O Algo (Union Jack shirt) sits bottom-left with his mouth synced to the voice; the Shorts need re-exporting with him.

- `[management]` Shorts ending: part 1 says "Follow for part two."; part 2 (and any single-part Short) says "Watch the full video on my channel." Reuse `cta_fullvideo_fast140.wav` from a `shorts/` folder. This replaces "Follow for more stories like this."
- `[management]` Video 2 (r/cheating_stories, folder `~/Desktop/reddit_two`, ChatCut project `reddit_two`): exported as `Ultra_Production_Cheating_Stories_FINAL_1080p60.mp4` (17:40), quality scan clean. Four Shorts exported to `shorts/` (`Fiance_Short_Part1.mp4`, `Fiance_Short_Part2.mp4`, `Husband_Short_Part1.mp4`, `Husband_Short_Part2.mp4`; 1080x1920, 60fps, quality scan clean): "Short: Fiance part 1" (2:24) and "part 2" (2:16) from `1y5emiv`, "Short: Husband part 1" (0:58) and "part 2" (1:27) from `1y59fu4`. Shorts voice speed now depends on the narration: about 250 to 265 words per minute, pitch 1.25x. No mascot unless asked.

## Next
0. Upload video 2 and its four Shorts (part 1s before part 2s).
1. Check the final export (length 21:45, 60fps, audio), then upload to YouTube and set up the end screen in YouTube Studio over the last 10 seconds.
2. Upload the two Jasper Shorts (part 1 first) and link part 2 from part 1.
3. Record new gameplay for the next video and scan it for freezes first.
