from sklearn.ensemble import RandomForestClassifier
import joblib
from data_generator import generate_dataset

# Generate realistic synthetic dataset
df = generate_dataset(samples=2000)

X = df.drop("label", axis=1)
y = df["label"]

model = RandomForestClassifier(
    n_estimators=200,
    max_depth=12,
    random_state=42
)

model.fit(X, y)

joblib.dump(model, "model.pkl")

print("✅ Model trained with issue-aware realistic data")
