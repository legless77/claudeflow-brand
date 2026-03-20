"""
ClaudeFlow Brand — Video Engine Pipeline
-----------------------------------------
Topic/URL -> Script -> Footage -> TTS -> Subtitles -> Assembly -> Video file

Usage:
    python engine/pipeline.py --topic "breathing reduces anxiety" --duration 60
"""

import os
import sys
import argparse
from pathlib import Path

# Load env
from dotenv import load_dotenv
load_dotenv(Path(__file__).parent.parent / "config" / ".env")

PEXELS_API_KEY = os.getenv("PEXELS_API_KEY")
FAL_API_KEY = os.getenv("FAL_API_KEY")
ELEVENLABS_API_KEY = os.getenv("ELEVENLABS_API_KEY")


def generate_script(topic: str, duration_seconds: int = 60) -> str:
    """
    Generate a short-form video script from a topic.
    Brand voice: calm, grounded, direct. No hype. No em dashes.
    Word count target: ~130 words per 60s (speaking pace).
    """
    # TODO: call Claude API with brand voice prompt
    # For now returns placeholder
    word_target = int(duration_seconds * 130 / 60)
    raise NotImplementedError(
        f"Script generation not yet implemented. "
        f"Target: {word_target} words for {duration_seconds}s video on: {topic}"
    )


def fetch_footage(keywords: list[str], count: int = 5) -> list[str]:
    """
    Fetch stock video clips from Pexels matching keywords.
    Returns list of local file paths.
    """
    if not PEXELS_API_KEY:
        raise ValueError("PEXELS_API_KEY not set in config/.env")
    # TODO: implement Pexels search + download
    raise NotImplementedError("Footage fetching not yet implemented")


def generate_voiceover(script: str, output_path: str, voice: str = "edge") -> str:
    """
    Convert script to audio.
    voice="edge" uses EdgeTTS (free, fast)
    voice="elevenlabs" uses ElevenLabs (premium, realistic)
    Returns path to audio file.
    """
    # TODO: implement TTS
    raise NotImplementedError("Voiceover generation not yet implemented")


def generate_subtitles(audio_path: str, output_path: str) -> str:
    """
    Generate SRT subtitles from audio using Whisper.
    Returns path to .srt file.
    """
    # TODO: implement Whisper transcription
    raise NotImplementedError("Subtitle generation not yet implemented")


def assemble_video(
    footage_paths: list[str],
    audio_path: str,
    subtitle_path: str,
    output_path: str,
    format: str = "portrait"  # portrait (9:16) or landscape (16:9)
) -> str:
    """
    Assemble final video using MoviePy + FFmpeg.
    Returns path to finished video file.
    """
    # TODO: implement MoviePy assembly
    raise NotImplementedError("Video assembly not yet implemented")


def run_pipeline(topic: str, duration: int = 60, output_dir: str = "output") -> str:
    """
    Full pipeline: topic -> finished video file.
    Returns path to output video.
    """
    print(f"[ClaudeFlow] Starting pipeline: '{topic}' ({duration}s)")

    # Step 1: Script
    print("[1/5] Generating script...")
    script = generate_script(topic, duration)

    # Step 2: Footage
    print("[2/5] Fetching stock footage...")
    keywords = topic.split()[:3]
    footage = fetch_footage(keywords, count=5)

    # Step 3: Voiceover
    print("[3/5] Generating voiceover...")
    audio_path = f"{output_dir}/{topic[:20].replace(' ', '_')}_audio.mp3"
    generate_voiceover(script, audio_path)

    # Step 4: Subtitles
    print("[4/5] Generating subtitles...")
    subtitle_path = audio_path.replace(".mp3", ".srt")
    generate_subtitles(audio_path, subtitle_path)

    # Step 5: Assemble
    print("[5/5] Assembling video...")
    output_path = f"{output_dir}/{topic[:20].replace(' ', '_')}.mp4"
    assemble_video(footage, audio_path, subtitle_path, output_path)

    print(f"[ClaudeFlow] Done: {output_path}")
    return output_path


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="ClaudeFlow Video Pipeline")
    parser.add_argument("--topic", required=True, help="Video topic")
    parser.add_argument("--duration", type=int, default=60, help="Target duration in seconds")
    args = parser.parse_args()
    run_pipeline(args.topic, args.duration)
