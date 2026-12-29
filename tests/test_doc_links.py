"""Exercise the documented link checker on a synthetic repository."""
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

SOURCE = Path(__file__).resolve().parents[1] / "scripts/ci"


class DocLinkTests(unittest.TestCase):
    def test_link_destinations_use_repository_or_document_base(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            ci = root / "scripts/ci"
            ci.mkdir(parents=True)
            for name in ("validate_docs.py", "validate-doc-paths.sh"):
                shutil.copyfile(SOURCE / name, ci / name)
            docs = root / "docs"
            docs.mkdir()
            (root / "Root Guide.md").touch()
            (docs / "sibling.md").touch()
            guide = docs / "guide.md"
            guide.write_text(
                "[root](/Root%20Guide.md#overview)\n"
                "[sibling](sibling.md)\n"
                '[quoted](sibling.md "Read the guide (v2)")\n'
                "[single](sibling.md 'Local guide')\n"
                "[paren](sibling.md (Local guide))\n"
                '[angled](</Root Guide.md> "Root guide")\n'
                "[web](//example.invalid/other/page)\n", encoding="utf-8")

            def check():
                return subprocess.run(["bash", str(ci / "validate-doc-paths.sh")],
                                      cwd=docs, capture_output=True, text=True, check=False)

            result = check()
            self.assertEqual(result.returncode, 0, result.stderr)
            # A file beside the referring document cannot satisfy a root link.
            (root / "Root Guide.md").rename(docs / "Root Guide.md")
            result = check()
            self.assertEqual(result.returncode, 1, result.stdout)
            self.assertIn("missing /Root%20Guide.md#overview", result.stderr)
            self.assertIn("docs/guide.md: missing /Root Guide.md", result.stderr.splitlines())
