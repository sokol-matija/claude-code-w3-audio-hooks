#!/usr/bin/env python3
"""
Play random audio file from the hooks/audio directory.

Uses macOS built-in afplay command for reliable audio playback.
Includes timeout protection to prevent hung processes.
"""

import os
import random
import subprocess
from pathlib import Path
from datetime import datetime


def log_debug(message):
    """Write debug message to log file."""
    try:
        with open("/tmp/play_audio_debug.log", "a") as f:
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            f.write(f"[{timestamp}] {message}\n")
    except Exception:
        pass


def play_random_audio():
    """
    Play a random MP3 file from the hooks/audio directory.

    Uses afplay (macOS built-in) which is reliable and won't hang like pyttsx3.
    Includes a 10-second timeout to prevent process accumulation.
    """
    log_debug("play_random_audio() called")
    print("🔊 Playing completion audio...")
    try:
        # Get audio directory path
        script_dir = Path(__file__).parent
        audio_dir = script_dir / "audio"
        log_debug(f"Audio directory: {audio_dir}")

        # Check if audio directory exists
        if not audio_dir.exists():
            log_debug("Audio directory does not exist")
            print("⚠️ Audio directory not found")
            return  # Fail silently if no audio directory

        # Get all MP3 files
        audio_files = list(audio_dir.glob("*.mp3"))
        log_debug(f"Found {len(audio_files)} audio files")

        if not audio_files:
            log_debug("No audio files found")
            print("⚠️ No audio files found")
            return  # Fail silently if no audio files

        # Pick a random audio file
        audio_file = random.choice(audio_files)
        log_debug(f"Playing: {audio_file.name}")

        # Play using afplay with timeout protection
        # afplay is macOS built-in and reliably completes without hanging
        result = subprocess.run(
            ["afplay", str(audio_file)],
            capture_output=True,  # Suppress output
            timeout=10,  # 10-second timeout (most files are < 5 seconds)
            check=False  # Don't raise exception on non-zero exit
        )
        log_debug(f"afplay exit code: {result.returncode}")

        if result.returncode == 0:
            print(f"✅ Audio played: {audio_file.name}")
        else:
            print(f"⚠️ Audio playback failed (exit code: {result.returncode})")

    except subprocess.TimeoutExpired:
        # If audio takes longer than 10 seconds, kill it
        # This prevents process accumulation
        log_debug("Timeout expired while playing audio")
        print("⚠️ Audio playback timeout (>10s)")
        pass
    except FileNotFoundError:
        # afplay not found (shouldn't happen on macOS)
        log_debug("afplay command not found")
        print("❌ afplay command not found")
        pass
    except Exception as e:
        # Fail silently for any other errors
        log_debug(f"Exception: {type(e).__name__}: {str(e)}")
        print(f"⚠️ Audio playback error: {type(e).__name__}")
        pass


if __name__ == "__main__":
    log_debug("=== STOP HOOK TRIGGERED ===")
    play_random_audio()
