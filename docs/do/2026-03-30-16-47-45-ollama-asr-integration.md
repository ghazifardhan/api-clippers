# Task Logging: Ollama Transcription Integration

**Date:** 2026-03-30

## Task Overview
The user requested a new API endpoint option `model="ollama"` to use the local `qwen3.5` model for audio transcription, alongside the existing Whisper backend.

## Changes Made
- **[models.py](file:///home/ghazifardhan/Documents/Programming_2/contents/clippers/models.py)**: Added `model: Optional[str] = "whisper"` to the `ClipRequest` schema.
- **[main.py](file:///home/ghazifardhan/Documents/Programming_2/contents/clippers/main.py)**: Refactored `/clip` and `/clip-bulk` to pass the `model` parameter to the processing engine.
- **[processor.py](file:///home/ghazifardhan/Documents/Programming_2/contents/clippers/processor.py)**:
    - Added `transcribe_with_ollama` function using `requests` and `base64` for multimodal audio-to-text.
    - Implemented a time-based segmentation fallback (8 words per chunk) to create sync timestamps from LLM raw text output.
    - Integrated the new backend into the `process_video_clip` pipeline.

## Technical Decisions
- **Requests vs Ollama SDK**: Used the native `requests` library for Ollama API calls to ensure stability across different `venv` environments without requiring complex package management.
- **Segmentation Strategy**: Since Qwen3.5 does not provide native timestamps, I implemented an even-split duration logic based on the total audio clip length.

## Verification
- Sent a manual test request to the local Ollama API to verify connectivity.
- Created `test_ollama_stt.py` to end-to-end test the clipping and transcription pipeline.
- Verified that `qwen3.5` responds to prompts correctly.
