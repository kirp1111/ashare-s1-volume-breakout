import shutil
import tempfile
import unittest
from pathlib import Path
from prompt_vault import ROOT, verify


class TestPromptVault(unittest.TestCase):
    def test_catalog(self):
        current, blobs = verify()
        self.assertEqual(len(blobs), 3)
        self.assertEqual(len(current), 1)
        self.assertEqual(current, {("S1", "4.3.2")})
        self.assertEqual((ROOT / "VERSION").read_text().strip(), "4.3.2")
        versions = {v["version"]: v["prompt_sha256"] for v, _ in blobs}
        self.assertEqual(versions, {
            "1.1": "adb3a3d87531b27d37d536cadff7f44124283d83d997a845679a090d11e72d62",
            "1.2": "b52ce6be1af050817b840dc9584eb97a3ff41d491c8bcbfc88aba097bf9e55f7",
            "4.3.2": "242116e55ec109c28776ec1c68a2fe165769bbdb961590d15317f46bb5cf7f1d",
        })

    def test_reject_plaintext(self):
        with tempfile.TemporaryDirectory() as work:
            tmp = Path(work)
            shutil.copytree(ROOT / "prompts", tmp / "prompts")
            (tmp / "prompts" / "example.txt").write_text("synthetic")
            with self.assertRaisesRegex(ValueError, "plaintext"):
                verify(tmp)

    def test_reject_changed_record(self):
        with tempfile.TemporaryDirectory() as work:
            tmp = Path(work)
            shutil.copytree(ROOT / "prompts", tmp / "prompts")
            f = next((tmp / "prompts").rglob("prompt.enc"))
            f.write_bytes(f.read_bytes() + b"X")
            with self.assertRaisesRegex(ValueError, "Changed ciphertext"):
                verify(tmp)
