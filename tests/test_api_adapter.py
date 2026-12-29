import copy
import json
import unittest
from pathlib import Path
from unittest.mock import patch

import server


ROOT = Path(__file__).resolve().parents[1]


def read_json(relative_path):
    with (ROOT / relative_path).open(encoding="utf-8") as file:
        return json.load(file)


class TarotApiAdapterTests(unittest.TestCase):
    def test_adapter_deck_is_projected_from_catalog_collections(self):
        catalog = read_json("CATALOG.json")
        source_cards = []
        for entry in catalog["collections"]:
            collection = read_json(entry["path"])
            source_cards.extend(collection["cards"])

        api_cards = server.build_full_deck()
        self.assertEqual(len(api_cards), len(source_cards))
        for api_card, source in zip(api_cards, source_cards):
            with self.subTest(card=source["id"]):
                self.assertEqual(api_card["name"], source["name"]["zh-Hant"])
                self.assertEqual(api_card["name_en"], source["name"]["en"])
                self.assertEqual(
                    api_card["meaning"], source["meanings"]["upright"]["general"]
                )
                self.assertEqual(
                    api_card["reverse"], source["meanings"]["reversed"]["general"]
                )
                self.assertEqual(
                    api_card["suit"], source.get("suit", {}).get("zh-Hant", "")
                )
                self.assertEqual(api_card["element"], source.get("element", ""))
                self.assertEqual(
                    api_card["type"], "大秘儀" if source["arcana"] == "major" else "小秘儀"
                )

        self.assertEqual(len(server.build_full_deck(major_only=True)), 22)
        self.assertEqual(len(server.build_minor_deck()), 56)

    def test_legacy_routes_and_response_shapes_are_preserved(self):
        route_methods = {
            route.path: route.methods
            for route in server.app.routes
            if hasattr(route, "methods")
        }
        for path in ("/", "/draw", "/three", "/celtic", "/major"):
            self.assertIn("GET", route_methods[path])

        root_response = server.root()
        self.assertEqual(
            set(root_response), {"name", "version", "endpoints", "deck"}
        )
        self.assertEqual(root_response["deck"], "78張：大秘儀22張 + 小秘儀56張")

        draw_cards = server.draw_one(2)["cards"]
        self.assertEqual(len(draw_cards), 2)
        self.assertEqual(
            set(draw_cards[0]),
            {"card", "type", "suit", "element", "position", "meaning", "name_en"},
        )
        self.assertEqual(len({card["card"] for card in draw_cards}), 2)

        three_response = server.draw_three()
        self.assertEqual(set(three_response), {"占卜", "結果"})
        self.assertEqual(
            set(three_response["結果"][0]),
            {"position", "card", "type", "suit", "position_status", "meaning"},
        )
        self.assertEqual(
            [item["position"] for item in three_response["結果"]],
            [position["name"]["zh-Hant"] for position in server.SPREADS[server.THREE_CARD_SPREAD_ID]["positions"]],
        )

        celtic_response = server.celtic_cross()
        self.assertEqual(set(celtic_response), {"占卜", "結果"})
        self.assertEqual(len(celtic_response["結果"]), 10)
        self.assertEqual(
            set(celtic_response["結果"][0]),
            {"位置", "牌", "類型", "花色", "狀態", "含義"},
        )
        self.assertEqual(
            [item["位置"] for item in celtic_response["結果"]],
            [position["name"]["zh-Hant"] for position in server.SPREADS[server.CELTIC_CROSS_SPREAD_ID]["positions"]],
        )

        major_response = server.major_only(2)
        self.assertEqual(set(major_response), {"占卜", "結果"})
        self.assertEqual(len(major_response["結果"]), 2)
        self.assertEqual(set(major_response["結果"][0]), {"牌", "英文", "狀態", "含義"})

    def test_spread_endpoints_use_data_positions_and_draw_defaults(self):
        three_spread = copy.deepcopy(server.SPREADS[server.THREE_CARD_SPREAD_ID])
        three_spread["positions"][0]["name"]["zh-Hant"] = "資料檔測試位置"
        dummy_card = {
            "card": "愚人",
            "type": "大秘儀",
            "suit": "",
            "element": "",
            "position": "正位",
            "meaning": "測試牌義",
            "name_en": "The Fool",
        }
        with patch.dict(
            server.SPREADS, {server.THREE_CARD_SPREAD_ID: three_spread}
        ), patch.object(server, "draw_cards", return_value=[dummy_card] * 3) as draw:
            response = server.draw_three()
        self.assertEqual(response["結果"][0]["position"], "資料檔測試位置")
        draw.assert_called_once_with(
            3, reverse_chance=0.3, draw_without_replacement=True
        )

        with patch.object(
            server, "draw_cards", return_value=[dummy_card] * 10
        ) as draw:
            server.celtic_cross()
        draw.assert_called_once_with(
            10, reverse_chance=0.25, draw_without_replacement=True
        )

    def test_draw_defaults_are_read_from_rule_json(self):
        first_card = server.build_full_deck()[0]
        rule_override = {
            "draw_without_replacement": False,
            "reverse_probability": {"default": 0.0, "celtic_cross": 0.25},
        }
        with patch.dict(server.RULES["settings"], rule_override), patch.object(
            server.random, "choices", return_value=[first_card]
        ) as choices, patch.object(server.random, "random", return_value=0.5):
            result = server.draw_cards(1)

        choices.assert_called_once()
        self.assertEqual(result[0]["position"], "正位")
        self.assertEqual(result[0]["meaning"], first_card["meaning"])


if __name__ == "__main__":
    unittest.main()
