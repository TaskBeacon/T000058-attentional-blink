from collections import Counter
from pathlib import Path
import yaml
from src.utils import generate_attentional_blink_conditions, summarize_block


def test_plans():
    for p in Path("config").glob("*.yaml"):
        t = yaml.safe_load(p.read_text(encoding="utf8"))["task"]
        for practice in [False, True]:
            counts = t["practice_condition_counts" if practice else "condition_counts"]
            for b in range(1 if practice else t["total_blocks"]):
                rows = generate_attentional_blink_conditions(block_idx=b, condition_counts=counts,
                    seed=t["random_seed"], is_practice=practice)
                assert len(rows) == t["practice_trials" if practice else "trial_per_block"]
                assert Counter(rows) == counts
                if not practice and b==0 and len(rows)==102:
                    assert "|".join(rows[0].to_dict()["stream"]) == "K||C|F|T|U|G|E|6|W|N|J|M||L|H||R|P"
                for r in rows:
                    d = r.to_dict()
                    assert d["t2_index"] - d["t1_index"] == d["lag"]
                    assert d["stream"][d["t1_index"]] == d["t1"]
                    assert d["stream"][d["t2_index"]] == d["t2"]
                    assert d["t1"] != d["t2"]
                    assert bool(d["t2"]) == d["t2_present"]


def test_missing_and_absence():
    miss = dict(condition="short_present", is_practice=False, t1_correct=True, t2_present=True, t2_correct=False)
    absent = dict(miss, condition="short_absent", t2_present=False, t2_correct=True)
    hit = dict(miss, condition="long_present", t2_correct=True)
    result = summarize_block([miss, absent, dict(hit, is_practice=True)])
    assert result["conditional_t2_accuracy"] == 0
    assert result["absence_accuracy"] == 1
    assert result["blink_magnitude"] is None
    assert summarize_block([miss, absent, hit])["blink_magnitude"] == 1
    assert summarize_block([dict(miss, t1_correct=False)])["conditional_t2_accuracy"] is None
