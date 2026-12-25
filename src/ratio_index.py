"""Indeks rasio dokter per 100.000 penduduk dan indeks ketimpangan wilayah."""
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
TARGET_PER_100K = 40.0


def load_data(path=ROOT / "data/doctors_population.csv"):
    df = pd.read_csv(path)
    df["ratio_per_100k"] = (df["doctors"] / df["population"] * 1e5).round(2)
    df["deficit_doctors_40"] = ((TARGET_PER_100K - df["ratio_per_100k"]).clip(lower=0) / 1e5 * df["population"]).round(0)
    df["status"] = np.where(df["ratio_per_100k"] < 25, "Krisis", np.where(df["ratio_per_100k"] < TARGET_PER_100K, "Defisit", "Surplus"))
    return df


if __name__ == "__main__":
    df = load_data()
    nat = df["doctors"].sum() / df["population"].sum() * 1e5
    print("rasio nasional (dokter per 100.000):", round(float(nat), 2))
    print(df.sort_values("ratio_per_100k").head(6)[["province", "ratio_per_100k", "status", "deficit_doctors_40"]].to_string(index=False))
