import sys
import os
from moviepy import TextClip, ColorClip, CompositeVideoClip

font_path = os.path.join(os.path.dirname(__file__), 'fonts', 'DejaVuSansCondensed-Bold.ttf')

# 3. Test empty or space
try:
    for test_str in ["", " ", "   "]:
        print(f"Testing '{test_str}'...")
        txt = TextClip(text=test_str, font=font_path, font_size=50, color="black", method="label")
        print(f"Txt size: {txt.size}")
        bg = ColorClip(size=(100, 75), color=(255, 255, 255)).with_duration(1)
        
        comp = CompositeVideoClip([bg, txt.with_position('center')]).with_duration(1)
        frame = comp.get_frame(0)
        print(f"Frame shape: {frame.shape}")
except Exception as e:
    print(f"Error space: {e}")
