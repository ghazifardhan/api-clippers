import sys
import os
from moviepy import TextClip, CompositeVideoClip, ColorClip

# We use the font in the processor.py directory
font_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fonts', 'DejaVuSans-Bold.ttf')

def test_textclip(text):
    # Attempt 1: Just label
    t1 = TextClip(text=text, font_size=48, color='white', font=font_path, stroke_color='black', stroke_width=1.0, method='label')
    t1.save_frame('test_label.png')

    # Attempt 2: label with padding in string
    t2 = TextClip(text=f" {text} ", font_size=48, color='white', font=font_path, stroke_color='black', stroke_width=1.0, method='label')
    t2.save_frame('test_label_padded.png')

    # Attempt 4: caption with fixed height and background, text_align='center'
    w = t1.w + 40
    t4 = TextClip(text=text, font_size=48, color='white', bg_color='blue', font=font_path, stroke_color='black', stroke_width=1.0, method='caption', size=(w, 80), text_align='center')
    t4.save_frame('test_caption_fixed_height.png')
    
    # Attempt 5: same but without background, manually composite
    t5 = TextClip(text=text, font_size=48, color='white', font=font_path, stroke_color='black', stroke_width=1.0, method='caption', size=(w, 80), text_align='center')
    bg = ColorClip(size=(w, 80), color=(0, 0, 255)).with_duration(1)
    t5_comp = CompositeVideoClip([bg, t5.with_position('center')])
    t5_comp.save_frame('test_caption_manual_bg.png')

if __name__ == '__main__':
    test_textclip("ANDA")
