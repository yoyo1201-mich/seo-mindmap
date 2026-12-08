# seo-mindmap

規劃「如何讓 MICH 被搜尋到」的心智圖。

- `mindmap.md`：心智圖內容（Markdown，每個標題或清單項目是一個節點）。要改內容就改這個檔。
- `index.html`：可互動的心智圖網頁，用瀏覽器打開就能看。由 `build.py` 從 `mindmap.md` 產生。
- `template.html`：網頁外框。
- `lib/`：心智圖用的程式庫（d3、markmap），放在本地，不從外部網站載入。

改完 `mindmap.md` 後執行：

```
python3 build.py
```

也可以把 `mindmap.md` 貼到 https://markmap.js.org/repl 直接預覽。
