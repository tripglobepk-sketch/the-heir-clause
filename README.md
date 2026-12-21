# THE HEIR CLAUSE — AI Cinematic Drama Studio

A production workspace for a repeatable vertical short-drama studio. The first production is **THE HEIR CLAUSE, Episode 1 — “The Bride He Bought”**.

## What is in this repository

- `STORY_BIBLE.md` — season and episode plan
- `CHARACTER_BIBLE.md` — locked character identities and continuity rules
- `STORYBOARD.md` — five-scene storyboard and generation record
- `prompts/` — exact VidoGrid prompts for each 15-second clip
- `assets/raw/` — original Gemini reference captures
- `assets/characters/` — cropped character references for VidoGrid `@image1`–`@image3`
- `clips/` — downloaded VidoGrid clips, named in story order
- `subtitles/` — caption file for the finished episode
- `audio/` — reserved for audio stems
- `final/` — finished episode
- `.github/workflows/prepare-refs.yml` — crops the Gemini captures into production character cards
- `.github/workflows/stitch.yml` — stitches, captions and verifies the episode

## Production settings

- VidoGrid provider: **Grok**
- Model: **Grok Imagine Video 1.5 FREE**
- Orientation: **9:16 Portrait**
- Resolution: **480p for Clips 01–02; 720p for Clips 03–05**
- Duration: **15s**
- Audio: **On**
- Cost: **0 credits**

## Free-quota record

- Account: `main`
- Daily allowance: 20 free videos
- Episode use: 5 accepted generations
- Paid credits: **0**

## Delivery

**Delivered:** [Episode 1 — The Bride He Bought](final/episode_01.mp4)

- Runtime: **75.25 seconds**
- Format: **720×1280, 30fps, H.264 High + AAC stereo 48kHz**
- Size: **23.14 MB**
- Captions: burned in, DejaVu Sans, bottom safe area
- Actions artifact: **`final-video`** on [run 50728105525](https://github.com/tripglobepk-sketch/the-heir-clause/actions/runs/50728105525)
- Verification frames: `assets/qa/final_*.jpg`
- Audio verification: `assets/qa/transcripts/`

A clip is only counted when VidoGrid History shows `COMPLETED` and the downloaded file exists in `clips/` in the correct order. The episode is only counted when the stitched file has been checked for duration, streams, resolution, audio, captions and scene order.
