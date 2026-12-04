"""Shortlists for nearshoring and reshoring: suppliers of a trade in a sourcing region,
best matched first."""
from __future__ import annotations

import pandas as pd

# Sourcing regions buyers use when they move supply closer to home or away from a tariff.
REGIONS: dict[str, tuple[str, ...]] = {
    "north_america": ("United States", "Canada", "Mexico"),
    "eu": (
        "Austria", "Belgium", "Bulgaria", "Croatia", "Cyprus", "Czechia", "Denmark", "Estonia",
        "Finland", "France", "Germany", "Greece", "Hungary", "Ireland", "Italy", "Latvia",
        "Lithuania", "Luxembourg", "Malta", "Netherlands", "Poland", "Portugal", "Romania",
        "Slovakia", "Slovenia", "Spain", "Sweden",
    ),
    "europe_non_eu": ("United Kingdom", "Switzerland", "Norway", "Turkey", "Serbia", "Ukraine"),
    "southeast_asia": (
        "Vietnam", "Thailand", "Malaysia", "Indonesia", "Philippines", "Singapore", "Cambodia",
    ),
    "south_asia": ("India", "Bangladesh", "Pakistan", "Sri Lanka"),
    "latin_america": (
        "Mexico", "Brazil", "Argentina", "Chile", "Colombia", "Peru", "Costa Rica", "Guatemala",
    ),
}


def reshoring_shortlist(
    df: pd.DataFrame,
    *,
    trade: str | None = None,
    region: str | None = None,
    countries: tuple[str, ...] = (),
    exclude_countries: tuple[str, ...] = (),
    min_confidence: float = 0.8,
    limit: int = 50,
) -> pd.DataFrame:
    """Suppliers of ``trade`` (a substring of Vertical or Category, any case) in ``region`` or
    ``countries``, outside ``exclude_countries`` (a tariffed origin), with a name match of at
    least ``min_confidence``; best web authority rank first."""
    if region and region not in REGIONS:
        raise ValueError(f"unknown region {region!r}; one of {sorted(REGIONS)}")
    out = df
    if trade:
        text = (out["Vertical"].fillna("") + " " + out["Category"].fillna("")).str.casefold()
        out = out[text.str.contains(trade.casefold(), regex=False)]
    wanted = set(countries) | set(REGIONS.get(region or "", ()))
    if wanted:
        out = out[out["Country"].isin(wanted)]
    if exclude_countries:
        out = out[~out["Country"].isin(exclude_countries)]
    out = out[pd.to_numeric(out["Confidence"], errors="coerce") >= min_confidence]
    rank = pd.to_numeric(out["Web authority rank"], errors="coerce")
    return out.assign(_rank=rank).sort_values("_rank", na_position="last").drop(columns="_rank").head(limit)
