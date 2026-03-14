#!/usr/bin/env python3
"""
塔羅牌 API - 78張牌
"""

from fastapi import FastAPI, Query
import random

app = FastAPI(title="塔羅牌 API", version="1.0")

# 塔羅牌資料
TAROT = {
    # 大秘儀 (22張)
    0: {"name": "愚人", "name_en": "The Fool", "meaning": "新的開始、自由、冒險", "reverse": "衝動、魯莽、固執"},
    1: {"name": "魔術師", "name_en": "The Magician", "meaning": "創造力、意志力、技能", "reverse": "技藝不精、欺騙"},
    2: {"name": "女祭司", "name_en": "The High Priestess", "meaning": "直覺、智慧、神秘", "reverse": "冷漠、封閉"},
    3: {"name": "皇后", "name_en": "The Empress", "meaning": "豐盛、母性、創造", "reverse": "依賴、過度保護"},
    4: {"name": "皇帝", "name_en": "The Emperor", "meaning": "權威、穩定、領導", "reverse": "暴君、固執"},
    5: {"name": "教皇", "name_en": "The Hierophant", "meaning": "傳統、指導、信仰", "reverse": "反叛、創新"},
    6: {"name": "戀人", "name_en": "The Lovers", "meaning": "愛情的結合、選擇、和諧", "reverse": "不和、誘惑"},
    7: {"name": "戰車", "name_en": "The Chariot", "meaning": "勝利、意志、決心", "reverse": "失敗、缺乏方向"},
    8: {"name": "力量", "name_en": "Strength", "meaning": "勇氣、耐心、內在力量", "reverse": "軟弱、缺乏信心"},
    9: {"name": "隱士", "name_en": "The Hermit", "meaning": "內省、智慧、指引", "reverse": "孤立、過度謹慎"},
    10: {"name": "命運之輪", "name_en": "Wheel of Fortune", "meaning": "命運轉變、機會、幸運", "reverse": "不走運、固執"},
    11: {"name": "正義", "name_en": "Justice", "meaning": "公正、真相、法律", "reverse": "不公正、虛假"},
    12: {"name": "倒吊人", "name_en": "The Hanged Man", "meaning": "犧牲、等待、新視角", "reverse": "犧牲無回報、停滯"},
    13: {"name": "死神", "name_en": "Death", "meaning": "結束、轉變、重生", "reverse": "害怕改變、停滯"},
    14: {"name": "節制", "name_en": "Temperance", "meaning": "平衡、耐心、節制", "reverse": "過度、失衡"},
    15: {"name": "惡魔", "name_en": "The Devil", "meaning": "束縛、慾望、物質", "reverse": "解脫覺醒"},
    16: {"name": "塔", "name_en": "The Tower", "meaning": "突變、瓦解、覺醒", "reverse": "擔心災難、逃避"},
    17: {"name": "星星", "name_en": "The Star", "meaning": "希望、靈感、平靜", "reverse": "絕望、失落"},
    18: {"name": "月亮", "name_en": "The Moon", "meaning": "幻覺、直覺、恐懼", "reverse": "覺醒擺脫恐懼"},
    19: {"name": "太陽", "name_en": "The Sun", "meaning": "成功、活力、快樂", "reverse": "暫時失敗、憂鬱"},
    20: {"name": "審判", "name_en": "Judgement", "meaning": "重生、覺醒、內在呼喚", "reverse": "自我懷疑、批判"},
    21: {"name": "世界", "name_en": "The World", "meaning": "完成、成就、週期結束", "reverse": "未完成、拖延"},
}

# 小秘儀 (56張)
MINOR_ARCANA = {
    "權杖": ["權杖一", "權杖二", "權杖三", "權杖四", "權杖五", "權杖六", "權杖七", "權杖八", "權杖九", "權杖十", "權杖侍者", "權杖騎士", "權杖皇后", "權杖國王"],
    "聖杯": ["聖杯一", "聖杯二", "聖杯三", "聖杯四", "聖杯五", "聖杯六", "聖杯七", "聖杯八", "聖杯九", "聖杯十", "聖杯侍者", "聖杯騎士", "聖杯皇后", "聖杯國王"],
    "寶劍": ["寶劍一", "寶劍二", "寶劍三", "寶劍四", "寶劍五", "寶劍六", "寶劍七", "寶劍八", "寶劍九", "寶劍十", "寶劍侍者", "寶劍騎士", "寶劍皇后", "寶劍國王"],
    "金幣": ["金幣一", "金幣二", "金幣三", "金幣四", "金幣五", "金幣六", "金幣七", "金幣八", "金幣九", "金幣十", "金幣侍者", "金幣騎士", "金幣皇后", "金幣國王"],
}

# 完整 78 張牌庫
FULL_DECK = []
for i in range(22):
    FULL_DECK.append({
        "name": TAROT[i]["name"],
        "type": "大秘儀",
        "meaning": TAROT[i]["meaning"],
        "reverse": TAROT[i]["reverse"]
    })
for suit, cards in MINOR_ARCANA.items():
    for card_name in cards:
        FULL_DECK.append({
            "name": card_name,
            "type": "小秘儀",
            "meaning": f"{suit}牌象徵",
            "reverse": "需注意負面"
        })

@app.get("/")
def root():
    return {
        "name": "塔羅牌 API",
        "version": "1.0",
        "endpoints": {
            "/draw": "抽一張牌",
            "/three": "三張牌占卜（過去/現在/未來）",
            "/celtic": "凱爾特十字占卜（10張）",
            "/major": "僅大秘儀22張"
        }
    }

@app.get("/draw")
def draw_one(num: int = Query(1, ge=1, le=5)):
    """抽1-5張牌"""
    drawn_cards = random.sample(FULL_DECK, num)
    cards = []
    for card in drawn_cards:
        is_reversed = random.random() < 0.3  # 30% 逆位
        cards.append({
            "card": card["name"],
            "type": card["type"],
            "position": "逆位" if is_reversed else "正位",
            "meaning": card["reverse"] if is_reversed else card["meaning"]
        })
    
    return {"cards": cards}

@app.get("/three")
def draw_three():
    """三張牌：過去/現在/未來"""
    positions = ["過去", "現在", "未來"]
    drawn_cards = random.sample(FULL_DECK, 3)
    result = []
    
    for i, pos in enumerate(positions):
        card = drawn_cards[i]
        is_reversed = random.random() < 0.3
        result.append({
            "position": pos,
            "card": card["name"],
            "position_status": "逆位" if is_reversed else "正位",
            "meaning": card["reverse"] if is_reversed else card["meaning"]
        })
    
    return {"占卜": "三張牌（過去/現在/未來）", "結果": result}

@app.get("/celtic")
def celtic_cross():
    """凱爾特十字占卜（10張）"""
    positions = [
        "現在的問題", "挑戰", "過去", "現在", "未來",
        "潛意識", "態度", "環境", "希望/恐懼", "結果"
    ]
    drawn_cards = random.sample(FULL_DECK, 10)
    result = []
    
    for i, pos in enumerate(positions):
        card = drawn_cards[i]
        is_reversed = random.random() < 0.25
        result.append({
            "位置": pos,
            "牌": card["name"],
            "狀態": "逆位" if is_reversed else "正位",
            "含義": card["reverse"] if is_reversed else card["meaning"]
        })
    
    return {"占卜": "凱爾特十字", "結果": result}

@app.get("/major")
def major_only(num: int = Query(3, ge=1, le=10)):
    """僅大秘儀"""
    # TAROT is a dictionary where keys are 0-21
    drawn_ids = random.sample(range(22), num)
    cards = []
    for card_id in drawn_ids:
        card = TAROT[card_id]
        is_reversed = random.random() < 0.3
        cards.append({
            "牌": card["name"],
            "英文": card["name_en"],
            "狀態": "逆位" if is_reversed else "正位",
            "含義": card["reverse"] if is_reversed else card["meaning"]
        })
    return {"占卜": "大秘儀", "結果": cards}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=3010)
