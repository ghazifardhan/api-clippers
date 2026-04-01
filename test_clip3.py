import sys
import os
from moviepy import TextClip, ColorClip, CompositeVideoClip

font_path = os.path.join(os.path.dirname(__file__), 'fonts', 'DejaVuSans-Bold.ttf')

try:
    print("Testing subtitle generation...")
    text_padded = "\n "
    txt = TextClip(
        text=text_padded,
        font_size=30,
        color='#FCBE11',
        method='caption',
        size=(int(1080 * 0.8), None),
        text_align='center',
        font=font_path,
        stroke_color='black',
        stroke_width=2.0
    )
    print(f"Txt size: {txt.size}")
    
    bg = ColorClip(size=(1080, 1920), color=(255, 255, 255)).with_duration(1)
    
    comp = CompositeVideoClip([bg, txt.with_position(('center', 0.7), relative=True)]).with_duration(1)
    frame = comp.get_frame(0)
    print(f"Frame shape: {frame.shape}")
except Exception as e:
    print(f"Error subtitle: {e}")
