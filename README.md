# 🃏 Tarot API

簡易塔羅牌占卜 API，使用 Python + FastAPI 開發。

## ✨ 功能

| 端點 | 說明 |
|------|------|
| `GET /draw?num=1` | 從完整 78 張牌組抽 1-5 張牌 |
| `GET /three` | 三張牌占卜（過去/現在/未來），使用完整 78 張牌組 |
| `GET /celtic` | 凱爾特十字牌陣（10張牌），使用完整 78 張牌組 |
| `GET /major?num=3` | 僅抽大秘儀 1-10 張 |

## 🚀 啟動

```bash
cd ~/tarot-api
pip install fastapi uvicorn
uvicorn server:app --host 0.0.0.0 --port 3010
```

## 📡 API 使用

```bash
# 單張牌或多張牌
curl 'http://localhost:3010/draw?num=1'

# 多張牌
curl "http://localhost:3010/draw?num=5"

# 三張牌
curl http://localhost:3010/three

# 凱爾特十字
curl http://localhost:3010/celtic

# 僅大秘儀
curl 'http://localhost:3010/major?num=3'
```

## 🃏 牌義說明

### 大秘儀（Major Arcana）

| 編號 | 名稱 | 關鍵詞 |
|------|------|--------|
| 0 | 愚人 The Fool | 新開始、自由冒險 |
| 1 | 魔術師 The Magician | 創造、意志力 |
| 2 | 女祭司 The High Priestess | 直覺、潛意識 |
| 3 | 皇后 The Empress | 豐盛、母性 |
| 4 | 皇帝 The Emperor | 權威、穩定 |
| 5 | 教皇 The Hierophant | 傳統、指引 |
| 6 | 戀人 The Lovers | 選擇、和諧 |
| 7 | 戰車 The Chariot | 勝利、意志 |
| 8 | 力量 Strength | 勇氣、耐心 |
| 9 | 隱士 The Hermit | 內省、尋找真相 |
| 10 | 命運之輪 Wheel of Fortune | 轉變、命運 |
| 11 | 正義 Justice | 平衡、因果 |
| 12 | 倒吊人 The Hanged Man | 犧牲、換個角度 |
| 13 | 死亡 Death | 轉化、結束 |
| 14 | 節制 Temperance | 平衡、耐心 |
| 15 | 惡魔 The Devil | 慾望、束縛 |
| 16 | 塔 The Tower | 突變、覺醒 |
| 17 | 星星 The Star | 希望、靈感 |
| 18 | 月亮 The Moon | 幻象、直覺 |
| 19 | 太陽 The Sun | 成功、活力 |
| 20 | 審判 Judgement | 覺醒、重新開始 |
| 21 | 世界 The World | 完成、成就 |

### 小秘儀（Minor Arcana）

#### 權杖 Wands
- **元素**：火
- **代表**：創意、熱情、行動力
- **牌組**：1-10、侍者、騎士、皇后、國王

#### 聖杯 Cups
- **元素**：水
- **代表**：情感、愛、直覺
- **牌組**：1-10、侍者、騎士、皇后、國王

#### 寶劍 Swords
- **元素**：風
- **代表**：思想、溝通、挑戰
- **牌組**：1-10、侍者、騎士、皇后、國王

#### 金幣 Pentacles
- **元素**：土
- **代表**：物質、工作、實際
- **牌組**：1-10、侍者、騎士、皇后、國王

## 📁 目錄結構

```
tarot-api/
├── server.py          # API 主程式
├── images/
│   ├── 00_the_fool.jpg      # 大秘儀 22 張
│   ├── 01_the_magician.jpg
│   ├── ...
│   └── minor/
│       ├── 01_wands.jpg     # 小秘儀 56 張
│       ├── 01_cups.jpg
│       └── ...
└── README.md
```

## 🔧 技術細節

- **框架**：FastAPI
- **牌組資料**：大秘儀 22 張 + 小秘儀 56 張
- **端口**：3010
- **圖片尺寸**：512x768 (大秘儀), 256x384 (小秘儀)

---

*Made with ❤️ by Alex Family V6*
