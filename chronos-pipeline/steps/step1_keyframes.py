"""
Generate keyframe images for each scene using Google Gemini API (Nano Banana Pro).
Scene 1 is generated first as the style reference.
Scenes 2-10 include Scene 1's image as a reference for style consistency.
"""
import base64
import time
from pathlib import Path
from google import genai
from google.genai import types
from google.genai.errors import ClientError
from PIL import Image
import io

from config import GEMINI_API_KEY, IMAGE_MODEL, IMAGE_ASPECT_RATIO, KEYFRAMES_DIR
from prompts.black_plague import SCENES, STYLE_INSTRUCTION

MAX_RETRIES = 3
INITIAL_BACKOFF = 10  # seconds


def generate_keyframe(client, scene: dict, reference_image_path: Path = None) -> Path:
    """Generate a single keyframe image for a scene, with retry on rate limits."""
    output_path = KEYFRAMES_DIR / f"Scene_{scene['id']:02d}.png"

    if output_path.exists():
        print(f"  ⏭  Scene {scene['id']} keyframe already exists, skipping.")
        return output_path

    # Build the prompt content
    contents = []

    # If we have a reference image (Scenes 2-10), include it for style consistency
    if reference_image_path and reference_image_path.exists():
        ref_image = Image.open(reference_image_path)
        contents.append(ref_image)
        contents.append(f"{STYLE_INSTRUCTION}\n\n{scene['image_prompt']}")
    else:
        contents.append(scene['image_prompt'])

    # Configure for image output
    config = types.GenerateContentConfig(
        response_modalities=["IMAGE"],
        image_config=types.ImageConfig(
            aspect_ratio=IMAGE_ASPECT_RATIO,
        ),
    )

    print(f"  🎨 Generating Scene {scene['id']}: {scene['title']}...")

    for attempt in range(1, MAX_RETRIES + 1):
        try:
            response = client.models.generate_content(
                model=IMAGE_MODEL,
                contents=contents,
                config=config,
            )

            # Extract and save the image
            for part in response.parts:
                if part.inline_data:
                    image = Image.open(io.BytesIO(part.inline_data.data))
                    image.save(output_path, "PNG")
                    print(f"  ✅ Saved: {output_path.name} ({image.size[0]}x{image.size[1]})")
                    return output_path

            raise RuntimeError(f"No image generated for Scene {scene['id']}")

        except ClientError as e:
            if e.code == 429 and attempt < MAX_RETRIES:
                wait = INITIAL_BACKOFF * attempt
                print(f"  ⏳ Rate limited (attempt {attempt}/{MAX_RETRIES}). Waiting {wait}s...")
                time.sleep(wait)
                continue
            print(f"  ❌ Error generating Scene {scene['id']}: {e}")
            raise

        except Exception as e:
            print(f"  ❌ Error generating Scene {scene['id']}: {e}")
            raise

    raise RuntimeError(f"Failed after {MAX_RETRIES} retries for Scene {scene['id']}")


def run(scenes: list = None):
    """Generate all keyframes. Scene 1 first, then 2-10 with style reference."""
    scenes = scenes or SCENES
    client = genai.Client(api_key=GEMINI_API_KEY)

    print("\n🖼️  STEP 1: Generating Keyframes (Nano Banana Pro)")
    print(f"   Model: {IMAGE_MODEL}")
    print(f"   Aspect ratio: {IMAGE_ASPECT_RATIO}")
    print(f"   Output: {KEYFRAMES_DIR}\n")

    # Generate Scene 1 first (no reference)
    scene1 = scenes[0]
    try:
        reference_path = generate_keyframe(client, scene1)
    except Exception as e:
        print(f"  ⚠️  Scene 1 failed: {e}")
        print(f"  ⚠️  Continuing without style reference...")
        reference_path = None

    # Generate remaining scenes with Scene 1 as style reference (if available)
    for scene in scenes[1:]:
        try:
            generate_keyframe(client, scene, reference_image_path=reference_path)
        except Exception as e:
            print(f"  ⚠️  Skipping Scene {scene['id']} due to error: {e}")
        # Rate limiting — be respectful to the free tier
        time.sleep(10)

    generated = len(list(KEYFRAMES_DIR.glob("Scene_*.png")))
    print(f"\n✅ {generated}/{len(scenes)} keyframes generated.\n")


if __name__ == "__main__":
    run()
