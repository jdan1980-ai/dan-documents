# MASAMUNE — The Moon of a Clear Heart (2H)

- **Status (2026-12-12):** frame chosen (rider on the castle wall path toward a giant crescent moon, six kagaribi fires on the right; top-right variant of the second generation), Flow clip approved, user built the 2-hour video in CapCut, album delivered. Overlay done; thumbnail, SEO, Short: to do.
- **Concept:** Date Masamune, the "One-Eyed Dragon of Ōshū". His helmet carried a golden crescent; his death poem begins 曇りなき 心の月を ("the clear moon of the heart"). A lone rider in black armour with the golden crescent crest rides along the top of a castle wall toward a huge crescent moon, the two crescents on one line. Dragon / fusuma version rejected by the user (dragon used recently, fusuma panels drift in animation).
- **Facts checked (Wikipedia EN/JA):** smallpox cost him the right eye as a child; black armour and gold crescent helmet; Odawara 1590 (hair tied with mizuhiki, ready to die); 1613 embassy to Rome. White death robes at Odawara and the golden cross are NOT confirmed — do not use.

## §1 — Frame and animation
- 16:9 NanoBanana prompt B (rider, six fires, crescent crest) — see chat of 2026-12-09/12. Weak point: the helmet crest came out as thin horns, not the broad flat blade of the Sendai statue.
- Flow clip `Rider_on_horse_walking_path_5da80af8_1080p.mp4` (7.8 s, 1080p). Loop: frames 0→183 (frame 183 ≈ frame 0), seam = 24-frame optical-flow morph (OpenCV DIS, both frames warped toward each other) instead of a plain crossfade, which doubled the fire stands and swords. Unit 6.67 s. Horse is ~30% slower in the first 0.5 s of the Flow clip; the 1-s morph hides it. User: "nothing noticeable".

## §2 — Album (bank masamune 7 + ryu 2)
masamune 1635790/1635793/1635797 were rejected in the bank check; ryu's 5 good tracks are split between MASAMUNE, KOI and YOROI (plan below). Keys by chroma: all D minor except 1635794 (B♭ major). Each track gain-matched to −15.5 LUFS, then `sevenlights/tools/make_long_track.py --fade 3 --hours 2`, limiter −1 dBFS, MP3 320 in 4 × 30:00.

Order (same-request pairs 788/789, 794/795, 782/783 never adjacent, incl. the loop):

| # | Track | Starts in cycle |
|---|---|---|
| 1 | masamune 1635788 | 0:00 |
| 2 | masamune 1635791 | 2:57 |
| 3 | ryu 1635782 | 5:42 |
| 4 | masamune 1635789 | 8:42 |
| 5 | masamune 1635794 (B♭ maj) | 11:46 |
| 6 | masamune 1635796 | 14:22 |
| 7 | ryu 1635783 | 17:33 |
| 8 | masamune 1635795 | 20:34 |
| 9 | masamune 1635792 | 23:06 |

Cycle 25:53.1 × 4.6 = exactly 2:00:00. −15.7 LUFS, LRA 6.6, peak −1.0 dBFS. Files `MASAMUNE_2h_part1..4.mp3`. Content ID: the bank passed as a whole (2026-11-29).

## §6a — Overlay
**歩歩是道場** · *Hoho kore dōjō* · "Every step is the path of practice" (Zen phrase). `assets/masamune-hoho-kore-dojo-overlay.png`, 1920×1080, upper-left over the dark sky (`--kanji-size 96 --pitch 112 --dy -600 --scrim 140`), checked on frame 0 of the loop: clear of the moon. First tried lower-left: it sat on the lit stones. CapCut 0:03 → 0:14, fade 2/2. Not used before on the channel (grep).
**RU:** «Каждый шаг — место практики».

## Ryu split (agreed 2026-12-09)
- MASAMUNE: ryu 1635782, 1635783 (used above)
- KOI: ryu 1635780, 1635779
- YOROI: ryu 1635778 + yuki 1635769
