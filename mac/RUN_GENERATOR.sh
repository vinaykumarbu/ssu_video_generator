#!/bin/bash
# RUN_GENERATOR.sh - Mac Video Generator Launcher

clear
echo "🍎 Video Generator for macOS"
echo "============================"
echo
echo "✨ Process ANY number of songs!"
echo "✨ Generate 1080p videos!"
echo "✨ No installation needed!"
echo

# Check if Docker is running
if ! docker version >/dev/null 2>&1; then
    echo "❌ Docker Desktop is not running!"
    echo
    echo "Please:"
    echo "1. Start Docker Desktop"
    echo "2. Wait for 'Docker Desktop is running' status"
    echo "3. Run this script again"
    echo
    read -p "Press Enter to exit..."
    exit 1
fi

echo "✅ Docker Desktop is running"
echo

# Create input/output folders
mkdir -p input/songs input/photos output

echo "📁 Folders ready"
echo

# Count current files
songs=$(find input/songs -name "*.mp3" -o -name "*.wav" -o -name "*.m4a" -o -name "*.aac" -o -name "*.flac" 2>/dev/null | wc -l | tr -d ' ')
photos=$(find input/photos -name "*.jpg" -o -name "*.jpeg" -o -name "*.png" -o -name "*.bmp" 2>/dev/null | wc -l | tr -d ' ')

echo "📊 Current files:"
echo "   🎵 Songs: $songs"
echo "   🖼️  Photos: $photos"
echo

if [ $songs -gt 0 ] && [ $photos -gt 0 ]; then
    echo "🚀 Ready to process $songs songs!"
    echo "📹 Will generate 1080p video"
else
    echo "💡 Add your files first:"
    echo "   • Audio files (MP3, WAV, M4A, AAC, FLAC) → input/songs/"
    echo "   • Image files (JPG, PNG, BMP) → input/photos/"
    echo
    echo "Then run this script again!"
fi

echo
echo "🎬 Starting video generator container..."
echo "   (This may take 2-10 minutes depending on file count)"
echo "   (Press Ctrl+C to cancel)"
echo

# Run Docker container
docker-compose run --rm video-generator

# Check if video was created
if [ -n "$(find output -name "*.mp4" -newer input 2>/dev/null)" ]; then
    echo
    echo "🎉 SUCCESS! Video generated!"
    echo "📹 Check the 'output' folder for your video"
    echo "📁 Location: $(pwd)/output/"
    echo
    echo "Video specs:"
    echo "   • Resolution: 1920x1080 (1080p)"
    echo "   • Format: MP4 (H.264 + AAC)"
    echo "   • Quality: Optimized for web/social media"
else
    echo
    echo "⚠️  No new video found in output folder"
    echo "Check the logs above for any errors"
fi

echo
echo "🏁 Process completed!"
echo
read -p "Press Enter to exit..."
