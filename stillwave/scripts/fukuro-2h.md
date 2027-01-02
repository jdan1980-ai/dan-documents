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
