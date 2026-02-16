"""
Main orchestrator — runs the complete Chronos production pipeline.

Usage:
    python run_pipeline.py                    # Run all steps
    python run_pipeline.py --step 1           # Run only keyframe generation
    python run_pipeline.py --step 2           # Run only video animation
    python run_pipeline.py --step 3           # Run only narration
    python run_pipeline.py --step 4           # Run only metadata
    python run_pipeline.py --scenes 1,7       # Run only scenes 1 and 7 (all steps)
    python run_pipeline.py --step 1 --scenes 1,7  # Keyframes for scenes 1 and 7 only
"""
import argparse
import sys
import time

from config import EPISODE_TITLE, OUTPUT_DIR
from prompts.black_plague import SCENES
from steps import step1_keyframes, step2_animate, step3_narration, step4_metadata


def main():
    parser = argparse.ArgumentParser(description="Chronos Documentary Pipeline")
    parser.add_argument("--step", type=int, choices=[1, 2, 3, 4],
                        help="Run a specific step only (1=keyframes, 2=video, 3=narration, 4=metadata)")
    parser.add_argument("--scenes", type=str, default=None,
                        help="Comma-separated scene IDs to process (e.g., '1,7')")
    args = parser.parse_args()

    # Filter scenes if specified
    if args.scenes:
        scene_ids = [int(s.strip()) for s in args.scenes.split(",")]
        scenes = [s for s in SCENES if s["id"] in scene_ids]
        if not scenes:
            print(f"❌ No scenes found with IDs: {scene_ids}")
            sys.exit(1)
    else:
        scenes = SCENES

    # Header
    print("=" * 60)
    print(f"  CHRONOS PIPELINE — {EPISODE_TITLE}")
    print(f"  Processing {len(scenes)} scene(s)")
    print(f"  Output: {OUTPUT_DIR}")
    print("=" * 60)

    start_time = time.time()

    steps = {
        1: ("Keyframes", step1_keyframes.run),
        2: ("Video Animation", step2_animate.run),
        3: ("Narration", step3_narration.run),
        4: ("Edit Metadata", step4_metadata.run),
    }

    if args.step:
        # Run single step
        name, func = steps[args.step]
        print(f"\n▶ Running Step {args.step}: {name}")
        func(scenes)
    else:
        # Run all steps
        for step_num, (name, func) in steps.items():
            print(f"\n{'─' * 60}")
            print(f"▶ Step {step_num}/4: {name}")
            print(f"{'─' * 60}")
            func(scenes)

    elapsed = time.time() - start_time
    print(f"\n{'=' * 60}")
    print(f"  ✅ PIPELINE COMPLETE in {elapsed:.0f}s ({elapsed/60:.1f} min)")
    print(f"  Assets: {OUTPUT_DIR}")
    print(f"{'=' * 60}\n")


if __name__ == "__main__":
    main()
