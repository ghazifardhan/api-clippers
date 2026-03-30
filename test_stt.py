import os
import sys
from processor import process_video_clip

def test():
    source = "old.mp4"
    if not os.path.exists(source):
        print(f"Error: {source} not found.")
        return
        
    output = "test_subtitle_output.mp4"
    start = "00:00:05"
    end = "00:00:15"
    hook = "STT TEST"
    
    print(f"Running STT test on {source}...")
    try:
        process_video_clip(source, start, end, hook, output)
        print(f"Test complete! Output saved to {output}")
    except Exception as e:
        print(f"Test failed manually: {e}")

if __name__ == "__main__":
    test()
