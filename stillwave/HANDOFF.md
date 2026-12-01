# StillWave — handoff between chats

**Read this first in any new or parallel chat about StillWave.** Updated at the end of each working session. Full rules: `stillwave/CLAUDE.md`. One file per video: `stillwave/scripts/<slug>.md`.

## How a video is made now (samurai series, from 2026-11)

1. **Theme** from VidIQ data. Main keyword `samurai music` (~80K/month, low competition), also `samurai meditation music`, `empty mind`. What wins: one huge icon + a small samurai (tiger / dragon / wolf painted on fusuma, giant moon, katana).
2. **Frame**: NanoBanana prompt (photoreal, "a frame from a Kurosawa film", samurai back to camera, exactly two sheathed swords, no text). Crop black bars, exact 16:9, 4K.
3. **Animation**: Flow (camera locked, first frame = last frame, wind/mist stated for the whole clip, never name what must not appear) **or** a local script with no Flow credits (`stillwave/assets/okami-animate.py`: candle flicker, light, glowing eyes, mist/ink drift, breathing; seamless 12 s loop, native 4K).
4. **Music**: Musicful API, one prompt under 1000 characters (quiet, no percussion, nothing that builds). 4 requests = 8 tracks = 24 units, run in a helper cloud session in the "dan-documents" environment; tracks arrive on a git branch `claude/<album>-musicful`.
5. **Copyright check**: one video of all 8 tracks → user uploads Unlisted → YouTube check.
6. **Album**: pick 6 of 8 (one key, even loudness, tracks from the same request never adjacent, incl. across the loop), `sevenlights/tools/make_long_track.py`, loop to exactly 2:00:00, deliver **MP3 320 kbps in four 30-min parts** (~72 MB each). On 2026-11-21 CapCut, in the heavy 4K project, kept cutting the WAV parts it imported last (30-min and 15-min WAV alike: the files were intact, CapCut read them short); the MP3 parts imported in full, and the 15-min WAV parts also imported in full when added ONE AT A TIME (wait for "Готово!" before the next). So: MP3 by default; WAV only one by one. YouTube re-encodes the audio anyway. **Sound on trial**: "universal" master for headphones + TV (high-pass 40 Hz, −2 dB at 250 Hz, +2.5 dB shelf from 3.5 kHz, −14 LUFS) — see `stillwave/scripts/okami-2h.md` §2b.
7. **Overlay**: Japanese phrase (kanji + romaji + gloss), transparent PNG via `skills/stillwave-album/scripts/make_overlay.py`, CapCut 0:03–0:14.
8. **Thumbnail v2**: big white brush kanji on the left, tracked name, thin rule with a circle, "SAMURAI MEDITATION MUSIC" (`stillwave/assets/<slug>-compose-thumb-v2.py`).
9. **SEO**: title with Music in the first half and no hashtags; description with poetic tracklist + "(the cycle repeats until 2:00:00)" + links to other series videos; ~24 tags under 500 chars; pinned comment with a question.
10. **Upload**: user assembles in CapCut, schedules, Not for kids, playlists "Japanese Zen Music" + "Samurai Meditation Music — Japanese Zen for Focus & Sleep".
11. **Shorts**: one per published long-form, 24 s vertical (`stillwave/assets/samurai-short-build.py`), published the day after the long-form, Related video = the long-form. Copy in `stillwave/scripts/samurai-shorts-2026-11.md`.
12. **NEW (2026-11-19) — motion-graphics Shorts, version B**: everything animated in code, no Flow — eyes already glowing at frame 1, kinetic words, the kanji written stroke by stroke with a brush (KanjiVG order), ink-bleed transitions, gold dust, the video's own loop underneath. Full method: **`stillwave/motion-shorts.md`**. Script: `stillwave/assets/okami-short-motion.py` (tuned for ŌKAMI; adapt per slug). **Decision 2026-11-19 (user): no A/B — version B is the standard for every Short from now on.** `samurai-short-build.py` (version A) is retired. The user is also considering animating the hero picture in code instead of Flow for the long-form videos when it looks good enough (ŌKAMI is the first one).

## Current state (2026-11-19)

| Video | Status | Link |
|---|---|---|
| MUSHIN | published (the engine, ~54% of channel views) | https://youtu.be/CamT9sohYQM |
| BUSHIDO | published | https://youtu.be/pxjc2GIyvBY |
| DOJO | published (sounded muddy on the user's TV → TV master trial) | https://youtu.be/sV1xoJKKIw0 |
| RONIN | published | https://youtu.be/GNe88uwbsFg |
| Miyamoto Musashi | published | https://youtu.be/mJ3RMn3J4B8 |
| MUSHIN II | scheduled 2026-11-20 16:00 | https://youtu.be/aleEGL01VO4 |
| KATANA | scheduled 2026-11-22 16:00 | https://youtu.be/_fDIyyxtpWQ |
| ŌKAMI | scheduled 2026-11-24 (old candle loop, overlay, thumbnail, SEO); Short uploaded from the old frame | https://youtu.be/ujYOkplvF-k |
| SHOGUN | scheduled 2026-11-26 (tiger + masked shogun, 4K code loop, Short B ready) | https://youtu.be/zH_eo09q7EA |
| TAKA | uploaded: 4K loop, 10-track album (Content ID clean, MP3 parts), overlay 能ある鷹は爪を隠す, thumbnail, SEO, Short B | https://youtu.be/WxqidZzyv4M |
| YUKI | scheduled 2026-12-04 | https://youtu.be/kLP3c5VMEb0 |
| MICHI | scheduled 2026-12-07 | https://youtu.be/09s6xEuu3dQ |
| KUMA | ready, to upload after MICHI (description links to MICHI) | — |
| UMA | album, overlay, SEO ready (`scripts/uma-2h.md`); Short clip pending | — |

Shorts ready: BUSHIDO, DOJO, RONIN, MUSHIN II, KATANA (plan: 2 a day, 5–6 h apart, never before their long-form). ŌKAMI Short: uploaded; its description now has the long-form link.

Musicful balance: 70 units (~2 more albums). Next album: decide after the 2026-11-29 review (CTR of the thumbnails, end-screen clicks from MUSHIN, subscribers from Shorts). Candidates: another animal on fusuma (crane, bear, koi); SHOGUN has almost no search demand.

## Agreed for the next videos (2026-11-19)
- Every hero prompt comes as a pair: 16:9 for the long-form + 9:16 for the Shorts (generated with the approved 16:9 as reference, at the highest resolution NanoBanana offers). Shorts are then built from the native vertical frame, not from a crop of the 16:9 one.
- Frame the 16:9 so nothing has to be cropped later (e.g. start at the top edge of the painted doors), so all the pixels go into the 4K render.
- ŌKAMI: no 9:16 frame this time (user is saving credits); its Shorts use crops of the 16:9 loop.

- **Lesson (2026-11-19, ŌKAMI v2 frame):** smoke cannot be animated well in code. Separating the incense smoke from the painting left the wall behind it moving with the smoke, and the user rejected the result; ŌKAMI uses the old candle-stand loop (`okami-animate.py`). For frames meant for code animation, choose elements that work: flames/candles, light on gold, glowing eyes, ink clouds with frozen rails, breathing, gold dust, water ripples. Smoke, steam and anything that must move over a detailed background → Flow, or leave it out of the frame.

- **Shorts cover (user, 2026-11-20):** cover = scene with the samurai + big kanji + name in Latin letters, shown in the first ~2 s (frame 1 = cover), then into the hook — never a bare kanji on dark (ŌKAMI B). See `stillwave/motion-shorts.md` "Cover rule". For a Short that is already built, give only the cover JPG (the user puts it at the start in CapCut) — do not re-render the video. Save credits.

- **Costs (user, 2026-11-20):** NanoBanana frames are free for the user — only video generation (Flow) costs credits. Regenerate frames as many times as needed until the frame is ideal for code animation; never compromise a frame to save on images.

- **Shorts results (2026-11-21):** MUSASHI Short (version B, cover beat 武蔵 + moon hook, Flow clip) reached ~380 views — the best Short so far (BUSHIDO version A ~302 in a day). Early signal for version B + cover rule + a recognizable historical figure.

- **Working rule (user, 2026-11-22): be skeptical of everything we make.** The user wants a 100% result, not reassurance. Lead with problems and risks, say plainly when something is weak or unproven, never call a result good on one data point, and do not soften a critique to please. Praise only what the numbers support.

- **SHISHI → TAKA (2026-11-22):** the lion (karajishi) was dropped after review; its Musicful batch (`claude/shishi-musicful`, ids 1631203–1631210) is used for TAKA. Musicful balance: 22 units (not enough for an 8-track album: needs 24; a 10-track album needs 30). Seven Lights is paused (its content kept matching), so the whole Musicful balance goes to StillWave: 300 units = 10 albums of 10 tracks.

- **Music style is locked (user, 2026-11-25):** keep the proven Musicful sound of DOJO / BUSHIDO / KATANA / SHOGUN (shakuhachi + koto + warm drone, no percussion, one quiet level). Viewers are leaving positive comments on the music. New prompts change only the scene sentence and mood, never the instruments. Every new track is still checked (key, loudness, no swells) and goes through Content ID. Music bank of 10 future themes: `stillwave/scripts/music-bank/`, branch `claude/music-bank-2026-11`.

- **Order of work for animation (user, 2026-11-25):** first the user sends the final chosen image (file), THEN I write the Flow/animation prompt for that exact image — never in advance. Prompts written before the image is chosen do not match what the model drew and lead to paid re-generations.
- **Prompt edits = always the full prompt (user, 2026-12-01):** never send a fix as a line "add this to the end" — always send the complete, ready-to-paste prompt with the fix already merged in. The user does not assemble prompts by hand.

- **Album loop length (user, 2026-11-25):** aim for a ~30-minute loop per 2-hour video (≈4 repeats), so it does not get boring. With the music bank that means 9–10 good tracks per album; a theme with fewer good tracks borrows from another bank theme (same sound).

- **Questions get a direct answer (user, 2026-11-26):** when the user asks a question ("did you check X?"), answer it directly first (yes / no) and do not start checks, renders or other work on your own. Offer the check in one line and wait for the go-ahead.

- **Music bank Content ID: clean (2026-11-29).** YUKI, MICHI and KUMA albums are final. The three check videos stay unlisted/private (or are deleted) so their music is not public twice.

- **No recycled Shorts (user, 2026-12-01):** do not make second Shorts from existing loops or old frames — every Short gets new frames/content. Free Short days in December are filled with "Samurai Legends" (4 new stills each, facts checked on Wikipedia): Yasuke 3.12, 47 Ronin 4.12, Date Masamune 6.12, Hattori Hanzō 7.12, Uesugi Kenshin 9.12, Honda Tadakatsu 10.12, Sanada Yukimura 12.12, Hōjō Masako 13.12. Pilot: TOMOE (1.12); check its numbers on 8.12.

## Open decisions
- TV master: if the user approves ŌKAMI's on headphones, it becomes the standard for every album.
- DOJO: keep, or re-upload with the TV master.
