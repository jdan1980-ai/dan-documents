# SARU 猿 — the samurai and the snow monkeys (2 Hours)

## Meta
- **Status (2026-12-21):** still chosen (`assets/saru-2h-source.jpg`), loop unit built (`assets/saru-loop-unit-v2.mp4`, 4.83 s, 116 frames). Album, SEO, thumbnail, overlay, Short — to do.
- **Concept:** winter hot spring in the snowy mountains; three Japanese macaques bathe (one with snow on its head, a mother with a baby, one with its hands on the rock at the samurai's feet); the samurai sits still on a snowy rock, back to the camera, face hidden by the kasa. Chosen over JOYA / OOKAMI / HATSUHI: continues the samurai + animal series, works all winter, steam = easy loop. The summer "crickets / fireflies" clip was shelved until May–June (season mismatch).

## Loop (two Flow clips from the same still → one composite)
- Clip 1 `…07427813`: monkeys calm, but the samurai's breath came out as a thick sideways jet ("looks like he is smoking") at 0–4 s and 7.5–8 s.
- Clip 2 `…a73dcdc9` (prompt without breath): breath only in the first ~1.2 s, but monkeys active — the left one turns its head frontal → profile at ~4 s; a crossfade loop doubled the monkeys (user saw it).
- Both clips have a Flow segment pop at frame 127→128 (whole-frame texture/brightness jump, 3× a normal step) — the "small twitching" the user saw. Removed with a 12-frame dissolve splice.
- Composite (`assets/saru-tools/saru_composite.py`): lower-left polygon (monkeys + water, feathered 28 px) from clip 1 frames 5…, everything else (samurai, trees, sky) from clip 2 frames 32…; loop L=116, crossfade 30 frames. QA: every region's seam step within its own normal p95, no step above 1.2× p95, brightness drift ≤0.3; no doubled monkeys at the seam.
- Lesson: for a static loop with animals, the video prompt must make the animals doze (eyes closed, same pose all clip) — otherwise any crossfade doubles them.

---

# SARU — story cycle + album (2026-12-21)

## Video: six-shot story cycle (code-animated, no video model)
The Flow loops kept jittering (texture re-render), so SARU switched to six stills joined into a story, each animated in code
(steam over the water, snow, slow 3.5 % push-in), 30 s per shot, 2-s dissolves, cycle 3:00, file starts/ends on a clean shot 1.
Stills `assets/saru-cycle-1..6-*.jpg` (1 arrive, 2 meet, 3 rest, 4 mother, 5 over the shoulder, 6 leave), script `assets/saru-cycle.py`.
Shots 4 and 6: monkeys' eyes opened by edit (user wanted open eyes); 2 and 5 kept as sent.
QA: normal step 0.60, dissolve steps ≤2.86, file end→start 0.95.

## Album (bank yoroi 8 — KOI went to INU, RYŪ to INU/MASAMUNE)
All D minor. Request pairs (20/21, 24/25, 26/27, 28/29) never touch, wrap included. Each track gain-matched to −15.5 LUFS →
`make_long_track.py --fade 3 --hours 2` → alimiter −1 dBFS → MP3 320, 4 × 30:00. Cycle 22:07 × ~5.4 = exactly 2:00:00.
−15.7 LUFS, LRA 6.2. Files `SARU_2h_part1..4.mp3`. Content ID: the bank passed as a whole (2026-11-29).
Note: cycle is shorter than the ~30-min target — the bank has no more unused good tracks.

| Start | Track | Name |
|---|---|---|
| 0:00 | yoroi 1635820 | Steam Over the Mountain Spring |
| 3:12 | yoroi 1635824 | A Traveller on the Cedar Path |
| 5:54 | yoroi 1635826 | Red Faces in the Warm Water |
| 8:48 | yoroi 1635828 | The Mother Holds Her Child |
| 11:12 | yoroi 1635821 | Snow Falling Into Steam |
| 14:13 | yoroi 1635825 | Sitting Still on the Cold Stone |
| 16:54 | yoroi 1635827 | Eyes That Watch Without Fear |
| 19:37 | yoroi 1635829 | Footprints Back Into the Forest |
