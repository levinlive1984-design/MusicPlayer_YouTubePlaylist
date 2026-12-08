# v1.2.1 RESTORED — 驗收
- 原始來源：TruckSimulator-main(9).zip / TruckSimulator-main/youtube-player/index.html。
- 比對原始第一段完整 script：逐字相同。只增加獨立卡片樣式、預設開啟卡片與版本註解。
- 原版引擎測試：3/3 通過，涵蓋 API 失敗後重試、逾時後恢復、快速切歌與失敗重試。
- Chromium：199 首模擬歌單匯入、歌單與迷你播放器、下一首、暫停、繼續、關閉/開啟卡片時模擬播放狀態保持、搜尋、模擬儲存重新讀取、390×844 / 768×600 / 1115×644 / 1440×900 卡片邊界檢查皆通過，無 pageerror。
- 已檢視桌面和手機畫面。縮圖為測試佔位圖、199 首為模擬資料，非真實歌單內容。
- 限制：執行環境禁止網頁導覽，故直接注入 HTML 進行 Chromium 測試，替換外部 YouTube API 與 DB 儲存介面；未驗證真實 YouTube 音樂、實際 IndexedDB 或 GitHub Pages 線上部署。需上傳後實測。
