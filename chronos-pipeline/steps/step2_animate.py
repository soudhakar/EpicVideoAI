"""
Animate keyframe images into video clips using Seedance 2.0 API.
Uses image-to-video mode: uploads each keyframe + motion prompt → outputs MP4.

NOTE: The Seedance 2.0 API launches Feb 24, 2026.
Update SEEDANCE_API_URL in config.py when the API goes live.
If using Dreamina (jimeng.jianying.com), fal.ai, Replicate, or Volcengine ModelArk,
adapt the payload and endpoint accordingly.
"""
import requests
import time
import base64
from pathlib import Path

from config import (
    SEEDANCE_API_KEY, SEEDANCE_API_URL,
    VIDEO_RESOLUTION, VIDEO_DURATION, VIDEO_ASPECT_RATIO,
    KEYFRAMES_DIR, VIDEOS_DIR
)
from prompts.black_plague import SCENES


def encode_image_base64(image_path: Path) -> str:
    """Read an image file and return base64-encoded string."""
    with open(image_path, "rb") as f:
        return base64.b64encode(f.read()).decode("utf-8")


def submit_video_job(scene: dict, keyframe_path: Path) -> str:
    """Submit an image-to-video generation job. Returns task_id."""
    image_b64 = encode_image_base64(keyframe_path)

    payload = {
        "model": "seedance-2.0-pro",
        "prompt": scene["motion_prompt"],
        "image": image_b64,
        "settings": {
            "resolution": VIDEO_RESOLUTION,
            "duration": VIDEO_DURATION,
            "aspect_ratio": VIDEO_ASPECT_RATIO,
        },
    }

    headers = {
        "Authorization": f"Bearer {SEEDANCE_API_KEY}",
        "Content-Type": "application/json",
    }

    response = requests.post(SEEDANCE_API_URL, json=payload, headers=headers)
    response.raise_for_status()
    data = response.json()
    return data.get("task_id") or data.get("id")


def poll_for_result(task_id: str, max_wait: int = 300) -> str:
    """Poll until video is ready. Returns download URL."""
    headers = {"Authorization": f"Bearer {SEEDANCE_API_KEY}"}
    status_url = f"{SEEDANCE_API_URL}/{task_id}"

    elapsed = 0
    interval = 10  # seconds between polls

    while elapsed < max_wait:
        response = requests.get(status_url, headers=headers)
        data = response.json()
        status = data.get("status", "").lower()

        if status in ("completed", "success", "done"):
            return data.get("video_url") or data.get("output", {}).get("url")
        elif status in ("failed", "error"):
            raise RuntimeError(f"Video generation failed: {data}")

        print(f"    ⏳ Status: {status}... ({elapsed}s)")
        time.sleep(interval)
        elapsed += interval

    raise TimeoutError(f"Video generation timed out after {max_wait}s")


def download_video(url: str, output_path: Path):
    """Download video from URL to local file."""
    response = requests.get(url, stream=True)
    response.raise_for_status()
    with open(output_path, "wb") as f:
        for chunk in response.iter_content(chunk_size=8192):
            f.write(chunk)


def animate_scene(scene: dict) -> Path:
    """Generate video for a single scene."""
    output_path = VIDEOS_DIR / f"Scene_{scene['id']:02d}.mp4"
    keyframe_path = KEYFRAMES_DIR / f"Scene_{scene['id']:02d}.png"

    if output_path.exists():
        print(f"  ⏭  Scene {scene['id']} video already exists, skipping.")
        return output_path

    if not keyframe_path.exists():
        raise FileNotFoundError(f"Keyframe not found: {keyframe_path}")

    print(f"  🎬 Animating Scene {scene['id']}: {scene['title']}...")

    try:
        # Submit job
        task_id = submit_video_job(scene, keyframe_path)
        print(f"    📤 Submitted job: {task_id}")

        # Wait for result
        video_url = poll_for_result(task_id)
        print(f"    📥 Downloading video...")

        # Download
        download_video(video_url, output_path)
        print(f"  ✅ Saved: {output_path.name}")

    except Exception as e:
        print(f"  ❌ Error animating Scene {scene['id']}: {e}")
        raise

    return output_path


def run(scenes: list = None):
    """Animate all scenes."""
    scenes = scenes or SCENES

    print("\n🎬 STEP 2: Animating Keyframes (Seedance 2.0)")
    print(f"   Resolution: {VIDEO_RESOLUTION}")
    print(f"   Duration: {VIDEO_DURATION}s per scene")
    print(f"   Output: {VIDEOS_DIR}\n")

    for scene in scenes:
        try:
            animate_scene(scene)
        except Exception as e:
            print(f"  ⚠️  Skipping Scene {scene['id']} due to error: {e}")
        time.sleep(3)  # Brief pause between submissions

    print(f"\n✅ All {len(scenes)} videos generated.\n")


if __name__ == "__main__":
    run()
