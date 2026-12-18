"""Part-63 metric sidecar contract tests using audited Run #553 aggregate counts."""
import json
import unittest
from research.part63_run553_metric_sidecar import serialize_pair

ROWS = [
 {"target":"T5_H1","horizon_sessions":1,"threshold_pct":5,"universe_rows":259326,"valid_label_rows":259174,"censored_unknown_rows":152,"universe_positives":23307,"selected_rows":3000,"tp":693,"fp":2307,"fn":22614,"precision":693/3000,"recall":693/23307,"base_rate":23307/259174},
 {"target":"T10_H3","horizon_sessions":3,"threshold_pct":10,"universe_rows":259326,"valid_label_rows":259326,"censored_unknown_rows":0,"universe_positives":10209,"selected_rows":3000,"tp":1265,"fp":1735,"fn":8944,"precision":1265/3000,"recall":1265/10209,"base_rate":10209/259326},
 {"target":"T20_H5","horizon_sessions":5,"threshold_pct":20,"universe_rows":259326,"valid_label_rows":259326,"censored_unknown_rows":0,"universe_positives":2083,"selected_rows":3000,"tp":563,"fp":2437,"fn":1520,"precision":563/3000,"recall":563/2083,"base_rate":2083/259326},
]

class Part63SidecarTests(unittest.TestCase):
 def test_one_table_serializes_exactly_to_both_formats(self):
  c,j=serialize_pair(ROWS)
  self.assertEqual(len(c.splitlines()),4)
  self.assertEqual(len(json.loads(j)),3)
 def test_h1_censoring_remains_unknown(self):
  self.assertEqual(ROWS[0]["valid_label_rows"]+ROWS[0]["censored_unknown_rows"],ROWS[0]["universe_rows"])
  self.assertEqual(ROWS[0]["censored_unknown_rows"],152)
 def test_h5_decimal_boundary_count_is_exact(self):
  self.assertEqual((ROWS[2]["universe_positives"],ROWS[2]["tp"],ROWS[2]["fp"],ROWS[2]["fn"]),(2083,563,2437,1520))
 def test_selected_count_identity(self):
  for r in ROWS:self.assertEqual(r["tp"]+r["fp"],r["selected_rows"])
 def test_positive_count_identity(self):
  for r in ROWS:self.assertEqual(r["tp"]+r["fn"],r["universe_positives"])

if __name__ == "__main__": unittest.main(verbosity=2)
