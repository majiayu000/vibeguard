"""Exercise the published installer commands without contacting the network."""
from html import unescape
from pathlib import Path
import subprocess
import unittest

ROOT = Path(__file__).resolve().parents[1]
URL = "https://raw.githubusercontent.com/majiayu000/vibeguard/main/install.sh"


class BootstrapExampleTests(unittest.TestCase):
    def test_documented_commands_only_execute_after_a_complete_download(self):
        for name, expected in {
            "README.md": ["claude --dry-run", "claude"],
            "docs/README_CN.md": ["claude --dry-run", "claude"],
            "site/index.html": ["claude --dry-run", "claude"],
            "install.sh": ["claude --dry-run"],
        }.items():
            lines = [
                unescape(line.split("<code>")[-1].split("</code>")[0]).strip()
                for line in (ROOT / name).read_text(encoding="utf-8").splitlines()
                if URL in line and "curl " in line
            ]
            self.assertEqual(len(lines), len(expected), name)
            for line, args in zip(lines, expected):
                cases = [
                    ("return 22", 22, ""),
                    ("printf '%s\\n' 'echo unexpected'; return 18", 18, ""),
                    ("printf '%s\\n' 'echo \"$*\"'", 0, args),
                    ("printf '%s\\n' 'exit 2'", 2, ""),
                ]
                for stub, exit_code, stdout in cases:
                    with self.subTest(file=name, command=line, stub=stub):
                        result = subprocess.run(
                            ["bash", "--noprofile", "--norc", "-c",
                             "curl() { " + stub + "; }\n" + line],
                            env={"PATH": "/usr/bin:/bin"}, text=True,
                            capture_output=True, check=False,
                        )
                        self.assertEqual(result.returncode, exit_code, result.stderr)
                        self.assertEqual(result.stdout.strip(), stdout)


if __name__ == "__main__":
    unittest.main()
