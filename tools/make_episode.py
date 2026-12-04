"""把節目稿合成成一集 MP3。
用法：python tools/make_episode.py scripts/ep13.txt episodes/ep13.mp3 "第 13 集｜標題"
節目稿格式：每行「A：台詞」或「B：台詞」；空行＝換段（停頓長一點）；「B：……」＝停頓五秒；# 開頭是註解。"""
import asyncio, re, sys, io
import edge_tts, lameenc
from mutagen.id3 import ID3, TIT2, TPE1, TALB, TCON, COMM

VOICE = {'A': 'zh-TW-HsiaoChenNeural', 'B': 'zh-TW-HsiaoYuNeural'}   # zh-TW-YunJheNeural 目前服務端拒絕連線
RATE = '+4%'
SR, KBPS = 24000, 48        # edge-tts 預設輸出：24 kHz、48 kbps、單聲道

def silence(sec):
    """產生和 edge-tts 同規格的靜音 MP3，用來在句子之間停頓"""
    enc = lameenc.Encoder(); enc.set_bit_rate(KBPS); enc.set_in_sample_rate(SR); enc.set_channels(1); enc.set_quality(2)
    return bytes(enc.encode(b'\x00\x00' * int(SR * sec)) + enc.flush())

def parse(path):
    items = []
    for line in open(path, encoding='utf-8').read().split('\n'):
        line = line.strip()
        if line.startswith('#'): continue
        if not line: items.append(('pause', 0.9)); continue
        m = re.match(r'([AB])：(.+)', line)
        if not m: raise ValueError('看不懂這一行：' + line)
        who, text = m[1], m[2].strip()
        if re.fullmatch(r'[.…。\s]+', text): items.append(('pause', 5.0))
        else: items.append((who, text))
    return items

async def say(sem, who, text):
    async with sem:
        for tries in range(4):
            try:
                buf = io.BytesIO()
                async for chunk in edge_tts.Communicate(text, VOICE[who], rate=RATE).stream():
                    if chunk['type'] == 'audio': buf.write(chunk['data'])
                if buf.tell(): return buf.getvalue()
            except Exception as e:
                print('重試', tries + 1, e)
            await asyncio.sleep(2 + tries * 3)
        raise RuntimeError('合成失敗：' + text[:30])

async def main(src, out, title):
    items = parse(src); sem = asyncio.Semaphore(3)
    lines = [x for x in items if x[0] != 'pause']
    audio = await asyncio.gather(*(say(sem, w, t) for w, t in lines))
    it = iter(audio); gap = silence(0.35); parts = []
    for kind, v in items:
        if kind == 'pause': parts.append(silence(v))
        else: parts.append(next(it)); parts.append(gap)
    data = b''.join(parts)
    open(out, 'wb').write(data)
    tags = ID3(); tags.add(TIT2(encoding=3, text=title)); tags.add(TPE1(encoding=3, text='曉臻、曉雨（AI 語音）'))
    tags.add(TALB(encoding=3, text='通勤學 Python：自動化無聊事')); tags.add(TCON(encoding=3, text='Podcast'))
    tags.add(COMM(encoding=3, lang='zho', desc='', text='依《Automate the Boring Stuff with Python》第 3 版撰寫的導讀，CC BY-NC-SA 4.0'))
    tags.save(out)
    secs = len(data) * 8 / (KBPS * 1000)
    print('%s：%d 句，%d 分 %d 秒，%.1f MB' % (out, len(lines), secs // 60, secs % 60, len(data) / 1e6))

if __name__ == '__main__':
    asyncio.run(main(*sys.argv[1:4]))
