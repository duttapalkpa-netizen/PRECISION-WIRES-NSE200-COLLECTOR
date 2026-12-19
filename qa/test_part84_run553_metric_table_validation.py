"""Part-84 integration test against the original Run #553 artifact; no synthetic rows."""
import os
import unittest
from pathlib import Path
from research.part84_run553_metric_table_validation import validate_zip

class Run553ArtifactIntegrationTests(unittest.TestCase):
    @unittest.skipUnless(os.environ.get("RUN553_ARTIFACT_ZIP"),
                         "set RUN553_ARTIFACT_ZIP to run the real-artifact integration test")
    def test_original_artifact_and_shared_metric_table(self):
        out = Path(os.environ.get("RUN553_VALIDATION_OUT", "/tmp/part84-run553-test"))
        result = validate_zip(os.environ["RUN553_ARTIFACT_ZIP"], out)
        self.assertEqual(result["shared_table_serialization_exact_decimal"], "PASS")
        self.assertEqual(result["integer_conservation"], "PASS")
        self.assertEqual(result["h1_censor_mask"], "PASS")
        self.assertFalse(any(result["original_json_recall_parity"].values()))
        self.assertFalse(any(result["original_json_base_rate_parity"].values()))

if __name__ == "__main__":
    unittest.main(verbosity=2)
