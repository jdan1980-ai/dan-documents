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

Full 2-hour samurai meditation music on the channel: https://youtu.be/zbtuZPssE0g

#shorts #tsuru #crane #japanesefolklore #samuraimusic #zenmusic
```
Tags:
```
tsuru, crane, red crowned crane, japanese crane, tsuru no ongaeshi, crane wife, japanese folklore, japanese legend, crane dance, samurai, samurai music, samurai meditation music, japanese zen music, shorts
```
Pinned:
```
🌀 鶴は千年 — the crane lives a thousand years. Full 2 hours of TSURU here: https://youtu.be/zbtuZPssE0g 🌿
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

## Album (bank tsuru 9; 1635846 kept for the Short)
Order: 1635848 → 1635850 → 1635852 → 1635854 → 1635847 → 1635849 → 1635851 → 1635853 → 1635855. All D minor except 1635847
(G minor, in the middle). Request pairs (48/49, 50/51, 52/53, 54/55) never touch, wrap included. Each track
gain-matched to −15.5 LUFS → `make_long_track.py --fade 3 --hours 2` → alimiter −1 dBFS → MP3 320, 4 × 30:00.
Cycle 26:43.8 × 4.5 = exactly 2:00:00. −15.7 LUFS, LRA 6.8, peak −1.0 dBFS. Files `TSURU_2h_part1..4.mp3`.
Video: the user crossfades the 10-s Flow clip on itself in CapCut (1.5 s mix) — simpler and smoother than my 5-s loop.

## Overlay
`assets/tsuru-tsuru-wa-sennen-overlay.png` — 鶴は千年 · Tsuru wa sennen · the crane lives a thousand years. Lower-left on the
dark water, clear of the cranes. CapCut 0:03–0:14.

## Thumbnail
`assets/tsuru-2h-thumb-v1.jpg` (script `tsuru-compose-thumb-v1.py`): white brush 鶴 + TSURU + SAMURAI MEDITATION MUSIC in the
lower-left on the dark water (the sun in the upper left stays clear). Brightness 151.

## Title
```
Samurai Meditation Music for Deep Focus — TSURU | Cranes of the Winter River (2 Hours)
```
A/B:
```
Japanese Zen Music for Focus & Sleep — TSURU | A Samurai Watches the Cranes Dance (2 Hours)
```

## Description
```
Dawn on a frozen morning in Hokkaido. The river never freezes here, so steam rises from the dark water while red-crowned cranes stand in the shallows, and a lone samurai watches them from the snowy bank. In Japan the crane, tsuru, stands for a long life and for loyalty: a pair stays together for life, and every winter they dance for each other in the snow. A hundred years ago only a few dozen of these cranes were left in Hokkaido. Today there are more than a thousand.

Two hours of samurai meditation music for a quiet winter morning. A low shakuhachi flute, warm koto plucked one note at a time, a deep drone like slow breathing, and long silences between the phrases. No drums, no beats, nothing that rises or builds. One calm level from the first minute to the last.

Use it for:
- deep focus, study and long work sessions
- reading and slow winter mornings
- meditation and calm breathing
- falling asleep with a quiet mind

0:00 Steam Over the Winter River
2:58 Five Cranes at Dawn
6:06 Hoarfrost on the Willows
9:13 The Courtship Dance
12:06 A Thousand Years
14:25 The Samurai on the Riverbank
17:19 Snow Falling on Still Water
20:28 Red Crowns in the Morning Light
23:38 The Crane's Gift
(the cycle repeats until 2:00:00)

More from StillWave Zen:
INU — Samurai Meditation Music, Through the Snow With the Akita: https://youtu.be/SwRNFkhkulA
MASAMUNE — Samurai Meditation Music, the One-Eyed Dragon: https://youtu.be/DtnQjBGgexA
KITSUNE — Samurai Meditation Music, Walking With the Fox: https://youtu.be/esV2qbkdG1c
MICHI — Samurai Meditation Music for the Long Path: https://youtu.be/09s6xEuu3dQ

鶴は千年 — tsuru wa sennen: the crane lives a thousand years.

New Japanese Zen music every week. Subscribe if you want it in your feed.

#samuraimusic #japanesecrane #samuraimeditation #zenmusic #focusmusic
```

## Tags
```
stillwave, tsuru, japanese crane, red crowned crane, crane dance, samurai music, samurai meditation music, samurai relaxing music, japanese zen music, zen music, meditation music, focus music, deep focus music, sleep music, study music, relaxing music, shakuhachi flute music, koto music, japanese meditation music, winter meditation music, hokkaido winter, samurai and cranes by a winter river
```

## Pinned comment
```
❄️ 鶴 TSURU — a samurai on a snowy riverbank, watching the cranes at dawn. 鶴は千年: the crane lives a thousand years. 🕊️ What would you watch in silence if you had one quiet morning? Subscribe for more Japanese zen focus sessions every week 🌿
```

**Upload settings:** Not for kids · Playlists "Japanese Zen Music" + "Samurai Meditation Music — Japanese Zen for Focus & Sleep" · end screen → INU.

## Translations (YouTube Studio → Subtitles → Title & description)

### 🇯🇵 Japanese (ja)
Title:
```
侍の瞑想BGM 冬の川と丹頂鶴 — TSURU|集中・作業用BGM 2時間
```
Description:
```
北海道、凍てつく冬の夜明け。凍らない川から湯気が立ちのぼり、浅瀬には丹頂鶴が立っています。雪の岸辺では、ひとりの侍が静かにその姿を見つめています。鶴は長寿と夫婦の絆の象徴。つがいは一生を共にし、冬になると雪の上で互いに舞います。百年前、北海道の丹頂鶴はわずか数十羽まで減りましたが、今では千羽を超えるまでに戻りました。

尺八、琴、深く低いドローンだけの、静かな侍の音楽を2時間。太鼓も盛り上がりもありません。

集中・勉強・読書・睡眠用BGMに。

鶴は千年 — 鶴は千年生きる。

毎週新しい和の禅音楽を公開しています。チャンネル登録で見逃さずに。

#作業用BGM #睡眠用BGM #samuraimusic #zenmusic
```

### 🇪🇸 Spanish (es)
Title:
```
Música Samurái para Concentrarse — TSURU | Grullas del Río de Invierno (2 Horas)
```
Description:
```
Amanece en una mañana helada de Hokkaido. Este río nunca se congela, así que el vapor sube del agua oscura mientras las grullas de corona roja descansan en la orilla, y un samurái solitario las observa desde la nieve. En Japón la grulla, tsuru, simboliza una vida larga y la fidelidad: cada pareja permanece unida toda la vida y en invierno bailan la una para la otra sobre la nieve. Hace cien años apenas quedaban unas decenas en Hokkaido. Hoy son más de mil.

Dos horas de música samurái tranquila: flauta shakuhachi, koto y un bordón grave y profundo. Sin tambores, sin subidas.

Para concentrarte, estudiar, leer o dormir.

鶴は千年 — tsuru wa sennen: la grulla vive mil años.

Música zen japonesa nueva cada semana. Suscríbete para no perdértela.

#musicaparaconcentrarse #musicaparaestudiar #samuraimusic #zenmusic
```

### 🇧🇷 Portuguese (pt-BR)
Title:
```
Música Samurai para Concentração — TSURU | Grous do Rio de Inverno (2 Horas)
```
Description:
```
Amanhecer numa manhã gelada em Hokkaido. Esse rio nunca congela, então o vapor sobe da água escura enquanto os grous-da-manchúria ficam parados no raso, e um samurai sozinho observa tudo da margem coberta de neve. No Japão, o grou, tsuru, simboliza vida longa e fidelidade: o casal fica junto a vida inteira e, todo inverno, dança um para o outro na neve. Há cem anos restavam só algumas dezenas em Hokkaido. Hoje são mais de mil.

Duas horas de música samurai tranquila: flauta shakuhachi, koto e um bordão grave e profundo. Sem tambores, sem crescendos.

Para focar, estudar, ler ou dormir.

鶴は千年 — tsuru wa sennen: o grou vive mil anos.

Música zen japonesa nova toda semana. Se inscreve pra não perder.

#musicaparaestudar #musicaparaconcentracao #samuraimusic #zenmusic
```

### 🇰🇷 Korean (ko)
Title:
```
사무라이 명상 음악 집중 — TSURU | 겨울 강의 두루미 (2시간)
```
Description:
```
홋카이도의 얼어붙은 겨울 새벽. 이 강은 얼지 않아서 검은 물 위로 김이 피어오르고, 얕은 물가에는 두루미들이 서 있습니다. 눈 덮인 강가에서 한 사무라이가 조용히 그들을 바라봅니다. 일본에서 두루미(츠루)는 장수와 변치 않는 사랑을 뜻합니다. 한 번 짝을 이루면 평생을 함께하고, 겨울마다 눈 위에서 서로를 향해 춤을 춥니다. 백 년 전 홋카이도에는 수십 마리밖에 남지 않았지만, 지금은 천 마리가 넘습니다.

샤쿠하치, 고토, 깊고 낮은 드론만으로 채운 조용한 사무라이 음악 2시간. 북소리도, 고조되는 부분도 없습니다.

집중, 공부, 독서, 수면용으로.

鶴は千年 — 츠루와 센넨: 두루미는 천 년을 산다.

매주 새로운 일본 젠 음악을 올립니다. 구독하고 놓치지 마세요.

#공부할때듣는음악 #집중음악 #samuraimusic #zenmusic
```

### 🇩🇪 German (de)
Title:
```
Samurai Musik zum Konzentrieren — TSURU | Kraniche am Winterfluss (2 Stunden)
```
Description:
```
Ein eisiger Wintermorgen auf Hokkaido. Dieser Fluss friert nie zu, deshalb steigt Dampf vom dunklen Wasser auf, während Mandschurenkraniche im flachen Wasser stehen und ein einsamer Samurai sie vom verschneiten Ufer aus beobachtet. In Japan steht der Kranich, Tsuru, für ein langes Leben und für Treue: Ein Paar bleibt ein Leben lang zusammen, und jeden Winter tanzen die beiden füreinander im Schnee. Vor hundert Jahren gab es auf Hokkaido nur noch ein paar Dutzend dieser Kraniche. Heute sind es über tausend.

Zwei Stunden ruhige Samurai-Musik: Shakuhachi-Flöte, Koto und ein tiefer, langsamer Bordun. Keine Trommeln, keine Steigerungen.

Zum Konzentrieren, Lernen, Lesen oder Einschlafen.

鶴は千年 — tsuru wa sennen: Der Kranich lebt tausend Jahre.

Jede Woche neue japanische Zen-Musik. Abonniere, damit du nichts verpasst.

#musikzumlernen #konzentrationsmusik #samuraimusic #zenmusic
```

### 🇫🇷 French (fr)
Title:
```
Musique Samouraï pour se Concentrer — TSURU | Les Grues de la Rivière d'Hiver (2 Heures)
```
Description:
```
L'aube d'un matin glacé à Hokkaido. Cette rivière ne gèle jamais : la vapeur monte de l'eau sombre pendant que des grues du Japon se tiennent dans les hauts-fonds, et un samouraï seul les regarde depuis la rive enneigée. Au Japon, la grue, tsuru, symbolise la longévité et la fidélité : un couple reste uni toute sa vie et, chaque hiver, les deux dansent l'un pour l'autre dans la neige. Il y a cent ans, il n'en restait que quelques dizaines à Hokkaido. Aujourd'hui, elles sont plus d'un millier.

Deux heures de musique samouraï apaisante : flûte shakuhachi, koto et un bourdon grave et profond. Pas de tambours, rien qui monte.

Pour se concentrer, étudier, lire ou s'endormir.

鶴は千年 — tsuru wa sennen : la grue vit mille ans.

De la nouvelle musique zen japonaise chaque semaine. Abonnez-vous pour ne rien manquer.

#musiquepourtravailler #musiqueconcentration #samuraimusic #zenmusic
```

### 🇷🇺 Russian (ru)
Title:
```
Музыка самураев для концентрации — TSURU | Журавли зимней реки (2 часа)
```
Description:
```
Морозный зимний рассвет на Хоккайдо. Эта река никогда не замерзает, поэтому над тёмной водой поднимается пар, на мелководье стоят японские журавли, а с заснеженного берега на них молча смотрит одинокий самурай. В Японии журавль, цуру, означает долгую жизнь и верность: пара остаётся вместе всю жизнь, и каждую зиму журавли танцуют друг для друга на снегу. Сто лет назад на Хоккайдо их оставалось всего несколько десятков. Сегодня их больше тысячи.

Два часа спокойной самурайской музыки: флейта сякухати, кото и глубокий низкий бурдон. Без барабанов и нарастаний.

Для концентрации, учёбы, чтения или сна.

鶴は千年 — цуру ва сэннэн: журавль живёт тысячу лет.

Новая японская дзен-музыка каждую неделю. Подписывайтесь, чтобы ничего не пропустить.

#музыкадляконцентрации #музыкадляучебы #samuraimusic #zenmusic
```

### 🇮🇩 Indonesian (id)
Title:
```
Musik Samurai untuk Fokus — TSURU | Bangau di Sungai Musim Dingin (2 Jam)
```
Description:
```
Fajar di pagi yang membeku di Hokkaido. Sungai ini tak pernah membeku, jadi uap naik dari airnya yang gelap, sementara bangau mahkota merah berdiri di air dangkal, dan seorang samurai menatap mereka dari tepi sungai yang bersalju. Di Jepang, bangau atau tsuru melambangkan umur panjang dan kesetiaan: sepasang bangau hidup bersama seumur hidup, dan setiap musim dingin mereka menari untuk satu sama lain di atas salju. Seratus tahun lalu, hanya tersisa beberapa puluh ekor di Hokkaido. Sekarang jumlahnya lebih dari seribu.

Dua jam musik samurai yang tenang: seruling shakuhachi, koto, dan dengung rendah yang dalam. Tanpa drum, tanpa klimaks.

Cocok untuk fokus, belajar, membaca, atau tidur.

鶴は千年 — tsuru wa sennen: bangau hidup seribu tahun.

Musik zen Jepang baru setiap minggu. Subscribe biar nggak ketinggalan.

#musikbelajar #musikfokus #samuraimusic #zenmusic
```
