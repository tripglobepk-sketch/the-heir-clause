# Production log — THE HEIR CLAUSE, Episode 1

## Status

- Episode: 1
- Title: "The Bride He Bought"
- Current stage: production — Clip 01 completed; Clip 02 queued; Clips 03–05 to generate
- The user directed 720p for the remaining clips after Clips 01–02 were already generated/accepted at 480p.
- VidoGrid account: main
- Free quota at start: 20/20
- Quota after Clip 01 accepted: 19/20
- Accepted free generations so far: 3 (Clips 01, 02, 03)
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
| 04 | The Inheritance | — | main | 503 retry | clips/clip_04.mp4 | — | — | 720p requested; no accepted generation yet |
| 05 | The Reveal | — | main | 503 retry | clips/clip_05.mp4 | — | — | 720p requested; no accepted generation yet |

## Stitch and verification

- Workflow: `.github/workflows/stitch.yml`
- Final file: `final/episode_01.mp4`
- Expected duration: about 75 seconds
- Expected streams: H.264 video + AAC audio
- Expected resolution: 720×1280, 30fps
- Subtitle burn-in: yes
- Verification: pending
