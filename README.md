# MusicPlayer_YouTubePlaylist — v1.2.1 RESTORED

從使用者提供的 `TruckSimulator-main(9).zip` 的 `youtube-player/index.html`（v1.1.1）直接還原。核心 JavaScript 未改動；保留原版 Library、Artists、Albums、Playlists、播放佇列、迷你播放器、設定、歌單匯入、IndexedDB、原有嵌入模式。

## GitHub Pages
1. 建立 Public repository `MusicPlayer_YouTubePlaylist`。
2. 將本 ZIP 解壓後的全部內容上傳到 repository 根目錄（`index.html` 必須位於根目錄）。
3. Settings → Pages → Deploy from a branch → main → /(root) → Save。
4. 開啟 `https://<新帳號>.github.io/MusicPlayer_YouTubePlaylist/`。

獨立模式預設開啟卡片；關閉後右下角可再次開啟。半透明色彩採用原本 TruckSimulator 嵌入模式的設定。背景使用原版內建的深色舞台，不包含聯結車 3D 場景。可使用 `?truckEmbed=1` 進入原嵌入模式（需要宿主處理關閉訊息）。

新網域的 IndexedDB 是獨立的，舊帳號的歌單與設定不會自動轉移。請重新貼上 YouTube 歌單網址，例如 `https://youtube.com/playlist?list=PLq79Dm7z59pl4cgbHkTphDuhqu5HcxSsn`。不內建私人歌單或歌曲；不需要 API key 或 Cloudflare。請使用 HTTPS 網頁，不要直接以 file:// 開啟來驗證 YouTube。

YouTube 播放、歌單存取、嵌入權限、背景播放與自動播放均受到 YouTube 規範及瀏覽器限制；原版的收合行為保留，但實際播放不保證。此版不下載 YouTube 音訊。

## 測試
`node --test tests/engine.test.cjs`（Node.js 18+）
`python tests/browser_test.py`（Python + Playwright + Chromium，測試環境 Chromium 位於 /usr/bin/chromium）。瀏覽器測試用模擬 API 及記憶體儲存，不包含於實際播放器的執行路徑。
