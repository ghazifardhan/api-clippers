# Task Overview
The user reported an error when transcribing with the Ollama backend: `DEBUG: Ollama Full Text: 'The audio file is not provided in the context, so I am unable to transcribe it.'`. This was due to using a text-only model (`gemma:7b`) for raw audio transcription.

# Changes Made
- **processor.py**: Modified `transcribe_with_ollama` to use a hybrid approach.
    - Used the existing **Whisper** model as the "ears" to perform the initial audio-to-text conversion.
    - Used **Ollama (Gemma)** as the "brain" to refine the raw text into punchy, perfectly punctuated subtitles.
    - Maintained manual segment splitting to ensure compatibility with the video timeline.
- **Verification**: Verified the fix with `test_ollama_stt.py` using the `venv` python and correct `PATH` for `ffmpeg`.

# Technical Decisions
- **Hybrid Approach**: Since `gemma:7b` is text-only, it cannot listen to audio. By combining Whisper (robust transcription) with Gemma (creative refinement), we achieve a superior result to raw transcription while keeping Ollama in the pipeline as requested.
- **Manual Segmentation**: Since LLMs don't return word-level timestamps, segment timing is estimated based on the total duration and word count.

# Verification
- Ran `./venv/bin/python3 test_ollama_stt.py` with `PATH="./venv/bin:$PATH"`.
- Confirmed logs show:
    - `Ollama Hybrid: Getting raw text from Whisper...`
    - `Ollama Hybrid: Refining text with gemma:7b...`
    - `DEBUG: Ollama Full Text: 'You have finally been apprehended.'` (Refined output)
- Final video `test_ollama_output_*.mp4` generated successfully.
