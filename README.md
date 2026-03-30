# Video Clipper API

This is a FastAPI-based server that processes video files, clips them based on specified time stamps, performs smart cropping for vertical (9:16) format, and overlays STT-generated subtitles using OpenAI's Whisper model.

## Prerequisites

- **Python 3.8+**
- **FFmpeg**: Required by MoviePy and Whisper.
  - On macOS: `brew install ffmpeg`
  - On Ubuntu: `sudo apt update && sudo apt install ffmpeg`
- **GPU (Optional)**: If available, Whisper will automatically use NVIDIA GPU with CUDA for faster transcription.

## Setup

1.  **Clone the repository**:
    ```bash
    git clone <repository_url>
    cd api-clippers
    ```

2.  **Create a Virtual Environment**:
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows: venv\Scripts\activate
    ```

3.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

4.  **Prepare Assets**:
    - Place your source video file (e.g., `source_video.mp4`) in the root directory or specify the path in the request.
    - Ensure fonts are available in the `fonts/` directory (the project expects `fonts/DejaVuSans-Bold.ttf`).

## Running the Server

Start the server using:
```bash
python main.py
```
Or with `uvicorn`:
```bash
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```
The API will be available at `http://localhost:8000`.

## API Usage

### `POST /clip`

Triggers the video clipping and processing.

**Request Body (`application/json`)**:
```json
{
  "rank": 1,
  "start_timestamp": "00:10",
  "end_timestamp": "00:40",
  "duration_seconds": 30,
  "clip_title": "Viral Moment",
  "viral_score": 95,
  "viral_category": "comedy",
  "why_it_works": "High engagement at start",
  "hook_caption": "Wait for it...",
  "cut_note": "Trim edges",
  "source_video": "source_video.mp4"
}
```

**Example `curl` Command**:
```bash
curl -X POST http://localhost:8000/clip \
     -H "Content-Type: application/json" \
     -d '{
       "rank": 1,
       "start_timestamp": "00:10",
       "end_timestamp": "00:40",
       "duration_seconds": 30,
       "clip_title": "Example Clip",
       "viral_score": 90,
       "viral_category": "education",
       "why_it_works": "Informative hook",
       "hook_caption": "Did you know?",
       "cut_note": "None",
       "source_video": "source_video.mp4"
     }'
```

**Response**:
```json
{
  "status": "success",
  "output_file": "/path/to/project/clip_1_xxxxxx.mp4",
  "clip_details": {
    "title": "Example Clip",
    "duration": 30,
    "viral_score": 90
  }
}
```

## Logging

- The server logs output to `server.log`.
- Processing details and Whisper status are printed to the console.
