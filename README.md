# MusicPlayer_YouTubePlaylist v1.2.0 REBUILD

獨立 GitHub Pages 版本，以舊版 v1.1.1 的功能紀錄重建；非原始碼逐位元還原。純 HTML / CSS / JavaScript，無 npm、Worker、API Key、後端或 GitHub Actions。

## GitHub Pages
1. 建立新 Public repository：`MusicPlayer_YouTubePlaylist`。
2. 解壓 ZIP，把所有檔案及資料夾（含 `.nojekyll`）放到 repository 根目錄。根目錄必須直接看見 `index.html`。
3. Settings → Pages → Build and deployment → Deploy from a branch → main → /(root) → Save。
4. GitHub 顯示部署網址後開啟 `https://你的帳號.github.io/MusicPlayer_YouTubePlaylist/`。
5. 貼上公開 YouTube / YouTube Music 歌單連結，按「載入」，若自動播放被擋，按播放器播放鍵。點「＋ 儲存」可自訂歌單名稱。

## 功能與限制
- 完整歌單 ID 交給官方 IFrame API，不自行抓取影片網頁、不下載音訊、不需 Data API Key；歌曲清單由 `getPlaylist()` 回傳影片 ID，目前播放曲目的標題由官方播放器提供。私人、限制區域、不允許嵌入或需登入的內容可能無法播放。
- 支援 playlist、watch?v=...&list=...、music.youtube.com、youtu.be、Shorts、影片 ID 等網址；有 index 時從指定曲目載入。
- 上下首、播放/暫停、音量、進度、循環、隨機、保存及刪除歌單。
- 關閉半透明歌單小卡只隱藏設定區，不銷毀播放器；影片仍可見，切換分頁時暫停，不支援隱藏影片的純音訊背景播放。符合 YouTube 可見播放器要求。
- 設定存於 LocalStorage，不會從已刪除的 GitHub 網站自動遷移；新網址需要重新匯入。
- 先前記錄的測試歌單： https://youtube.com/playlist?list=PLq79Dm7z59pl4cgbHkTphDuhqu5HcxSsn&si=gPTWYU2FT-7GO8ub （未驗證目前可播放性）。
- 內嵌簡潔模式：`index.html?truckEmbed=1`（仍應保持播放器可見，未整合進 TruckSimulator）。

## 本機測試
在目錄執行 `python -m http.server 8000`，開啟 http://localhost:8000/。不要直接 file:// 雙擊 index.html。

`node --test tests/core.test.js` 執行網址與儲存測試。`tests/browser_test.py` 需要 Python Playwright 及 Chromium；以模擬 API 驗證控制流程，並非真實播放測試。詳見 TEST_REPORT.md。

官方文件：https://developers.google.com/youtube/iframe_api_reference 、 https://developers.google.com/youtube/terms/developer-policies
