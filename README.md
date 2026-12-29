# 塔羅知識與素材資料庫

這個倉庫的主要用途是提供可重用、可查詢的塔羅牌知識與素材，讓 AI、應用程式和研究工具按需要讀取牌義、牌陣規則或牌圖。**它不是以建立或擴充後端 API 為預設目標。**

不需要執行服務即可直接讀取倉庫中的 JSON 與牌圖。若某個任務明確需要 HTTP 介面，再使用下方的既有 FastAPI adapter。

## 給 AI 與工具的入口

1. 先讀 [`AGENTS.md`](AGENTS.md) 與 [`AI_GUIDE.md`](AI_GUIDE.md)，確認任務適合讀取哪一部分。
2. 以 [`CATALOG.json`](CATALOG.json) 找到牌卡集合、牌陣、實作預設、schema 和素材清冊。
3. 只讀取完成任務所需的集合；例如一個花色的牌義在 `data/cards/minor/<suit>.json`，不必載入全部 78 張牌。
4. 圖片與提示詞路徑以 [`assets/manifest.json`](assets/manifest.json) 為準，不要只靠檔名猜牌卡對應。

## 內容地圖

```text
AGENTS.md                     # AI coding agent 的倉庫定位與限制
AI_GUIDE.md                   # AI 如何按任務取用知識與素材
CATALOG.json                  # 機器可讀的內容索引
assets/manifest.json          # 78 張牌圖及提示詞清冊
images/                       # 既有圖檔與提示詞檔
  prompts.txt                 # 目前列出 22 張大秘儀提示詞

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

牌卡內容從既有 `server.py` 抽取，並以穩定 ID、繁中／英文名稱、花色、牌階、正逆位含義和牌圖 ID 表示。這次抽取沒有補造牌義來源：原始來源尚未記錄，相關內容也不應被描述成所有塔羅流派共通的唯一解釋。

`data/rules/legacy-api-defaults.json` 記錄目前程式的抽牌預設，例如不重複抽牌與逆位機率；它們是專案實作設定，不是通用塔羅規則。

牌圖與提示詞的來源／授權目前沒有完整紀錄。清冊會明確標成 `not_recorded`；在來源與授權確認前，不要由檔案已存在或能公開讀取推論出可再散布或可用於訓練。

**資料同步現況：**本階段的牌卡與牌陣 JSON 尚未接入 `server.py`；既有 API 仍使用程式碼內的資料。只編輯 JSON 不會改變 API 回應。若日後明確要求將 adapter 改為讀取這些資料，需另外保留既有端點與回應格式並加相容性測試。

## 選配：既有 REST API

REST API 只是其中一種使用方式；此分支沒有改動 API 程式或端點行為。若明確需要啟動目前服務：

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
