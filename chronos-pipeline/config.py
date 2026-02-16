"""
Central configuration for the Chronos pipeline.
All paths, API settings, and generation parameters.
"""
import os
from dotenv import load_dotenv
from pathlib import Path

load_dotenv()

# ─── API Keys ───
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
SEEDANCE_API_KEY = os.getenv("ATLASCLOUD_API_KEY")
ELEVENLABS_API_KEY = os.getenv("ELEVENLABS_API_KEY")

# ─── Paths ───
BASE_DIR = Path(__file__).parent
OUTPUT_DIR = BASE_DIR / "outputs"
KEYFRAMES_DIR = OUTPUT_DIR / "keyframes"
VIDEOS_DIR = OUTPUT_DIR / "videos"
NARRATION_DIR = OUTPUT_DIR / "narration"
FINAL_DIR = OUTPUT_DIR / "final"

for d in [KEYFRAMES_DIR, VIDEOS_DIR, NARRATION_DIR, FINAL_DIR]:
    d.mkdir(parents=True, exist_ok=True)

# ─── Image Generation (Gemini / Nano Banana Pro) ───
IMAGE_MODEL = "gemini-3-pro-image-preview"
IMAGE_ASPECT_RATIO = "16:9"
# Number of variations to generate per scene (pick best manually or auto-select)
IMAGE_VARIATIONS = 1  # Set to 4 if you want to pick the best

# ─── Video Generation (Seedance 2.0) ───
SEEDANCE_API_URL = "https://api.atlascloud.ai/api/v1/model/generateVideo"  # Atlas Cloud API
VIDEO_RESOLUTION = "1080p"
VIDEO_DURATION = 10  # seconds per clip
VIDEO_ASPECT_RATIO = "16:9"

# ─── Narration (ElevenLabs) ───
NARRATOR_VOICE = "onwK4e9ZLuTAKqWW03F9"  # "Daniel" — British male, good for documentary
# Alternative voice IDs: "pNInz6obpgDQGcFmaJgB" (Adam), "ErXwobaYiN019PkySvjV" (Antoni)
ELEVENLABS_MODEL = "eleven_turbo_v2_5"

# ─── Episode Settings ───
EPISODE_NAME = "black_plague"
EPISODE_TITLE = "The Black Plague: The Pandemic That Remade the World"
TOTAL_SCENES = 10
