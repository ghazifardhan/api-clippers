import os
import uuid
from processor import process_video_clip

def test_ollama_transcription():
    source_video = "old.mp4"
    if not os.path.exists(source_video):
        print(f"Error: {source_video} not found for testing.")
        return

    output_path = f"test_ollama_output_{uuid.uuid4().hex[:4]}.mp4"
    
    print("--- Testing Ollama (gemma:7b) Transcription ---")
    try:
        process_video_clip(
            source_path=source_video,
            start_time="00:00:05",
            end_time="00:00:10",
            hook_caption="Testing Ollama Backend",
            output_path=output_path,
            transcription_model="ollama"
        )
        print(f"Success! Video rendered with Ollama subtitles to: {output_path}")
    except Exception as e:
        print(f"Ollama integration test failed: {e}")

if __name__ == "__main__":
    test_ollama_transcription()
