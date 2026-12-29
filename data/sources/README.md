# 牌義與牌位來源追溯

## 目前來源缺口

目前 78 張牌的正位與逆位通用牌義都沒有可追溯的原始書目來源：共 **156 個 meaning 欄位**，每張牌各 2 個。各欄位在牌卡 JSON 的 `meaning_sources.upright` 與 `meaning_sources.reversed` 明確標記 `status: "not_recorded"`，且 `references` 為空。

三張牌與凱爾特十字共有 13 個牌位定義；每個牌位的名稱／語境，以及兩個牌陣目前的整體解讀方法來源，也都標為 `not_recorded`。倉庫既有 `provenance` 指向的是抽取來源（`server.py` 與 commit），不是牌義原始書目或傳統依據。

`registry.json` 目前刻意沒有來源紀錄。不要把舊程式碼、檔名、搜尋到但未核對的書目或 AI 生成文字補成來源。

## 狀態定義

- `documented`：這個欄位的內容可由一筆或多筆有精確定位的來源支持；至少一個引用必須列出 source ID、頁碼／章節／URL 錨點與所涵蓋欄位。
- `partial`：已有可查來源，但只支持部分內容或只有部分內容能精確定位；用 `references` 和 `covers` 說明已支持的部分。
- `not_recorded`：沒有記錄可追溯來源；`references` 必須為空陣列。這不等於確定沒有來源，只代表倉庫沒有記錄。

## 引用格式

1. 在 `registry.json` 登錄每個來源一次，給予穩定英文 slug `id`，並填來源類型、作者／機構、原文標題、出版年或版本、出版者／網站、傳統／流派與語言。網頁來源補 URL 和查閱日期；沒有資料的 optional 欄位留空，不猜測。
2. 在卡牌的 `meaning_sources.upright` 或 `.reversed`，或牌位／牌陣的 source attribution，引用 registry 的 `source_id`，並填 `locator`（例如頁碼、章節標題、段落、URL 錨點）和 `covers`（例如 `general`、`context`）。
3. `source_id` 必須存在於 registry；每個引用應能支持所標記的具體牌義、牌位語境或方法。不同流派互異時分別登錄，不要合併成單一通則。
4. 可按 registry 的 `citation_format.render_template` 呈現引用；缺少的 optional 欄位應省略，不可以臆填。

模板形式：作者／機構（年份）。標題。版本。出版者／網站。定位。URL（查閱日期）。卡牌／牌位的 `locator` 與 `covers` 一併顯示，讓讀者知道引用支持哪一段。
