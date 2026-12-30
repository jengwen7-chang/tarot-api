# AI 使用指南

## 先判斷倉庫用途

本倉庫的主要交付物是**可重用的塔羅知識資料與素材**。不要因為根目錄有 `server.py`，就把使用者的請求預設解讀成新增、擴充或部署 API。`server.py` 是既有的可選 REST adapter；除非使用者明確要求服務介面，否則優先讀寫結構化內容。

## 按任務找最小資料集

| 任務 | 從這裡開始 |
|---|---|
| 查某張大秘儀牌 | `data/cards/major.json`，以穩定 `id` 篩選 |
| 查某花色的小秘儀 | `data/cards/minor/<wands\|cups\|swords\|pentacles>.json` |
| 查三張牌或凱爾特十字位置 | `data/spreads/` 對應 JSON |
| 了解不重複抽牌、逆位機率等程式設定 | `data/rules/legacy-api-defaults.json` |
| 找牌圖、替代文字或檔案授權狀態 | `assets/manifest.json`，再依 `path` 讀 `images/` |
| 選用替代視覺牌組 | `CATALOG.json` 的 `assets.visual_decks`，再用 `manifest_filter` 篩選素材清冊 |
| 找牌圖生成提示詞 | 原有大秘儀提示詞在 `images/prompts.txt`；毛絨黏土牌組提示詞在 `images/plush-clay/prompts.json` |
| 找可用資料集、數量和 schema | `CATALOG.json` |
| 使用既有 HTTP 端點 | 只有在明確需要 API 時才讀 `server.py` 和 README 的 REST 區段 |

## 解讀資料時的限制

- 牌義資料是從既有 `server.py` 抽取而來；`provenance` 只記錄程式碼抽取來源，不是原始牌義書目。不要虛構來源，也不要把專案文字宣稱為所有塔羅傳統的定論。
- 正位與逆位文字是不同欄位。抽牌方向、牌陣位置和牌義是分開的概念，不要混成一個無來源的「固定規則」。
- 每張牌以 `meaning_sources.upright` 與 `.reversed` 分別標註來源狀態；牌位以 `source_attribution`、牌陣整體解讀方法以 `interpretation_sources` 標註。狀態意義與統一引用格式見 `data/sources/README.md`。
- 每筆引用的 `source_id` 必須存在於 `CATALOG.json` 指向的來源 registry，並提供精確 `locator` 與 `covers`。`not_recorded` 表示倉庫沒有可追溯來源紀錄，不可自行補成書目。
- `data/rules/legacy-api-defaults.json` 和牌陣中的 `implementation_defaults` 描述目前專案程式的行為，不代表使用者指定了這些設定，也不代表通用占卜慣例。
- 需要補充新的流派或來源時，先記錄名稱、版本／出版資訊及可查來源；不要默默覆寫現有內容。

## 素材與授權

- 以 manifest 的 `id` 與 `path` 連結牌卡和素材，不要只靠檔名推斷。
- 預設牌組仍是每張牌既有的 `image_asset_id`；替代圖以 `style_set_id` 選取，不要覆寫預設素材連結。
- `CATALOG.json` 的 `assets.visual_decks` 提供替代牌組 ID、風格、提示詞清單與 manifest 篩選鍵，方便其他 AI 工具按需載入。
- `provenance.status` 或 `license.status` 為 `not_recorded` 時，表示來源／授權未知；不能推論素材可再散布或可用於模型訓練。
- `images/prompts.txt` 只列 22 個大秘儀提示詞。manifest 標成 `linked_image_status: not_verified`，不可直接聲稱每張現有牌圖都是由該提示詞生成。

## 修改與相容性

- 新增牌卡時使用唯一、穩定的英文 slug ID；不可用顯示名稱作為唯一鍵。
- 依 `data/schemas/` 中的 JSON Schema 維持資料格式，更新 `CATALOG.json` 與完整性測試。
- 只有明確的 API 任務才修改 `server.py`。adapter 已透過 `CATALOG.json` 載入 `data/cards/`、`data/spreads/` 和 `data/rules/`；修改時保留既有路由、參數限制及回應欄位，並更新 API 相容性測試。
- `server.py` 在啟動時載入 JSON。編輯資料檔後需重新啟動服務才能套用；牌義或規則更新應改結構化資料，不要另加一份程式碼內副本。
- 完成後至少執行 `python3 -m unittest discover -s tests -v`。
