---
title: 讓 MICH 被搜尋到
markmap:
  colorFreezeLevel: 2
  initialExpandLevel: 2
  maxWidth: 320
---

# 讓 MICH 被搜尋到

## 1. 搜公司名排第一（最優先）
### 先決定：官網代表哪個公司名
- 微智匯運算股份有限公司（台灣公司）
- 微智匯運算控股／Micro Intelligence Computing Holdings Inc.（官網目前用這個）
- 決定後，全站、LinkedIn、徵才平台寫法統一
### 頁面標題與描述
- 繁中首頁標題加「微智匯運算」，例：MICH 微智匯運算｜地端企業 AI 與主權數據中台
- 關於我們標題加中英文全名
- 英文首頁 /en 標題加 Micro Intelligence Computing
- 頁面描述只寫三個重點產業：製造（半導體、電子）、生技製藥、政府公部門
### 首頁畫面與頁尾
- 首屏文案自然帶入一次中文全名
- 頁尾放公司全名、地址、LinkedIn
- 頁尾補「部落格」「媒體報導」連結
### 結構化資料（已有，只要補）
- 既有 Organization 資料補別名：微智匯運算、微智匯、Micro Intelligence Computing
- 不要再加第二段，避免兩份資料互相矛盾
- LinkedIn 連結維持 linkedin.com/company/mich-ai
### 外部資料一致
- LinkedIn、Yourator、Cake、104、FINDIT 的公司名與官網網址統一
- 德好將官網（zeonic.com.tw）加連結回 MICH 官網
- Google 商家檔案（先確認辦公室地址符合資格）
### 上線後
- Search Console 對首頁、關於我們「要求建立索引」
- 用無痕視窗搜「微智匯運算」「微智匯」「Micro Intelligence Computing」確認排名

## 2. 網站技術基礎
### 已經做好的
- 中英文頁語言互指（hreflang）
- 首頁與 LowsiteOS 頁的常見問題結構化資料
- sitemap.xml 可讀取
### 待修
- 首頁區塊編號錯亂（04 導入流程排在 01 前面）
- 語言互指補 x-default
- 確認 sitemap 已提交到 Search Console
- 檢查手機版速度與載入表現（Core Web Vitals）

## 3. 關鍵字：依買家階段
### 認知期：知道有問題
- 企業用 ChatGPT 資安風險
- 防止營業秘密外流 AI
- 封閉網路 LLM、不聯網可以跑 AI 嗎
- 放在：部落格文章、常見問題
### 評估期：比較方案
- 雲端 AI vs 地端 AI 成本
- 自建 AI 機房 預算
- API 呼叫 vs 自架 LLM
- 企業知識庫 RAG 準確率
- 放在：比較表、立即試算、技術解析
### 決策期：找廠商
- 企業地端 AI 解決方案
- 私有化 LLM 部署 廠商
- 台灣主權 AI 廠商
- 放在：產品頁、預約 Demo 頁
### 品牌與口碑
- 微智匯運算 評價
- LowsiteOS 功能
- 微智匯 地端 AI
- 放在：案例頁、媒體報導頁
### 產業詞（三個重點產業）
- 製造：半導體 AI 良率分析、晶圓廠 地端 AI、MES 整合 AI、AI 智慧排程
- 生技製藥：生技製藥 AI 研發平台、藥廠 臨床數據 地端運算
- 政府公部門：機關 地端 AI、敏感數據 不出機關
### 借勢詞
- NVIDIA AI Enterprise 導入、NVIDIA NIM 企業部署
- NeMo Retriever、BioNeMo、Omniverse 數位孿生
### 英文
- On-premise enterprise AI platform
- Air-gapped LLM deployment
- Sovereign AI infrastructure
### 原則
- 一個主題對應一個頁面，不要全部塞首頁
- 放在標題、大標、前 100 字、網址、圖片替代文字
- 保留中英混寫：企業 RAG 導入、地端 LLM 部署
- 不搶單字「MICH」，鎖定 MICH AI、微智匯、LowsiteOS

## 4. 內容資產
### 案例頁
- 3 個匿名案例各寫成獨立頁（800–1,200 字）
- 保留客戶輪廓、系統環境、導入前後對比
- 不具名客戶
### 部落格
- 把 LowsiteOS 長頁的主題拆成獨立文章（雲端 vs 地端、MES 整合）
- 每篇對應一個認知期或評估期關鍵字
### 可下載資料（留名單）
- 地端 vs 雲端三年成本白皮書
- AI 落地資安檢核表
### 影片
- YouTube 產品示範影片
- 每支重要影片在官網有自己的觀看頁

## 5. 站外曝光與連結
### 媒體報導
- 新聞稿請媒體在公司名加官網連結
- 首頁放媒體 Logo 牆（灰階、單排、點了進站內頁）
- 經濟日報 NTT DATA／NetSuite 報導放關於我們的國際佈局
### 社群
- LinkedIn 每週固定發文，文章連回官網
### 展會與合作夥伴
- SEMICON Taiwan、Automation Taipei、台灣 AI 艦隊的參展名錄連回官網
- 合作夥伴目錄（若有夥伴身分）

## 6. AI 搜尋（ChatGPT、Perplexity、Google AI 摘要）
- 每頁開頭一句話講清楚「MICH 是什麼、做什麼」
- 常見問題用問答格式，答案可以單獨被引用
- 數字附上來源
- 各平台的公司名稱、介紹一致

## 7. 追蹤成效
### Search Console
- 品牌詞的排名、曝光、點擊
- 哪些頁面被索引
### GA4
- 轉換：預約 Demo、立即試算
- 串接 Search Console
### 情報監測
- 關鍵字：微智匯運算、微智匯、LowsiteOS、Micro Intelligence Computing
- 排除：Michigan、密西根、helmet、頭盔、TC2000

## 8. 不能寫的（已定規則）
- 不寫產品價格
- 不寫任何認證（ISO、FDA、HIPAA）
- 不公開台達貨櫃合作
- 不具名客戶案例
- 不寫金融產業
- 用「數據」，不用「資料」
- 產品名稱照簡報：DataOS、Agent Store、KM Master
