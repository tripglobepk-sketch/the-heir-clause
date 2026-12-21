# Production log — THE HEIR CLAUSE, Episode 1

## Status

- Episode: 1
- Title: "The Bride He Bought"
- Current stage: all five clips downloaded; stitching and final verification
- The user directed 720p for the remaining clips after Clips 01–02 were already generated/accepted at 480p.
- VidoGrid account: main
- Free quota at start: 20/20
- Quota after Clip 01 accepted: 19/20
- Accepted free generations so far: 5 (Clips 01, 02 at 480p; Clips 03, 04, 05 at 720p)
- Actual free quota remaining: 15/20
- Paid credits used: 0

## Reference images

| Tag | Character | Source | Production card | Status |
|---|---|---|---|---|
| @image1 | Evelyn Hart | assets/raw/evie_screen.jpg | assets/characters/evie.jpg | ready — 720×1280 |
| @image2 | Adrian Cross | assets/raw/adrian_screen.jpg | assets/characters/adrian.jpg | ready — 720×1280 |
| @image3 | Eleanor Cross | assets/raw/eleanor_screen.jpg | assets/characters/eleanor.jpg | ready — 720×1280 |

## Clip generation

| Clip | Scene | VidoGrid UUID | Account | Status | File | Duration | Audio | Notes |
|---|---|---|---|---|---|---|---|---|
| 01 | The Slap | e142bc5c-fcf0-11f1-805a-3a7bfa7db669 | main | COMPLETED | clips/clip_01.mp4 | 15.04s | AAC stereo | H.264 480×848 24fps; 3.5 MB; free quota used 1 |
| 02 | The Heir Clause | 1c69ceaa-fcf2-11f1-bfc9-0a123f936f14 | main | COMPLETED | clips/clip_02.mp4 | 15.04s | AAC stereo | H.264 480×848 24fps; 3.5 MB; free quota used 2 |
| 03 | The Lie | 9c066880-fcf2-11f1-8b2e-2a0e70edf1c0 | main | COMPLETED | clips/clip_03.mp4 | 15.04s | AAC stereo | H.264 720×1280 24fps; 5.6 MB; free quota used 3 |
| 04 | The Inheritance | a773722a-fcf3-11f1-a449-12820a5b680e | main | COMPLETED | clips/clip_04.mp4 | 15.04s target | AAC stereo | H.264 720×1280 24fps; 6.5 MB; free quota used 4 |
| 05 | The Reveal | c5e8c61a-fcf3-11f1-a82d-a629454c4e72 | main | COMPLETED | clips/clip_05.mp4 | 15.04s target | AAC stereo | H.264 720×1280 24fps; 5.8 MB; free quota used 5 |

## Stitch and verification

- Workflow: `.github/workflows/stitch.yml`
- Final file: `final/episode_01.mp4`
- Verified duration: **75.249333 seconds**
- Verified size: **23,140,220 bytes**
- Verified streams: **H.264 High video + AAC LC stereo 48kHz audio**
- Verified resolution: **720×1280, 30fps**
- Subtitle burn-in: **yes — DejaVu Sans, bottom safe area**
- Clip order: **01 → 02 → 03 → 04 → 05**
- Character continuity: **checked across the final verification frames**
- Audio continuity: **checked with Whisper transcripts for all five clips**
- Caption check: **checked in `assets/qa/final_*.jpg`**
- Final artifact: **`final-video` (artifact ID 17407013078)**
- Final status: **DELIVERED**
- Episode 1 complete. Production stops here until Episode 2 is requested.
