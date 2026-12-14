# TSURU (red-crowned crane) — sunrise on the snow marsh (2H) — draft

- **Status (2026-12-14):** hero still chosen (`assets/tsuru-2h-source.jpg`, 2000×1125, third round): samurai walks straight toward the camera along a straight trodden path at sunrise, backlit; a pair of red-crowned cranes dancing in the middle distance on the right; steaming river on the left. Music: bank tsuru (10 tracks, all passed the technical check; Content ID clean 2026-11-29).
- **Measured:** samurai centre x 1002 (frame centre 1000), height 41% (y 411–872), 253 px of path below the feet; two hilts at the left hip confirmed on a zoom; brightness 138.
- **Review rounds:** round 1 (grey day) too close to INU, cranes tiny, horizon through the chest, front-lit against the sun, footprints curving right. Round 2 (sunrise, dancing cranes) fixed the look but footprints still curved and the figure filled 2/3 of the frame. Round 3: a straight trodden path instead of footprints + "wide shot, figure ¼ of the height" → passes.
- **Plan (user approved 2026-12-14):** animation B — the samurai walks toward the camera, the cranes may dance; if the cranes jump at the seam, freeze them with the static ground plate (INU fallback A). Second thumbnail for A/B: cranes large in front, samurai a small silhouette against the sun. Short: the legend Tsuru no ongaeshi, 9:16 still with a crane in the snow before an old house with warm window light.

## §4 — Video prompt (Omni Flash or Flow, start frame only)
```
Animate this exact image. The samurai walks slowly and steadily straight toward the camera along the straight path in the snow, exactly on the centre line of the frame. He is already walking in the first frame and keeps the same slow, even pace until the last frame. The camera moves backward in front of him at exactly his walking speed, so he stays the same size and in the same place in the frame the whole time, never turning left or right. His face stays hidden under the hat and scarf; a faint breath of vapour rises from his scarf now and then. His two sheathed swords stay at his left hip exactly as in the image. On the right, the two red-crowned cranes keep dancing in the same place in the snow: they bow, lift their wide white wings and lower them again in a slow, repeating rhythm, staying the same size and in the same spot. Light snow falls gently through the whole frame from the first frame to the last, and the white steam keeps rising slowly from the river on the left. The low sun stays behind him, the sky and the light stay exactly the same. Same composition, colours and brightness as the image. Calm, slow, cinematic.
```

## §4b — Video prompt v2 (after the 16:9 clip walked BACKWARD, 2026-12-14)
Cause: "camera moves backward at exactly his speed, he stays the same size" + a dark backlit figure with a hidden face → the model kept him in place and moonwalked. v2 spells out his front, "walks FORWARD toward the camera", camera pulls back a little slower; scale is locked in post.
```
Animate this exact image. The samurai faces the camera: we see the front of his body, the crossed front collar of his kimono, his belt and the two sword hilts at the front of his belt, and his toes point toward the camera. He walks FORWARD toward the camera along the straight path, exactly on the centre line of the frame: he lifts one foot, swings it forward toward the camera and puts it down in front of the other, step after step, with a slow, steady, natural walking motion, his body moving toward us with every step. He is already walking in the first frame and keeps the same slow, even pace until the last frame, never turning left or right, never stopping. The camera slowly moves backward, a little slower than he walks, so he comes gradually a little closer during the clip and always stays fully inside the frame with his feet visible. His face stays hidden under the hat and scarf; a faint breath of vapour rises from his scarf now and then. His two sheathed swords stay at his left hip exactly as in the image. On the right, the two red-crowned cranes keep dancing in the same place in the snow: they bow, lift their wide white wings and lower them again in a slow, repeating rhythm. Light snow falls gently through the whole frame from the first frame to the last, and the white steam keeps rising slowly from the river on the left. The low sun stays behind him, the sky and the light stay exactly the same. Same composition, colours and brightness as the image. Calm, slow, cinematic.
```

## Short (2026-12-14)
Source: the user's 9:16 Omni Flash clip made with the §4 prompt (`…Samurai_walks_in_snow_0d6d9179_1080p.mp4`, 8 s): the samurai walks toward the camera, the cranes dance (one enters from the right at ~1 s), heavy snowflakes, breath vapour rising above the hat (the user likes it: "breath through the straw hat"). The camera pulls back faster than he walks (he shrinks ~2× over 8 s) — fine for a Short, would not loop. Slowed 3.75× with motion-compensated interpolation (ffmpeg minterpolate mci/aobmc) → 30 s; checked on a zoom: snow, cranes and legs clean. Text `assets/tsuru-short-text.py`: white with a soft dark scrim (the big flakes cross the text), centred in the sky above the hat; cover 鶴 / TSURU (first frame), then Tsuru no ongaeshi in four lines, then 鶴は千年 (tsuru wa sennen, the crane lives a thousand years), then the channel line. Music tsuru 1635846 from 0:30.

## Short copy
Title:
```
The Crane Who Wove With Her Own Feathers
```
Description:
```
Tsuru (鶴), the red-crowned crane. In the old Japanese tale Tsuru no Ongaeshi, a poor man frees a crane from a trap. That winter a young woman comes to his door and weaves cloth of wonder, asking only that he never watch her work. When he looks, he sees a crane at the loom, weaving with her own feathers. In Japan the crane is a sign of long life and faithful love: tsuru wa sennen, the crane lives a thousand years.

Full 2-hour samurai meditation music on the channel: [TSURU link]

#shorts #tsuru #crane #japanesefolklore #samuraimusic #zenmusic
```
Tags:
```
tsuru, crane, red crowned crane, japanese crane, tsuru no ongaeshi, crane wife, japanese folklore, japanese legend, crane dance, samurai, samurai music, samurai meditation music, japanese zen music, shorts
```
Pinned:
```
🌀 鶴は千年 — the crane lives a thousand years. Full 2 hours of TSURU here: [TSURU link] 🌿
```
**Upload settings:** Related video → TSURU long-form · Playlist "StillWave Shorts" · Not for kids · publish the day after TSURU.

## §4c — 16:9 clip v2 analysis and the switch to "walking away" (2026-12-14)
Clip `…Samurai_walks_forward_amidst_cranes_941b1310.mp4` (1280×720 only): 0–2.5 s he walks AWAY toward the sun, ~2.7 s turns 180° (profile frame, swords sticking out), 3.3–8 s walks toward the camera growing ~20%; cranes dance well. Cause: the backlit still is ambiguous front/back. User rejected salvaging the 3.3–8 s part: the face shows and looks bad; rule = face never visible. New plan: the samurai walks AWAY from the camera toward the rising sun on the centre line (a goal at infinity — no treadmill feel), back view made unambiguous in the still; cranes dance on the right.

## §1b — Hero still v2: walking AWAY toward the sun (2026-12-14) ← CURRENT
`assets/tsuru-2h-source-away.jpg` (2000×1125). Measured: samurai centre x 1000, sun x 999 (same vertical line), height 46% (y 470–988), 137 px below the feet; back view unambiguous (obi knot at the back, two scabbards pointing back on the left of the image); straight trodden path from the bottom centre to the sun; cranes dancing on the right, large and sharp; steaming river on the left; brightness 142, upper-left sky 131 (white text OK with a scrim). Verdict: take.

## §4d — Video prompt v3 (short, camera first, motion only — visual-skills rules)
```
Tracking shot from behind, the camera following the samurai at a steady distance. Maintain the samurai, the cranes and the scene from the first frame. He walks slowly away from the camera along the straight path toward the rising sun, one calm step after another, never turning around. On the right, the two cranes dance in place: they bow, raise their white wings and lower them again. Light snow falls, white steam drifts from the river. The sun and the light stay the same.
```

## §5 — Loop v1 from clip 3 (walking away, static-camera prompt) — 2026-12-14

Clip `Samurai_walking_away_from_camera_e4446ac3_1080p.mp4` (8 s). Findings: no 180° turn, face hidden, but the camera
pushes in ~33 % over 8 s (cranes grow, ground flows) — not loopable as is. Built in layers, no regeneration:
- **Plate:** every 4th frame warped into frame 9 by a ground homography, temporal median (removes figures, the clip's flakes, moving steam).
- **Samurai:** cut from each frame, height locked (quadratic fit), feet anchored at x 960 / y 934; gait loop frames 9→132 (123 frames,
  silhouette match 0.035 vs normal step 0.05); 8-frame DIS morph at the seam, limited to the figure area; broad shadow ratio
  scaled to output pixels, its drift spread evenly over the loop.
- **Cranes:** warped into frame 9 (they stay in place), feathered rect layer, ping-pong over frames 4→127 (no natural long
  crane loop exists in the clip: best match only at 40 frames). Unit = 246 frames = 10.25 s.
- **Snow:** code overlay, 3 layers, periodic per unit (`tsuru_snow.py`).
- Loop QA (`tsuru-tools/loop_qa_tsuru.py`): RESULT PASS. Unit saved as `assets/tsuru-loop-unit-v1.mp4`.
Tools: `stillwave/assets/tsuru-tools/`.

## §6 — Variant 3 chosen (2026-12-14): samurai stands, cranes in the steaming river

Loop v1 rejected by the user: walking on a static ground plate reads as walking on the spot ("нереально, несмотрибельно").
Lesson: a walker AWAY from the camera toward a visible goal on a fixed plate looks fake; only use the plate trick when there
are no ground landmarks (INU blizzard). Chosen: static camera, samurai standing, motion from steam, snow, cloth, cranes.
Video: Flow with the same still as first AND last frame (figures stay in place -> natural loop).

### §6a — Still chosen (user pick): `assets/tsuru-2h-source-stand.jpg` (2000×1125, brightness 157)
Review: cranes large on the sun path (two in courtship pose, one preening), steam, hoarfrost, film look; swords correct
(two, hilts forward, scabbards back at the left hip); samurai ~3/4 frame height on the right, three-quarter back view —
ear and back of head visible, no eyes/nose. Risk: head turn in the video -> prompt locks his head.

### §6b — Flow prompt (Frames to Video, SAME still as first AND last frame)
```
Locked-off static camera, no camera movement at all. Maintain the samurai, the cranes and the whole scene exactly as in the first frame. The samurai stands completely still, his head does not turn; only the loose end of his scarf stirs slightly and a faint breath of vapour rises in the cold air. The cranes stay in place in the water, moving gently: they slowly turn their heads, one preens its feathers, the two in the middle raise and lower their beaks. Thin steam drifts slowly over the river, the water flows with soft ripples, fine snow falls. The light stays the same.
```

### §6c — Loop from the standing clip (`Samurai_and_cranes_by_river_d3137151_1080p.mp4`, 10 s)
- Camera static (≤0.5 px). The model ignored the same-last-frame request (first vs last differ by 10.4) and turned his head
  into a near-profile in the first ~1.5 s (cheek and ear, no eyes/nose); from frame ~40 the head stays almost still.
- Loop: frames 81→201 (5 s), 20-frame DIS morph before frame 81; glitch frame 127→128 (whole-figure detail re-render)
  re-interpolated 124→131; flow-compensated 1-2-1 temporal smoothing against the generator's detail shimmer.
- QA: every seam value ok; "worst" flags remain on sky/ground at frames that are the source clip's own shimmer, not the seam.
- Unit: `assets/tsuru-loop-unit-stand-v1.mp4`. Tool: `tsuru-tools/tsuru_loop_static.py`, QA `loop_qa_tsuru_stand.py`.
