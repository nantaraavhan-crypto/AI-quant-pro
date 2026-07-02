from core.research_engine.dataset import build_ml_dataset
from core.research_engine.trainer import train_research_model


symbols = [
    "RELIANCE.NS",
    "TCS.NS",
    "INFY.NS",
    "HDFCBANK.NS",
    "ICICIBANK.NS",
    "SBIN.NS",
    "AXISBANK.NS",
    "LT.NS",
    "ITC.NS",
    "BAJFINANCE.NS",
    "BEL.NS",
    "TITAN.NS",
    "MARUTI.NS",
    "NTPC.NS",
    "POWERGRID.NS"
]

print("\nBuilding ML dataset...")

df = build_ml_dataset(
    symbols,
    horizon=5,
    target_return=0.02
)

print(f"\nTotal dataset rows: {len(df)}")

if df.empty:
    raise SystemExit("Dataset is empty. Cannot train model.")

print("\nTraining research model...")

metrics, importance, model_path, report_path, importance_path = train_research_model(df)

print("\n========== RESEARCH ENGINE RESULT ==========")

for key, value in metrics.items():
    print(f"{key}: {value}")

print("\n========== TOP 20 FEATURE IMPORTANCE ==========")
print(importance.head(20))

print("\nSaved files:")
print(model_path)
print(report_path)
print(importance_path)
