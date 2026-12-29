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

---

# SARU — upload package (2026-12-21)

## Overlay
`assets/saru-buji-kore-kinin-overlay.png` — 無事是貴人 / Buji kore kinin / Free of all doing — that is the noble one
(Linji / Rinzai record). Lower-left, cream, scrim 200 (shot 1 has bright snow there). Unused on the channel (checked).

## Thumbnail
`assets/saru-compose-thumb.py SRC OUT [left|right]` (INU/MICHI snow style: white brush 猿, SARU, SAMURAI MEDITATION MUSIC).
A = `assets/saru-2h-thumb.jpg` (shot 6, text left). B = `assets/saru-2h-thumb-b.jpg` (shot 4 mother + baby, text right).
Run both in YouTube Test & Compare.

## Title
```
Samurai Meditation Music for Deep Focus — SARU | Snow Monkeys at the Hot Spring (2 Hours)
```
A/B title:
```
Japanese Zen Music for Sleep & Focus — SARU | A Samurai Among Snow Monkeys (2 Hours)
```

## Description
```
A samurai walks through a snowy cedar forest to a steaming mountain hot spring. Snow monkeys sit in the warm water, red faces dusted with snow, a mother holding her baby close. He sits down on a cold stone beside them, rests a while in the steam and the falling snow, and walks on. Japanese macaques live farther north than any other monkey on Earth, and in the mountains of Nagano they warm themselves in hot springs all winter long.

Two hours of samurai meditation music for a calm winter day. A low shakuhachi flute, warm koto plucked one note at a time, a deep drone like slow breathing, and long silences between the phrases. No drums, no beats, nothing that rises or builds. One quiet level from the first minute to the last.

Use it for:
- deep focus, study and long work sessions
- reading and quiet winter evenings
- rest and recovery after a hard day
- falling asleep with a quiet mind

0:00 Steam Over the Mountain Spring
3:12 A Traveller on the Cedar Path
5:54 Red Faces in the Warm Water
8:48 The Mother Holds Her Child
11:12 Snow Falling Into Steam
14:13 Sitting Still on the Cold Stone
16:54 Eyes That Watch Without Fear
19:37 Footprints Back Into the Forest
(the cycle repeats until 2:00:00)

More from StillWave Zen:
TSURU — Samurai Meditation Music, the Dance of the Cranes: https://youtu.be/zbtuZPssE0g
INU — Samurai Meditation Music, Through the Snow With the Akita: https://youtu.be/SwRNFkhkulA
MASAMUNE — Samurai Meditation Music, the One-Eyed Dragon: https://youtu.be/DtnQjBGgexA
MUSHIN — Japanese Zen Music for Deep Focus: https://youtu.be/CamT9sohYQM

無事是貴人 — buji kore kinin: free of all doing, that is the noble one.

New Japanese Zen music every week. Subscribe if you want it in your feed.

#samuraimusic #snowmonkeys #samuraimeditation #zenmusic #focusmusic
```

## Tags
```
stillwave, saru, snow monkeys, japanese macaque, snow monkey hot spring, onsen, samurai music, samurai meditation music, samurai relaxing music, japanese zen music, zen music, meditation music, focus music, deep focus music, sleep music, study music, relaxing music, shakuhachi flute music, koto music, japanese meditation music, winter meditation music, winter samurai music, samurai at the hot spring with snow monkeys
```

## Pinned comment
```
♨️ 猿 SARU — a samurai rests by a mountain hot spring with the snow monkeys. 無事是貴人: free of all doing, that is the noble one. 🐒 Where do you go when you need to rest? Subscribe for more Japanese zen focus sessions every week 🌿
```

**Upload settings:** Not for kids · Playlists "Japanese Zen Music" + "Samurai Meditation Music — Japanese Zen for Focus & Sleep" · end screen → TSURU.

## Translations (YouTube Studio → Subtitles → Title & description) — 11 languages

### 🇯🇵 Japanese (ja)
Title:
```
侍の瞑想BGM 雪の温泉と猿たち — SARU|集中・作業用BGM 2時間
```
Description:
```
雪の杉林を抜け、侍が湯気の立つ山の温泉へたどり着きます。湯にはニホンザルたち。雪をかぶった赤い顔、子を胸に抱く母猿。侍は冷たい岩に腰を下ろし、湯気と降る雪の中でしばし休み、また歩き出します。ニホンザルは世界で最も北に住むサル。長野の山では冬じゅう温泉で体を温めます。

尺八、琴、深く低いドローンだけの、静かな侍の音楽を2時間。太鼓も盛り上がりもありません。

集中・勉強・読書・睡眠用BGMに。

無事是貴人 — 何も求めず、ありのままでいる人こそ尊い。

毎週新しい和の禅音楽を公開しています。チャンネル登録で見逃さずに。

#作業用BGM #睡眠用BGM #samuraimusic #zenmusic
```

### 🇪🇸 Spanish (es)
Title:
```
Música Samurái para Concentrarse — SARU | Monos de la Nieve en las Aguas Termales (2 Horas)
```
Description:
```
Un samurái atraviesa un bosque nevado de cedros hasta unas aguas termales humeantes en la montaña. Allí, los monos de la nieve se bañan en el agua caliente, con la cara roja cubierta de copos, y una madre abraza a su cría. Él se sienta en una piedra fría a su lado, descansa entre el vapor y la nieve, y sigue su camino. El macaco japonés vive más al norte que cualquier otro mono del mundo.

Dos horas de música samurái tranquila: flauta shakuhachi, koto y un bordón grave y profundo. Sin tambores, sin subidas.

Para concentrarte, estudiar, leer o dormir.

無事是貴人 — buji kore kinin: quien no busca nada es verdaderamente noble.

Música zen japonesa nueva cada semana. Suscríbete para no perdértela.

#musicaparaconcentrarse #musicaparaestudiar #samuraimusic #zenmusic
```

### 🇧🇷 Portuguese (pt-BR)
Title:
```
Música Samurai para Concentração — SARU | Macacos da Neve na Fonte Termal (2 Horas)
```
Description:
```
Um samurai atravessa uma floresta de cedros coberta de neve até uma fonte termal fumegante na montanha. Ali, macacos da neve se aquecem na água quente, com o rosto vermelho salpicado de neve, e uma mãe abraça o filhote. Ele se senta numa pedra fria ao lado deles, descansa no vapor e na neve, e segue o caminho. O macaco-japonês vive mais ao norte do que qualquer outro macaco do mundo.

Duas horas de música samurai calma: flauta shakuhachi, koto e um bordão grave e profundo. Sem tambores, sem clímax.

Para concentração, estudo, leitura ou para dormir.

無事是貴人 — buji kore kinin: quem nada busca é verdadeiramente nobre.

Música zen japonesa nova toda semana. Se inscreva para não perder.

#musicaparaestudar #musicaparaconcentracao #samuraimusic #zenmusic
```

### 🇰🇷 Korean (ko)
Title:
```
사무라이 명상 음악 집중 — SARU | 눈 내리는 온천의 원숭이들 (2시간)
```
Description:
```
사무라이가 눈 덮인 삼나무 숲을 지나 김이 피어오르는 산속 온천에 다다릅니다. 따뜻한 물속에는 눈을 맞은 붉은 얼굴의 원숭이들, 새끼를 품에 안은 어미 원숭이. 그는 차가운 바위에 앉아 김과 눈 속에서 잠시 쉬고, 다시 길을 떠납니다. 일본원숭이는 세상에서 가장 북쪽에 사는 원숭이입니다.

샤쿠하치, 고토, 깊고 낮은 드론만으로 된 고요한 사무라이 음악 2시간. 북소리도, 고조도 없습니다.

집중, 공부, 독서, 수면을 위한 음악.

無事是貴人 — 아무것도 구하지 않는 사람이 참으로 귀하다.

매주 새로운 일본 젠 음악. 구독하고 놓치지 마세요.

#공부할때듣는음악 #집중음악 #samuraimusic #zenmusic
```

### 🇩🇪 German (de)
Title:
```
Samurai Musik zum Konzentrieren — SARU | Schneeaffen an der heißen Quelle (2 Stunden)
```
Description:
```
Ein Samurai geht durch einen verschneiten Zedernwald zu einer dampfenden heißen Quelle in den Bergen. Dort sitzen Schneeaffen im warmen Wasser, die roten Gesichter voller Schneeflocken, eine Mutter hält ihr Junges fest. Er setzt sich auf einen kalten Stein neben sie, ruht im Dampf und im fallenden Schnee und geht dann weiter. Japanmakaken leben weiter nördlich als jeder andere Affe der Welt.

Zwei Stunden ruhige Samurai-Musik: Shakuhachi-Flöte, Koto und ein tiefer, warmer Grundton. Keine Trommeln, keine Steigerung.

Zum Konzentrieren, Lernen, Lesen oder Einschlafen.

無事是貴人 — buji kore kinin: Wer nichts mehr sucht, ist wahrhaft edel.

Jede Woche neue japanische Zen-Musik. Abonniere, um nichts zu verpassen.

#musikzumlernen #konzentrationsmusik #samuraimusic #zenmusic
```

### 🇫🇷 French (fr)
Title:
```
Musique Samouraï pour se Concentrer — SARU | Singes des Neiges à la Source Chaude (2 Heures)
```
Description:
```
Un samouraï traverse une forêt de cèdres enneigée jusqu'à une source chaude fumante dans la montagne. Des singes des neiges s'y baignent, le visage rouge couvert de flocons, une mère serrant son petit contre elle. Il s'assoit sur une pierre froide à côté d'eux, se repose dans la vapeur et la neige, puis reprend sa route. Le macaque japonais vit plus au nord que tout autre singe au monde.

Deux heures de musique samouraï apaisante : flûte shakuhachi, koto et un bourdon grave et profond. Pas de percussions, pas de montée.

Pour se concentrer, étudier, lire ou s'endormir.

無事是貴人 — buji kore kinin : celui qui ne cherche plus rien est vraiment noble.

Nouvelle musique zen japonaise chaque semaine. Abonne-toi pour ne rien manquer.

#musiquepourtravailler #musiqueconcentration #samuraimusic #zenmusic
```

### 🇷🇺 Russian (ru)
Title:
```
Музыка Самурая для Концентрации — SARU | Снежные Обезьяны у Горячего Источника (2 Часа)
```
Description:
```
Самурай идёт через заснеженный кедровый лес к горячему горному источнику, над которым поднимается пар. В тёплой воде сидят снежные обезьяны — красные лица в снежинках, мать прижимает к себе детёныша. Он садится на холодный камень рядом с ними, отдыхает в пару и падающем снеге и идёт дальше. Японские макаки живут севернее всех других обезьян на Земле.

Два часа спокойной музыки самурая: флейта сякухати, кото и глубокий низкий гул. Без барабанов, без нарастаний.

Для концентрации, учёбы, чтения и сна.

無事是貴人 — бузи корэ кинин: тот, кто ничего не ищет, по-настоящему благороден.

Новая японская дзен-музыка каждую неделю. Подпишитесь, чтобы не пропустить.

#музыкадляконцентрации #музыкадляучебы #samuraimusic #zenmusic
```

### 🇮🇩 Indonesian (id)
Title:
```
Musik Samurai untuk Fokus — SARU | Monyet Salju di Pemandian Air Panas (2 Jam)
```
Description:
```
Seorang samurai berjalan melewati hutan cedar bersalju menuju pemandian air panas di pegunungan yang mengepulkan uap. Di sana monyet salju berendam di air hangat, wajah merah mereka tertutup salju, seekor induk memeluk anaknya. Ia duduk di batu dingin di samping mereka, beristirahat di antara uap dan salju yang turun, lalu melanjutkan perjalanan. Monyet Jepang hidup lebih jauh di utara daripada monyet lain mana pun di dunia.

Dua jam musik samurai yang tenang: seruling shakuhachi, koto, dan dengung rendah yang dalam. Tanpa drum, tanpa klimaks.

Untuk fokus, belajar, membaca, atau tidur.

無事是貴人 — buji kore kinin: yang tak lagi mencari apa pun, dialah yang mulia.

Musik zen Jepang baru setiap minggu. Subscribe agar tidak ketinggalan.

#musikbelajar #musikfokus #samuraimusic #zenmusic
```

### 🇵🇱 Polish (pl)
Title:
```
Muzyka Samurajów do Skupienia — SARU | Śnieżne Małpy przy Gorącym Źródle (2 Godziny)
```
Description:
```
Samuraj idzie przez zaśnieżony las cedrowy do parującego gorącego źródła w górach. W ciepłej wodzie siedzą śnieżne małpy, ich czerwone twarze pokrywa śnieg, a matka tuli swoje młode. Siada na zimnym kamieniu obok nich, odpoczywa w parze i padającym śniegu, po czym rusza dalej. Makaki japońskie żyją dalej na północ niż jakiekolwiek inne małpy na świecie.

Dwie godziny spokojnej muzyki samurajów: flet shakuhachi, koto i głęboki, niski bordun. Bez bębnów, bez narastania.

Do skupienia, nauki, czytania i snu.

無事是貴人 — buji kore kinin: kto niczego już nie szuka, jest prawdziwie szlachetny.

Nowa japońska muzyka zen co tydzień. Subskrybuj, aby niczego nie przegapić.

#muzykadonauki #muzykadoskupienia #samuraimusic #zenmusic
```

### 🇮🇱 Hebrew (he)
Title:
```
מוזיקת סמוראים לריכוז — SARU | קופי השלג במעיין החם (שעתיים)
```
Description:
```
סמוראי צועד ביער ארזים מושלג אל מעיין חם בהרים, שאדים עולים ממנו. במים החמימים יושבים קופי שלג, פניהם האדומות מכוסות פתיתים, ואם מחבקת את גורה. הוא מתיישב על אבן קרה לצידם, נח בין האדים והשלג היורד, וממשיך בדרכו. המקוק היפני חי צפונה יותר מכל קוף אחר בעולם.

שעתיים של מוזיקת סמוראים שקטה: חליל שאקוהאצ'י, קוטו וצליל עמוק ונמוך. בלי תופים, בלי התעצמות.

לריכוז, ללימודים, לקריאה ולשינה.

無事是貴人 — בוג'י קורה קינין: מי שאינו מבקש דבר, הוא האציל באמת.

מוזיקת זן יפנית חדשה בכל שבוע. הירשמו כדי לא לפספס.

#מוזיקהלריכוז #מוזיקהללימודים #samuraimusic #zenmusic
```

### 🇺🇦 Ukrainian (uk)
Title:
```
Музика Самурая для Концентрації — SARU | Снігові Мавпи біля Гарячого Джерела (2 Години)
```
Description:
```
Самурай іде засніженим кедровим лісом до гарячого гірського джерела, над яким здіймається пара. У теплій воді сидять снігові мавпи — червоні обличчя у сніжинках, мати пригортає дитинча. Він сідає на холодний камінь поруч із ними, відпочиває в парі й падаючому снігу та йде далі. Японські макаки живуть північніше за всіх інших мавп на Землі.

Дві години спокійної музики самурая: флейта сякухачі, кото та глибокий низький гул. Без барабанів, без наростань.

Для концентрації, навчання, читання та сну.

無事是貴人 — бузі коре кінін: той, хто нічого не шукає, справді шляхетний.

Нова японська дзен-музика щотижня. Підписуйтеся, щоб не пропустити.

#музикадляконцентрації #музикадлянавчання #samuraimusic #zenmusic
```

## Short (2026-12-21)
`assets/saru-short.py ASSETS MUSIC OUT` — 1080×1920, 32 s, no video model: vertical crops of shots 6 → 4 → 3 (steam, snow,
4 % push-in, 1-s dissolves), white text with a soft dark top band, 1-s fades. Cover = frame 1 (猿 / SARU / SAMURAI MEDITATION
MUSIC above the hat, `assets/saru-short-cover.jpg`). Lines: northernmost monkeys → Nagano hot springs all winter → mother and
baby → samurai stops to rest → 無事是貴人 vertical, ready-made → "SARU — 2 hours on the channel". Music yoroi 1635822
(rejected from the album) from 0:40, −13.5 LUFS. Facts: Japanese macaques are the northernmost non-human primates; Jigokudani (Nagano).

## Short copy
Title:
```
Snow Monkeys Bathe in Hot Springs All Winter 🐒♨️
```
Description:
```
Saru (猿), the monkey. Japanese macaques live farther north than any other monkey on Earth, and in the mountains of Nagano they warm themselves in hot springs all winter. A samurai on a long road stops to rest beside them: buji kore kinin, free of all doing, that is the noble one.

Full 2-hour samurai meditation music on the channel: https://youtu.be/-EX-dzFn9-c

#shorts #snowmonkeys #onsen #samurai #samuraimusic #zenmusic
```
Tags:
```
saru, snow monkeys, japanese macaque, snow monkey hot spring, jigokudani, onsen, nagano, samurai, samurai music, samurai meditation music, japanese zen music, meditation music, shorts
```
Pinned:
```
♨️ 無事是貴人 — free of all doing, that is the noble one. Full 2 hours of SARU here: https://youtu.be/-EX-dzFn9-c 🌿
```
**Upload settings:** Related video → SARU long-form · Playlist "StillWave Shorts" · Not for kids · publish the day after SARU.
