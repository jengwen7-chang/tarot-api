#!/usr/bin/env python3
"""
塔羅牌 API v2.0 - 78張牌
修復：去重抽牌、三張牌和凱爾特加入小秘儀
"""

from fastapi import FastAPI, Query
import random

app = FastAPI(title="塔羅牌 API", version="2.0")

# 大秘儀 (22張)
TAROT = {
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
    10: {"name": "命運輪", "name_en": "Wheel of Fortune", "meaning": "命運轉變、機會、幸運", "reverse": "不走運、固執"},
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

SUITS = {
    "權杖": {"element": "火", "theme": "行動、熱情、創造力"},
    "聖杯": {"element": "水", "theme": "情感、關係、直覺"},
    "寶劍": {"element": "風", "theme": "思考、溝通、抉擇"},
    "金幣": {"element": "土", "theme": "物質、工作、身體"},
}

RANKS = [
    ("一", "新的起點與能量萌芽", "起步不穩、資源尚未到位"),
    ("二", "選擇、平衡與初步規劃", "猶豫不決、兩難拉扯"),
    ("三", "擴展、合作與看見成果", "協作卡住、期待落差"),
    ("四", "穩定、休整與建立基礎", "停滯、過度保守"),
    ("五", "衝突、挑戰與重新調整", "消耗過度、難以收束"),
    ("六", "改善、支持與小有進展", "成果延遲、需要更多信任"),
    ("七", "堅持立場、守住界線", "防衛過強、信心動搖"),
    ("八", "速度、變化與訊息流動", "節奏混亂、溝通延誤"),
    ("九", "累積經驗、保持韌性", "疲憊、防備心過高"),
    ("十", "責任到頂、階段完成", "壓力過重、需要卸載"),
    ("侍者", "新訊息、學習與探索", "經驗不足、消息不明"),
    ("騎士", "推進、行動與追求目標", "衝動、方向不穩"),
    ("皇后", "成熟照顧、滋養與承接", "過度付出、情緒失衡"),
    ("國王", "掌控、決策與成熟力量", "控制欲、僵硬固執"),
]


def build_minor_deck():
    cards = []
    for suit, meta in SUITS.items():
        for rank, meaning, reverse in RANKS:
            cards.append({
                "name": f"{suit}{rank}",
                "name_en": f"{rank} of {suit}",
                "suit": suit,
                "element": meta["element"],
                "type": "小秘儀",
                "meaning": f"{meta['theme']}：{meaning}",
                "reverse": reverse,
            })
    return cards


MINOR_ARCANA = build_minor_deck()


def build_full_deck(major_only: bool = False):
    major_cards = [{"id": card_id, **card, "type": "大秘儀"} for card_id, card in TAROT.items()]
    if major_only:
        return major_cards
    return major_cards + MINOR_ARCANA


def draw_cards(num: int, major_only: bool = False, reverse_chance: float = 0.3):
    deck = build_full_deck(major_only=major_only)
    drawn = random.sample(deck, min(num, len(deck)))
    cards = []
    for card in drawn:
        is_reversed = random.random() < reverse_chance
        cards.append({
            "card": card["name"],
            "type": card["type"],
            "suit": card.get("suit", ""),
            "element": card.get("element", ""),
            "position": "逆位" if is_reversed else "正位",
            "meaning": card["reverse"] if is_reversed else card["meaning"],
            "name_en": card.get("name_en", ""),
        })
    return cards

@app.get("/")
def root():
    return {
        "name": "塔羅牌 API",
        "version": "2.0",
        "endpoints": {
            "/draw": "抽1-5張牌（不重複）",
            "/three": "三張牌占卜（過去/現在/未來）",
            "/celtic": "凱爾特十字占卜（10張）",
            "/major": "僅大秘儀22張"
        },
        "deck": "78張：大秘儀22張 + 小秘儀56張"
    }

@app.get("/draw")
def draw_one(num: int = Query(1, ge=1, le=5)):
    """抽1-5張不重複的牌"""
    return {"cards": draw_cards(num)}

@app.get("/three")
def draw_three():
    """三張牌：過去/現在/未來（不重複，含小秘儀）"""
    positions = ["過去", "現在", "未來"]
    cards = draw_cards(3)
    result = []
    
    for pos, card in zip(positions, cards):
        result.append({
            "position": pos,
            "card": card["card"],
            "type": card["type"],
            "suit": card["suit"],
            "position_status": card["position"],
            "meaning": card["meaning"]
        })
    
    return {"占卜": "三張牌（過去/現在/未來）", "結果": result}

@app.get("/celtic")
def celtic_cross():
    """凱爾特十字占卜（10張不重複，含小秘儀）"""
    positions = [
        "現在的問題", "挑戰", "過去", "現在", "未來",
        "潛意識", "態度", "環境", "希望/恐懼", "結果"
    ]
    cards = draw_cards(10, reverse_chance=0.25)
    result = []
    
    for pos, card in zip(positions, cards):
        result.append({
            "位置": pos,
            "牌": card["card"],
            "類型": card["type"],
            "花色": card["suit"],
            "狀態": card["position"],
            "含義": card["meaning"]
        })
    return {"占卜": "凱爾特十字", "結果": result}

@app.get("/major")
def major_only(num: int = Query(3, ge=1, le=10)):
    """僅大秘儀（不重複）"""
    cards = []
    for card in draw_cards(num, major_only=True):
        cards.append({
            "牌": card["card"],
            "英文": card["name_en"],
            "狀態": card["position"],
            "含義": card["meaning"]
        })
    return {"占卜": "大秘儀", "結果": cards}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=3010)
