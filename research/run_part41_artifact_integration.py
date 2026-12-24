"""Bounded integration check against retained Run #553 original artifact outputs."""
import csv, json, sys
from pathlib import Path
from research.part41_producer_metrics_boundary import build_corrected_metric_payload, merge_corrected_metrics

ROOT = Path(sys.argv[1])
BASE = ROOT / "outputs/backtest"
def read_rows(name):
    with (BASE / name).open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

universe = read_rows("walk_forward_universe_probabilities.csv")
selected = read_rows("walk_forward_predictions.csv")
original = json.loads((BASE / "walk_forward_metrics.json").read_text())
corrected, csv_text, json_text = build_corrected_metric_payload(universe, selected)
merged, _, _ = merge_corrected_metrics(original, universe, selected)
assert merged["state_performance"] == original["state_performance"]
assert merged["precision"] == corrected["precision"]
assert merged["recall"] == corrected["recall"]
assert merged["base_rate"] == corrected["base_rate"]
expected = {
 "T5_H1": {"universe_rows":259326,"valid_label_rows":259174,"censored_unknown_rows":152,"universe_positives":23307,"selected_rows":3000,"tp":693,"fp":2307,"fn":22614},
 "T10_H3":{"universe_rows":259326,"valid_label_rows":259326,"censored_unknown_rows":0,"universe_positives":10209,"selected_rows":3000,"tp":1265,"fp":1735,"fn":8944},
 "T20_H5":{"universe_rows":259326,"valid_label_rows":259326,"censored_unknown_rows":0,"universe_positives":2083,"selected_rows":3000,"tp":563,"fp":2437,"fn":1520},
}
for r in corrected["eligible_universe_metrics"]:
    for k,v in expected[r["target"]].items():
        assert r[k] == v, (r["target"], k, r[k], v)
    assert r["tp"] + r["fp"] == r["selected_rows"]
    assert r["tp"] + r["fn"] == r["universe_positives"]
    key=r["target"]
    assert abs(original["precision"][key]-corrected["precision"][key]) < 1e-14
    assert abs(original["recall"][key]-corrected["recall"][key]) > 1e-5
    assert abs(original["base_rate"][key]-corrected["base_rate"][key]) > 1e-5
print(json.dumps({"universe_rows":len(universe),"selected_rows":len(selected),"targets":corrected["eligible_universe_metrics"],"producer_merge_preserves_unrelated_fields":"PASS","original_precision_parity":"PASS","original_recall_base_rate_defect":"REPRODUCED","independent_conservation":"PASS"}, indent=2))
