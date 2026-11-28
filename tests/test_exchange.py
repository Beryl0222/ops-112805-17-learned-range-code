"""保存在交换资料中的输入关系。"""

import json
from pathlib import Path
import unittest

import numpy as np


SAMPLE = Path(__file__).resolve().parents[1] / "examples" / "cases.json"


class ExchangeTest(unittest.TestCase):
    def test_sample_contract(self):
        d = json.loads(SAMPLE.read_text(encoding="utf-8"))
        blocks = d["block_headers"]
        self.assertEqual(blocks[0]["id"], blocks[1]["context_from"])
        self.assertIsNone(blocks[2]["context_from"])
        self.assertGreater(len(d["symbol_ids"])+1, d["scenarios"]["short_total"])
        for b in blocks:
            self.assertEqual(len(b["table_ids"]), b["end"] - b["start"])
            self.assertTrue(any(i not in d["symbol_ids"] for i in d["tensor"][b["start"]:b["end"]]))
