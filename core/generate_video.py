#!/usr/bin/env python3
"""
Video Generator - Main Processing Script
Reads configuration and processes video with FFmpeg
"""

import os
import sys
import json
import subprocess
import glob
import argparse
from pathlib import Path
import datetime

class VideoProcessor:
    def __init__(self, config_file=None):
        self.config = self.load_config(config_file)
        self.paths = self.config["paths"]
        
    def load_config(self, config_file):
        """Load configuration from setup"""
        if not config_file:
            possible_configs = [
                Path.cwd() / "config.json",
                Path(__file__).parent / "config.json",
                Path("/app/config.json")
            ]
            
            for config_path in possible_configs:
                if config_path.exists():
                    config_file = config_path
                    break
        
        if not config_file or not Path(config_file).exists():
            print("❌ Configuration file not found!")
            print("Please run setup first or provide config file.")
            sys.exit(1)
        
        with open(config_file, 'r') as f:
            config = json.load(f)
            
        return config
    
    def check_ffmpeg(self):
        """Check FFmpeg availability"""
        try:
            result = subprocess.run(['ffmpeg', '-version'], 
                                  capture_output=True, text=True, timeout=10)
            if result.returncode == 0:
                print("✅ FFmpeg ready")
                return True
        except Exception as e:
            print(f"❌ FFmpeg error: {e}")
            return False
        
        return False
    
    def scan_input_files(self):
        """Scan and validate input files using config"""
        songs_dir = Path(self.paths["songs_dir"])
        photos_dir = Path(self.paths["photos_dir"])
        
        audio_formats = self.config["requirements"]["supported_audio_formats"]
        image_formats = self.config["requirements"]["supported_image_formats"]
        
        audio_files = []
        for fmt in audio_formats:
            pattern = f"*{fmt}"
            audio_files.extend(glob.glob(str(songs_dir / pattern)))
        
        image_files = []
        for fmt in image_formats:
            pattern = f"*{fmt}"
            image_files.extend(glob.glob(str(photos_dir / pattern)))
        
        return sorted(audio_files), image_files
    
    def validate_inputs(self):
        """Validate inputs according to requirements"""
        required_audio = self.config["requirements"]["audio_files"]
        required_images = self.config["requirements"]["image_files"]
        
        audio_files, image_files = self.scan_input_files()
        
        errors = []
        
        if len(audio_files) != required_audio:
            errors.append(f"Expected {required_audio} audio files, found {len(audio_files)}")
        
        if len(image_files) != required_images:
            errors.append(f"Expected {required_images} image files, found {len(image_files)}")
        
        if errors:
            return False, errors
        
        return True, {"audio_files": audio_files, "image_file": image_files[0]}
    
    def process_video(self, audio_files, image_file):
        """Process video with 1080p resolution using FFmpeg - Fixed video length"""
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        output_file = Path(self.paths["output_dir"]) / f"generated_video_{timestamp}_1080p.mp4"
        temp_dir = Path(self.paths["temp_dir"])
        temp_dir.mkdir(exist_ok=True)
        
        try:
            print("🔄 Processing audio files...")
            print("📐 Resolution: 1920x1080")
            print("🎵 Audio: 128kbps AAC")
            print("🎬 Video: H.264")
            print()
            
            print("📊 Calculating audio duration...")
            total_duration = 0
            audio_durations = []
            
            for i, audio_file in enumerate(audio_files, 1):
                try:
                    duration_cmd = ['ffprobe', '-v', 'quiet', '-show_entries', 
                                  'format=duration', '-of', 'csv=p=0', str(audio_file)]
                    result = subprocess.run(duration_cmd, capture_output=True, text=True, timeout=10)
                    
                    if result.returncode == 0 and result.stdout.strip():
                        duration = float(result.stdout.strip())
                        audio_durations.append(duration)
                        total_duration += duration
                        minutes = int(duration // 60)
                        seconds = int(duration % 60)
                        print(f"   {i}. {Path(audio_file).name} ({minutes}:{seconds:02d})")
                    else:
                        print(f"   {i}. {Path(audio_file).name} (duration unknown)")
                        audio_durations.append(0)
                except:
                    print(f"   {i}. {Path(audio_file).name} (duration unknown)")
                    audio_durations.append(0)
            
            if total_duration > 0:
                total_minutes = int(total_duration // 60)
                total_seconds = int(total_duration % 60)
                print(f"\n🕐 Total audio duration: {total_minutes}:{total_seconds:02d}")
                print(f"📹 Video will be exactly: {total_minutes}:{total_seconds:02d}")
            else:
                print("\n⚠️  Could not determine audio duration")
            print()
            
            print("🎬 Creating video...")
            
            cmd = ['ffmpeg']
            
            for audio_file in audio_files:
                cmd.extend(['-i', str(audio_file)])
            
            cmd.extend(['-i', str(image_file)])
            
            if len(audio_files) == 1:
                cmd.extend([
                    '-filter_complex', 
                    f'[{len(audio_files)}:v]scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2:black,loop=loop=-1:size=1:start=0[v]',
                    '-map', '[v]',
                    '-map', '0:a',
                ])
            else:
                audio_inputs = ''.join([f'[{i}:a]' for i in range(len(audio_files))])
                cmd.extend([
                    '-filter_complex', 
                    f'{audio_inputs}concat=n={len(audio_files)}:v=0:a=1[a];[{len(audio_files)}:v]scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2:black,loop=loop=-1:size=1:start=0[v]',
                    '-map', '[v]',
                    '-map', '[a]',
                ])
            
            cmd.extend([
                '-c:v', 'libx264',
                '-preset', 'fast',
                '-crf', '25',
                '-tune', 'stillimage',
                '-pix_fmt', 'yuv420p',
                '-c:a', 'aac',
                '-b:a', '128k',
                '-ar', '44100',
                '-r', '1',
                '-shortest',
                '-movflags', '+faststart'
            ])
            
            if total_duration > 0:
                cmd.extend(['-t', str(total_duration)])
            
            cmd.extend([str(output_file), '-y'])
            
            print("⏳ Encoding video...")
            if total_duration > 0:
                print(f"🎯 Target duration: {total_minutes}:{total_seconds:02d}")
            start_time = datetime.datetime.now()
            
            process = subprocess.Popen(cmd, stdout=subprocess.PIPE, 
                                     stderr=subprocess.PIPE, 
                                     universal_newlines=True)
            
            stdout, stderr = process.communicate()
            
            end_time = datetime.datetime.now()
            processing_time = (end_time - start_time).total_seconds()
            
            if process.returncode == 0:
                print(f"✅ Video created in {processing_time:.1f} seconds!")
                print(f"📹 Output: {output_file.name}")
                
                if output_file.exists():
                    file_size = output_file.stat().st_size / (1024 * 1024)
                    print(f"📊 File size: {file_size:.2f} MB")
                    
                    try:
                        duration_cmd = ['ffprobe', '-v', 'quiet', '-show_entries', 
                                      'format=duration', '-of', 'csv=p=0', str(output_file)]
                        result = subprocess.run(duration_cmd, capture_output=True, text=True, timeout=5)
                        if result.returncode == 0:
                            actual_duration = float(result.stdout.strip())
                            actual_minutes = int(actual_duration // 60)
                            actual_seconds = int(actual_duration % 60)
                            print(f"⏱️  Actual duration: {actual_minutes}:{actual_seconds:02d}")
                            
                            if total_duration > 0:
                                duration_diff = abs(actual_duration - total_duration)
                                if duration_diff < 2:
                                    print("✅ Duration matches audio length!")
                                else:
                                    print(f"⚠️  Duration difference: {duration_diff:.1f} seconds")
                    except:
                        pass
                
                return True
            else:
                print("❌ Video generation failed!")
                print("Error details:")
                error_lines = stderr.split('\n')
                for line in error_lines[-10:]:
                    if line.strip() and any(keyword in line.lower() for keyword in ['error', 'failed', 'invalid']):
                        print(f"   {line}")
                return False
                
        except Exception as e:
            print(f"❌ Unexpected error: {e}")
            return False
    
    def run(self):
        """Main processing function"""
        print("🎬 Video Generator - Processing Engine")
        print("=" * 40)
        
        if not self.check_ffmpeg():
            print("❌ FFmpeg not available!")
            return False
        
        print("📂 Scanning input files...")
        is_valid, result = self.validate_inputs()
        
        if not is_valid:
            print("❌ Input validation failed:")
            for error in result:
                print(f"   • {error}")
            return False
        
        audio_files = result["audio_files"]
        image_file = result["image_file"]
        
        print("✅ Input validation passed!")
        print(f"🎵 Processing {len(audio_files)} audio files")
        print(f"🖼️  Using image: {Path(image_file).name}")
        
        print("\n📋 Processing order:")
        for i, audio_file in enumerate(audio_files, 1):
            print(f"   {i:2d}. {Path(audio_file).name}")
        
        print("\n" + "=" * 40)
        success = self.process_video(audio_files, image_file)
        
        if success:
            print("🎉 Video generation completed successfully!")
        else:
            print("💥 Video generation failed!")
        
        return success

def main():
    parser = argparse.ArgumentParser(description="Video Generator - Main Processor")
    parser.add_argument("--config", help="Path to config.json file")
    args = parser.parse_args()
    
    try:
        processor = VideoProcessor(args.config)
        success = processor.run()
        
        if not success:
            sys.exit(1)
            
    except Exception as e:
        print(f"💥 Error: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()
