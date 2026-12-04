"""Example: CNC machine shops in North America, and metal fabricators in Southeast Asia."""
from global_manufacturers import load, reshoring_shortlist

df = load()
cols = ["Company", "Domain", "City", "Country", "Category"]
print(reshoring_shortlist(df, trade="cnc", region="north_america", limit=15)[cols].to_string(index=False))
print()
print(reshoring_shortlist(df, trade="metal fabrication", region="southeast_asia", limit=15)[cols].to_string(index=False))
