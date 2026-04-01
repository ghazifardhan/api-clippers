import sys
import os
from moviepy import TextClip, ColorClip, CompositeVideoClip

font_path = os.path.join(os.path.dirname(__file__), 'fonts', 'DejaVuSansCondensed-Bold.ttf')

# 1. Test single normal line
try:
    txt = TextClip(text="BAYAR BUMBLE PREMIUM", font=font_path, font_size=50, color="black", method="label")
    print(f"Txt size: {txt.size}, width: {txt.w}, height: {txt.h}")
    bg = ColorClip(size=(int(txt.w + 60), int(txt.h + 20)), color=(255, 255, 255)).with_duration(1)
    
    comp = CompositeVideoClip([bg, txt.with_position('center')]).with_duration(1)
    frame = comp.get_frame(0)
    print(f"Frame shape: {frame.shape}")
except Exception as e:
    print(f"Error text: {e}")

# 2. Test quote icon
try:
    quote_txt = TextClip(text="\"", font=font_path, font_size=112, color="white", method="label")
    print(f"Quote size: {quote_txt.size}")
    bg2 = ColorClip(size=(75, 75), color=(0, 204, 204)).with_duration(1)
    print(f"Bg2 size: {bg2.size}")

    comp2 = CompositeVideoClip([bg2, quote_txt.with_position('center')]).with_duration(1)
    frame2 = comp2.get_frame(0)
    print(f"Frame2 shape: {frame2.shape}")
except Exception as e:
    print(f"Error quote: {e}")
