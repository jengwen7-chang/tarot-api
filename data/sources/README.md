# 牌義與牌位來源追溯

## 目前登錄狀態

`registry.json` 登錄 14 筆直接核對過且實際被引用的來源，包括 Waite 原典，以及 Biddy Tarot、Labyrinthos、Luna Factory、NES Tarot 和固定版本的 Tarotoo、Alrex、Daman、Mrizhou 資料／技能頁。每筆來源只登錄一次；牌卡、牌位與方法欄位各自引用精確頁面、檔案或段落。

78 張牌的正逆位通用牌義共 156 個欄位：2 個 `documented`、69 個 `partial`、85 個 `not_recorded`。只有整個欄位的內容有直接文本支持時才標 `documented`；來源只支持部分現有詞語時標 `partial`，並在來源註記說明支持與缺少的部分。未有直接支持的欄位維持 `not_recorded`，`references` 為空。

三張牌與凱爾特十字共有 13 個牌位：9 個 `documented`、4 個 `partial`。兩個牌陣的整體解讀方法都已找到可定位的直接描述。這些引用記錄的是可查證的內容支持，不代表現有牌義原本就是從該書或文章抄錄而來；既有牌義的抽取來源仍是 `server.py`，那不是原典 provenance。

## 問題、牌位與抽到的牌如何一起解讀

對三張牌，Luna Factory 直接說明先聚焦問題、選定牌陣，再按位置順序讀牌義，最後把三張牌編成一個故事；Labyrinthos 描述牌位關係；Tarotoo、Daman 與 NES 說明問題、牌位與牌義可如何進入整體解讀；Alrex 與 Mrizhou 各自描述時間線敘事或牌間關係。這些是各來源明文描述的不同讀法，不是本倉庫或 AI 已實作的確定演算法，也不是唯一通用規則。

對凱爾特十字，Waite 在 *The Pictorial Key to the Tarot* 第七節明確從一個具體問題開始，說明各張牌的牌位角色，並要求把最後一張牌與桌上其他牌及其占卜牌義一起納入結果。Labyrinthos 的現代指南另有牌組敘事、牌對比較及以 Outcome 統整的說法。這些來源描述不同時代／文章中的特定方法；它們不證明本倉庫目前的 AI 或程式已照此運作。

凱爾特十字牌位的 `Present` 和 `Future` 在本倉庫分別位於第 4、5 位；Labyrinthos 指南把 `Present` 放第 1 位、`Future` 放第 4 位，所以本倉庫這兩個牌位只標 `partial`，並在引用註記中保留順序差異。

## 狀態定義

- `documented`：整個欄位內容可由一筆或多筆有精確定位的來源直接支持。
- `partial`：可查來源只直接支持欄位內容的一部分，或支持概念但不支持本倉庫的特定順序／完整措辭；引用註記說明支持範圍與缺口。
- `not_recorded`：倉庫沒有可追溯來源紀錄；`references` 必須為空陣列。這不代表確定沒有來源，只代表尚未記錄直接支持。

## 引用格式

1. 在 `registry.json` 為每個來源登錄一筆穩定英文 slug `id`，填入可核對的來源類型、作者／機構、標題、出版者／網站、傳統／流派、語言與 URL。來源未明示的選填資料省略，不猜測。
2. 在卡牌的 `meaning_sources.upright` 或 `.reversed`，或牌位／牌陣的 source attribution，引用 registry 的 `source_id`，並填 `locator`（頁碼、章節標題、段落或 URL）和 `covers`（欄位路徑，例如 `meanings.upright.general`、`name`、`context`、`interpretation_method`）。
3. `source_id` 必須存在於 registry。每個引用都要能支持所標記的具體內容；`partial` 的細節放在引用 `note`，不可把一個流派說成普遍或唯一牌義。
4. 可按 registry 的 `citation_format.render_template` 呈現引用；缺少的選填欄位應省略，不可臆填。

引用模板形式：作者／機構（年份）。標題。版本。出版者／網站。定位。URL（查閱日期）。引用輸出要同時顯示 `locator` 與 `covers`，讓讀者知道來源支持哪個欄位。


## 候選來源範圍與界線

本次將有可定位、直接支援現有牌義、牌位或解讀方法的頁面／固定版本加入 registry。`metabismuth/tarot-json` 只提供牌名、分類與圖片索引，GitHub `tarot-json` topic 只列候選專案；它們沒有直接牌義或牌陣讀法，因此不作語義引用。Look Tarot 的已核對內容提供教學活動或逆位討論，但沒有足夠精確地對應本倉庫的牌位或整體解讀方法，所以也不加入 registry。

Biddy Tarot 與 NES Tarot 的條款限制內容重製；其他 repository 的授權範圍也各有差異。這裡保存的是來源定位與支持範圍，不代表可以複製、再發布或訓練使用來源全文。GitHub 候選使用 commit 固定版本；其內部提到的 Waite 等上游作品不會被當成該 repository 自身的直接證據。
