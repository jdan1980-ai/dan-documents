# StillWave (@stillwavezen) — Project Instructions

This file is the single source of truth for the StillWave channel. All production work must follow these rules.

## Channel info

- **Channel:** StillWave
- **Handle:** [@stillwavezen](https://www.youtube.com/@stillwavezen)
- **Niche:** Japanese ambient → **expanding to deep work / focus music for coding / studying / late-night work** (gradual hybrid pivot, see Phase plan below)
- **Aesthetic:** **HYBRID** — modern productivity scene + 1 Japanese accent (see §Aesthetic below)
- **Tagline:** Sleep · Focus · Meditation · Deep Work
- **Cadence:** 4 videos / week

## ⏳ Format transition plan (May 2026 — June 2026)

> **Why gradual?** YouTube's algorithm takes 2–3 weeks to "re-categorize" a channel after a niche shift. Sudden change kills 30–50% of impressions. We phase the new format in slowly.

| Phase | Period | New-format videos / week | Old format (иероглиф / Hz) / week |
|-------|--------|---------------------------|------------------------------------|
| **Phase 1** — soft intro | weeks 1–2 (May 8 → May 22) | 1 of 4 | 3 of 4 |
| **Phase 2** — half-and-half | weeks 3–4 (May 22 → Jun 5) | 2 of 4 | 2 of 4 |
| **Phase 3** — new norm | week 5+ (from Jun 5) | 3–4 of 4 | 1 of 4 (legacy / niche) |

**Current phase:** Phase 1 (soft intro). Update this line as we move forward.

---

## 🎨 Aesthetic — HYBRID spec (Spacious Tokyo Penthouse baseline)

**Default backdrop for all hybrid videos:** Spacious open-plan luxury Japanese penthouse on a high floor of a Tokyo / Osaka / Kyoto skyscraper at night. **Massive corner-wrap or full-wall floor-to-ceiling glass windows** are the dominant visual feature (>50% of visible interior surfaces). Beyond the glass: massive Japanese cityscape — countless neon signs (kanji + katakana in pink, cyan, electric green, warm amber), distant skyscrapers with lit windows extending to horizon, **red taillight streaks of cars on highways below**, warm yellow street lights of Tokyo creating a sea of urban glow.

The room **breathes** — high ceilings (12–14 ft), generous negative space across floor and walls, sense of luxury through emptiness. Three light sources balance the scene:

- 🔥 **Fireplace** (warm amber, left wall) — modern linear gas fireplace embedded in a slate stone or charcoal-stained wood feature wall, long horizontal flame visible behind tinted glass
- 💻 **Open MacBook screen glow** (warm soft, on the desk) — laptop is ALWAYS OPEN with content actively visible (writing app / code editor / research notes — match the use case)
- 🌃 **Cool neon city** through the windows (right / back) — pink, cyan, amber accents through possibly rain-streaked glass

Every new-format thumbnail/scene must include all six:

1. **Spacious open-plan luxury Japanese penthouse interior** — high ceilings, sense of breathing room, dark walnut / cedar / oak finishes + slate stone accents, low desk or kotatsu-style table
2. **Massive floor-to-ceiling windows** showing big Japanese city night view (neon kanji/katakana signs, distant skyscrapers, red taillight streaks below) — windows must be the dominant feature, NOT a small accent
3. **Modern minimalist fireplace** on a side wall — long horizontal flame, warm amber glow casting into the room
4. **OPEN MacBook with active screen content** — writing app / code editor / research notes (match the use case). Screen content rendered as **abstract horizontal text-stripe patterns**, NEVER readable letters (avoids garbled-text artifact)
5. **ONE Japanese accent** (rotate per video):
   - 🌿 Bonsai (black pine, juniper) on desk
   - 🏮 Andon paper lantern (warm amber glow) on desk or windowsill
   - 🍵 Japanese ceramic tea cup with steam
   - 📜 Hanging scroll with kanji calligraphy on wall (atmospheric only, unreadable)
   - 🌸 Ikebana arrangement
   - 🎴 Shoji-inspired interior screens (modern interpretation, not traditional)
6. **Photorealistic cinematic style**:
   - Ultra-wide 16:9 cinematic framing showing the spacious room
   - Shallow depth of field on the foreground prop, city lights + fireplace flame as soft glowing bokeh
   - Muted dark interior palette (charcoal blacks, walnut/cedar browns, slate gray stone) contrasted with vibrant but soft neon city accents (pink, cyan, amber) AND warm fireplace amber
   - Atmospheric depth: 4 distinct planes (foreground prop / mid-ground room with fireplace / background floor-to-ceiling windows / far-background neon Tokyo skyline)
   - **NO text, NO logos, NO watermarks** in image (laptop screen UI doesn't count — describe screen content as abstract stripe patterns, not readable letters)

This Spacious Tokyo Penthouse backdrop is the LOCKED visual signature of StillWave. Every hybrid video uses it. Different videos vary the **prop, mood (rainy / clear / misty / snowing), Japanese accent, and laptop screen content** — but the spacious penthouse + massive windows + fireplace stays consistent. Builds brand recognition.

### Laptop screen content per use case

| Video use case | Screen content (described as abstract patterns) |
|----------------|-------------------------------------------------|
| Coding / programming | Dark VS Code-style editor with horizontal stripes in green/blue/orange syntax-highlight colors (NOT readable code) |
| Writing / journaling | Clean dark writing app with paragraph-shaped horizontal text stripes and a blinking cursor (NOT readable text) |
| Studying / research | Notes app with mixed text stripes and occasional bigger heading blocks, dark mode |
| Trading / analysis | Dark trading dashboard with abstract candle-stick chart shapes and number stripes |
| Reading | E-reader-style page with horizontal text stripes, warm reading mode |

## Old format (иероглиф / Hz / sumi-e) — still allowed in Phase 1–2

Continue using the original style for the videos that aren't in the new format yet. Don't kill it — phase it down per the table above.

---

## 🛠️ Pipeline

Long-form has TWO mode options. **Default = Mode B (looped motion)** for the Phase 1 batch and beyond — gives the video life (rain on glass / fireplace flicker / laptop screen activity) without overspending on credits.

### Mode A — Static image + audio (cheapest, no Flow/Kling)

| Stage | Long-form |
|-------|-----------|
| Music | Suno AI v5.5 |
| Image | NanoBanana 16:9 |
| Video | ❌ Not generated — single still image |
| Assembly | `ffmpeg` loops the still for the audio length |
| Thumbnail | Same NanoBanana 16:9 image |

```bash
ffmpeg -loop 1 -i thumbnail.jpg -i music.mp3 \
  -c:v libx264 -tune stillimage -pix_fmt yuv420p -r 1 \
  -c:a aac -b:a 192k -shortest -t 7200 output.mp4
```

Use for: budget runs, fastest turnaround, or if Flow/Kling gives bad results.

### Mode B — Looped motion video + audio (default for Phase 1+)

| Stage | Long-form |
|-------|-----------|
| Music | Suno AI v5.5 |
| Image | NanoBanana 16:9 (start frame) |
| Video | **Flow / Kling — 8-second seamless loop** with subtle motion (rain on glass, fireplace flicker, laptop screen activity) |
| Assembly | `ffmpeg -stream_loop -1` repeats the 8-sec loop for the full audio length |
| Thumbnail | Same NanoBanana 16:9 image |

```bash
ffmpeg -stream_loop -1 -i loop.mp4 -i music.mp3 \
  -c:v libx264 -preset medium -crf 23 -pix_fmt yuv420p \
  -c:a aac -b:a 192k -shortest -t 7200 output.mp4
```

Faster alternative (no re-encode — requires loop already in 1080p H.264 yuv420p):

```bash
ffmpeg -stream_loop -1 -i loop.mp4 -i music.mp3 \
  -c:v copy -c:a aac -b:a 192k -shortest -t 7200 output.mp4
```

For specific length use `-t 7200` (2H), `-t 10800` (3H), `-t 28800` (8H).

### Loop motion rules (for Flow / Kling prompts)

- **Camera locked** — no pan, zoom, dolly, or shake. Frame stays identical to the start image.
- **3–4 motion elements only** — rain on glass / fireplace flicker / laptop screen activity / steam from a cup. Pick 3–4 max.
- **Everything else still** — bonsai, tea cup itself, table, walls, furniture, distant city. Static.
- **Distant cars / red taillights:** static shapes — NOT visibly moving (full traffic motion would be too distracting for ambient focus).
- **Loop must be perfectly seamless** — last frame matches first frame. The looped audio is 2–3 hours long, so any seam shows up 900+ times. Pick repeating cycles for typewriter screen text and rain to ensure clean loop join.
- **Subtle, not dramatic** — viewers leave this on for hours. Distracting motion = swipe-away.

### Walking-shot start frame — checklist BEFORE approving a still for Flow / any video model

Claude checks every point itself (measure the pixels, don't eyeball the preview) and rejects the still if one fails. Learned the hard way on INU (5 failed generations):

1. **Walker exactly on the vertical centre line** of the frame, seen straight from behind. Off-centre walker → the model walks him diagonally.
2. **Goal (gate / temple / moon) on the same centre line, far on the horizon**, small enough not to grow during an 8-s push-in.
3. **Nothing near the camera** (statues, steps, trees, edges of a path) — anything close slides out of frame and breaks the loop. Foreground = empty, repeating ground (snowfield, path).
4. **Straight footprint line from bottom centre to the feet** — tells the model the direction.
5. **Figures ≤ ¼ of frame height**, with room on every side.
6. **Storm / smoke / fire already at full strength** in the still.
7. Exactly two swords, thrust through the obi at the left hip, angled back.
8. **Clean downloaded file only, never a screenshot.** Start frame only — never the same first + last frame (figures then stand still).
9. **Video prompt for a walker toward the camera:** never write "the camera moves at his speed so he stays the same size" — on TSURU 16:9 the model then kept him in place and walked him BACKWARD. Describe his front explicitly (chest, crossed kimono collar, hilts at the front of the belt, toes toward the camera), "steps forward toward the camera", and let the camera pull back a little slower than he walks; the growth is removed in post (scale lock about the vanishing point, as on INU).
10. **Face never visible** (user rule). A walker toward the camera always risks the model rendering a face (TSURU 16:9: an ugly face once he turned toward us). Prefer walking AWAY from the camera toward a goal at infinity (the sun, the moon) on the centre line. If the still is backlit (dark silhouette, face hidden), front vs back is ambiguous — the model then picks a side and may turn the figure 180° mid-clip (TSURU: walked away 0–2.5 s, turned, walked toward us). So the still must show the side unambiguously: back view = obi knot at the back, scabbards pointing back toward the camera, soles of the lifted foot.

### Realism / film look — mandatory for every samurai still (from 2026-12-13)

User feedback on MASAMUNE: it looked like a video game / fairy tale ("детские игры"). Target look: a live-action historical film — the feel of *The Last Samurai* (2003) or Kurosawa — as close to reality as possible. Do NOT put film titles in the prompt; describe the look instead. Every samurai still prompt must include:
- **Shot on 35 mm film**, natural film grain, slight softness, real lens (no CGI sharpness, no glossy render).
- **Natural, motivated light only**: overcast daylight, dusk, real firelight; no glowing halos, no magical rim light.
- **Muted earthy palette**: desaturated greens, browns, greys, cold blue-grey; fire is small and dim-orange, not saturated.
- **Weathered, imperfect world**: uneven old stones, moss, mud, worn wood, irregular spacing — nothing evenly repeated (no rows of identical lamps).
- **Real-scale sky**: the moon small and pale, as it really looks; no giant glowing crescent.
- **Real armour and clothing**: worn lacquer, faded cord, frayed cloth, dirt and snow on the hem; helmet crests heavy and solid, never thin horn-like wires.
- **Real people and animals proportions**, nothing stylised or cute.
Reject a still in review if it reads as a game, fantasy poster or toy.

### Image review standard — every still the user sends (from 2026-12-14)

The user wants only proven, optimized images that pull in new viewers. Review every still as a **professional photographer AND a YouTube growth expert**, unprompted and in full — never stop at the technical checklist. Always check and report:
- **Click power / channel fit:** does it stand out in a phone feed at thumbnail size? Is the hero subject (the animal, the title object) big enough to read? Is it too similar to a recent upload (same outfit + same setting + same direction = reads as a repeat)? Does the scene match the title?
- **Photography:** horizon / strong lines must not cut through the neck or chest; light direction consistent (backlit subject = dark with a rim light, not evenly front-lit); clear focal point; balance; depth (foreground / subject / background); contrast with the sky for text.
- **Realism:** the film-look rule above.
- **Animation readiness:** the walking-shot checklist above; enough motion already in the still (snow, steam, breath, fire) so the loop is alive.
- **Thumbnail space:** a calm, text-friendly area (dark enough for white text, or plan dark ink).
Give a clear verdict (take / regenerate), the reasons ranked by impact, and — if regenerating — the full corrected prompt. Image generations cost the user nothing, so recommend another round whenever a flaw would cost clicks or break the video.

### Loop QA — mandatory before sending ANY loop preview to the user

Run `python3 -I stillwave/assets/inu-tools/loop_qa.py <unit.mp4> <morph_frames>` on the loop unit. Send only on `RESULT PASS`. It checks, per region (each subject separately, the ground ring around the feet, the sky):
- seam step vs that region's own normal frame step (catches jumps, hopping, ground pulled along)
- sharpness of the seam frames vs the softest real frames (catches double exposure, smear, "shadow" trails)
Then also look myself at a contrast-boosted contact sheet of every seam frame per subject (extra/frozen limbs, face/mouth state change, mask edges). Every defect the user had to point out on INU (hop, ground drag, frozen paw, trailing shadow) is now one of these checks; add a new check whenever a new kind of defect slips through.

### Shorts pipeline (unchanged)

| Stage | Tool |
|-------|------|
| Music | Suno AI v5.5 |
| Image | NanoBanana 9:16 |
| Video | Flow / Kling 9:16 (15–60 sec subtle motion loop — Shorts still need motion) |
| Assembly | CapCut + ffmpeg |

---

## 🎵 Suno rules

### Style field (Prompt A)

- Describe instruments, atmosphere, BPM
- ALWAYS end with the locked tail:

```
instrumental only, no vocals, no singing, no chanting, no spoken word, pure instrumental
```

### Lyrics field (Prompt B)

ALWAYS use this format:

```
[no lyrics, no vocals, instrumental only]
[opening: описание вступления]
[section A: описание части A]
[section B: описание части B]
[section C: описание части C]
[loop point: как зацикливается]
[mood: образ/сцена/состояние]
[texture: фактура звука]
```

### Scene-based descriptions ONLY

| ✅ Use | ❌ Don't use |
|--------|--------------|
| moss on stone steps, mist rising from still pond | emotional, powerful |
| programmer awake at 3 AM, bonsai watching, code on screen | sweeping, uplifting |
| temple bell at dawn, frost on bamboo | beautiful, moving |

Concrete imagery — never abstract emotional adjectives.

---

## 📝 Title format (3-phase evolution)

### Phase 1 (current) — keyword-first English, иероглиф dropped from title

```
Quiet Focus Music — Japanese Tea House Rain | 2H Deep Work
```

### Phase 2 — add brand prefix "StillWave —"

```
StillWave — Quiet Tea Garden Focus | 2H Coding & Writing
```

### Phase 3 — established branded format

```
StillWave — Lantern Glow Focus | 3H Late Night Coding
```

**Иероглиф stays in:** description body, playlist titles, tags. **Removed from:** video title, thumbnail.

## 🎨 Design rules

- **Photorealistic cinematic** style (NOT sumi-e / illustration)
- **No text on thumbnail image** — the title handles itself in YouTube UI
- **No glow / effects on text anywhere** — plain solid colors only when text is needed
- **Default YouTube copy in English** (descriptions, titles, tags, hashtags, pinned comment)
- **Every long-form video also gets localized title + short description** in 11 languages (ja, es, pt-BR, ko, de, fr, ru, id, pl, he, uk — pl/he/uk for every NEW long-form video from 2026-12-21; already-published videos are not back-filled), added via YouTube Studio → Subtitles → Title & description — never as a multi-language wall in the main description. Rules, keyword bank and channel About translations: `localization.md`

---

## ⚡ Triggers

When the user types one of these in chat, follow the trigger spec exactly.

### `SW: [параметры]` → LONG VIDEO package

**Pre-production (always do first):**

1. Google Trends check for the topic
2. Search top 3 competitor videos on the same topic
3. Identify content gap before proceeding

**Deliver this 12-item package:**

1. **Suno Prompt A** — Style field (instruments / atmosphere / BPM + locked tail)
2. **Suno Prompt B** — Lyrics field ([no lyrics, no vocals, instrumental only] + scene structure)
3. **NanoBanana prompt 16:9** (4K, photorealistic, hybrid aesthetic, no text)
4. **NanoBanana prompt 9:16** (vertical version of the same scene for Shorts cross-promo)
5. **ffmpeg encode command** with target length
6. **YouTube Title** (per current Phase format)
7. **YouTube Description** (English, SEO, concept explanation, benefits list, timestamps if applicable, CTA)
8. **Tags** (15-20, primary keywords first)
9. **Hashtags** (3-5)
10. **Pinned Comment** (subscription CTA + engagement question)
11. **A/B Title Variant**
12. **🌍 Translations** — title + short description in 11 languages per `localization.md` (8 standard + pl, he, uk) (native keyword first, not literal translation)

**Hype line (from 2026-12-24):** every NEW long-form description carries this line right after the first paragraph (the Hype button works on this channel's long videos for 7 days; never on Shorts):
```
🔥 If this music helps you rest, please Hype this video — it helps our small channel reach more people.
```

### `SWS: [тема]` → SHORTS package

**Pre-production:** Google Trends + competitor Shorts check, identify gap.

**Deliver this 11-item package** (no translations for Shorts — long-form only):

1. **Concept & Hook** (first 2 seconds)
2. **NanoBanana prompt 9:16** (vertical, 4K, hybrid aesthetic)
3. **NanoBanana prompt 16:9** (horizontal version)
4. **Flow / Kling prompt 9:16** (15-60 sec subtle motion loop — Shorts still need motion)
5. **Text overlay** (3 lines max, plain solid colors)
6. **Shorts Title** (max 60 chars, hook-first)
7. **Description** (2-3 lines + link to full video)
8. **Tags** (10-15)
9. **Hashtags** (5-7, `#shorts` last)
10. **Pinned Comment** (engagement question CTA)
11. **A/B Title Variant**

### `GAP: SW` → CONTENT GAP analysis

1. Review `published-videos.md`
2. Search competitors for new content
3. Google Trends: japanese zen + deep focus + work music keywords
4. **TOP 10 unused themes** with: theme + suggested title (current Phase) + Why gap exists / Demand: High/Medium/Low
5. **TOP 3 recommendations** with priority order

### `CAL: [месяц]` → MONTHLY CALENDAR + ANALYTICS

**Step 1 — Analytics:** Pull VidIQ analytics (@stillwavezen). Metrics: views, watch time, avg duration, subscribers, likes, comments. Best/worst performer. Best upload day + time. Best format (Hz / иероглиф / Deep Work hybrid).

**Step 2 — Competitor check:** New videos from MERSO / Power Hour Focus / Hikari Zen / etc. since last CAL. New trends or formats they test.

**Step 3 — Gap (mini):** 16 best unused themes for the month, balanced for the current Phase ratio.

**Step 4 — Calendar (4 videos / week):** For each slot: Week + Day (best day from analytics) / Video concept + format (new hybrid OR legacy иероглиф) / Priority (🔥 High / 🟡 Medium / 🟢 Experiment) / Effort (Low / Medium / High).

**Step 5 — Recommendations:** Best format to double down this month / one experiment to try / what to stop doing / thumbnail+title pattern working best.

### `THUMB: [тема]` → CANVA THUMBNAIL (legacy / special-case)

Default for new format: **NanoBanana 16:9 image is the thumbnail itself** — no Canva step needed.

Use Canva ONLY when a special variant is needed (e.g., text overlay for a viral hook, A/B test). Old style (dark navy/teal, sumi-e ink wash, kanji calligraphy, plain solid white text) is still available but not the default.

---

## Source-of-truth files in this folder

- `CLAUDE.md` — this file (project rules + triggers)
- `script-template.md` — copy-paste template for every new video
- `published-videos.md` — every published video with stats; update after each upload
- `competitor-tracker.md` — tracked competitors (Hikari Zen, RollinSound, MERSO, Power Hour Focus, etc.)
- `content-ideas.md` — backlog (output of `GAP:` and `CAL:` runs)
- `production-status.md` — pipeline tracker per video
- `localization.md` — multi-language titles/descriptions: rules, languages, keyword bank, channel About translations
- `translations-long-videos.md` — translated titles for every long-form video (most viewed first) + description templates
- `scripts/<slug>.md` — one file per video

---

## 🔑 YouTube Data API v3 access

**Key location:** `/root/.config/youtube-api-key` (chmod 600, NOT in repo). Never commit, never paste in chat.

**Read pattern:**

```bash
KEY=$(cat /root/.config/youtube-api-key)
```

**Channel ID for StillWave:** `UC188FjOT6tivjPOPfZ69s7Q` (handle: `@stillwavezen`).

**Useful endpoints (curl + jq):**

```bash
# Channel stats (subs, total views, video count)
curl -s "https://www.googleapis.com/youtube/v3/channels?key=$KEY&id=UC188FjOT6tivjPOPfZ69s7Q&part=statistics,snippet,contentDetails" | jq

# All uploads playlist (use uploads playlist ID returned above — UU + channel ID)
curl -s "https://www.googleapis.com/youtube/v3/playlistItems?key=$KEY&playlistId=UU188FjOT6tivjPOPfZ69s7Q&maxResults=50&part=snippet,contentDetails" | jq

# Video full metadata (incl. tags) — comma-separated IDs
curl -s "https://www.googleapis.com/youtube/v3/videos?key=$KEY&id=VIDEO_ID1,VIDEO_ID2&part=snippet,statistics,contentDetails" | jq

# Search by keyword (100 quota units — use sparingly)
curl -s "https://www.googleapis.com/youtube/v3/search?key=$KEY&q=power+hour+focus+music&maxResults=20&order=viewCount&part=snippet,id" | jq
```

**Quota:** 10,000 units / day. Common costs: channel/video/playlistItems = 1, search = 100.

**Common workflows:**
- After publish — pull video metadata with `videos.list` to verify SEO landed correctly
- Competitor audit — get top channel videos via `playlistItems` from their uploads playlist
- Tag mining — pull `videos.list` for top-performing competitor videos to see exact tags they use
- Trend check — `search.list` with topic keyword + `order=viewCount` to find the breakouts