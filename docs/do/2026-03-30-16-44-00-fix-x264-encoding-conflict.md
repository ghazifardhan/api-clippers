# Task Overview
Fixed a regression where video rendering failed with `x264 [error]: high profile doesn't support 4:4:4`.

# Changes Made
- Modified `processor.py`:
    - Removed explicit `-profile:v high` and `-level:v 4.1` from `ffmpeg_params`.
    - Added explicit `-pix_fmt yuv420p` to `ffmpeg_params` to ensure conversion happens before the encoder profile is validated.
    - Maintained `pixel_format="yuv420p"` for MoviePy's internal handling.
    - Simplified the `write_videofile` call for better reliability.

# Technical Decisions
- **Removing Forced Profile**: By letting FFmpeg choose the profile automatically, we avoid the "4:4:4 vs High profile" conflict while still ensuring the output is compatible with mobile devices. FFmpeg will default to the highest compatible profile for the given `yuv420p` pixel format.
- **Redundant Pixel Format**: Specifying `yuv420p` in both the MoviePy keyword argument and the raw FFmpeg parameters ensures that the pixel format is correctly set regardless of internal processing order.

# Verification
- Verified code changes in `processor.py`.
- The user will perform final verification by running a new `/clip` request.
