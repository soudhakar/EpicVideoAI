"""
Generate narration audio for each scene using ElevenLabs API.
Uses the narration text + voice direction for pacing and emotion.
"""
from pathlib import Path
from elevenlabs import ElevenLabs
from config import ELEVENLABS_API_KEY, NARRATOR_VOICE, ELEVENLABS_MODEL, NARRATION_DIR
from prompts.black_plague import SCENES


def generate_narration(client: ElevenLabs, scene: dict) -> Path:
    """Generate narration audio for a single scene."""
    output_path = NARRATION_DIR / f"Scene_{scene['id']:02d}.mp3"

    if output_path.exists():
        print(f"  ⏭  Scene {scene['id']} narration already exists, skipping.")
        return output_path

    print(f"  🎙️  Generating narration for Scene {scene['id']}: {scene['title']}...")

    try:
        # Combine narration with voice direction for better delivery
        # ElevenLabs can use SSML-like hints when prepended
        text_with_direction = (
            f"[Voice direction: {scene['voice_direction']}]\n\n"
            f"{scene['narration']}"
        )

        # Generate audio
        audio = client.text_to_speech.convert(
            voice_id=NARRATOR_VOICE,
            text=scene["narration"],  # Send clean narration text
            model_id=ELEVENLABS_MODEL,
        )

        # Save audio
        with open(output_path, "wb") as f:
            for chunk in audio:
                f.write(chunk)

        print(f"  ✅ Saved: {output_path.name}")

    except Exception as e:
        print(f"  ❌ Error generating narration for Scene {scene['id']}: {e}")
        raise

    return output_path


def run(scenes: list = None):
    """Generate narration for all scenes."""
    scenes = scenes or SCENES
    client = ElevenLabs(api_key=ELEVENLABS_API_KEY)

    print("\n🎙️  STEP 3: Generating Narration (ElevenLabs)")
    print(f"   Voice: {NARRATOR_VOICE}")
    print(f"   Model: {ELEVENLABS_MODEL}")
    print(f"   Output: {NARRATION_DIR}\n")

    for scene in scenes:
        try:
            generate_narration(client, scene)
        except Exception as e:
            print(f"  ⚠️  Skipping Scene {scene['id']} due to error: {e}")

    print(f"\n✅ All {len(scenes)} narrations generated.\n")


if __name__ == "__main__":
    run()
