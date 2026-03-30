# Task Overview: Add YouTube Download Endpoint

The user requested a new API endpoint to download YouTube videos by URL. This allows the system to fetch source videos directly from YouTube instead of requiring them to be manually uploaded or provided locally.

## Changes Made
- **Dependency Update**: Added `yt-dlp` to `requirements.txt`.
- **Data Models**: Added `YouTubeDownloadRequest` with `url`, optional `filename`, and optional `browser`.
- **Anti-Bot Measures**:
    - Configured `yt-dlp` to spoof the `android` player client to bypass "Sign in to confirm you're not a bot" prompts.
    - Added support for extracting cookies from local browsers (Chrome, Safari, Firefox, etc.) via the `browser` parameter.
- **Service Layer**: Updated `download_youtube_video` in `processor.py` with these anti-bot configurations.
- **API Layer**: Updated the `/download-youtube-video` endpoint in `main.py`.

## Technical Decisions
- **Android Spoofing**: One of the most effective non-cookie methods to bypass YouTube's bot detection.
- **Browser Cookies**: Providing a fallback way for users to leverage their own authenticated sessions if spoofing fails.

## Verification
- **Code Review**: Verified that the endpoint correctly parses the request, calls the download function, and handles exceptions with 500 errors.
- **Manual Verification**: Encouraged the user to test with a live YouTube URL.
