# AI CINEMATIC DRAMA STUDIO

A repeatable production pipeline for premium vertical micro-dramas.

## Production target

- **Series:** THE HEIR CLAUSE
- **Episode 1:** "The Bride He Bought"
- **Format:** 5 × 15-second clips, vertical 9:16, 480p generation, Audio On
- **Runtime:** approximately 75 seconds
- **Generator:** VidoGrid — Grok Imagine Video 1.5 FREE
- **Stitch:** GitHub Actions + FFmpeg
- **Delivery:** `final/episode_01.mp4` and downloadable Actions artifact

## Folder map

- `STORY_BIBLE.md` — season arc, episode outline, rules of the world
- `CHARACTER_BIBLE.md` — locked character identities and visual continuity
- `STORYBOARD.md` — exact 15-second beats, prompts, generation records
- `prompts/` — one plain-text VidoGrid prompt per clip
- `assets/raw/` — original Gemini reference captures used to make character cards
- `assets/characters/` — cropped, production-ready character references
- `assets/locations/` — location references, when used
- `clips/` — downloaded VidoGrid clips in story order
- `subtitles/` — timed, dialogue-accurate caption file
- `audio/` — reserved for isolated audio, score or voice stems
- `final/` — finished episode for delivery
- `production_log.md` — account, UUID, status and verification notes

## Creative rules

1. Every clip opens on a visual or emotional hook within the first two seconds.
2. Every 15-second clip has three beats: 0–5s action/dialogue, 5–10s development, 10–15s turn or cliffhanger.
3. Dialogue is short, natural English and is always spoken by an on-screen character, except where deliberately marked as a phone voice.
4. No narration explains the plot. The audience learns through confrontation, reaction and revelation.
5. Character references are uploaded to VidoGrid in the same order every time: `@image1` Evelyn, `@image2` Adrian, `@image3` Eleanor.
6. Wardrobe, hair, lighting and location continuity are locked across the episode.
7. Free generation only. Never spend paid credits without explicit permission.
8. A clip is not marked complete until History says `COMPLETED`, the file is downloaded, and the file checks pass.
9. The episode is not delivered until the stitched MP4 has been verified for duration, streams, resolution, audio and scene order.

## Season 1 — THE HEIR CLAUSE

**Logline:** A disgraced heiress agrees to a one-year contract marriage with the billionaire who controls her family’s estate, only to discover that the heir clause was never about a child — it was about protecting her from his own family.

### Episode 1 — "The Bride He Bought"

Evelyn Hart publicly confronts Adrian Cross, the billionaire who bought her father’s debt. He offers to return her mother’s home if she signs a one-year marriage contract. The contract contains an heir clause. Eleanor Cross introduces a surrogate on the wedding night and claims Evelyn cannot bear a child. Evelyn leaves, but Adrian reveals that her father hid a controlling stake in Cross Global in her name. At the family gala, Evelyn announces that she owns fifty-one percent of the company, reveals that she is pregnant, and receives a phone call from a man she believed was dead — her father.

**Episode 1 cliffhanger:** Evelyn’s father is alive and has called her.

### Future episodes (season spine)

- **Episode 2 — "The Father Returns":** Evelyn must decide whether to trust the man who abandoned her while Eleanor tries to have the trust declared invalid.
- **Episode 3 — "The Surrogate’s Secret":** The surrogate is not a stranger; she is connected to Adrian’s uncle and has her own claim on the Cross name.
- **Episode 4 — "The Boardroom Betrayal":** A hostile board vote forces Evelyn and Adrian into a public war that exposes the one secret they have kept from each other.
- **Episode 5 — "The Vow":** The contract marriage becomes a real marriage, but only if Evelyn can save Adrian from the family that made him.

## Repeatable studio workflow

1. Lock the season concept and episode logline.
2. Write the character bible and generate locked reference images.
3. Write the five-scene, 15-second storyboard.
4. Prepare exact prompts and confirm all `@image` tags.
5. Check the VidoGrid account, free quota and zero-credit cost.
6. Generate one clip at a time; wait for History to confirm completion; download immediately.
7. Record UUID, account, file, duration and checks in `STORYBOARD.md`.
8. Extract last frames for continuity if the same account and model remain in use.
9. Push clips; let GitHub Actions stitch, caption and verify the episode.
10. Watch the final file end to end; only then mark the episode delivered.

## Quality bar

The episode must look like a premium streaming drama, not a slideshow or a collection of unrelated AI shots. The audience should feel romantic chemistry, family tension, suspicion and the thrill of a reversal. Every cut must move the story forward.
