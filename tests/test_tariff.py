import pandas as pd
import pytest

from global_manufacturers import load, reshoring_shortlist


def test_the_sample_loads_whole():
    df = load()
    assert len(df) == 5000 and df["Overture ID"].is_unique


def test_a_shortlist_keeps_its_region_and_leaves_out_the_tariffed_origin():
    df = pd.DataFrame({
        "Company": ["A", "B", "C"], "Vertical": ["CNC machine shops"] * 3, "Category": [""] * 3,
        "Country": ["Mexico", "China", "Canada"], "Confidence": ["0.9", "0.95", "0.5"],
        "Web authority rank": ["10", "5", "1"],
    })
    out = reshoring_shortlist(df, trade="cnc", region="north_america", exclude_countries=("China",))
    assert list(out["Company"]) == ["A"]
    with pytest.raises(ValueError):
        reshoring_shortlist(df, region="mars")
