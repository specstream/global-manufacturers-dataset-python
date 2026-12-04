# Global Manufacturers Dataset (Python)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24825418.svg)](https://doi.org/10.5281/zenodo.24825418)

A Python loader, a country and trade breakdown, and a reshoring shortlist helper for the Global Manufacturers and Industrial Suppliers Directory sample: 5,000 manufacturers, industrial suppliers, wholesalers and exporters in 147 countries and 35 trades, each with its own website and domain, city, region, country, trade, category, web authority rank, match confidence and Overture ID.

The sample is drawn from the SpecStream manufacturers dataset of 412,359 companies in 198 countries, built from the Overture Maps release of November 18, 2026. Each company was kept only when its website matches its name. Business records only: 0 email addresses, 0 phone numbers and 0 URLs with a query string, checked by `verify.py`.

## Install

```bash
pip install -r requirements.txt
```

## Use

```python
from global_manufacturers import load, by_country, by_trade, reshoring_shortlist

df = load()                      # 5,000 rows from data/, or from Hugging Face
print(by_country(df).head(10))   # companies per country
print(by_trade(df))              # companies per trade

# CNC machine shops in North America, best matched first
reshoring_shortlist(df, trade="cnc", region="north_america", limit=20)

# Metal and steel suppliers in the EU, leaving out one origin country
reshoring_shortlist(df, trade="steel", region="eu", exclude_countries=("Germany",))
```

```bash
python breakdown.py     # prints and writes by_country.csv and by_trade.csv
python reshoring.py     # two example shortlists
python verify.py        # the checks run before every upload
```

Regions in `global_manufacturers/tariff.py`: `north_america`, `eu`, `europe_non_eu`, `southeast_asia`, `south_asia`, `latin_america`.

## Data

* `data/global_manufacturers_directory_2026.csv` and `.parquet`: 5,000 rows
* `data/summary_by_country.csv`, `data/summary_by_sector.csv`

Columns: `Company`, `Website`, `Domain`, `City`, `Region`, `Country`, `Vertical` (the trade), `Category`, `Other categories`, `Web authority rank`, `Confidence`, `Overture ID`, `Overture release date`, `Source`, `Licence`.

The same files: [Zenodo (DOI 10.5281/zenodo.24825418)](https://zenodo.org/records/24825418), [Hugging Face](https://huggingface.co/datasets/SpecStreamAI/global-manufacturers-directory-2026), [Kaggle](https://www.kaggle.com/datasets/specstream/global-manufacturers-directory-2026).

## Full lists, updated

* Every trade and country, with a source URL on every row: [specstream.ai/data/manufacturers](https://specstream.ai/data/manufacturers)
* [Supply chain and procurement guide](https://specstream.ai/supply-chain-manufacturer-data)
* The newest 100 rows of any list cost $15; whole country lists of up to 5,000 rows cost $15, $29 or $49; the Monthly Pro Pass gives 5,000 rows a month across every list for $49 a month.
* [Search packs](https://specstream.ai/deals#packs) and the [Search API](https://specstream.ai/docs/search-api). New accounts get $2 of credit, no card.

## License

Code: MIT. Data: CC BY 4.0. Company names, websites and places come from Overture Maps under the Community Data License Agreement Permissive 2.0 (https://cdla.dev/permissive-2-0/).

Cite as: SpecStream SAS (2026). Global Manufacturers and Industrial Suppliers Directory Sample (5,000 Verified Companies Across 147 Countries, 2026). Zenodo. https://doi.org/10.5281/zenodo.24825418

Made by [SpecStream](https://specstream.ai), the live web data engine.
