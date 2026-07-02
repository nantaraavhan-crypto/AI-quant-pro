from core.data.historical_data import get_historical_data
from core.features.v2.feature_engine import build_features

print("=" * 60)
print("AI QUANT FEATURE ENGINE TEST")
print("=" * 60)

# Download data
df = get_historical_data("RELIANCE.NS")

print(f"\nDownloaded {len(df)} rows.")

# Build all features
df = build_features(df)

print(f"\nFeature Engine created {len(df.columns)} columns.\n")

print("=" * 60)
print("FEATURE LIST")
print("=" * 60)

for col in df.columns:
    print(col)

print("\n" + "=" * 60)
print("LAST 5 ROWS")
print("=" * 60)

print(df.tail())

print("\n" + "=" * 60)
print("FEATURE SUMMARY")
print("=" * 60)

print(df.describe())