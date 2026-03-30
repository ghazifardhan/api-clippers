# Task Overview
Fixed an issue where subtitles (specifically descenders and strokes) were clipped at the bottom of the video in `processor.py`.

# Changes Made
- Modified `processor.py`:
    - Updated subtitle generation logic to append a trailing newline `\n ` to each segment.
    - Increased `stroke_width` from `1.5` to `2.0` for better visibility and a more "premium" look.
    - Reverted subtitle `size` width from `0.7` to `0.8` of the video width to provide more horizontal breathing room and prevent unnecessary wrapping.
    - Simplified the subtitle segment filtering logic.

# Technical Decisions
- Adding a trailing newline is the most reliable workaround for ImageMagick's `caption:` protocol clipping descenders in MoviePy.
- Increasing the stroke width helps the text stand out better against complex backgrounds.
- Using 80% width instead of 70% reduces the number of segments that wrap into multiple lines, improving readability.

# Verification
- Verified the code logic in `processor.py`.
- Checked line positioning (`0.7` relative height) to ensure the added newline doesn't push the text off-screen.
