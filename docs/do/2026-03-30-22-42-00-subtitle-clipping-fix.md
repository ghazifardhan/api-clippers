# Task Overview
Fix the issue where subtitles were cut off at the bottom and the background box padding was disproportionate.

# Changes Made
- `processor.py`:
  - Replaced `method='label'` and `method='caption'` sizing logic with a two-pass architecture.
  - Implemented a temporary `TextClip` pass to accurately measure the tight width of the word (`temp_clip.w`).
  - Switched the final text render to `method='caption'` using `size=(w + 40, 80)` to define a perfectly centered, fixed-height, auto-scaling-width box.
  - Removed old manual composite clip workarounds.

# Technical Decisions
- **Preventing ImageMagick cutoffs**: By setting a fixed height of `80` with `method='caption'` and adding horizontal padding (`w + 40`), we forced MoviePy/ImageMagick to allocate a large enough canvas for the text and its stroke before painting the blue background. This circumvented the font baseline calculations that were prematurely cropping the bottom of letters.
- **Proportional Padding**: Dynamically calculating the box width based on the actual word size ensures the blue padding is visually even on the left and right, while the fixed height guarantees vertical consistency across all words.

# Verification
- Wrote a separate `test_text.py` script to isolate and debug MoviePy's exact `TextClip` behavior.
- Executed the `test_stt.py` script and extracted a test frame using `ffmpeg`.
- Verified the final output frame (`final_perfect_caption_verification.png`) to ensure zero character clipping and perfect aesthetic proportions.
