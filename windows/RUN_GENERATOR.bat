@echo off
title Video Generator for Windows
color 0A

echo.
echo     🪟 Video Generator for Windows
echo     ==============================
echo.
echo     ✨ Process ANY number of songs!
echo     ✨ Generate 1080p videos!
echo     ✨ No installation needed!
echo.

REM Check if Docker Desktop is running
docker version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Docker Desktop is not running!
    echo.
    echo Please:
    echo 1. Start Docker Desktop
    echo 2. Wait for "Docker Desktop is running" status
    echo 3. Run this script again
    echo.
    pause
    exit /b 1
)

echo ✅ Docker Desktop is running
echo.

REM Create input/output folders
if not exist "input" mkdir "input"
if not exist "input\songs" mkdir "input\songs"
if not exist "input\photos" mkdir "input\photos"
if not exist "output" mkdir "output"

echo 📁 Folders ready
echo.

REM Count current files
set /a songs=0
set /a photos=0

for %%f in (input\songs\*.mp3 input\songs\*.wav input\songs\*.m4a input\songs\*.aac input\songs\*.flac) do (
    if exist "%%f" set /a songs+=1
)

for %%f in (input\photos\*.jpg input\photos\*.jpeg input\photos\*.png input\photos\*.bmp) do (
    if exist "%%f" set /a photos+=1
)

echo 📊 Current files:
echo    🎵 Songs: %songs%
echo    🖼️  Photos: %photos%
echo.

if %songs% gtr 0 if %photos% gtr 0 (
    echo 🚀 Ready to process %songs% songs!
    echo 📹 Will generate 1080p video
) else (
    echo 💡 Add your files first:
    echo    • Audio files ^(MP3, WAV, M4A, AAC, FLAC^) → input\songs\
    echo    • Image files ^(JPG, PNG, BMP^) → input\photos\
    echo.
    echo Then run this script again!
)

echo.
echo 🎬 Starting video generator container...
echo    ^(This may take 2-10 minutes depending on file count^)
echo    ^(Press Ctrl+C to cancel^)
echo.

REM Run Docker container
docker-compose run --rm video-generator

REM Check if video was created
set video_found=0
for %%f in (output\*.mp4) do set video_found=1

if %video_found%==1 (
    echo.
    echo 🎉 SUCCESS! Video generated!
    echo 📹 Check the 'output' folder for your video
    echo 📁 Location: %CD%\output\
    echo.
    echo Video specs:
    echo    • Resolution: 1920x1080 ^(1080p^)
    echo    • Format: MP4 ^(H.264 + AAC^)
    echo    • Quality: Optimized for web/social media
) else (
    echo.
    echo ⚠️  No new video found in output folder
    echo Check the logs above for any errors
)

echo.
echo 🏁 Process completed!
echo.
pause
