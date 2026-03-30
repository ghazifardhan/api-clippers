# Task Overview
Fixed an issue where generated video clips were not playable on Android and iOS devices.

# Changes Made
- Modified `processor.py`:
    - Updated `write_videofile` to use `pixel_format="yuv420p"`, which is mandatory for iOS compatibility.
    - Added `ffmpeg_params` to include:
        - `-movflags +faststart`: Moves the metadata (moov atom) to the beginning for immediate playback.
        - `-profile:v high`: Uses the standard High profile for H.264.
        - `-level:v 4.1`: Sets a widely supported level for mobile hardware decoders.

# Technical Decisions
- **YUV420P**: Most mobile devices do not support High 10 or High 4:4:4 profiles which can sometimes be produced by default encoders if the source uses them. Standardizing to YUV420P ensures universal playback.
- **FastStart**: This is essential for videos intended for social media or web distribution, as it allows the device to start playing the video file before the entire file is downloaded.
- **H.264 Profile 4.1**: This is the sweet spot for modern mobile devices, offering high quality with broad hardware acceleration support.

# Verification
- Verified code changes in `processor.py`.
- The user will perform the final verification by attempting to play newly generated clips on their mobile devices.
