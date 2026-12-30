# 塔羅知識與素材資料庫

這個倉庫的主要用途是提供可重用、可查詢的塔羅牌知識與素材，讓 AI、應用程式和研究工具按需要讀取牌義、牌陣規則或牌圖。**它不是以建立或擴充後端 API 為預設目標。**

不需要執行服務即可直接讀取倉庫中的 JSON 與牌圖。若某個任務明確需要 HTTP 介面，再使用下方的既有 FastAPI adapter。

## 給 AI 與工具的入口

1. 先讀 [`AGENTS.md`](AGENTS.md) 與 [`AI_GUIDE.md`](AI_GUIDE.md)，確認任務適合讀取哪一部分。
2. 以 [`CATALOG.json`](CATALOG.json) 找到牌卡集合、牌陣、實作預設、schema 和素材清冊。
3. 只讀取完成任務所需的集合；例如一個花色的牌義在 `data/cards/minor/<suit>.json`，不必載入全部 78 張牌。
4. 圖片與提示詞路徑以 [`assets/manifest.json`](assets/manifest.json) 為準，不要只靠檔名猜牌卡對應；替代視覺牌組則看 `CATALOG.json` 的 `assets.visual_decks`。

## 內容地圖

```text
AGENTS.md                     # AI coding agent 的倉庫定位與限制
AI_GUIDE.md                   # AI 如何按任務取用知識與素材
CATALOG.json                  # 機器可讀的內容索引
assets/manifest.json          # 既有牌圖與替代視覺牌組的素材清冊
images/                       # 原有 78 張牌圖與提示詞檔
  prompts.txt                # 目前列出 22 張大秘儀提示詞
  plush-clay/                 # 新增的 78 張毛絨／黏土風格替代牌圖與提示詞

data/cards/                   # 結構化牌卡資料
  major.json                  # 22 張大秘儀
  minor/{wands,cups,swords,pentacles}.json  # 每花色 14 張

data/spreads/                 # 牌陣位置與專案使用的解讀語境
data/rules/                   # 專案實作預設；不代表所有塔羅傳統

data/schemas/                 # JSON Schema

server.py                     # 既有、可選的 FastAPI adapter
tests/                        # catalog 與資料完整性測試
```

## 資料說明

牌卡內容從既有 `server.py` 抽取，並以穩定 ID、繁中／英文名稱、花色、牌階、正逆位含義和牌圖 ID 表示。後續來源稽核只把可直接核對的原典／指南登錄為來源；它們支持現有欄位的程度逐項標記，並不證明既有內容原本抄自這些資料，也不應被描述成所有塔羅流派共通的唯一解釋。

**來源稽核：**156 個正逆位通用牌義欄位中，2 個為 `documented`、69 個為 `partial`、85 個仍為 `not_recorded`；13 個牌位中，9 個為 `documented`、4 個為 `partial`。兩個牌陣的解讀方法均有可定位的文字來源，但這不表示本倉庫已有一套引用這些書文的 AI 合成演算法。來源範圍、狀態定義和引用格式見 [`data/sources/README.md`](data/sources/README.md)；登錄來源集中於 `data/sources/registry.json`。程式碼抽取 provenance 不能當作牌義原典引用。

`data/rules/legacy-api-defaults.json` 記錄目前程式的抽牌預設，例如不重複抽牌與逆位機率；它們是專案實作設定，不是通用塔羅規則。

原有牌圖與提示詞的來源／授權紀錄並不完整。新增毛絨黏土牌圖已在清冊記下 AI 生成來源，但其授權仍標為 `not_recorded`；不要由檔案已存在或能公開讀取推論出可再散布或可用於訓練。

## 替代牌圖：毛絨黏土塔羅

新增牌組 `plush-clay-cute-78` 提供另一套 78 張可愛毛絨／手捏黏土牌圖。原本 `images/` 圖片及牌卡資料中的 `image_asset_id` 保持不變；需要替代牌圖時，依 `CATALOG.json` 的 `assets.visual_decks` 篩選 manifest 中相同 `style_set_id` 的素材。逐張生成提示詞與檔案對應記錄在 [`images/plush-clay/prompts.json`](images/plush-clay/prompts.json)。

**資料同步現況：**`server.py` 透過 `CATALOG.json` 讀取牌卡、牌陣和抽牌預設；既有端點與回應欄位維持不變。修改 JSON 後需重新啟動服務，讓 adapter 重新載入資料。

## 選配：既有 REST API

REST API 只是其中一種使用方式；adapter 讀取結構化資料並保留既有端點。若明確需要啟動目前服務：

```bash
pip install fastapi uvicorn
uvicorn server:app --host 0.0.0.0 --port 3010
```

既有端點：

| 端點 | 說明 |
|---|---|
| `GET /draw?num=1` | 從 78 張牌中不重複抽 1–5 張 |
| `GET /three` | 三張牌：過去／現在／未來 |
| `GET /celtic` | 凱爾特十字，10 張牌 |
| `GET /major?num=3` | 僅從 22 張大秘儀抽 1–10 張 |

## 驗證資料

```bash
python3 -m unittest discover -s tests -v
```
