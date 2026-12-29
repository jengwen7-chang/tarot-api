#!/usr/bin/env python3
"""塔羅牌 API v2.0：以結構化 JSON 為資料來源的相容 adapter。"""

import json
import random
from pathlib import Path
from typing import Optional

from fastapi import FastAPI, Query


ROOT = Path(__file__).resolve().parent


def _read_json(relative_path):
    with (ROOT / relative_path).open(encoding="utf-8") as file:
        return json.load(file)


CATALOG = _read_json("CATALOG.json")
RULE_ENTRY = next(
    entry for entry in CATALOG["rule_sets"] if entry["id"] == "legacy-api-defaults"
)
RULES = _read_json(RULE_ENTRY["path"])
SPREADS = {
    entry["id"]: _read_json(entry["path"])
    for entry in CATALOG["spreads"]
}
THREE_CARD_SPREAD_ID = "spread-three-card-past-present-future"
CELTIC_CROSS_SPREAD_ID = "spread-celtic-cross"


def _to_legacy_card(card):
    """Project a canonical card record into the legacy adapter's internal shape."""
    arcana = card["arcana"]
    return {
        "id": card["number"] if arcana == "major" else card["id"],
        "name": card["name"]["zh-Hant"],
        "name_en": card["name"]["en"],
        "meaning": card["meanings"]["upright"]["general"],
        "reverse": card["meanings"]["reversed"]["general"],
        "suit": card.get("suit", {}).get("zh-Hant", ""),
        "element": card.get("element", ""),
        "type": "大秘儀" if arcana == "major" else "小秘儀",
    }


def _load_canonical_deck():
    cards = []
    for collection_entry in CATALOG["collections"]:
        collection = _read_json(collection_entry["path"])
        cards.extend(_to_legacy_card(card) for card in collection["cards"])
    return cards


CANONICAL_DECK = _load_canonical_deck()


def build_minor_deck():
    return [card.copy() for card in CANONICAL_DECK if card["type"] == "小秘儀"]


def build_full_deck(major_only: bool = False):
    return [
        card.copy()
        for card in CANONICAL_DECK
        if not major_only or card["type"] == "大秘儀"
    ]


def draw_cards(
    num: int,
    major_only: bool = False,
    reverse_chance: Optional[float] = None,
    draw_without_replacement: Optional[bool] = None,
):
    deck = build_full_deck(major_only=major_only)
    settings = RULES["settings"]
    if reverse_chance is None:
        reverse_chance = settings["reverse_probability"]["default"]
    if draw_without_replacement is None:
        draw_without_replacement = settings["draw_without_replacement"]

    count = min(num, len(deck))
    if draw_without_replacement:
        drawn = random.sample(deck, count)
    else:
        drawn = random.choices(deck, k=count)

    cards = []
    for card in drawn:
        is_reversed = random.random() < reverse_chance
        cards.append({
            "card": card["name"],
            "type": card["type"],
            "suit": card["suit"],
            "element": card["element"],
            "position": "逆位" if is_reversed else "正位",
            "meaning": card["reverse"] if is_reversed else card["meaning"],
            "name_en": card["name_en"],
        })
    return cards


def _spread_draw_options(spread):
    defaults = spread.get("implementation_defaults", {})
    settings = RULES["settings"]
    return {
        "reverse_chance": defaults.get(
            "reversal_probability", settings["reverse_probability"]["default"]
        ),
        "draw_without_replacement": defaults.get(
            "draw_without_replacement", settings["draw_without_replacement"]
        ),
    }


DRAW_LIMITS = RULES["settings"]["draw_limits"]

app = FastAPI(title="塔羅牌 API", version="2.0")


@app.get("/")
def root():
    deck = CATALOG["deck"]
    draw_max = DRAW_LIMITS["draw_endpoint"]["max"]
    draw_label = "不重複" if RULES["settings"]["draw_without_replacement"] else "可重複"
    return {
        "name": "塔羅牌 API",
        "version": "2.0",
        "endpoints": {
            "/draw": f"抽1-{draw_max}張牌（{draw_label}）",
            "/three": "三張牌占卜（過去/現在/未來）",
            "/celtic": "凱爾特十字占卜（10張）",
            "/major": f"僅大秘儀{deck['major_arcana_count']}張",
        },
        "deck": (
            f"{deck['card_count']}張：大秘儀{deck['major_arcana_count']}張 + "
            f"小秘儀{deck['minor_arcana_count']}張"
        ),
    }


@app.get("/draw")
def draw_one(
    num: int = Query(
        1,
        ge=DRAW_LIMITS["draw_endpoint"]["min"],
        le=DRAW_LIMITS["draw_endpoint"]["max"],
    )
):
    """抽 1–5 張牌；牌組與預設由結構化資料載入。"""
    return {"cards": draw_cards(num)}


@app.get("/three")
def draw_three():
    """三張牌：過去／現在／未來（不重複，含小秘儀）。"""
    spread = SPREADS[THREE_CARD_SPREAD_ID]
    positions = [position["name"]["zh-Hant"] for position in spread["positions"]]
    cards = draw_cards(spread["card_count"], **_spread_draw_options(spread))
    result = []

    for pos, card in zip(positions, cards):
        result.append({
            "position": pos,
            "card": card["card"],
            "type": card["type"],
            "suit": card["suit"],
            "position_status": card["position"],
            "meaning": card["meaning"],
        })

    return {"占卜": "三張牌（過去/現在/未來）", "結果": result}


@app.get("/celtic")
def celtic_cross():
    """凱爾特十字占卜：位置與抽牌預設由牌陣 JSON 載入。"""
    spread = SPREADS[CELTIC_CROSS_SPREAD_ID]
    positions = [position["name"]["zh-Hant"] for position in spread["positions"]]
    cards = draw_cards(spread["card_count"], **_spread_draw_options(spread))
    result = []

    for pos, card in zip(positions, cards):
        result.append({
            "位置": pos,
            "牌": card["card"],
            "類型": card["type"],
            "花色": card["suit"],
            "狀態": card["position"],
            "含義": card["meaning"],
        })
    return {"占卜": "凱爾特十字", "結果": result}


@app.get("/major")
def major_only(
    num: int = Query(
        3,
        ge=DRAW_LIMITS["major_endpoint"]["min"],
        le=DRAW_LIMITS["major_endpoint"]["max"],
    )
):
    """僅大秘儀；牌卡資料由 canonical JSON 載入。"""
    cards = []
    for card in draw_cards(num, major_only=True):
        cards.append({
            "牌": card["card"],
            "英文": card["name_en"],
            "狀態": card["position"],
            "含義": card["meaning"],
        })
    return {"占卜": "大秘儀", "結果": cards}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=3010)
