import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
COLLECTOR = ROOT / "collector" / "nse_download.py"


class DirectCollectorPermissionGuardTests(unittest.TestCase):
    def test_deny_exits_before_http_import_and_output_creation(self):
        with tempfile.TemporaryDirectory() as td:
            temp = Path(td)
            fake_http = temp / "fake_http"
            fake_http.mkdir()
            import_marker = temp / "requests_imported"
            network_marker = temp / "http_called"
            (fake_http / "requests.py").write_text(
                "import os\nfrom pathlib import Path\n"
                "Path(os.environ['PW_REQUESTS_IMPORTED_MARKER']).write_text('imported')\n"
                "class RequestException(Exception): pass\n"
                "class Session:\n"
                " def get(self, *a, **k):\n"
                "  Path(os.environ['PW_HTTP_CALLED_MARKER']).write_text('called')\n"
                "  raise AssertionError('HTTP must never be reached')\n",
                encoding="utf-8",
            )
            output_dir = temp / "raw-output"
            env = dict(os.environ)
            env["PYTHONPATH"] = os.pathsep.join((str(fake_http), str(ROOT)))
            env["PW_REQUESTS_IMPORTED_MARKER"] = str(import_marker)
            env["PW_HTTP_CALLED_MARKER"] = str(network_marker)
            env["GITHUB_WORKFLOW_REF"] = "direct"
            env["GITHUB_REF"] = "refs/heads/part15-test"
            result = subprocess.run(
                [sys.executable, str(COLLECTOR), "--sessions", "1", "--out", str(output_dir)],
                cwd=ROOT, env=env, capture_output=True, text=True, timeout=10,
            )
            self.assertEqual(result.returncode, 77, (result.stdout, result.stderr))
            self.assertIn('"decision": "DENY"', result.stdout)
            self.assertFalse(import_marker.exists(), "HTTP client was imported before DENY")
            self.assertFalse(network_marker.exists(), "HTTP call occurred despite DENY")
            self.assertFalse(output_dir.exists(), "output directory was created despite DENY")

    def test_permission_guard_precedes_http_import_and_output_setup(self):
        source = COLLECTOR.read_text(encoding="utf-8")
        guard = source.index("enforce_permission(")
        http_import = source.index("import requests", source.index("def main():"))
        output_setup = source.index("out.mkdir", source.index("def main():"))
        self.assertLess(guard, http_import)
        self.assertLess(http_import, output_setup)


if __name__ == "__main__":
    unittest.main(verbosity=2)
