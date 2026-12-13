# MASAMUNE — The Moon of a Clear Heart (2H)

- **Status (2026-12-12):** frame chosen (rider on the castle wall path toward a giant crescent moon, six kagaribi fires on the right; top-right variant of the second generation), Flow clip approved, user built the 2-hour video in CapCut, album delivered. Overlay, thumbnail, SEO, translations (8 languages), Short (video + copy) done.
- **Published:** https://youtu.be/DtnQjBGgexA (video ID `DtnQjBGgexA`).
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

**v3 bright (2026-12-13):** `assets/masamune-compose-thumb-v3-bright.py` → `assets/masamune-2h-thumb-v3-bright.jpg`, gamma 0.55 + contrast 1.08 + colour 1.12: mean brightness 27 → 53 /255. Reason: KUMA (34/255) got only 325 impressions and a 4.31% CTR in 2 days, while MICHI (101/255) started best; dark thumbnails disappear in the dark feed. Hypothesis, to be checked with YouTube Test & Compare on KUMA. Same v3 made for KUMA (34 → 58) and KITSUNE (33 → 54).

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

## §12 — Translations (YouTube Studio → Subtitles → Title & description)

> One block per language: title, then description, each in its own copy box. Rules: `../localization.md`. Long-form only.

### 🇯🇵 Japanese (ja)
Title:
```
侍の瞑想BGM 伊達政宗 — 独眼竜、月へ向かう夜|集中・作業用BGM 2時間
```
Description:
```
伊達政宗、奥州の独眼竜。幼いころ疱瘡で右目の光を失い、のちに黒い甲冑と金の三日月の兜で知られる武将となりました。夜の城壁の上、静かな六つのかがり火のそばを、ひとり月へ向かって馬を進めます。

尺八、琴、深く低いドローンだけの、静かな侍の音楽を2時間。太鼓も盛り上がりもありません。

集中・勉強・読書・睡眠用BGMに。

歩歩是道場 — 一歩一歩が修行の場。

毎週新しい和の禅音楽を公開しています。チャンネル登録で見逃さずに。

#作業用BGM #睡眠用BGM #samuraimusic #zenmusic
```

### 🇪🇸 Spanish (es)
Title:
```
Música Samurái para Concentrarse — MASAMUNE | El Dragón de un Solo Ojo (2 Horas)
```
Description:
```
Date Masamune, el Dragón de un Solo Ojo. De niño perdió la vista del ojo derecho por la viruela; como señor, cabalgaba con armadura negra bajo una media luna dorada. Aquí cabalga solo de noche por lo alto de la muralla de un castillo, junto a seis fuegos tranquilos, hacia la luna.

Dos horas de música samurái tranquila: flauta shakuhachi, koto y un bordón grave y profundo. Sin tambores, nada que crezca.

Para concentrarte, estudiar, leer o dormir.

歩歩是道場 — cada paso es el camino de la práctica.

Música zen japonesa nueva cada semana. Suscríbete para no perderte nada.

#musicaparaconcentrarse #musicaparaestudiar #samuraimusic #zenmusic
```

### 🇧🇷 Portuguese (pt-BR)
Title:
```
Música Samurai para Concentração — MASAMUNE | O Dragão de Um Olho Só (2 Horas)
```
Description:
```
Date Masamune, o Dragão de Um Olho Só. Quando criança, perdeu a visão do olho direito por causa da varíola; como senhor, cavalgava de armadura negra sob uma lua crescente dourada. Aqui ele cavalga sozinho à noite no alto da muralha de um castelo, passando por seis fogueiras tranquilas, rumo à lua.

Duas horas de música samurai tranquila: flauta shakuhachi, koto e um bordão grave e profundo. Sem tambores, nada que cresça.

Para focar, estudar, ler ou dormir.

歩歩是道場 — cada passo é o caminho da prática.

Música zen japonesa nova toda semana. Inscreva-se para não perder nada.

#musicaparaestudar #musicaparaconcentracao #samuraimusic #zenmusic
```

### 🇰🇷 Korean (ko)
Title:
```
사무라이 명상 음악 — 다테 마사무네(MASAMUNE) | 외눈의 용 · 집중 음악 2시간
```
Description:
```
다테 마사무네, 오슈의 외눈의 용. 어린 시절 천연두로 오른쪽 눈의 시력을 잃었고, 훗날 검은 갑옷과 황금 초승달 투구로 이름을 떨친 영주가 되었습니다. 밤의 성벽 위, 고요한 여섯 개의 화톳불 곁을 지나 홀로 달을 향해 말을 몹니다.

샤쿠하치, 고토, 깊고 낮은 드론으로만 이루어진 조용한 사무라이 음악 2시간. 북소리도, 고조되는 부분도 없습니다.

집중, 공부, 독서, 수면할 때 틀어 두세요.

歩歩是道場 — 한 걸음 한 걸음이 수행의 길.

매주 새로운 일본 젠 음악이 올라옵니다. 구독하고 놓치지 마세요.

#공부할때듣는음악 #집중음악 #samuraimusic #zenmusic
```

### 🇩🇪 German (de)
Title:
```
Samurai-Musik zur Konzentration — MASAMUNE | Der Einäugige Drache (2 Std.)
```
Description:
```
Date Masamune, der Einäugige Drache. Als Kind verlor er durch die Pocken das Augenlicht seines rechten Auges; als Fürst ritt er in schwarzer Rüstung unter einer goldenen Mondsichel. Hier reitet er nachts allein über eine Burgmauer, vorbei an sechs ruhigen Feuern, dem Mond entgegen.

Zwei Stunden ruhige Samurai-Musik: Shakuhachi-Flöte, Koto und ein tiefer, dunkler Bordun. Keine Trommeln, nichts, was sich steigert.

Zum Konzentrieren, Lernen, Lesen oder Einschlafen.

歩歩是道場 — jeder Schritt ist der Weg der Übung.

Jede Woche neue japanische Zen-Musik. Abonniere den Kanal, um nichts zu verpassen.

#musikzumlernen #konzentrationsmusik #samuraimusic #zenmusic
```

### 🇫🇷 French (fr)
Title:
```
Musique Samouraï pour se Concentrer — MASAMUNE | Le Dragon Borgne (2H)
```
Description:
```
Date Masamune, le Dragon Borgne. Enfant, il perdit la vue de l'œil droit à cause de la variole ; seigneur, il chevauchait en armure noire sous un croissant de lune doré. Ici, il chevauche seul la nuit au sommet du rempart d'un château, près de six feux paisibles, vers la lune.

Deux heures de musique samouraï apaisante : flûte shakuhachi, koto et un bourdon grave et profond. Pas de tambours, rien qui monte.

Pour se concentrer, étudier, lire ou s'endormir.

歩歩是道場 — chaque pas est le chemin de la pratique.

De la nouvelle musique zen japonaise chaque semaine. Abonnez-vous pour ne rien manquer.

#musiquepourtravailler #musiqueconcentration #samuraimusic #zenmusic
```

### 🇷🇺 Russian (ru)
Title:
```
Музыка самураев для концентрации — MASAMUNE | Одноглазый дракон (2 часа)
```
Description:
```
Датэ Масамунэ, Одноглазый дракон. В детстве он ослеп на правый глаз после оспы, а став правителем, ездил в чёрных доспехах под золотым полумесяцем. Здесь он ночью в одиночестве едет по крепостной стене, мимо шести тихих костров, навстречу луне.

Два часа спокойной самурайской музыки: флейта сякухати, кото и глубокий низкий бурдон. Без барабанов и нарастаний.

Для концентрации, учёбы, чтения или сна.

歩歩是道場 — каждый шаг есть путь практики.

Новая японская дзен-музыка каждую неделю. Подписывайтесь, чтобы ничего не пропустить.

#музыкадляконцентрации #музыкадляучебы #samuraimusic #zenmusic
```

### 🇮🇩 Indonesian (id)
Title:
```
Musik Samurai untuk Fokus — MASAMUNE | Naga Bermata Satu (2 Jam)
```
Description:
```
Date Masamune, Naga Bermata Satu. Saat kecil ia kehilangan penglihatan mata kanannya karena cacar; sebagai penguasa, ia berkuda dengan zirah hitam di bawah bulan sabit emas. Di sini ia berkuda sendirian di atas tembok kastel pada malam hari, melewati enam api yang tenang, menuju bulan.

Dua jam musik samurai yang tenang: seruling shakuhachi, koto, dan dengung rendah yang dalam. Tanpa drum, tanpa klimaks.

Cocok untuk fokus, belajar, membaca, atau tidur.

歩歩是道場 — setiap langkah adalah jalan latihan.

Musik zen Jepang baru setiap minggu. Subscribe biar nggak ketinggalan.

#musikbelajar #musikfokus #samuraimusic #zenmusic
```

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
