# Task Overview
Added documentation to help users set up and start the server project.

# Changes Made
- Created `README.md`: Contains project description, prerequisites, setup instructions, and API usage examples.

# Technical Decisions
- Used standard FastAPI/Uvicorn running commands.
- Included Whisper and FFmpeg as prerequisite requirements.
- Provided a clear `curl` example for API interaction.
- Documented `fonts/` requirement for MoviePy TextClip.

# Verification
- Verified file existence and correct instructions via code analysis of `main.py`, `processor.py`, and `requirements.txt`.
- Ensured the `README.md` reflects the actual implementation of the `/clip` endpoint.
