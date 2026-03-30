# Task Summary
Added visual progress feedback to the terminal during video rendering and bulk processing operations.

# Changes Made
- `processor.py`:
  - Removed `logger=None` from `write_videofile` to enable the native MoviePy/tqdm progress bar in the terminal during rendering.
- `main.py`:
  - Added a progress counter for bulk clipping jobs (e.g., "[Bulk Progress] 2/5 - Processing Clip: ...").

# Technical Decisions
- Enabled the standard MoviePy logger instead of suppressing it, which uses `tqdm` under the hood to show a real-time progress bar of the render frames. This provides much-needed visibility during longer exports.
- Added a simple text-based counter to `trigger_clip_bulk` since standard Pydantic lists don't natively provide processing progress through FastAPI's logging layer.
