# FUKURO 梟, самурай и сова (музыка, 2 часа)

- **Выход:** среда 13 января 2027, 19:00 по Израилю (план). Шортс 14 января.
- **Музыка:** банк 2027-01, fukuro, 10 треков, 38 минут: 1669132–1669141. Перед сборкой отобрать самые ровные.
- **Сюжет:** самурай идёт ночью через лес с фонарём. Сова следит за ним со старого кедра. Он садится и гасит фонарь. В темноте сова подлетает и садится рядом. Под утро её нет, осталось одно перо.
- **Отличие от соседних видео:** ночь, туман и иней вместо снега (SHIKA, SARU) и пещеры (MUSASHI).
- **Сова:** длиннохвостая неясыть, по-японски фукуро. Круглая голова без «ушек», чёрные глаза.

- **Главная картинка выбрана 2.01.2027:** `assets/fukuro-source.jpg`, круглый бумажный фонарь. Референс для кадров 2–8. Обложка: `assets/fukuro-thumb.jpg`, ждёт согласия.

- **Все 8 кадров приняты 2.01.2027:** `assets/fukuro-frames/`. Порядок в видео: 1 главная, 2 тропа, 3 ветка, 4 фонарь погас, 5 полёт, 7 глаза, 6 вдвоём, 8 перо; по 30 с, круг 4 минуты. Мелочь: в кадре 8 у каменного фонаря есть круглая верхушка, в кадрах 1 и 6 её нет.
- **Видео, версия 3 (2.01.2027):** `assets/fukuro-mist.py`. Пользователь отказался от версии 2: сову, самурая и ветки не оживлять, выглядит плохо. Двигаются только туман и мерцание огня.
- **Видео, версия 2, отклонена:** `assets/fukuro-live.py`, по просьбе пользователя больше жизни: слои и глубина, туман между деревьями, мерцание фонаря, дым, дыхание, качание папоротника, сова моргает и двигает крыльями. Первая версия `assets/fukuro-cyc.py` показалась просто картинками. **Надпись:** `assets/fukuro-itcho-nakazu-overlay.png`, 一鳥不鳴山更幽, строка поэта Ван Аньши (XI век), в Японии её пишут на свитках для чайной комнаты.
- **Музыка, отбор по замеру:** 1669136, 135, 133, 138, 141, 140, 139, все в одном ладу от ре, круг около 26 минут. Без 134 и 137 (другая тональность) и 132 (самое резкое вступление нот). Ждёт согласия.

- **Звук леса поверх музыки (просьба пользователя 2.01.2027):** `assets/fukuro-forest.py`. Библиотека vidIQ: nature-wind-through-trees-11520, nature-quiet-snowy-woods-0755, сова nature-owl-hoot-7034. Не брать: 0760 (слышны шаги), 7473 (щелчки), 0759 (летние сверчки). Пробы: только ветер и ветер с далёкой совой. Лес на 18 LU тише музыки. Условия использования библиотеки не проверены.
- **Сдача:** круг видео 20 минут (повторить 5 раз), концовка 20 минут, звук 2 часа, надпись PNG.

- **2.01.2027, отзыв на версию 3:** огонь нормально, туман не понравился. Новый туман `assets/fukuro-mist2.py`: 1 низкий, стелется по земле; 2 тонкие полосы между деревьями. Ждём выбора. Сову в первых пробах не было слышно, в пробе C она на 2–6 дБ громче музыки в своей полосе частот.

- **Решено 2.01.2027:** туман 2 (тонкие полосы между деревьями), сова остаётся, на 2,5 дБ тише пробы C, 11 раз за 2 часа. Звук собирает `assets/fukuro-aud.py`, картинку `assets/fukuro-mist2.py`.

- **Собрано и отправлено 2.01.2027:** круг 20 минут (5 раз), концовка 20 минут, звук 2 часа (−16 LUFS), надпись, обложка. Сова на 1:42, 11:18, 22:04, 31:28, 42:14, 53:46, 1:03:22, 1:14:13, 1:25:26, 1:36:41, 1:48:16. Ждём ссылку на YouTube: добавить видео в `tools/youtube-translations.gs`.

## Кадры, 16:9

### 1. Главная картинка, она же обложка
Без референса. Сделайте 4 варианта и пришлите мне, выберем один. По нему делаем остальные.
```
Ultra-realistic cinematic photograph, 16:9 horizontal, 4K. Deep night in an old Japanese cedar forest in winter. A samurai sits on a low mossy stone at the foot of a huge old cedar, right of centre, turned slightly to the left. He is about fifty, with a calm weathered face, black and grey hair tied back in a simple topknot, short grey beard. He wears a dark charcoal kimono and dark hakama trousers, two sheathed swords at his left hip. On a mossy stone lantern right beside him, at the height of his shoulder, sits a large Ural owl, looking straight into the camera. The owl has a round head with no ear tufts, a pale grey heart-shaped face, solid black eyes and grey-brown streaked feathers. The man looks at the owl quietly.

Cold silver blue moonlight falls through the trees and outlines the owl and the man's shoulder. A small paper lantern on the ground gives one soft warm golden glow from below. Thin mist between the trunks, frost on the moss and ferns. The man and the owl are large in the frame and fill most of its height. The left third of the image is very dark, almost empty forest.

Deep blacks, cold silver blue and one warm gold light, high contrast, sharp focus on the owl's face and the man's face, quiet and watchful mood. Exactly one man, exactly one owl, exactly two sheathed swords, natural hands with five fingers. No snow on the ground, no moon in the frame, no text, no letters, no watermark.
```

### 2. Дорога с фонарём
Приложите выбранную главную картинку.
```
Use the attached image as a reference for the man, his hair, his clothes, the forest, the light and the colours. Create a new image.

Ultra-realistic cinematic wide photograph, 16:9 horizontal, 4K. Deep winter night in an old cedar forest. The same samurai walks away from the camera along a narrow forest path with old mossy stone steps. We see him directly from behind: his back, his tied hair, both heels. His head, body and feet all point away from the camera. He holds a small round paper lantern on a short wooden stick in his right hand, and it throws a warm golden circle on the steps and the nearest trunks. Two sheathed swords at his left hip. He is small, right of centre, among huge black cedar trunks that rise out of the frame.

Thin mist, frost on the ferns, cold blue moonlight far behind the trees. The left third is almost black. Quiet, lonely, watchful mood. Exactly one man, exactly one lantern, exactly two sheathed swords. No owl, no snow on the ground, no moon in the frame, no text, no letters, no watermark.
```

### 3. Сова на кедре
Приложите главную картинку.
```
Use the attached image as a reference for the owl, the forest, the light and the colours. Create a new image.

Ultra-realistic cinematic wildlife photograph, 16:9 horizontal, 4K. The same Ural owl sits high on a thick frosted branch of an old cedar, right of centre, seen slightly from below. Round head with no ear tufts, pale grey heart-shaped face, solid black eyes, grey-brown streaked feathers, both feet on the branch. It looks down to the lower left, as if it is following someone on the path. From far below a very faint warm golden glow touches the feathers of its chest. Cold silver blue moonlight outlines its head and back.

Dark blurred trunks and thin mist behind, the left third almost black. Shallow depth of field, sharp focus on the eyes and the face. Still and watchful mood. Exactly one owl, no people, no buildings, no snow, no moon in the frame, no text, no letters, no watermark.
```

### 4. Фонарь погас
Приложите главную картинку.
```
Use the attached image as a reference for the man, his face, his hair, his clothes, the forest and the lantern. Create a new image.

Ultra-realistic cinematic photograph, 16:9 horizontal, 4K. The same samurai sits on the low mossy stone at the foot of the old cedar and leans forward, his face and body turned to the left. In front of him on the ground stands the same large round white paper lantern from the reference image, the same size: as tall as his leg from the foot to the knee, and wider than his head. It has just gone out. Only a last dim orange ember glows deep inside the paper, and a thin thread of pale smoke rises from the open top. He rests one hand on the black top rim of the lantern and quietly watches the smoke. His other hand lies on his knee.

The last weak warm light touches his fingers and the lower part of his sleeve. His face is already lit by cold silver blue moonlight. The forest behind is blue and black with thin mist and frost on the ferns. He is right of centre, the left third is very dark. Sharp focus on his face, his hand and the smoke. Tender, quiet mood.

Exactly one man, two natural hands with five fingers each, exactly two sheathed swords at his left hip, exactly one large lantern standing on the ground. No lantern in his hands, no open flame, no owl, no snow on the ground, no moon in the frame, no text, no letters, no watermark.
```

### 5. Сова летит
Приложите главную картинку.
```
Use the attached image as a reference for the owl, the forest, the light and the colours. Create a new image.

Ultra-realistic cinematic wildlife photograph, 16:9 horizontal, 4K. The same Ural owl glides silently between huge black cedar trunks at night, flying towards the lower left. Both wings are fully open and wide, with clear dark bars on the long soft feathers, body level, feet tucked in. Round head with no ear tufts, pale grey heart-shaped face, solid black eyes looking ahead. Cold silver blue moonlight shines through the edges of its wing feathers.

The owl is right of centre and large in the frame. Thin mist, dark blurred trees behind, the left third almost black. Sharp focus on the face and the nearer wing, no motion blur on the head. Silent, weightless mood. Exactly one owl with exactly two wings, no people, no lantern, no snow, no moon in the frame, no text, no letters, no watermark.
```

### 6. Вдвоём в темноте
Приложите главную картинку.
```
Use the attached image as a reference for the man, his hair, his clothes, the owl, the forest, the light and the colours. Create a new image.

Ultra-realistic cinematic wide photograph, 16:9 horizontal, 4K. Deep winter night in the cedar forest, no lamp is burning, only cold moonlight. The same samurai sits on the low mossy stone, seen directly from behind, looking out into a misty clearing between the trees. His head, back and legs all face away from the camera. Beside him, to his right, the same Ural owl sits on the mossy stone lantern, also seen from behind, looking the same way. The two dark shapes are close together, outlined with thin silver blue light. The unlit paper lantern stands on the ground next to him.

They are right of centre and fill about half of the image height. Soft glowing mist in the clearing in front of them, black trunks on both sides, the left third very dark. Peaceful, companionable silence. Exactly one man, exactly one owl, exactly two sheathed swords. No fire, no warm light, no snow on the ground, no moon in the frame, no text, no letters, no watermark.
```

### 7. Глаза совы, крупно
Приложите главную картинку.
```
Use the attached image as a reference for the owl, the light and the colours. Create a new image.

Ultra-realistic cinematic extreme close-up photograph, 16:9 horizontal, 4K. The face of the same Ural owl at night, right of centre, looking straight into the camera. Round head with no ear tufts, pale grey heart-shaped face with fine feather rings, solid black eyes, small yellowish beak half hidden in feathers. A tiny warm point of lantern light is reflected in each black eye. Cold silver blue moonlight comes from the left side and shows every fine feather, with a few tiny drops of dew on them.

The background is completely black and out of focus, the left third is empty darkness. Very shallow depth of field, sharp focus on the eyes. Calm, wise, unblinking mood. Exactly one owl, exactly two eyes, no orange or yellow eyes, no people, no text, no letters, no watermark.
```

### 8. Утро, перо
Приложите главную картинку.
```
Use the attached image as a reference for the mossy stone lantern, the forest and the style. Create a new image.

Ultra-realistic cinematic close-up photograph, 16:9 horizontal, 4K. Early winter dawn in the cedar forest. On top of the old mossy stone lantern lies one single owl feather, grey-brown with clear dark bars, its edge lightly covered with frost. The first pale light comes from the right through the mist, soft grey blue with a hint of warm gold on the edge of the feather. Behind it, far out of focus, the path between the cedars disappears into the mist.

The stone lantern is right of centre, the left third is dark and empty. Shallow depth of field, sharp focus on the feather and the frost. Quiet, a little sad, peaceful mood. Exactly one feather, no owl, no people, no sun in the frame, no snow, no text, no letters, no watermark.
```

# Тексты для YouTube

vidIQ 2.01.2027: night sounds 1,09 млн в месяц, конкуренция 29; japanese flute music 51 тыс., 28; owl sounds 48 тыс., 26; night nature sounds 48 тыс., 19, растёт.

## Название
```
Japanese Flute Music & Night Sounds for Deep Sleep — FUKURO | The Owl and the Samurai (2 Hours)
```

## Запасное название для A/B
```
Samurai Meditation Music for Sleep — FUKURO (梟) | An Owl in the Night Forest (2 Hours)
```

## Описание
```
Japanese flute music with night sounds for deep sleep: 2 hours of shakuhachi and koto in a cedar forest, with quiet wind and an owl calling now and then from far away.

New Japanese Zen music comes out here every week, along with a sleep story set in old Japan. Subscribe if you want the next one: https://www.youtube.com/@stillwavezen?sub_confirmation=1

Listen next: SHIKA, 3 hours with a deer in the first snow: https://youtu.be/Aip-RhENpnE

A samurai walks through the forest at night with a paper lantern. An owl watches him from an old cedar. He sits down, the candle goes out, and he doesn't light it again. He just stays there in the dark. After a while the owl flies down and sits next to him. In the morning there is one feather left on the stone.

一鳥不鳴山更幽 (itchō nakazu, yama sara ni yū): not one bird calls, and the mountain is quieter still. It's a line by the Chinese poet Wang Anshi, and in Japan people hang it in tea rooms.

Fukurō (梟) is the Japanese word for owl. It can also be written 不苦労, "no hardship", so owls are kept at home as a lucky charm.

Good for:
- falling asleep, with the volume low
- seated meditation and slow breathing
- late work, study and reading

0:00 Lantern on the Path
4:10 Old Cedars
7:57 The Owl Looks Down
11:34 The Flame Goes Out
15:32 Silent Wings
19:08 Two in the Dark
22:28 One Feather at Dawn
(the album repeats until 2:00:00)

More from StillWave Zen:
MUSHIN, Japanese Zen music for deep focus: https://youtu.be/CamT9sohYQM
OKAMI, samurai music for night calm: https://youtu.be/ujYOkplvF-k

The pictures were made with AI.

#japaneseflutemusic #nightsounds #sleepmusic #samuraimusic #zenmusic
```

## Теги
```
japanese flute music,night sounds,deep sleep music,sleep music,owl sounds,owl sounds at night,night nature sounds,nature sleep sounds,samurai meditation music,samurai music,japanese zen music,japanese meditation music,zen music,meditation music,shakuhachi music,koto music,traditional japanese music,japanese ambient music,forest sounds,calm music,relaxing music,fukuro,stillwave zen
```

## Закреплённый комментарий
```
The owl calls 11 times in these two hours, always from far away. Which one did you hear last before you fell asleep?

There's new music here every week and a sleep story set in old Japan. If you liked this one, press Hype under the video. It's free, but it only works for the first seven days.
```

## Переводы

### Japanese (ja)

```
尺八と夜の森の音で眠る｜梟 FUKURO 侍とふくろう（2時間）睡眠用・瞑想・作業用
```

```
侍が提灯を持って夜の森を歩いています。古い杉の上から、一羽のふくろうが見ています。侍は腰をおろし、ろうそくの火が消えても、つけ直しません。ただ暗い中に座っています。しばらくすると、ふくろうが降りてきて隣にとまりました。

尺八と琴のゆっくりした音楽に、静かな風の音と、ときどき遠くで鳴くふくろうの声を重ねた2時間。眠る前に、瞑想に、夜の作業に。歌は入っていません。

毎週、新しい和の禅音楽を公開しています。よかったらチャンネル登録してください。

#睡眠用BGM #尺八 #samuraimusic #zenmusic
```

### Spanish (es)

```
Flauta japonesa y sonidos de la noche para dormir | El búho y el samurái — FUKURO (2 horas)
```

```
Un samurái camina de noche por el bosque con un farol de papel. Un búho lo mira desde un cedro viejo. Él se sienta, la vela se apaga y no la vuelve a encender. Se queda ahí, a oscuras. Al rato, el búho baja y se posa a su lado.

Dos horas de flauta shakuhachi y koto, con viento suave y un búho que canta de vez en cuando a lo lejos. Para dormir, meditar o trabajar de noche. Sin voces.

Cada semana hay música zen japonesa nueva. Suscríbete si quieres escuchar la próxima.

#musicaparadormir #flautajaponesa #samuraimusic #zenmusic
```

### Portuguese (pt)

```
Flauta japonesa e sons da noite para dormir | A coruja e o samurai — FUKURO (2 horas)
```

```
Um samurai caminha à noite pela floresta com uma lanterna de papel. Uma coruja olha para ele do alto de um cedro. Ele se senta, a vela apaga e ele não acende de novo. Fica ali, no escuro. Depois de um tempo, a coruja desce e pousa do lado dele.

Duas horas de flauta shakuhachi e koto, com vento leve e uma coruja que canta de vez em quando, bem longe. Para dormir, meditar ou trabalhar à noite. Sem vocais.

Toda semana tem música zen japonesa nova. Se inscreva para ouvir a próxima.

#musicaparadormir #flautajaponesa #samuraimusic #zenmusic
```

### Korean (ko)

```
일본 피리와 밤의 숲 소리 | 부엉이와 사무라이 FUKURO (2시간) 수면, 명상
```

```
사무라이가 종이 등불을 들고 밤의 숲을 걷습니다. 오래된 삼나무 위에서 부엉이 한 마리가 그를 지켜봅니다. 그가 자리에 앉자 촛불이 꺼지고, 그는 다시 켜지 않습니다. 그냥 어둠 속에 앉아 있습니다. 얼마 뒤 부엉이가 내려와 곁에 앉습니다.

샤쿠하치와 고토에 잔잔한 바람 소리, 가끔 멀리서 들리는 부엉이 소리를 더한 2시간입니다. 잠들기 전에, 명상할 때, 밤에 일할 때 틀어 두세요. 노래는 없습니다.

매주 새로운 일본 선 음악이 올라옵니다. 다음 음악도 듣고 싶다면 구독해 주세요.

#수면음악 #명상음악 #samuraimusic #zenmusic
```

### German (de)

```
Japanische Flöte & Nachtgeräusche zum Einschlafen | Die Eule und der Samurai — FUKURO (2 Std.)
```

```
Ein Samurai geht nachts mit einer Papierlaterne durch den Wald. Von einer alten Zeder aus schaut ihm eine Eule zu. Er setzt sich hin, die Kerze geht aus, und er zündet sie nicht wieder an. Er bleibt einfach im Dunkeln sitzen. Nach einer Weile kommt die Eule herunter und setzt sich neben ihn.

Zwei Stunden Shakuhachi-Flöte und Koto, dazu leiser Wind und ab und zu eine Eule in der Ferne. Zum Einschlafen, Meditieren oder für späte Arbeit. Ohne Gesang.

Jede Woche gibt es hier neue japanische Zen-Musik. Abonniere den Kanal, wenn du die nächste hören möchtest.

#Einschlafmusik #Nachtgeräusche #samuraimusic #zenmusic
```

### French (fr)

```
Flûte japonaise et sons de la nuit pour dormir | La chouette et le samouraï — FUKURO (2 h)
```

```
Un samouraï traverse la forêt de nuit avec une lanterne en papier. Du haut d'un vieux cèdre, une chouette le regarde. Il s'assoit, la bougie s'éteint et il ne la rallume pas. Il reste là, dans le noir. Au bout d'un moment, la chouette descend et se pose à côté de lui.

Deux heures de flûte shakuhachi et de koto, avec un vent léger et une chouette qu'on entend de temps en temps, au loin. Pour dormir, méditer ou travailler tard. Sans voix.

Il y a de la nouvelle musique zen japonaise chaque semaine. Abonnez-vous si vous voulez entendre la prochaine.

#musiquepourdormir #flutejaponaise #samuraimusic #zenmusic
```

### Russian (ru)

```
Японская флейта и звуки ночного леса для сна | Сова и самурай — FUKURO (2 часа)
```

```
Самурай идёт по ночному лесу с бумажным фонарём. Со старого кедра за ним следит сова. Он садится, свеча гаснет, и он её больше не зажигает. Просто сидит в темноте. Через какое-то время сова слетает вниз и садится рядом.

Два часа флейты сякухати и кото, тихий ветер и сова, которая изредка ухает вдалеке. Чтобы уснуть, помедитировать или спокойно поработать ночью. Без вокала.

Каждую неделю здесь выходит новая японская дзен-музыка. Подпишитесь, если хотите услышать следующую.

#музыкадлясна #звукиприроды #samuraimusic #zenmusic
```

### Indonesian (id)

```
Seruling Jepang & suara malam untuk tidur | Burung hantu dan samurai — FUKURO (2 Jam)
```

```
Seorang samurai berjalan malam-malam di hutan sambil membawa lentera kertas. Dari atas pohon cedar tua, seekor burung hantu memperhatikannya. Dia duduk, lilinnya padam, dan dia tidak menyalakannya lagi. Dia diam saja dalam gelap. Tidak lama kemudian burung hantu itu turun dan hinggap di sampingnya.

Dua jam seruling shakuhachi dan koto, dengan angin pelan dan suara burung hantu sesekali dari kejauhan. Untuk tidur, meditasi, atau kerja malam. Tanpa vokal.

Setiap minggu ada musik zen Jepang baru di sini. Subscribe kalau ingin mendengar yang berikutnya.

#musiktidur #suaramalam #samuraimusic #zenmusic
```

### Polish (pl)

```
Japoński flet i odgłosy nocy do snu | Sowa i samuraj — FUKURO (2 godz.)
```

```
Samuraj idzie nocą przez las z papierową latarnią. Ze starego cedru patrzy na niego sowa. Siada, świeca gaśnie, a on już jej nie zapala. Po prostu siedzi w ciemności. Po chwili sowa zlatuje na dół i siada obok niego.

Dwie godziny fletu shakuhachi i koto, cichy wiatr i sowa, która czasem odzywa się z daleka. Do snu, medytacji albo nocnej pracy. Bez wokalu.

Co tydzień pojawia się tu nowa japońska muzyka zen. Zasubskrybuj, jeśli chcesz usłyszeć następną.

#muzykadosnu #odgłosynatury #samuraimusic #zenmusic
```

### Hebrew (he)

```
חליל יפני וצלילי לילה לשינה | הינשוף והסמוראי — FUKURO (שעתיים)
```

```
סמוראי הולך בלילה ביער עם פנס נייר. מלמעלה, מארז עתיק, ינשוף מסתכל עליו. הוא מתיישב, הנר כבה, והוא לא מדליק אותו שוב. פשוט יושב בחושך. אחרי כמה זמן הינשוף יורד ונעמד לידו.

שעתיים של חליל שאקוהאצ'י וקוטו, עם רוח שקטה וינשוף שקורא מדי פעם מרחוק. לשינה, למדיטציה או לעבודה בלילה. בלי שירה.

בכל שבוע עולה כאן מוזיקת זן יפנית חדשה. תירשמו לערוץ אם בא לכם לשמוע את הבאה.

#מוזיקהלשינה #צלילילילה #samuraimusic #zenmusic
```

### Ukrainian (uk)

```
Японська флейта і звуки нічного лісу для сну | Сова і самурай — FUKURO (2 години)
```

```
Самурай іде нічним лісом із паперовим ліхтарем. Зі старого кедра за ним стежить сова. Він сідає, свічка гасне, і він її більше не запалює. Просто сидить у темряві. За якийсь час сова злітає вниз і сідає поруч.

Дві години флейти сякухаті й кото, тихий вітер і сова, яка зрідка пугукає вдалині. Щоб заснути, помедитувати або спокійно попрацювати вночі. Без вокалу.

Щотижня тут виходить нова японська дзен-музика. Підпишіться, якщо хочете почути наступну.

#музикадлясну #звукиприроди #samuraimusic #zenmusic
```

## Шортс, 14 января 2027, 04:00 по Израилю
31 секунда, 1080×1920. Кадры `assets/fukuro-short/`, туман и свет фонаря как в длинном видео, фонарь гаснет в кадре, в начале ухает сова. Надписи: An owl followed him all night. / He had one lantern. / Then it went out. / He didn't light it again. / So the owl came down. / They sat there until morning. / The owl left one feather. Ждёт согласия.

### Название шортса
```
An Owl Followed This Samurai All Night
```
### Описание шортса
```
He walked into the forest with one lantern. When it went out, he didn't light it again, and the owl came down and sat next to him.

2 hours of Japanese flute and night forest sounds for sleep: ССЫЛКА

#owl #samurai #japan #sleepmusic #shorts
```
### Теги шортса
```
owl, samurai, japanese owl, fukuro, samurai story, night forest, night sounds, japanese flute music, sleep music, samurai meditation music, japanese zen music, zen, stillwave zen
```
### Комментарий под шортсом
```
Would you have lit the lantern again? The full 2 hours with the owl are here: ССЫЛКА
```
