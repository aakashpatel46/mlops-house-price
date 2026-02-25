import pandas as pd
import numpy as np
from pathlib import Path

np.random.seed(42)

n = 2000
zip_codes = np.random.choice([44101, 44102, 44103, 44104], size=n)
area = np.random.normal(1500, 400, size=n).clip(400, 4500).round()
bedrooms = np.random.choice([1, 2, 3, 4, 5], size=n, p=[0.1, 0.25, 0.35, 0.2, 0.1])
location_score = np.random.choice([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], size=n)

base = 50000 + area * 120 + bedrooms * 15000 + location_score * 8000
zip_effect = {44101: 30000, 44102: 15000, 44103: 0, 44104: -10000}
noise = np.random.normal(0, 30000, size=n)
price = (base + np.vectorize(zip_effect.get)(zip_codes) + noise).clip(30000).round()

df = pd.DataFrame({
    "zip_code": zip_codes,
    "area_sqft": area.astype(int),
    "bedrooms": bedrooms.astype(int),
    "location_score": location_score.astype(int),
    "price": price.astype(int)
})

Path("data/raw").mkdir(parents=True, exist_ok=True)
df.to_csv("data/raw/houses.csv", index=False)
print("Saved: data/raw/houses.csv", df.shape)