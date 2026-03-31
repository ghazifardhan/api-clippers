# Task Overview: Subtitle Quality & Performance Fix

The objective was to reduce "misses" and transcription hallucinations in automated Indonesian video subtitles while managing the 4GB VRAM constraint of the RTX 3050 GPU.

## Changes Made
- **[processor.py](file:///home/ghazifardhan/Documents/Programming_2/contents/clippers/processor.py)**:
    - Upgraded Whisper model from `base` (74M parameters) to `small` (461M parameters).
    - Offloaded Whisper inference to the **CPU** (`device="cpu"`) to avoid VRAM contention with Ollama/Gemma.
    - Increased `beam_size` from 1 to 5 to improve transcription accuracy using a deeper search.
    - Retained `language='id'` and `initial_prompt` for Indonesian context.
    - Updated Ollama refinement prompt to be strictly literal and grammatically correct.

## Technical Decisions
- **CPU Offloading**: The user's i5-12500H (12 cores) is highly efficient for Whisper `small` inference. Moving it to the CPU ensures that Gemma (7B) has the entire 4GB GPU VRAM, preventing system hangs and OOM errors encountered in the previous attempt.
- **Beam Search**: Increasing the beam size to 5 significantly reduces missed words and hallucinations by allowing the model to explore multiple transcription hypotheses simultaneously.

## Verification
- Successfully ran `python3 test_ollama_stt.py`.
- Verified that the `small` model loads on CPU and produces accurate Indonesian text (e.g., *"Anda akan akhirnya ditangkap"*).
- Verified that the system no longer hangs during simultaneous Whisper + Ollama execution.
