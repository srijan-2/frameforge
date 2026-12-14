#!/usr/bin/env python3 -I
"""Generate voiceover from a shotlist using Kokoro TTS (ONNX)."""
import json, sys, os, subprocess
import numpy as np
import soundfile as sf
from kokoro_onnx import Kokoro

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
MODELS_DIR = os.path.join(os.path.dirname(SCRIPT_DIR), "models")

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 -I generate_vo.py <shotlist.json> [voice]")
        sys.exit(1)

    shotlist_path = os.path.abspath(sys.argv[1])
    voice = sys.argv[2] if len(sys.argv) > 2 else "af_sarah"

    with open(shotlist_path) as f:
        data = json.load(f)

    text = " ".join(s.get("vo", "") for s in data["shots"]).strip()
    if not text:
        print("No voiceover text found in shotlist")
        sys.exit(1)

    print(f"Text ({len(text.split())} words): {text[:80]}...")
    print(f"Voice: {voice}")

    model_path = os.path.join(MODELS_DIR, "kokoro-v1.0.onnx")
    voices_path = os.path.join(MODELS_DIR, "voices-v1.0.bin")
    kokoro = Kokoro(model_path, voices_path)

    print("Available voices:", kokoro.get_voices()[:10])

    samples, sample_rate = kokoro.create(text, voice=voice, speed=0.95, lang="en-us")
    print(f"Generated {len(samples)/sample_rate:.1f}s of audio at {sample_rate}Hz")

    out_dir = os.path.dirname(shotlist_path)
    wav_path = os.path.join(out_dir, "vo.wav")
    mp3_path = os.path.join(out_dir, "vo.mp3")

    sf.write(wav_path, samples, sample_rate)

    subprocess.run(["/usr/bin/ffmpeg", "-y", "-loglevel", "error",
                    "-i", wav_path, "-c:a", "libmp3lame", "-b:a", "192k",
                    mp3_path], check=True)
    os.remove(wav_path)
    print(f"Saved: {mp3_path}")

if __name__ == "__main__":
    main()
