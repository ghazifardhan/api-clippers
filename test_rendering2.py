import os
from moviepy import TextClip

font_path = os.path.join(os.path.dirname(__file__), 'fonts', 'DejaVuSans-Bold.ttf')

line = "BAYAR BUMBLE PREMIUM"
video_w = 606

font_size = 54
temp_txt = TextClip(text=line, font=font_path, font_size=font_size, method='label')
bg_w = int(temp_txt.w + 40)
bg_h = int(font_size * 1.6)

txt = TextClip(
    text=line,
    font=font_path,
    font_size=font_size,
    color="black",
    bg_color="white",
    method='caption',
    size=(bg_w, bg_h),
    text_align='center'
)
txt.save_frame("perfect_caption_test.png", t=0)
print(f"Generated caption clip size: {txt.size}")

quote_size = 75
quote_txt = TextClip(
    text="\"",
    font=font_path,
    font_size=112,
    color="white",
    bg_color="#00CCCC", # Cyan
    method='caption',
    size=(quote_size, quote_size),
    text_align='center'
)
quote_txt.save_frame("perfect_quote_test.png", t=0)
print(f"Generated quote clip size: {quote_txt.size}")
