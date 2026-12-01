# UMA 馬 — the samurai and the black horse (2 Hours)

## Meta
- **Status (2026-12-01):** frame chosen (fog variant, horse left / samurai right), Flow clip `…dff49ea1` (second generation), album built (bank uma, 8 tracks), overlay, SEO. Short: 9:16 frame chosen, clip not generated yet.
- **Concept:** first test of the front-facing format (competitor Kokoro Journey): a samurai leads a black horse straight toward the camera along a misty cedar path at sunrise; the camera tracks backward so both stay the same size. Clean indigo haori, crimson bridle cords. Black horse, not white (their HAKUBA is white).
- **Clip lessons:**
  - First Flow clip: Veo cut inside the clip (background and steam jump at 3.3 s) and froze the last second to match the first frame. "The last frame matches the first frame" in the prompt causes the freeze — drop that line, find the loop point in the finished clip.
  - Patching a Veo cut with interpolation/ramps shows as a dissolve; the user rejected it. Regenerate instead.
  - Second clip: even pace, natural loop (last → first like a normal frame step), one tree jump at 5.1 s on the left edge. Fixed by circular temporal smoothing of the background only (≥120 px away from the figures, path untouched) → `uma-loop-v4.mp4`, accepted by the user.
- Thick fog must be in the still itself: the video prompt cannot add it without breaking the loop.

## §2 — Album (bank uma, 8 of 10; 1635816, 1635817 left out: B♭ minor / swelling)
Order 1635811 · 1635810 · 1635812 · 1635813 · 1635814 · 1635819 · 1635815 · 1635818 (D/G minor alternating). Loop 20:42.4 × 5.8 = exactly 2:00:00, seams 3 s (seam 1: 0.5 s), −15.4 LUFS, peak −1.0 dB, MP3 320 4 × 30:00. Loop is short of the ~30-min standard: the uma bank has only 8 good tracks.

## §6a — Overlay
**人馬一体** · *Jinba ittai* · "Horse and man as one". `assets/uma-jinba-ittai-overlay.png`, upper-left over the fog (`--kanji-size 96 --pitch 108 --dx -40 --dy -600 --scrim 150`), checked on frame 0 of the loop: clear of the horse's ears. CapCut 0:03 → 0:14, fade 2/2.
**RU:** «Человек и конь — одно целое».

## §7 — Title
```
Samurai Meditation Music for Deep Focus — UMA | The Black Horse in the Mist (2 Hours)
```

## §8 — Description
```
Uma (馬), the horse. For the samurai, the horse was not a tool but a companion: they travelled, fought and rested together, and the old masters called the bond jinba ittai, horse and man as one. Here a samurai walks on foot beside his black horse along a misty cedar path at sunrise, in no hurry, step for step.

Two hours of samurai meditation music for a calm morning walk through the mist. A low shakuhachi flute, warm koto plucked one note at a time, a deep dark drone like slow breathing, and long silences between the phrases. No drums, no beats, nothing that rises or builds. One quiet level from the first minute to the last.

Use it for:
- deep focus, study and long work sessions
- walking meditation and breathwork
- a calm, steady start to the day
- falling asleep with a quiet, steady mind

0:00 Through the Morning Mist
2:59 The Black Horse Walks Beside Me
5:43 Crimson Reins
8:17 Hoofbeats on the Quiet Road
10:45 Breath in the Cold Air
12:42 Two Travelers, One Path
15:21 Sunrise Behind the Cedars
18:10 Horse and Man as One
(the cycle repeats until 2:00:00)

More from StillWave Zen:
MICHI — Samurai Meditation Music for the Long Path: https://youtu.be/09s6xEuu3dQ
YUKI — Samurai Meditation Music with Snowstorm Sounds: https://youtu.be/kLP3c5VMEb0
OKAMI — Samurai Music for Deep Focus, the Wolf Guardian: https://youtu.be/ujYOkplvF-k
MUSHIN — Japanese Zen Music for Deep Focus: https://youtu.be/CamT9sohYQM

人馬一体 — jinba ittai: horse and man as one.

New Japanese Zen music every week. Subscribe if you want it in your feed.

#samuraimusic #uma #horse #samuraimeditation #zenmusic
```

## §9 — Tags
```
stillwave, uma, samurai horse, black horse, samurai and horse, jinba ittai, samurai music, samurai meditation music, samurai relaxing music, japanese zen music, zen music, meditation music, focus music, deep focus music, sleep music, study music, relaxing music, shakuhachi flute music, koto music, japanese meditation music, morning mist, samurai walking with a black horse through the misty forest at sunrise
```

## §11 — Pinned comment
```
🌀 馬 UMA — the samurai and his horse walked as one: 人馬一体, jinba ittai. 🍃 Who walks beside you on your own path? Subscribe for more Japanese zen focus sessions every week 🌿
```

**Upload settings:** Not for kids · Playlists "Japanese Zen Music" + "Samurai Meditation Music" · first publish Scheduled · end screen → MUSHIN.

## §5 — Thumbnail
`assets/uma-compose-thumb.py` → `assets/uma-2h-thumb.jpg` from the user's 16:9 still (`assets/uma-2h-source.jpg`): 馬 / UMA / SAMURAI MEDITATION MUSIC on the left over a dark scrim, the horse and samurai large in the centre.
**🇺🇦** Обложка: 馬 / UMA слева на затемнении, конь и самурай крупно по центру.

## Short
`assets/uma-short-motion.py` on `assets/uma-animate.py` (code loop of the user's 9:16 still `assets/uma-916-source.jpg`: drifting fog, breathing sunrise glow, the horse's breath steam every 4 s, a few motes; figures do not walk). Cover beat per the standard block (kanji top y 560, subtitle ends ~1000); the cover frame is shifted down 300 px with mirrored fog on top so the block clears the heads. Track uma 1635811 from 0:40. Smoothness check: 0 frozen frames, CV 0.12–0.22.
**🇺🇦** Шортс из вертикального кадра, оживлённого кодом: туман, свет, пар от дыхания коня. Фигуры не идут. Обложка по стандарту блока; кадр на обложке сдвинут вниз, чтобы иероглиф не закрывал головы.

## Short copy
Title:
```
For a Samurai, the Horse Was a Companion, Not a Tool
```
Description:
```
Uma (馬), the horse. For the samurai, the horse was a companion on the long road, and the old masters called the bond jinba ittai: horse and man as one. A samurai walks beside his black horse through the morning mist.

Full 2-hour samurai meditation music on the channel: [UMA link]

#shorts #uma #horse #samurai #samuraimusic #zenmusic
```
Tags:
```
uma, horse, black horse, samurai horse, samurai and horse, jinba ittai, samurai, samurai music, samurai meditation music, japanese zen music, meditation music, shorts
```
Pinned:
```
🌀 人馬一体 — horse and man as one. Full 2 hours of UMA here: [UMA link] 🌿
```
**Upload settings:** Related video → UMA long-form · Playlist "StillWave Shorts" · Not for kids.
