#!/bin/bash
# SETUP.sh - Mac Setup Script

clear
echo "🍎 Video Generator Setup for macOS"
echo "==================================="
echo

# Check if Docker Desktop is installed
if ! command -v docker &> /dev/null; then
    echo "❌ Docker Desktop not found!"
    echo
    echo "Please install Docker Desktop:"
    echo "1. Go to: https://docker.com/products/docker-desktop"
    echo "2. Download Docker Desktop for Mac"
    echo "3. Install and start Docker Desktop"
    echo "4. Run this setup script again"
    echo
    read -p "Press Enter to exit..."
    exit 1
fi

echo "✅ Docker Desktop found"

# Check if Docker is running
if ! docker version >/dev/null 2>&1; then
    echo "⚠️  Docker Desktop is installed but not running"
    echo
    echo "Please start Docker Desktop and run this setup again"
    read -p "Press Enter to exit..."
    exit 1
fi

echo "✅ Docker Desktop is running"
echo

# Make scripts executable
echo "🔧 Setting up permissions..."
chmod +x mac/RUN_GENERATOR.sh
chmod +x mac/SETUP.sh

# Create folder structure
echo "📁 Creating folder structure..."
mkdir -p input/songs input/photos output examples

# Create helpful README files
cat > input/songs/README.txt << 'EOF'
🎵 SONGS FOLDER
===============

Add your audio files here:
• MP3, WAV, M4A, AAC, or FLAC format
• Any number of songs (1, 5, 9, 15, etc.)
• Files will be processed in alphabetical order

Tips:
• Name files: 01-song.mp3, 02-song.mp3 for specific order
• Avoid special characters in filenames
• Each song will play in sequence in the final video
EOF

cat > input/photos/README.txt << 'EOF'
🖼️  PHOTOS FOLDER
================

Add exactly 1 image file here:
• JPG, JPEG, PNG, or BMP format
• Recommended: 1920x1080 resolution
• This will be the background for your entire video

The image will be scaled/padded to fit 1080p resolution.
EOF

cat > output/README.txt << 'EOF'
📹 OUTPUT FOLDER
===============

Your generated videos will appear here.

File format: generated_video_YYYYMMDD_HHMMSS_1080p.mp4

Video specifications:
• Resolution: 1920x1080 (1080p)
• Video codec: H.264
• Audio codec: AAC 192kbps
• Frame rate: 1 FPS (optimized for static image)
• Compatible with all devices and platforms
EOF

# Test Docker setup
echo "🧪 Testing Docker setup..."
if docker-compose --version >/dev/null 2>&1; then
    echo "✅ Docker Compose ready"
else
    echo "❌ Docker Compose not available"
    echo "Please reinstall Docker Desktop"
    exit 1
fi

# Try building the container
echo "🏗️  Building video generator container..."
echo "   (This may take 2-3 minutes on first run)"

if docker-compose build >/dev/null 2>&1; then
    echo "✅ Container built successfully"
else
    echo "❌ Container build failed"
    echo "Please check your internet connection and try again"
    exit 1
fi

echo
echo "🎉 Setup completed successfully!"
echo
echo "Next steps:"
echo "1. Add audio files to: input/songs/"
echo "2. Add image file to: input/photos/"
echo "3. Double-click: mac/RUN_GENERATOR.sh"
echo
echo "Or run from Terminal:"
echo "   ./mac/RUN_GENERATOR.sh"
echo
read -p "Press Enter to finish..."
