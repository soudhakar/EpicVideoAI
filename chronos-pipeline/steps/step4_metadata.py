"""
Generate a manifest file and DaVinci Resolve-friendly metadata
to make final assembly easier.
"""
import json
from pathlib import Path
from config import KEYFRAMES_DIR, VIDEOS_DIR, NARRATION_DIR, FINAL_DIR, EPISODE_TITLE
from prompts.black_plague import SCENES


def run(scenes: list = None):
    """Generate assembly manifest and scene metadata."""
    scenes = scenes or SCENES

    print("\n📋 STEP 4: Generating Edit Metadata")

    manifest = {
        "episode": EPISODE_TITLE,
        "total_scenes": len(scenes),
        "total_duration_sec": sum(s["duration_sec"] for s in scenes),
        "scenes": [],
    }

    for scene in scenes:
        scene_data = {
            "id": scene["id"],
            "title": scene["title"],
            "year": scene["year"],
            "duration_sec": scene["duration_sec"],
            "camera_notes": scene["camera_notes"],
            "keyframe": str(KEYFRAMES_DIR / f"Scene_{scene['id']:02d}.png"),
            "video": str(VIDEOS_DIR / f"Scene_{scene['id']:02d}.mp4"),
            "narration_audio": str(NARRATION_DIR / f"Scene_{scene['id']:02d}.mp3"),
            "narration_text": scene["narration"],
            "voice_direction": scene["voice_direction"],
            "text_overlay": f"{scene['year']} — {scene['title']}",
        }
        manifest["scenes"].append(scene_data)

    # Save manifest
    manifest_path = FINAL_DIR / "manifest.json"
    with open(manifest_path, "w") as f:
        json.dump(manifest, f, indent=2)

    # Save narration script (for reference during editing)
    script_path = FINAL_DIR / "narration_script.txt"
    with open(script_path, "w") as f:
        f.write(f"{EPISODE_TITLE}\n")
        f.write("=" * len(EPISODE_TITLE) + "\n\n")
        for scene in scenes:
            f.write(f"SCENE {scene['id']} — {scene['title']} ({scene['year']})\n")
            f.write(f"Duration: {scene['duration_sec']}s\n")
            f.write(f"Camera: {scene['camera_notes']}\n")
            f.write(f"Voice: {scene['voice_direction']}\n\n")
            f.write(f"{scene['narration']}\n\n")
            f.write("—" * 40 + "\n\n")

    print(f"  ✅ Manifest: {manifest_path}")
    print(f"  ✅ Script: {script_path}")

    # Summary
    total_min = sum(s["duration_sec"] for s in scenes) / 60
    print(f"\n📊 Episode Summary:")
    print(f"   Scenes: {len(scenes)}")
    print(f"   Total duration: ~{total_min:.1f} minutes")
    print(f"   Assets ready in: {FINAL_DIR}\n")


if __name__ == "__main__":
    run()
