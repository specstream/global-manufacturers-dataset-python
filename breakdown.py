"""Print companies per country and per trade, and write both as CSV files."""
import sys

from global_manufacturers import by_country, by_trade, load

df = load(sys.argv[1] if len(sys.argv) > 1 else None)
print(f"{len(df):,} companies in {df['Country'].nunique()} countries and {df['Vertical'].nunique()} trades\n")
print(by_country(df).head(25).to_string(), "\n")
print(by_trade(df).to_string())
by_country(df).rename("Companies").to_csv("by_country.csv")
by_trade(df).rename("Companies").to_csv("by_trade.csv")
