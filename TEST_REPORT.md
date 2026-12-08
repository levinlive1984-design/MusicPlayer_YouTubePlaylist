# v1.2.0 REBUILD 驗收紀錄

- Node.js：JavaScript 語法檢查通過，18/18 網址解析及儲存相關單元測試通過。
- Chromium / Playwright：實際 DOM 與 CSS 渲染；320、390、768、1280px 寬度無水平溢位，影片區域至少 200×200px；桌面與手機截圖檢視。
- 模擬 YouTube IFrame API：原先使用的播放清單網址完整傳入、3 首模擬曲目、上下首、指定曲目、暫停/播放、進度、音量、循環/隨機、收合/展開後 iframe 物件不變且模擬播放不中斷、儲存/重新讀取模擬 LocalStorage、內嵌模式、API 連線錯誤提示均通過。
- 限制：執行環境阻擋 Chromium 網址導航且無法解析 YouTube 網域。瀏覽器測試將原始 HTML/CSS/JS 直接載入，使用模擬 YouTube API 與儲存。未驗證真實歌單可用性、音訊、真實連播、真實 LocalStorage 持久性或 GitHub Pages 線上部署。
- 此版本是依過往 v1.1.1 功能紀錄重建，不是原始 ZIP 的精確還原；設計採深色介面，歌單收合時保留可見播放器，切換分頁時暫停。
