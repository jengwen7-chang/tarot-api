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
| 找生成提示詞清單 | `images/prompts.txt`；目前只有 22 張大秘儀的提示詞記錄 |
| 找可用資料集、數量和 schema | `CATALOG.json` |
| 使用既有 HTTP 端點 | 只有在明確需要 API 時才讀 `server.py` 和 README 的 REST 區段 |

## 解讀資料時的限制

- 牌義資料是從既有 `server.py` 抽取而來；原始牌義來源尚未記錄。不要虛構來源，也不要把專案文字宣稱為所有塔羅傳統的定論。
- 正位與逆位文字是不同欄位。抽牌方向、牌陣位置和牌義是分開的概念，不要混成一個無來源的「固定規則」。
- `data/rules/legacy-api-defaults.json` 和牌陣中的 `implementation_defaults` 描述目前專案程式的行為，不代表使用者指定了這些設定，也不代表通用占卜慣例。
- 需要補充新的流派或來源時，先記錄名稱、版本／出版資訊及可查來源；不要默默覆寫現有內容。

## 素材與授權

- 以 manifest 的 `id` 與 `path` 連結牌卡和素材，不要只靠檔名推斷對應。
- `provenance.status` 或 `license.status` 為 `not_recorded` 時，表示來源／授權未知；不能推論素材可再散布或可用於模型訓練。
- `images/prompts.txt` 只列 22 個大秘儀提示詞。manifest 標成 `linked_image_status: not_verified`，不可直接聲稱每張現有牌圖都是由該提示詞生成。

## 修改與相容性

- 新增牌卡時使用唯一、穩定的英文 slug ID；不可用顯示名稱作為唯一鍵。
- 依 `data/schemas/` 中的 JSON Schema 維持資料格式，更新 `CATALOG.json` 與完整性測試。
- 只有明確的 API 任務才修改 `server.py`。若 API 需要改為讀取 canonical JSON，先保留現有路由與回應格式，並另外測試相容性。
- 目前 `server.py` 尚未讀取 `CATALOG.json` 或 `data/` 中的結構化資料；它仍有自己的程式碼內資料。因此只修改 JSON 不會改變 API 回應。若任務明確涉及既有 API 資料，先檢查兩邊並維持一致；若要遷移 adapter，另加回應相容性測試。
- 完成後至少執行 `python3 -m unittest discover -s tests -v`。
