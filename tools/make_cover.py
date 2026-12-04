"""產生節目封面 cover.jpg（1400×1400，Podcast App 要求正方形、至少 1400 像素）"""
from PIL import Image, ImageDraw, ImageFont
W = 1400
im = Image.new('RGB', (W, W), '#1d2433'); d = ImageDraw.Draw(im)
font = lambda size, bold=False: ImageFont.truetype('C:/Windows/Fonts/msjhbd.ttc' if bold else 'C:/Windows/Fonts/msjh.ttc', size)
mono = lambda size: ImageFont.truetype('C:/Windows/Fonts/consola.ttf', size)
# 背景：一條捷運路線，站點是本書的四個主題
d.line([(120, 1010), (1280, 1010)], fill='#2f5bb7', width=26)
for i, (x, name) in enumerate([(180, '檔案'), (520, '網頁'), (860, '試算表'), (1200, '自動化')]):
    d.ellipse([x - 42, 968, x + 42, 1052], fill='#ffe36e' if i == 1 else '#f6f7f4', outline='#2f5bb7', width=12)
    d.text((x, 1100), name, font=font(52, True), fill='#f6f7f4', anchor='mt')
d.text((120, 150), '通勤學 Python', font=font(150, True), fill='#f6f7f4')
d.text((124, 350), '自動化無聊事', font=font(118, True), fill='#ffe36e')
d.text((128, 540), '>>> import commute', font=mono(64), fill='#8fb0ff')
d.text((128, 630), '每集 15–20 分鐘，不看螢幕也能聽懂', font=font(54), fill='#c9cfdb')
d.text((128, 1270), 'Automate the Boring Stuff with Python 中文導讀', font=font(40), fill='#9aa2b3')
im.save('cover.jpg', quality=90)
print('cover.jpg', im.size)
