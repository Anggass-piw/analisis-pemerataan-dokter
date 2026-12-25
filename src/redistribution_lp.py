"""LP redistribusi/penambahan dokter untuk mengurangi defisit wilayah (PuLP)."""
from pathlib import Path
import numpy as np
import pulp
from ratio_index import load_data, TARGET_PER_100K
from lorenz_gini import gini_coefficient

ROOT = Path(__file__).resolve().parents[1]


def plan_redistribution(budget_doctors=5000):
    df = load_data()
    need = ((TARGET_PER_100K - df["ratio_per_100k"]).clip(lower=0) / 1e5 * df["population"]).to_numpy()
    prob = pulp.LpProblem("redistribusi_dokter", pulp.LpMinimize)
    add = {i: pulp.LpVariable(f"tambah_{i}", lowBound=0) for i in range(len(df))}
    prob += pulp.lpSum(add[i] for i in add) <= budget_doctors
    # prioritaskan wilayah dengan rasio terendah: bobot = 1 / rasio
    weights = (1.0 / df["ratio_per_100k"].clip(lower=1)).to_numpy()
    prob += pulp.lpSum(-weights[i] * add[i] for i in add)
    for i in range(len(df)):
        prob += add[i] <= float(need[i])
    prob.solve(pulp.PULP_CBC_CMD(msg=False))
    plan = df[["province", "population", "doctors", "ratio_per_100k", "status"]].copy()
    plan["tambahan_dokter"] = [round(pulp.value(add[i]) or 0.0) for i in add]
    plan["dokter_end"] = plan["doctors"] + plan["tambahan_dokter"]
    plan["rasio_end"] = (plan["dokter_end"] / plan["population"] * 1e5).round(2)
    gini_before = gini_coefficient(df["population"], df["doctors"])
    gini_after = gini_coefficient(plan["population"], plan["dokter_end"])
    return {"status": pulp.LpStatus[prob.status], "plan": plan, "budget": budget_doctors,
            "terpakai": int(plan["tambahan_dokter"].sum()), "gini_before": round(gini_before, 3), "gini_after": round(gini_after, 3)}


if __name__ == "__main__":
    res = plan_redistribution()
    print("status:", res["status"], "| dokter dialokasikan:", res["terpakai"], "dari anggaran", res["budget"])
    print("Gini sebelum:", res["gini_before"], "-> sesudah:", res["gini_after"])
    print(res["plan"].sort_values("tambahan_dokter", ascending=False).head(8).to_string(index=False))
