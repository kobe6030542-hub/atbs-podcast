# 通勤學 Python：自動化無聊事

《Automate the Boring Stuff with Python》第 3 版的中文口語導讀 Podcast，一章一集。

- 收聽頁面：GitHub Pages 上的 `index.html`
- 訂閱：把 `feed.xml` 的網址貼到 Podcast App

## 製作方式

1. 在 `scripts/epNN.txt` 寫節目稿，一行一句台詞：`A：` 是曉臻，`B：` 是曉雨。空行代表停頓。
2. `python tools/make_episode.py scripts/epNN.txt episodes/epNN.mp3 "標題"` 用 edge-tts 合成語音。
3. 在 `episodes.json` 加上這一集的資料。
4. `python tools/build_feed.py https://帳號.github.io/repo名稱` 產生 `feed.xml` 和 `index.html`。
5. commit 並 push，GitHub Pages 會自動更新。

需要的套件：`pip install edge-tts lameenc mutagen pillow`

## 授權

節目稿依 Al Sweigart《Automate the Boring Stuff with Python》第 3 版（<https://automatetheboringstuff.com/3e/>，CC BY-NC-SA 4.0）另行撰寫，不是原書朗讀。本節目的節目稿與音檔同樣以 [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) 釋出，僅限非商業使用。語音由微軟神經語音（edge-tts）合成。
