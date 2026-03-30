# Task Overview
Revert the subtitle aesthetic from the "TikTok" style (blue block background, word-level timing, all-caps) back to a standard stylized format showing phrase-level yellow text with black outlines.

# Changes Made
- Modified `processor.py` to revert word-level grouping back to segment-level phrase grouping by iterating over `result['segments']` instead of pulling individual `words`.
- Removed the blue bounding box, text animations, and uppercase transformation logic.
- Applied `color='yellow'`, `stroke_color='black'`, and `stroke_width=2.5` to visually match the provided reference image ("Gua cek, lainnya."). 
- Set TextClip `method='caption'` and `size=(int(video.w * 0.9), None)` to ensure the text beautifully wraps within the width of the frame.

# Technical Decisions
- Switched back from exact word timing to Segment timing arrays provided natively by the whisper output, which drastically improves render speed because fewer `TextClip` objects must be composited.
- Relied on `method='caption'` for native multi-line text wrapping so longer sentences naturally fold into a legible block without needing artificial newline generation.

# Verification
- Ran the pipeline manually via `test_stt.py` and extracted video frames using `ffmpeg`.
- Visually reviewed the `reverted_verification.png` test frame to ensure it accurately reflected the color, stroke width, casing, and alignment of the source materials provided.
