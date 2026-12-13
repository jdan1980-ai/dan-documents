# MASAMUNE — The Moon of a Clear Heart (2H)

- **Status (2026-12-12):** frame chosen (rider on the castle wall path toward a giant crescent moon, six kagaribi fires on the right; top-right variant of the second generation), Flow clip approved, user built the 2-hour video in CapCut, album delivered. Overlay, thumbnail, SEO, Short (video + copy) done.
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

## §5 — Thumbnail
`assets/masamune-compose-thumb-v2.py` → `assets/masamune-2h-thumb-v2.jpg` from frame 0 of the loop (`assets/masamune-2h-source.jpg`), cropped (60,24)-(1820,1014): a slight zoom that keeps the whole horse and the moon (the first crop, (330,10)-(1770,820), cut the horse in half — rejected by the user). v2 layout: white brush 政宗, tracked MASAMUNE, rule with circle, SAMURAI MEDITATION MUSIC. Needs `stillwave/assets/fonts/YujiBoku-Regular.ttf` (on the main StillWave branch).

## §7 — Title
```
Samurai Meditation Music for Deep Focus — MASAMUNE | The One-Eyed Dragon (2 Hours)
```

## §8 — Description
```
Date Masamune (伊達政宗), the One-Eyed Dragon of Ōshū. As a child he lost the sight of his right eye to smallpox; as a lord he rode in black armour under a golden crescent moon. His last poem begins with "the clear moon of the heart". Here he rides alone along the top of a castle wall at night, past six quiet fires, toward a great crescent moon.

Two hours of samurai meditation music for a long, calm night. A low shakuhachi flute, warm koto plucked one note at a time, a deep dark drone like slow breathing, and long silences between the phrases. No drums, no beats, nothing that rises or builds. One quiet level from the first minute to the last.

Use it for:
- deep focus, study and long work sessions
- reading and quiet evening work
- calm, clear thinking before a decision
- falling asleep with a quiet, steady mind

0:00 Riding Toward the Moon
2:57 Six Fires on the Wall
5:42 The Crescent on His Helmet
8:42 Black Armor, Quiet Heart
11:46 Night Over the Castle
14:22 The One-Eyed Dragon Rests
17:33 Hoofbeats on Frosted Stone
20:34 A Clear Moon in the Heart
23:06 Every Step Is the Path
(the cycle repeats until 2:00:00)

More from StillWave Zen:
UMA — Samurai Meditation Music, the Black Horse in the Mist: https://youtu.be/lP3zSErfCuw
KITSUNE — Samurai Meditation Music, Walking With the Fox: https://youtu.be/esV2qbkdG1c
MICHI — Samurai Meditation Music for the Long Path: https://youtu.be/09s6xEuu3dQ
MUSHIN — Japanese Zen Music for Deep Focus: https://youtu.be/CamT9sohYQM

歩歩是道場 — hoho kore dōjō: every step is the path of practice.

New Japanese Zen music every week. Subscribe if you want it in your feed.

#samuraimusic #masamune #samuraimeditation #zenmusic #focusmusic
```

## §9 — Tags (23 tags, 407 chars)
```
stillwave, masamune, date masamune, one eyed dragon, dokuganryu, samurai music, samurai meditation music, samurai relaxing music, japanese zen music, zen music, meditation music, focus music, deep focus music, sleep music, study music, relaxing music, shakuhachi flute music, koto music, japanese meditation music, samurai on horseback, crescent moon, night ambience, samurai riding toward the moon at night
```

## §11 — Pinned comment
```
🌙 政宗 MASAMUNE — the One-Eyed Dragon rode under a golden crescent moon. 歩歩是道場: every step is the path of practice. 🍃 What is your path tonight? Subscribe for more Japanese zen focus sessions every week 🌿
```

**Upload settings:** Not for kids · Playlists "Japanese Zen Music" + "Samurai Meditation Music — Japanese Zen for Focus & Sleep" · Scheduled, after UMA (17.12) · end screen → MUSHIN. The UMA link in the description works only once UMA is public.

## Short
Built: `assets/masamune-short-motion.py` on the user's 9:16 still (`assets/masamune-916-source.jpg`, 1116×2000 — the chat-compressed copy; re-render from the 2K original if it arrives as a file). Code animation: each fire flickers on its own rhythm with a breathing light pool, sparks rise from the near fire, stars twinkle, the moon glows softly, slow 4.5% push-in; the rider does not move. Cover at 0–2.5 s in the fixed layout (政宗 270 px top y 560, MASAMUNE 88 px, THE ONE-EYED DRAGON 36 px, scrim); legend lines in a left column over the dark valley (safe zone x 70–460, y ≈ 700–1400), 独眼竜 vertical. Music: masamune 1635790 (rejected from the album) from 0:40, −13 LUFS. Cover JPG `assets/masamune-short-cover.jpg` (= frame 1). A first try painted out the moon's faint dark disc and left a visible box around the moon — dropped. Render ~9 min. Publish the day after the long-form; Related video = MASAMUNE.

**Legend Short script (approved 2026-12-12, 30 s).** Rules (user): the kanji appears READY, never written stroke by stroke; Shorts stay at ~30 s, never shorter — the saved time goes into soft transitions: every text fades in ≈1 s, holds, fades out ≈1 s before the next.

| Time | On screen | Transitions |
|---|---|---|
| 0–2.5 s | Cover: 政宗 / MASAMUNE | fades out 1 s |
| 2.5–7.5 s | As a boy, smallpox took his right eye. | in 1 s, out 1 s |
| 7.5–13.5 s | Legend says he had the eye cut out — so no enemy could ever seize it. | in 1 s, out 1 s (longest line) |
| 13.5–18.5 s | 独眼竜 appears whole + "Dokuganryū — the One-Eyed Dragon" | kanji in 1.2 s, gloss 0.5 s later |
| 18.5–24 s | He ruled the north in black armour, under a golden moon. | in 1 s, out 1 s |
| 24–30 s | Yet he asked every portrait to show him with two eyes. | fades out by the end; the rider and moon stay |

Fact status: smallpox / right eye — confirmed (EN+JA Wikipedia). Cutting out the eye — told as a legend ("various theories" on EN Wikipedia). Two-eyed portrait by his will — EN Wikipedia, read only via a summary; re-check before publishing. Hook vs. TOMOE (11 views): MUSASHI (467) had a strong hook; this one is "cut out his own eye".

## Short copy
Title:
```
Legend Says He Cut Out His Own Eye — The One-Eyed Dragon
```
Description:
```
Date Masamune (伊達政宗). Smallpox took the sight of his right eye when he was a child. Legend says he had the eye cut out so that no enemy could ever seize it. He grew up to rule the north of Japan in black armour under a golden crescent moon, remembered as Dokuganryū, the One-Eyed Dragon.

Full 2-hour samurai meditation music on the channel: [MASAMUNE link]

#shorts #masamune #samurai #samuraimusic #zenmusic
```
Tags:
```
masamune, date masamune, one eyed dragon, samurai, samurai history, samurai legend, samurai music, samurai meditation music, japanese zen music, crescent moon, shorts
```
Pinned:
```
🌙 政宗 — the One-Eyed Dragon. Full 2 hours of MASAMUNE here: [MASAMUNE link] 🌿
```
**Upload settings:** Related video → MASAMUNE long-form · Playlist "StillWave Shorts" · Not for kids.
