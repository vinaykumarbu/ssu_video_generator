#!/usr/bin/env python3
"""
Manual Video Generator
Process any number of songs on-demand - Auto-delete input files after processing
"""

import os
import time
import json
import glob
import subprocess
from pathlib import Path
import sys
import datetime

class ManualVideoGenerator:
    def __init__(self):
        self.base_dir = Path("/app")
        self.input_dir = self.base_dir / "input"
        self.songs_dir = self.input_dir / "songs"
        self.photos_dir = self.input_dir / "photos"
        self.output_dir = self.base_dir / "output"
        self.temp_dir = self.base_dir / "temp"
        
        # Create directories
        for dir_path in [self.songs_dir, self.photos_dir, self.output_dir, self.temp_dir]:
            dir_path.mkdir(parents=True, exist_ok=True)
    
    def scan_files(self):
        """Scan for available files"""
        # Audio files
        audio_extensions = ['.mp3', '.wav', '.m4a', '.aac', '.flac']
        audio_files = []
        for ext in audio_extensions:
            audio_files.extend(glob.glob(str(self.songs_dir / f"*{ext}")))
        
        # Image files
        image_extensions = ['.jpg', '.jpeg', '.png', '.bmp']
        image_files = []
        for ext in image_extensions:
            image_files.extend(glob.glob(str(self.photos_dir / f"*{ext}")))
        
        return sorted(audio_files), image_files
    
    def display_status(self):
        """Show current file status"""
        audio_files, image_files = self.scan_files()
        
        print("🎬 Manual Video Generator v2.0")
        print("=" * 50)
        print(f"📂 Input folders:")
        print(f"   🎵 Songs: {self.songs_dir}")
        print(f"   🖼️  Photos: {self.photos_dir}")
        print(f"   📹 Output: {self.output_dir}")
        print()
        
        print(f"📊 Current files:")
        print(f"   🎵 Audio files: {len(audio_files)}")
        print(f"   🖼️  Image files: {len(image_files)}")
        print()
        
        if len(audio_files) > 0:
            print("🎵 Audio files found:")
            for i, audio_file in enumerate(audio_files, 1):
                print(f"   {i:2d}. {Path(audio_file).name}")
        
        if len(image_files) > 0:
            print(f"\n🖼️  Image files found:")
            for i, image_file in enumerate(image_files, 1):
                print(f"   {i:2d}. {Path(image_file).name}")
        
        return audio_files, image_files
    
    def validate_files(self, audio_files, image_files):
        """Validate files for processing"""
        errors = []
        warnings = []
        
        if len(audio_files) == 0:
            errors.append("No audio files found")
        
        if len(image_files) == 0:
            errors.append("No image files found")
        elif len(image_files) > 1:
            warnings.append(f"Multiple images found, will use: {Path(image_files[0]).name}")
        
        if len(audio_files) == 1:
            warnings.append("Only 1 audio file - video will be very short")
        
        return errors, warnings
    
    def confirm_processing(self, audio_files, image_files):
        """Ask user to confirm processing"""
        print("\n" + "=" * 50)
        print("🔍 Processing Summary:")
        print(f"   📊 Will process: {len(audio_files)} audio files")
        print(f"   🖼️  Using image: {Path(image_files[0]).name}")
        print(f"   📐 Output: 1920x1080 (1080p)")
        
        # Calculate estimated duration
        estimated_minutes = max(2, len(audio_files) * 0.5)
        print(f"   ⏱️  Estimated time: {estimated_minutes:.1f} minutes")
        print()
        print("⚠️  Input files will be DELETED after successful processing!")
        print()
        
        # In container, auto-confirm
        print("🚀 Starting processing automatically...")
        return True
    
    def process_video(self, audio_files, image_file):
        """Process video using generate_video.py"""
        try:
            # Create config for processing
            config = {
                "system": "docker",
                "platform": "Manual Processing",
                "paths": {
                    "base_dir": str(self.base_dir),
                    "input_dir": str(self.input_dir),
                    "songs_dir": str(self.songs_dir),
                    "photos_dir": str(self.photos_dir),
                    "output_dir": str(self.output_dir),
                    "temp_dir": str(self.temp_dir)
                },
                "requirements": {
                    "audio_files": len(audio_files),  # Dynamic!
                    "image_files": 1,
                    "supported_audio_formats": [".mp3", ".wav", ".m4a", ".aac", ".flac"],
                    "supported_image_formats": [".jpg", ".jpeg", ".png", ".bmp"]
                }
            }
            
            config_file = self.base_dir / "config.json"
            with open(config_file, 'w') as f:
                json.dump(config, f, indent=4)
            
            # Run the processor
            cmd = ["python", "generate_video.py", "--config", str(config_file)]
            result = subprocess.run(cmd, capture_output=False, text=True)
            
            return result.returncode == 0
            
        except Exception as e:
            print(f"❌ Processing error: {e}")
            return False
    
    def delete_input_files(self, audio_files, image_files):
        """Delete all input files after successful processing"""
        try:
            print("\n🗑️  Cleaning up input files...")
            
            # Delete audio files
            deleted_audio = 0
            for audio_file in audio_files:
                try:
                    Path(audio_file).unlink()
                    deleted_audio += 1
                    print(f"   🗑️  Deleted: {Path(audio_file).name}")
                except Exception as e:
                    print(f"   ⚠️  Could not delete {Path(audio_file).name}: {e}")
            
            # Delete image files
            deleted_images = 0
            for image_file in image_files:
                try:
                    Path(image_file).unlink()
                    deleted_images += 1
                    print(f"   🗑️  Deleted: {Path(image_file).name}")
                except Exception as e:
                    print(f"   ⚠️  Could not delete {Path(image_file).name}: {e}")
            
            # Delete any README files (optional)
            try:
                readme_files = [
                    self.songs_dir / "README.txt",
                    self.photos_dir / "README.txt",
                    self.songs_dir / "INSTRUCTIONS.txt",
                    self.photos_dir / "INSTRUCTIONS.txt"
                ]
                for readme in readme_files:
                    if readme.exists():
                        readme.unlink()
            except:
                pass  # Don't worry if README deletion fails
            
            print(f"✅ Cleanup completed!")
            print(f"   🗑️  Deleted {deleted_audio} audio files")
            print(f"   🗑️  Deleted {deleted_images} image files")
            print(f"   📁 Input folders are now empty and ready for next batch")
            
            return True
            
        except Exception as e:
            print(f"⚠️  Cleanup error: {e}")
            return False
    
    def run(self):
        """Main processing function - Auto-delete input files after success"""
        try:
            # Display current status
            audio_files, image_files = self.display_status()
            
            # Validate files
            errors, warnings = self.validate_files(audio_files, image_files)
            
            # Show warnings
            if warnings:
                print("\n⚠️  Warnings:")
                for warning in warnings:
                    print(f"   • {warning}")
            
            # Check for errors
            if errors:
                print("\n❌ Cannot process:")
                for error in errors:
                    print(f"   • {error}")
                print("\n💡 Please add the required files and try again.")
                print("   📁 Songs: Add audio files to /app/input/songs/")
                print("   📁 Photos: Add image files to /app/input/photos/")
                return False
            
            # Confirm and process
            if self.confirm_processing(audio_files, image_files):
                print("\n🎬 Starting video generation...")
                
                success = self.process_video(audio_files, image_files[0])
                
                if success:
                    print("\n🎉 Video generation completed!")
                    print(f"📁 Check output folder: {self.output_dir}")
                    
                    # Auto-delete input files after successful processing
                    self.delete_input_files(audio_files, image_files)
                    
                    print("\n💡 Ready for next batch:")
                    print("   📁 Add new files to input folders")
                    print("   ▶️  Run generator again")
                    
                    return True
                else:
                    print("\n❌ Video generation failed!")
                    print("🔒 Input files preserved (not deleted due to failure)")
                    return False
            else:
                print("\n🚫 Processing cancelled.")
                return False
                
        except KeyboardInterrupt:
            print("\n\n🛑 Process interrupted!")
            print("🔒 Input files preserved (not deleted due to interruption)")
            return False
        except Exception as e:
            print(f"\n💥 Unexpected error: {e}")
            print("🔒 Input files preserved (not deleted due to error)")
            return False

def main():
    """Entry point"""
    print("🐳 Manual Video Generator v2.0")
    print("Process any number of songs on-demand!")
    print("⚠️  Input files will be automatically deleted after successful processing!")
    print()
    
    try:
        generator = ManualVideoGenerator()
        success = generator.run()
        
        # Keep container alive briefly to show results
        print("\nContainer will exit in 10 seconds...")
        time.sleep(10)
        
        sys.exit(0 if success else 1)
        
    except Exception as e:
        print(f"💥 Fatal error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
