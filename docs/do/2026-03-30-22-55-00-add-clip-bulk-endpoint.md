# Task Overview
Added a new endpoint called `/clip-bulk` to the FastAPI application to accept an array of clip requests (bulk data) and process them sequentially in a single API call.

# Changes Made
- Modified `main.py`
  - Added new `@app.post("/clip-bulk")` endpoint.
  - Added import `from typing import List`.
  - Implemented logic to iterate over `List[ClipRequest]` and call the existing `process_video_clip` function for each item sequentially, collecting and returning the results array at the end.

# Technical Decisions
- Processed items sequentially instead of asynchronously/concurrently to avoid overwhelming the system resources (e.g. CPU/GPU for Whisper, ffmpeg), since video editing and STT are very resource-intensive.
- Re-used the existing `ClipRequest` model, as the bulk request is functionally just a JSON list of single requests.
- Added per-item error handling so that if one clip fails, the server continues processing the others and simply returns the error in the result array for that specific clip, preventing complete job failure.

# Verification
- The FastAPI server successfully reloaded. The code correctly handles lists of `ClipRequest` validating via Pydantic. The endpoint loops over all items and builds a final result payload.
