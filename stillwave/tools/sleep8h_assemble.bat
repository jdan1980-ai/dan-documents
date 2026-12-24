@echo off
rem 8-hour sleep video: 2 min of picture, then black screen. Put this file next to the 8 parts and the picture.
cd /d "%~dp0"
if exist "sleep8h-intro.jpg.jpg" if not exist "sleep8h-intro.jpg" ren "sleep8h-intro.jpg.jpg" "sleep8h-intro.jpg"
if exist "CHAS_8_iz_8.mp3" if not exist "SLEEP_8h_part8.mp3" ren "CHAS_8_iz_8.mp3" "SLEEP_8h_part8.mp3"
if not exist "sleep8h-intro.jpg" (echo NO PICTURE: sleep8h-intro.jpg & goto fail)
for /L %%i in (1,1,8) do if not exist "SLEEP_8h_part%%i.mp3" (echo NO AUDIO: SLEEP_8h_part%%i.mp3 & goto fail)

echo STEP 1 of 3: picture, 2 minutes
ffmpeg -v error -stats -y -loop 1 -framerate 10 -i sleep8h-intro.jpg -t 120 -vf "scale=1920:1080,format=yuv420p,fade=t=out:st=114:d=6" -c:v libx264 -preset veryfast -tune stillimage -crf 23 a.mp4 || goto fail
echo STEP 2 of 3: black screen
ffmpeg -v error -stats -y -loop 1 -framerate 10 -i sleep8h-intro.jpg -t 60 -vf "scale=1920:1080,format=yuv420p,drawbox=color=black:t=fill" -c:v libx264 -preset veryfast -tune stillimage -crf 23 b.mp4 || goto fail

(for /L %%i in (1,1,8) do echo file 'SLEEP_8h_part%%i.mp3') > list.txt
(
echo file 'a.mp4'
for /L %%i in (1,1,478) do echo file 'b.mp4'
) > video.txt

echo STEP 3 of 3: joining 8 hours
ffmpeg -v error -stats -y -f concat -safe 0 -i video.txt -f concat -safe 0 -i list.txt -map 0:v -map 1:a -c copy -t 28800 -movflags +faststart sleep8h_fast.mp4 || goto fail
del a.mp4 b.mp4 video.txt
echo.
echo DONE: sleep8h_fast.mp4
pause
exit /b 0

:fail
echo.
echo ERROR. Take a screenshot of this window.
pause
exit /b 1
