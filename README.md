# 🎬 Video Generator - Cross Platform

Generate 1080p videos by combining audio files with a background image!

## ✨ Features

- ✅ Process ANY number of songs (1, 5, 9, 15, etc.)
- ✅ Generate 1080p (1920x1080) videos
- ✅ Support multiple audio formats (MP3, WAV, M4A, AAC, FLAC)
- ✅ Support multiple image formats (JPG, PNG, BMP)
- ✅ Works on Mac and Windows
- ✅ No Python/FFmpeg installation needed
- ✅ One-click operation

## 🚀 Quick Start

### Prerequisites

- Install Docker Desktop from [docker.com](https://docker.com/products/docker-desktop)
- Start Docker Desktop

### Usage

#### 🍎 Mac Users

1. Double-click: `mac/RUN_GENERATOR.sh`
2. Add files to `input/songs/` and `input/photos/`
3. Run script again to process

#### 🪟 Windows Users

1. Double-click: `windows/RUN_GENERATOR.bat`
2. Add files to `input/songs/` and `input/photos/`
3. Run script again to process

## 📁 File Requirements

### Audio Files (input/songs/)

- **Formats:** MP3, WAV, M4A, AAC, FLAC
- **Count:** Any number (1 or more)
- **Processing:** Alphabetical order
- **Tip:** Name files `01-song.mp3`, `02-song.mp3` for specific order

### Image Files (input/photos/)

- **Formats:** JPG, JPEG, PNG, BMP
- **Count:** Exactly 1 image
- **Recommended:** 1920x1080 resolution
- **Usage:** Background for entire video

## 📹 Output

### Video Specifications

- **Resolution:** 1920x1080 (1080p)
- **Format:** MP4 (H.264 + AAC)
- **Audio Quality:** 192kbps AAC
- **Optimization:** Web/social media ready
- **Naming:** `generated_video_YYYYMMDD_HHMMSS_1080p.mp4`

## 🛠️ Setup (First Time Only)

### Mac Setup

```bash
chmod +x mac/SETUP.sh
./mac/SETUP.sh
```
