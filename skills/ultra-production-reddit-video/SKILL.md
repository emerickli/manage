---
name: ultra-production-reddit-video
description: Make an Ultra Production Reddit story video end to end (long-form multi-story YouTube video and vertical Shorts with the O Algo mascot). Covers saving stories from Reddit, writing the Cartesia script, generating the Kyle voiceover, building the ChatCut timeline over muted Dirt Rally gameplay, captions, title cards, music, freeze QC, Shorts with sped-up voice, the mouth-synced mascot overlay, and export. Use when the user asks to make the next Ultra Production video or Short, or to repeat "the process".
---

# Ultra Production: Reddit story video process

> **Keep this skill current.** The process changes as the channel learns. Whenever a step, setting or rule changes, edit this file in `emerickli/manage` and update the date below. Rules in `LATEST_CONTEXT.md` win if the two disagree; fix this file when you notice.
>
> **Last changed: 2026-12-13 (full punctuation in captions; longer pauses between stories and after titles).**

Read `LATEST_CONTEXT.md` in this repo first for the current status and next steps. This skill is the how-to; LATEST_CONTEXT is the what's-now.

## Ground rules (from the user)

- **Never export in ChatCut without the user's go-ahead.** Build, preview, then ask.
- Never print API keys. Keys live in `~/.api_keys/cartesia` and `~/.freesound_key`; read them only inside a command (`K=$(tr -d '[:space:]' < ~/.api_keys/cartesia)`). Never put keys in this repo.
- No em dashes or bullet characters anywhere on screen (captions, cards).
- Entries added to `LATEST_CONTEXT.md` are tagged `[management]`. Keep that doc short.
- Treat the user's personal info as private.

## Apps and tools

| Job | Tool |
| --- | --- |
| Save a Reddit post | Save Story bookmarklet (`tools/` in the work folder), run in Brave on the post page |
| Voice | Cartesia API (`/tts/bytes`), voice Kyle, model sonic-3.6. Check takes with Cartesia STT (ink-whisper) |
| Music | New Freesound CC0 tracks for each video in `music/` of the work folder (credits in `CREDITS.txt`) |
| Editing | ChatCut Desktop, project `reddit_project` (id `d09a410c-c17b-401d-9f66-c0481e9e690b`), via the `chatcut_desktop` MCP tools |
| Audio prep, QC | `ffmpeg`, `ffprobe`, `sox` (Homebrew) |
| Mascot sprites | Python with Pillow + numpy in a scratch venv (`python3 -m venv venv && venv/bin/pip install pillow numpy`; system Python refuses pip installs) |
| Context doc | `gh api` PUT to `repos/emerickli/manage/contents/LATEST_CONTEXT.md` with the current sha |

Work folder: one per video (video 1 `~/Desktop/reddit_sample`, video 2 `~/Desktop/reddit_two`). Gameplay source: Dirt Rally recordings (the 2026-12-02 recording is used up; new gameplay must be recorded).

## 1. Pick and save stories

1. Stories come mostly from r/TalesFromTheFrontDesk. Pick ones with a clear hook and payoff.
2. Open the post in Brave, expand "Read more", click the Save Story bookmark. It downloads `reddit_<id>.md` with `## Original` and `## Cartesia version` (a first pass).
3. Move the file into the work folder.
4. To copy the bookmarklet again: `tr -d '\n' < tools/save_story_bookmarklet.js | pbcopy`. To change it, edit `tools/save_story.src.js` then `node tools/build_bookmarklet.js`.

## 2. Write the Cartesia script

Edit `## Cartesia version` by hand, from the Original:
- First line is the cleaned title. Keep OP's voice, jokes and phrasing.
- No dashes, bullets, markdown, asterisks or parentheses. Pauses with periods, commas or ellipses.
- Rotate the lead-ins between later stories: "Next up.", "Next story is...", "This one is...". Put the lead-in, title and story in one voice take.
- Pacing between stories: about 2.25s of silence before each lead-in and before the outro, then about 1.2s between the end of the title and the first line of the story. The title card stays up through that second pause. Split the voice clip in the silence after the title to set it.
- When a story is told by a woman, say so once in a few plain words before it starts ("This first one is from the wife's side."). Keep it quick and don't make a thing of it.
- Say a "/" in the post as the word "slash" ("pregnant/postpartum" is "pregnant slash postpartum"). Never swap it for "and" or "or".
- Keep age and gender tags from the post title, they are uniquely Reddit. The card shows them as posted ("34F"); the script spells them out so Kyle says them: "My wife, thirty four F, has been cheating on me, thirty four M".
- Spell out numbers, money, times and abbreviations ("two hundred dollars", "seven p.m.").
- Fix typos, split run-ons, emphasis with short words and periods ("I. Wonder. Why.").
- Drop TL;DR and "Edit:" replies.

## 3. Generate the voice

`scripts/cartesia_tts.sh <text-file> <out.wav>` (Kyle `c961b81c-a935-4c17-bfb3-ba2239de8c2f`, sonic-3.6, WAV 44.1 kHz, speed 0.8, volume 1.0, emotion angry).
- Files: `reddit_<id>_hook.wav` (first line), `reddit_<id>_narration.wav`. Old takes get `_OLD`, raw combined takes `_RAW`.
- Generate a new multi-story channel intro and new lead-in lines (rotation in step 2) for every video; never reuse ones from an earlier video. Only `channel_outro.wav` is reused.
- Run STT on each take and compare with the script; regenerate lines that are misread.
- Join pieces with `sox` (use `--ignore-length` on Cartesia files).

## 4. Long-form video in ChatCut (16:9, 30fps timeline)

Order: story 1 hook, then multi intro, then story 1. Each later story: lead-in line, title read, story. Then outro and 10s end screen.

- **Gameplay:** muted. Scan every new recording for capture freezes before editing (`scripts/qc_scan.sh`). Cut menus, loads, pauses, freezes, crash resets. Never reuse a clip across videos. Jumps in footage get a Cross Dissolve (15f, 24f for a game mode change). A freeze cut can get a static "lag*" text for about 1s.
- **Title card:** MG asset "Reddit title card (frosted)" (`8dd33cc489`), plain fade, set the title via `propertyOverrides.title`. Put a Gaussian Blur (radius 50) on the gameplay under the card with a rectangle mask and opacity keyframes so it fades with the card. Hide caption cards under the title card (`edit_captions delete_cards`, which hides).
- **Captions:** transcribe the voice track, then caption template `CaptionPop.jsx` (project workspace `caption-snap/`): Montserrat Black, white, black outline, word turns #4DA8FF with a pop, max 2 lines, low under the car (long-form) and clear of the speedometer. Read every card with `read_captions words:true` and fix ASR mistakes with `set_card_text` / `merge_cards` (example: "CamperTime" split into "campertime" + "Um"). Keep the last caption up through every break in the voice: extend each card to the start of the next one (`set_card_timing`). Adding, moving or speeding up clips can reset this, so do it last and check again after any timeline edit. Captions show full punctuation (track style `punctuationMode: all`), quotes included, matching the Cartesia script; fix any punctuation speech recognition got wrong.
- **Music:** one CC0 track looped, new for each video (never reuse a track from an earlier video), about 13 to 15 dB under the voice, light guitar lofi or groovy. Not piano-led or eerie. Skip quiet intros. Fade in 45f, out 60f.
- **Outro:** `channel_outro.wav` right after the last story, then 10s of gameplay with Gaussian Blur radius 250 (fades in) for the YouTube end screen.

## 5. Shorts (vertical 1080x1920, 30fps timeline)

1. **Split** a story into parts under 3 minutes at a cliffhanger line. Part 1 = narration from the start (it already starts with the hook/title) + 0.4s silence + "Follow for part two." Part 2 = the title line (same as part 1) + narration from the split + 0.4s silence + "Watch the full video on my channel." (reuse `cta_fullvideo_fast140.wav`). No recap. A story that fits in one Short gets the same ending.
2. **Speed up:** `ffmpeg -i in.wav -af "asetrate=44100*1.25,aresample=44100,atempo=<speed/1.25>" out.wav`. Pitch stays 1.25x. Aim for about 250 to 265 words per minute overall: 1.28x for a narration made at speed 1.0, 1.4x for one made at 0.8 to 0.9. Drop the long-form lead-in ("This one is"), and for a woman narrator add a short "This one's from the wife's side." after the title in part 1.
3. **New timeline per part** ("Short: <name> part N"). Gameplay center-crop fill: `left -1167, top 0, width 3413, height 1920`. Reuse already-clean footage ranges.
4. **Title card** scaled to 1728x972 at left -324, top 214, `glassOpacity 0.62`, ending as the spoken title ends (about 104 to 128 frames), with the frost blur mask (center 0.5/0.36458, size 0.93333x0.225, corner_radius 32, feather 1; send the full mask shape) and opacity keyframes matching the card.
5. **Captions:** CaptionPop at fontSize 96, outlineWidth 20, 13 characters per line, 2 lines, track layout left 50, top 640, width 980, height 340 (above the car). Hide cards under the title card. Full punctuation, no gaps, words checked against the script, same as long-form.
6. **Music** a lot quieter than long-form (-24 to -37 dB; video 2 uses -27.5 dB).
7. **Mascot O Algo** (section 6) only if the user asks: the finished video 1 Shorts and the video 2 Shorts have none.
8. **First frame:** check frame 0 of each Short. Move the gameplay start if it opens on a TIME/DIFF popup or with the car against the camera.
9. Preview frames, then ask before exporting.

## 6. O Algo mascot (mouth synced to the voice)

Sprites in `~/Desktop/reddit_sample/shorts/mascot/`: `algo_open.png` (mouth open, Union Jack shirt) and `algo_closed_flag.png` (same sprite with the closed mouth blended in, so only the mouth changes). Both 600x362 with alpha. Sources: open `f4f65736-..._removalai_preview.png` in the work folder, closed `thumbnail/algo_union_jack.png` (scaled 0.96, offset +40,-41 to line up the head, mouth blended with a feathered ellipse at 238,108 to 352,188).

1. `scripts/render_mascot.py <voice.wav> <timeline_frames> <voice_start_frame> <out.mov>` (run with the venv Python, from the mascot folder). It measures loudness per frame (30fps), opens the mouth when a frame is within 9 dB of the 90th percentile loudness, merges flickers shorter than 2 frames, and renders a ProRes 4444 overlay with alpha. Expect the mouth open about half the time.
2. `push_asset` the .mov into `Assets/Shorts`, then add it with `edit_item` on a new top video track (`trackId` one above the highest, `media:"video"`), full timeline length.
3. Current placement: `left -110, top 1377, width 900, height 543` (bottom-left, bigger, shoulder off the left edge).
4. Check open and closed frames with `preview_timeline` and `viewerCrop` on the mascot.
5. If the voice is regenerated, re-render the overlay, since the mouth timing comes from the audio.

## 7. QC and export (only after the user says go)

- Export with `export`: native resolution, fps 60, `sdr_h264`, into the work folder (Shorts into `shorts/`). 60fps output keeps the 60fps gameplay motion although the timeline is 30fps. Delete old exports first if the user asks.
- Run `scripts/qc_scan.sh <file>` on every export: no freeze, black or silence lines; loudness around -20 LUFS.
- QC previews for the user can go to Vimeo (480p, 24fps); delete local previews after.

## 8. After each video

- Update `LATEST_CONTEXT.md` (tag new lines `[management]`, keep it short, bump its date).
- If any step here changed, edit this skill and change **Last changed** at the top.
