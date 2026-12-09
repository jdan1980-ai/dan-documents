# Treblo trial album — 528 Hz deep healing sleep (2026-12-09)

**EN:** First test of the Treblo API (model `v3-preview`) as a music source for Seven Lights.
8 instrumental tracks, 31:45 raw / 31:03 as a crossfaded preview. Not a finished video — a quality
and cost check before deciding whether Treblo can replace or join Suno/Musicful for 3-hour albums.

**RU:** Первый тест Treblo API (модель `v3-preview`) как источника музыки для Seven Lights.
8 инструментальных треков, 31:45 сырых / 31:03 в превью с кроссфейдами. Это не готовое видео,
а проверка качества и цены перед решением, брать ли Treblo для 3-часовых альбомов.

## Facts measured / Что измерено

| | |
|---|---|
| Endpoint | `POST /v1/generations/v3`, `num_songs: 2`, `instrumental: true`, `length_range: [240, 300]` |
| Cost | **100 credits per track** (3000 → 2200 for 8 tracks) |
| Time | ~4 min per request (both songs in parallel) |
| Output | MP3 320 kbps, files on `cdn.treblo.com` (host added to the environment) |
| Length | 3:08–4:35 — `length_range` is a soft target, 2 of 8 came out under 4:00 |
| Loudness | −14.1…−15.1 LUFS integrated, LRA 5.0–10.5 LU, peak −1.5 dB |
| Gotchas | Tags are checked against a dictionary: `sleep music`, `relaxing`, `vocals`, `bass drop` → 422. `?credits_check=true` does **not** dry-run, it generates (and charges). Status goes `GENERATING → SAVING → SUCCESS`. |

For a 3-hour album: ~45 tracks × 100 = ~4500 credits — more than the current balance.
Для 3-часового альбома нужно ~45 треков ≈ 4500 кредитов — больше текущего остатка.

## Settings / Настройки

Tags: `ambient, healing, meditation, drone, soft piano, calm, slow, new age, atmospheric`
Negative tags: `drums, percussion, beat, loud, vocal`

Prompts (2 tracks each):

```
P0: Deep healing sleep music, 528 Hz solfeggio feel. Soft ambient pads, warm slow drone, gentle sparse felt piano notes. No vocals, no drums, no percussion, no sudden sounds, flat calm dynamics, very slow, spacious reverb.
P1: Deep healing sleep music in the spirit of 528 Hz. Warm, slow evolving ambient pads over a low steady drone, a few soft felt piano notes far apart, long reverb tails. No vocals, no drums, no beat, no sudden sounds, flat calm dynamics.
P2: Night-time chakra meditation ambient. Gentle shimmering synth pads like soft starlight, a deep warm drone, very sparse and quiet piano, breathing slow swells. No vocals, no drums, no percussion, no sudden sounds, even volume throughout.
P3: Calm healing sleep soundscape, 528 Hz mood. Soft cloud-like pads, slow warm drone, occasional distant piano tones, hushed and spacious, like slow waves of light. No vocals, no drums, no beat, no sudden sounds, flat dynamics.
```

Note: Treblo does not tune to 528 Hz — "528 Hz" in the prompt is only a mood word. If the video
title promises 528 Hz, the tone has to be added in mixing (e.g. a quiet 528 Hz sine layer).

## Tracklist (order: more movement first, flattest dynamics last)

| # | Name | Length | Prompt | Treblo task id |
|---|---|---|---|---|
| 01 | Golden Breath | 4:27 | P0 | 948cff43-68bf-48d7-a09a-bfbcc31d2836 |
| 02 | Starlight Over the Crown | 4:10 | P3 | 9e6f27d5-8ad3-4617-9e8d-44b15825bee1 |
| 03 | Slow Waves of Light | 3:37 | P2 | 27388984-aff7-457f-8fd1-fffdbad7c1a7 |
| 04 | Heart of Green Light | 3:08 | P3 | 2d3d2073-3e2e-4238-bef8-1254ab66523e |
| 05 | Warm Night Drone | 3:55 | P2 | 6f090f8d-a47b-4f14-9d96-f96fd83c75ae |
| 06 | Seven Candles | 3:54 | P0 | 52d46c65-c83b-4e4e-8e7b-249affbd1867 |
| 07 | Moonlit Stillness | 3:57 | P1 | 12c4901a-0ba1-4f6d-bda8-4290bf8b9586 |
| 08 | Into the Quiet Light | 4:35 | P1 | edce344f-4692-46ab-9c46-90a10b34856f |

Re-download any time: `python sevenlights/tools/treblo_album.py --ids <id>,<id> --out album/`

Preview timestamps (6 s crossfades):

```
0:00 Golden Breath
4:21 Starlight Over the Crown
8:25 Slow Waves of Light
11:56 Heart of Green Light
14:59 Warm Night Drone
18:48 Seven Candles
22:36 Moonlit Stillness
26:27 Into the Quiet Light
```
