import unittest
from unittest.mock import patch
from tempfile import TemporaryDirectory
from pathlib import Path
import contextlib
import io
import os
import tabtap


class CheckoutTests(unittest.TestCase):
    def test_takeout(self):
        with TemporaryDirectory() as folder:
            with contextlib.chdir(folder), contextlib.redirect_stdout(io.StringIO()):
                with patch.object(tabtap.messagebox, "showinfo"), patch.object(
                    tabtap.messagebox, "askyesno", side_effect=[True, True]
                ), patch("builtins.input", side_effect=[
                    "1", "1", "1", "4", "1", "9", "2025550100", "Demo", "TAPTAB2026"
                ]):
                    tabtap.main()
                receipt = Path("TabTap_receipts.txt").read_text(encoding="utf8")
                self.assertIn("$11.00", receipt)
                self.assertIn("Takeout", receipt)
                self.assertEqual(tabtap.load_customers()["2025550100"][1], 10)

    def test_reward_limits(self):
        for subtotal, points, discount, remaining in [
            (20, 250, 20, 50), (15, 250, 10, 155), (60, 550, 40, 170)
        ]:
            with self.subTest(subtotal=subtotal), contextlib.redirect_stdout(io.StringIO()):
                customers = {"2025550100": ["Demo", points, "2025-01-01"]}
                with patch.object(tabtap.messagebox, "askyesno", return_value=True), patch(
                    "builtins.input", side_effect=["2025550100", "Demo"]
                ):
                    result = tabtap.checkout(subtotal, customers)
                self.assertEqual(result[0], discount)
                self.assertEqual(result[-1], remaining)
