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
