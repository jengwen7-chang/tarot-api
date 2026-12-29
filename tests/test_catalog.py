import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read_json(relative_path):
    with (ROOT / relative_path).open(encoding="utf-8") as file:
        return json.load(file)


class TarotCatalogTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.catalog = read_json("CATALOG.json")
        cls.manifest = read_json(cls.catalog["assets"]["manifest"])
        cls.collections = [
            (entry, read_json(entry["path"])) for entry in cls.catalog["collections"]
        ]

    def test_catalog_paths_and_schemas_exist(self):
        paths = [
            entry["path"] for entry in self.catalog["collections"]
        ] + [
            entry["path"] for entry in self.catalog["spreads"]
        ] + [
            entry["path"] for entry in self.catalog["rule_sets"]
        ] + list(self.catalog["schemas"].values()) + [
            self.catalog["assets"]["manifest"],
            self.catalog["assets"]["prompt_list"],
        ]
        for relative_path in paths:
            with self.subTest(path=relative_path):
                self.assertTrue((ROOT / relative_path).is_file())

    def test_repository_role_and_agent_guide_do_not_default_to_api_work(self):
        self.assertIn("knowledge and assets library", self.catalog["repository_role"])
        self.assertIn("Do not assume a backend/API task", self.catalog["default_working_mode"])
        self.assertEqual(self.catalog["optional_adapters"][0]["path"], "server.py")
        self.assertTrue(self.catalog["runtime_status"]["uses_catalog_data"])
        self.assertEqual(self.catalog["runtime_status"]["migration_status"], "complete")
        guide = (ROOT / "AI_GUIDE.md").read_text(encoding="utf-8")
        agent_instructions = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
        self.assertIn("Do not add, expand, or deploy a backend/API", agent_instructions)
        self.assertIn("server.py", guide)
        self.assertIn("已透過 `CATALOG.json` 載入", guide)

    def test_card_collections_have_expected_counts_and_unique_ids(self):
        cards = []
        counts = {"major": 0, "minor": 0}
        for catalog_entry, collection in self.collections:
            self.assertEqual(collection["dataset_id"], catalog_entry["id"])
            self.assertEqual(len(collection["cards"]), catalog_entry["card_count"])
            for card in collection["cards"]:
                self.assertRegex(card["id"], r"^[a-z0-9]+(?:-[a-z0-9]+)+$")
                self.assertEqual(card["deck_id"], self.catalog["deck"]["id"])
                self.assertEqual(card["arcana"], collection["arcana"])
                self.assertTrue(card["name"]["zh-Hant"])
                self.assertTrue(card["name"]["en"])
                self.assertTrue(card["meanings"]["upright"]["general"])
                self.assertTrue(card["meanings"]["reversed"]["general"])
                counts[card["arcana"]] += 1
                cards.append(card)

        ids = [card["id"] for card in cards]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertEqual(counts, {"major": 22, "minor": 56})
        self.assertEqual(len(cards), self.catalog["deck"]["card_count"])

    def test_every_card_links_to_an_existing_manifest_image(self):
        manifest_assets = {asset["id"]: asset for asset in self.manifest["assets"]}
        image_assets = [
            asset for asset in self.manifest["assets"] if asset["type"] == "card_image"
        ]
        self.assertEqual(len(image_assets), 78)
        self.assertEqual(len(manifest_assets), len(self.manifest["assets"]))

        linked_card_ids = set()
        for _, collection in self.collections:
            for card in collection["cards"]:
                asset = manifest_assets[card["image_asset_id"]]
                self.assertEqual(asset["type"], "card_image")
                self.assertEqual(asset["card_id"], card["id"])
                self.assertTrue((ROOT / asset["path"]).is_file())
                self.assertEqual(asset["license"]["status"], "not_recorded")
                linked_card_ids.add(card["id"])

        self.assertEqual(linked_card_ids, {asset["card_id"] for asset in image_assets})
        prompt_assets = [
            asset for asset in self.manifest["assets"]
            if asset["type"] == "generation_prompt_list"
        ]
        self.assertEqual(len(prompt_assets), 1)
        self.assertEqual(prompt_assets[0]["record_count"], 22)
        self.assertEqual(prompt_assets[0]["linked_image_status"], "not_verified")
        prompt_lines = (ROOT / prompt_assets[0]["path"]).read_text(encoding="utf-8").splitlines()
        self.assertEqual(len([line for line in prompt_lines if line.strip()]), 22)

    def test_spread_position_counts_and_order_are_consistent(self):
        for entry in self.catalog["spreads"]:
            spread = read_json(entry["path"])
            with self.subTest(spread=spread["id"]):
                self.assertEqual(spread["id"], entry["id"])
                self.assertEqual(spread["card_count"], entry["card_count"])
                self.assertEqual(len(spread["positions"]), spread["card_count"])
                self.assertEqual(
                    [position["order"] for position in spread["positions"]],
                    list(range(1, spread["card_count"] + 1)),
                )
                ids = [position["id"] for position in spread["positions"]]
                self.assertEqual(len(ids), len(set(ids)))
                for position_id in ids:
                    self.assertRegex(position_id, r"^[a-z0-9]+(?:-[a-z0-9]+)*$")

    def test_draw_defaults_are_labeled_as_project_implementation(self):
        rules_entry = self.catalog["rule_sets"][0]
        rules = read_json(rules_entry["path"])
        self.assertEqual(rules["scope"], "project_implementation_default")
        self.assertFalse(rules["universal_tarot_rule"])
        self.assertEqual(rules["settings"]["deck_size"], 78)
        self.assertEqual(rules["settings"]["reverse_probability"]["celtic_cross"], 0.25)

    def test_schemas_are_valid_json_and_use_2020_12(self):
        for relative_path in self.catalog["schemas"].values():
            with self.subTest(schema=relative_path):
                schema = read_json(relative_path)
                self.assertEqual(
                    schema["$schema"], "https://json-schema.org/draft/2020-12/schema"
                )
                self.assertEqual(schema["type"], "object")


if __name__ == "__main__":
    unittest.main()
