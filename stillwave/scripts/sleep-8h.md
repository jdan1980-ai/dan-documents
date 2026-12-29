# 8-hour sleep compilation (Musicful bank)

Audio: `tools/sleep_compilation.py`, 8 parts of 1 h (74 tracks, second pass reshuffled).
Picture: `assets/sleep8h-intro.jpg` for the first 2 minutes, then fade to black. Thumbnail: `assets/sleep8h-thumb.jpg`.
Keywords and title scores: vidIQ, 2026-12-24.

## Title (vidIQ 96/100)
```
Japanese Sleep Music, Black Screen — A Quiet Winter Night in Japan (8 Hours)
```
## A/B title (vidIQ 94/100)
```
Japanese Sleep Music, Black Screen — Fall Asleep Like a Samurai (8 Hours)
```
## Description
```
Japanese sleep music with a black screen: 8 hours of calm samurai meditation music for deep sleep.

The picture stays for the first two minutes, then the screen fades to black, so no light disturbs you. Soft Japanese flute, koto and slow deep drones. No drums, no vocals, one quiet level from the first minute to the last.

Use this black screen sleep music to fall asleep, to rest with insomnia, for night meditation or quiet night work.

眠 (nemuri) means sleep. Good night.

#japanesesleepmusic #blackscreen #sleepmusic #deepsleep #japanesemusic #zenmusic #8hourssleepmusic
```
## Tags (in this order)
```
black screen sleep music,japanese sleep music,sleep music black screen,8 hours sleep music,sleep music,deep sleep music,japanese music,japanese zen music,japanese flute music,japanese meditation music,koto music,japanese ambient music,traditional japanese music,relaxing japanese music,zen sleep music,relaxing sleep music,calming sleep music,music for sleep,sleep meditation music,meditation music,black screen
```
## Pinned comment
```
眠 Good night. What time did you press play? 🌙

🔥 If this music helps you rest, please Hype this video — it helps our small channel reach more people.
```
## Translations (title / description)

### Japanese
```
日本の睡眠音楽・黒い画面 — 静かな日本の冬の夜（8時間）
```
```
深い眠りのための静かな和風音楽8時間。最初の2分のあと画面は暗くなります。歌も太鼓もありません。
```
### Spanish
```
Música japonesa para dormir, pantalla negra — una tranquila noche de invierno en Japón (8 horas)
```
```
8 horas de música japonesa tranquila para un sueño profundo. Tras dos minutos la pantalla se vuelve negra.
```
### Portuguese (Brazil)
```
Música japonesa para dormir, tela preta — uma noite calma de inverno no Japão (8 horas)
```
```
8 horas de música japonesa calma para um sono profundo. Depois de dois minutos a tela fica preta.
```
### Korean
```
일본 수면 음악, 검은 화면 — 일본의 고요한 겨울밤 (8시간)
```
```
깊은 잠을 위한 잔잔한 일본 음악 8시간. 처음 2분 후 화면이 어두워집니다.
```
### German
```
Japanische Einschlafmusik, schwarzer Bildschirm — eine stille Winternacht in Japan (8 Std.)
```
```
8 Stunden ruhige japanische Musik für tiefen Schlaf. Nach zwei Minuten wird der Bildschirm schwarz.
```
### French
```
Musique japonaise pour dormir, écran noir — une paisible nuit d'hiver au Japon (8 h)
```
```
8 heures de musique japonaise paisible pour un sommeil profond. Après deux minutes, l'écran devient noir.
```
### Russian
```
Японская музыка для сна, чёрный экран — тихая зимняя ночь в Японии (8 часов)
```
```
8 часов спокойной японской музыки для глубокого сна. Через две минуты экран гаснет.
```
### Indonesian
```
Musik Tidur Jepang, Layar Hitam — Malam Musim Dingin yang Tenang di Jepang (8 Jam)
```
```
8 jam musik Jepang yang tenang untuk tidur nyenyak. Setelah dua menit layar menjadi hitam.
```
### Polish
```
Japońska muzyka do snu, czarny ekran — cicha zimowa noc w Japonii (8 godz.)
```
```
8 godzin spokojnej japońskiej muzyki do głębokiego snu. Po dwóch minutach ekran gaśnie.
```
### Hebrew
```
מוזיקה יפנית לשינה, מסך שחור — לילה חורפי שקט ביפן (8 שעות)
```
```
8 שעות של מוזיקה יפנית שקטה לשינה עמוקה. אחרי שתי דקות המסך מחשיך.
```
### Ukrainian
```
Японська музика для сну, чорний екран — тиха зимова ніч у Японії (8 годин)
```
```
8 годин спокійної японської музики для глибокого сну. Через дві хвилини екран гасне.
```

## Assembly on the user's PC (fast method — use this one)
The PC encodes 1080p at only ~2x (8 h single pass took ~3.5 h). Encode 2 min of picture and 1 min of black once, then join by stream copy (about 5–10 min). PowerShell, in the folder with the parts, `sleep8h-intro.jpg` and `list.txt`:
```
ffmpeg -y -loop 1 -framerate 10 -i sleep8h-intro.jpg -t 120 -vf "scale=1920:1080,format=yuv420p,fade=t=out:st=114:d=6" -c:v libx264 -preset veryfast -tune stillimage -crf 23 a.mp4
ffmpeg -y -loop 1 -framerate 10 -i sleep8h-intro.jpg -t 60 -vf "scale=1920:1080,format=yuv420p,drawbox=color=black:t=fill" -c:v libx264 -preset veryfast -tune stillimage -crf 23 b.mp4
@("file 'a.mp4'") + (1..478 | % { "file 'b.mp4'" }) | Set-Content -Encoding ascii video.txt
ffmpeg -y -f concat -safe 0 -i video.txt -f concat -safe 0 -i list.txt -map 0:v -map 1:a -c copy -t 28800 -movflags +faststart sleep8h_fast.mp4
```
