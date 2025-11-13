# 📁 Sample Files for Testing

## Audio Files

You can test the system with any audio files:

- `song1.mp3` - Any MP3 file
- `song2.wav` - Any WAV file
- `song3.m4a` - Any M4A file

## Image Files

You can test with any image:

- `background.jpg` - Any JPG image
- `photo.png` - Any PNG image

## Test Instructions

1. Copy 2-3 audio files to `input/songs/`
2. Copy 1 image file to `input/photos/`
3. Run the generator for your platform:
   - Mac: `./mac/RUN_GENERATOR.sh`
   - Windows: `windows\RUN_GENERATOR.bat`

## Expected Output

- Video duration = total length of all audio files
- Video shows your image for the entire duration
- Audio plays all songs in alphabetical order
