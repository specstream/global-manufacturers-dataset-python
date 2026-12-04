"""Load the Global Manufacturers and Industrial Suppliers Directory sample (5,000 companies)."""
from __future__ import annotations

from pathlib import Path

import pandas as pd

from .tariff import REGIONS, reshoring_shortlist

__all__ = ["load", "by_country", "by_trade", "REGIONS", "reshoring_shortlist"]

DATA = Path(__file__).resolve().parent.parent / "data" / "global_manufacturers_directory_2026.parquet"
HF_URL = (
    "https://huggingface.co/datasets/SpecStreamAI/global-manufacturers-directory-2026"
    "/resolve/main/global_manufacturers_directory_2026.parquet"
)


def load(path: str | Path | None = None) -> pd.DataFrame:
    """The 5,000 rows: from ``path``, else the copy in this repository, else Hugging Face."""
    source = Path(path) if path else DATA
    df = pd.read_parquet(source if source.exists() else HF_URL)
    for column in ("Web authority rank", "Confidence"):
        df[column] = pd.to_numeric(df[column], errors="coerce")
    return df


def by_country(df: pd.DataFrame) -> pd.Series:
    """Companies per country, largest first."""
    return df.groupby("Country").size().sort_values(ascending=False)


def by_trade(df: pd.DataFrame) -> pd.Series:
    """Companies per trade (the Vertical column), largest first."""
    return df.groupby("Vertical").size().sort_values(ascending=False)
