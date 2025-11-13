@echo off
title Video Generator Setup for Windows
color 0A

echo.
echo     🪟 Video Generator Setup for Windows
echo     ====================================
echo.

REM Check if Docker Desktop is installed
docker --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Docker Desktop not found!
    echo.
    echo Please install Docker Desktop:
    echo 1. Go to: https://docker.com/products/docker-desktop
    echo 2. Download Docker Desktop for Windows
    echo 3. Install and start Docker Desktop
    echo 4. Run this setup script again
    echo.
    pause
    exit /b 1
)

echo ✅ Docker Desktop found
echo.

REM Check if Docker is running
docker version >nul 2>&1
if %errorlevel% neq 0 (
    echo ⚠️  Docker Desktop is installed but not running
    echo.
    echo Please start Docker Desktop and run this setup again
    pause
    exit /b 1
)

echo ✅ Docker Desktop is running
echo.

REM Create folder structure
echo 📁 Creating folder structure...
if not exist "input" mkdir "input"
if not exist "input\songs" mkdir "input\songs"
if not exist "input\photos" mkdir "input\photos"
if not exist "output" mkdir "output"
if not exist "examples" mkdir "examples"

REM Create helpful README files
echo 🔧 Creating help files...

echo 🎵 SONGS FOLDER> input\songs\README.txt
echo ===============>> input\songs\README.txt
echo.>> input\songs\README.txt
echo Add your audio files here:>> input\songs\README.txt
echo • MP3, WAV, M4A, AAC, or FLAC format>> input\songs\README.txt
echo • Any number of songs (1, 5, 9, 15, etc.)>> input\songs\README.txt
echo • Files will be processed in alphabetical order>> input\songs\README.txt
echo.>> input\songs\README.txt
echo Tips:>> input\songs\README.txt
echo • Name files: 01-song.mp3, 02-song.mp3 for specific order>> input\songs\README.txt
echo • Avoid special characters in filenames>> input\songs\README.txt
echo • Each song will play in sequence in the final video>> input\songs\README.txt

echo 🖼️  PHOTOS FOLDER> input\photos\README.txt
echo ================>> input\photos\README.txt
echo.>> input\photos\README.txt
echo Add exactly 1 image file here:>> input\photos\README.txt
echo • JPG, JPEG, PNG, or BMP format>> input\photos\README.txt
echo • Recommended: 1920x1080 resolution>> input\photos\README.txt
echo • This will be the background for your entire video>> input\photos\README.txt
echo.>> input\photos\README.txt
echo The image will be scaled/padded to fit 1080p resolution.>> input\photos\README.txt

echo 📹 OUTPUT FOLDER> output\README.txt
echo ===============>> output\README.txt
echo.>> output\README.txt
echo Your generated videos will appear here.>> output\README.txt
echo.>> output\README.txt
echo File format: generated_video_YYYYMMDD_HHMMSS_1080p.mp4>> output\README.txt
echo.>> output\README.txt
echo Video specifications:>> output\README.txt
echo • Resolution: 1920x1080 (1080p)>> output\README.txt
echo • Video codec: H.264>> output\README.txt
echo • Audio codec: AAC 192kbps>> output\README.txt
echo • Frame rate: 1 FPS (optimized for static image)>> output\README.txt
echo • Compatible with all devices and platforms>> output\README.txt

REM Test Docker setup
echo 🧪 Testing Docker setup...
docker-compose --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Docker Compose not available
    echo Please reinstall Docker Desktop
    pause
    exit /b 1
)

echo ✅ Docker Compose ready
echo.

REM Try building the container
echo 🏗️  Building video generator container...
echo    (This may take 2-3 minutes on first run)
echo.

docker-compose build >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Container build failed
    echo Please check your internet connection and try again
    pause
    exit /b 1
)

echo ✅ Container built successfully
echo.
echo 🎉 Setup completed successfully!
echo.
echo Next steps:
echo 1. Add audio files to: input\songs\
echo 2. Add image file to: input\photos\
echo 3. Double-click: windows\RUN_GENERATOR.bat
echo.
echo 🚀 Ready to generate videos!
echo.
pause

