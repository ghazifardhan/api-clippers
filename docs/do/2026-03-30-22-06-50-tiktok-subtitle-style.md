# Task Overview
Replicate the TikTok subtitle style from a reference video, featuring word-level highlighting with a blue background, all-caps bold text, and a "pop" animation.

# Changes Made
- `processor.py`:
  - Updated `model.transcribe` to include `word_timestamps=True`.
  - Refactored subtitle generation to iterate over individual words.
  - Applied style: `color='white'`, `bg_color='blue'`, `font_size=70`, `method='label'`.
  - Added a `zoom` function to `resized()` for a "pop" effect.
  - Forced text to `.upper()`.

# Technical Decisions
- **Word-level highlighting**: Used Whisper's `word_timestamps` to get precise timing for each word, enabling the "karaoke" style.
- **Background box**: Used `TextClip`'s `bg_color` attribute for the signature blue highlight.
- **Animation**: Implemented a procedural zoom (0.8x to 1.0x in 0.1s) for each word to create the "pop" effect seen on TikTok.
- **Venv Activation**: Restarted tests with `source venv/bin/activate` as requested by the user to ensure environment consistency.

# Verification
- Ran `test_stt.py` which processed 10 seconds of `old.mp4`.
- Verified the output `test_subtitle_output.mp4` using the `browser_subagent`.
- Confirmed all-caps, blue background, bold font, and animations are working as expected.
