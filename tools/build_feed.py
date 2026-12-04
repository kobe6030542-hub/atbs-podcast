"""依 episodes.json 產生 Podcast 訂閱檔 feed.xml 與網頁 index.html
用法：python tools/build_feed.py https://帳號.github.io/repo名稱"""
import json, os, sys, html, email.utils, datetime
from mutagen.mp3 import MP3
BASE = sys.argv[1].rstrip('/')
SHOW = dict(title='通勤學 Python：自動化無聊事', author='曉臻、曉雨（AI 語音）',
    desc='《Automate the Boring Stuff with Python》第 3 版的中文口語導讀，一章一集，適合通勤時收聽。節目稿為另行撰寫的導讀，不是原書朗讀；語音由微軟神經語音合成。依原書授權，本節目以 CC BY-NC-SA 4.0 釋出。')
eps = json.load(open('episodes.json', encoding='utf-8'))
esc = lambda s: html.escape(s, quote=True)
items = []
for e in sorted(eps, key=lambda e: e['date'], reverse=True):
    f = 'episodes/%s.mp3' % e['id']; size = os.path.getsize(f); secs = int(MP3(f).info.length)
    date = email.utils.format_datetime(datetime.datetime.fromisoformat(e['date']).replace(tzinfo=datetime.timezone(datetime.timedelta(hours=8))))
    e.update(size=size, secs=secs, url='%s/%s' % (BASE, f))
    items.append('''  <item>
    <title>%s</title>
    <description>%s</description>
    <enclosure url="%s" length="%d" type="audio/mpeg"/>
    <guid isPermaLink="false">atbs-podcast-%s</guid>
    <pubDate>%s</pubDate>
    <itunes:duration>%d</itunes:duration>
    <itunes:episode>%d</itunes:episode>
    <itunes:explicit>false</itunes:explicit>
  </item>''' % (esc(e['title']), esc(e['desc']), e['url'], size, e['id'], date, secs, e['n']))
feed = '''<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:itunes="http://www.itunes.com/dtds/podcast-1.0.dtd" xmlns:atom="http://www.w3.org/2005/Atom">
<channel>
  <title>%(t)s</title>
  <link>%(b)s/</link>
  <atom:link href="%(b)s/feed.xml" rel="self" type="application/rss+xml"/>
  <language>zh-tw</language>
  <description>%(d)s</description>
  <copyright>CC BY-NC-SA 4.0</copyright>
  <itunes:author>%(a)s</itunes:author>
  <itunes:summary>%(d)s</itunes:summary>
  <itunes:image href="%(b)s/cover.jpg"/>
  <itunes:category text="Technology"/>
  <itunes:category text="Education"/>
  <itunes:explicit>false</itunes:explicit>
  <itunes:type>episodic</itunes:type>
%(i)s
</channel>
</rss>
''' % dict(t=esc(SHOW['title']), b=BASE, d=esc(SHOW['desc']), a=esc(SHOW['author']), i='\n'.join(items))
open('feed.xml', 'w', encoding='utf-8').write(feed)
rows = ''.join('<li><h2>%s</h2><p>%s</p><audio controls preload="none" src="%s"></audio><p class="m">%d 分鐘 · <a href="scripts/%s.txt">節目稿</a> · <a href="%s" download>下載 MP3</a></p></li>' % (esc(e['title']), esc(e['desc']), 'episodes/%s.mp3' % e['id'], round(e['secs'] / 60), e['id'], 'episodes/%s.mp3' % e['id']) for e in sorted(eps, key=lambda e: e['n']))
page = '''<!doctype html><html lang="zh-Hant"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>%(t)s</title><link rel="alternate" type="application/rss+xml" title="%(t)s" href="feed.xml">
<style>body{margin:0;font:17px/1.7 -apple-system,"PingFang TC","Microsoft JhengHei",sans-serif;background:#f6f7f4;color:#1d2433}main{max-width:40rem;margin:0 auto;padding:1.5rem 1rem 4rem}
header{display:flex;gap:1rem;align-items:center}header img{width:120px;height:120px;border-radius:14px}h1{font-size:1.5rem;margin:0}
.sub{background:#fff;border:1px solid #dde1e6;border-radius:12px;padding:.8rem 1rem;margin:1.2rem 0}.sub code{display:block;overflow-wrap:anywhere;background:#f0f2f6;padding:.4rem .6rem;border-radius:6px;margin:.4rem 0}
ol{list-style:none;padding:0}li{background:#fff;border:1px solid #dde1e6;border-radius:12px;padding:.8rem 1rem;margin:.8rem 0}li h2{font-size:1.1rem;margin:0}li p{margin:.3rem 0}audio{width:100%%}.m{font-size:.85rem;color:#5d6577}
footer{font-size:.8rem;color:#5d6577}@media (prefers-color-scheme:dark){body{background:#14171d;color:#e7e9ee}li,.sub{background:#1c2029;border-color:#2d3340}.sub code{background:#252a35}a{color:#8fb0ff}}</style></head>
<body><main><header><img src="cover.jpg" alt=""><div><h1>%(t)s</h1><p>%(d)s</p></div></header>
<div class="sub"><b>在手機上訂閱</b>：打開 Podcast App（Apple Podcasts 選「資料庫 → ⋯ → 依 URL 追蹤節目」，Pocket Casts、Podcast Addict 選「新增 RSS 網址」），貼上：<code>%(b)s/feed.xml</code></div>
<ol>%(r)s</ol>
<footer>節目稿依 Al Sweigart《Automate the Boring Stuff with Python》第 3 版（<a href="https://automatetheboringstuff.com/3e/">automatetheboringstuff.com</a>，CC BY-NC-SA 4.0）另行撰寫，本節目同樣以 CC BY-NC-SA 4.0 釋出，僅供非商業學習使用。</footer></main></body></html>
''' % dict(t=esc(SHOW['title']), d=esc(SHOW['desc']), b=BASE, r=rows)
open('index.html', 'w', encoding='utf-8').write(page)
print('feed.xml：%d 集；index.html' % len(eps))
