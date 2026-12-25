"""Kurva Lorenz dan koefisien Gini untuk distribusi dokter."""
import numpy as np


def lorenz_curve(population, doctors):
    pop = np.asarray(population, dtype=float); doc = np.asarray(doctors, dtype=float)
    ratio = doc / pop
    order = np.argsort(ratio)
    pop_s, doc_s = pop[order], doc[order]
    cum_pop = np.concatenate([[0], np.cumsum(pop_s) / pop_s.sum()])
    cum_doc = np.concatenate([[0], np.cumsum(doc_s) / doc_s.sum()])
    return cum_pop, cum_doc


def gini_coefficient(population, doctors):
    x, y = lorenz_curve(population, doctors)
    area_under = float(np.trapezoid(y, x))
    return float(1 - 2 * area_under)


if __name__ == "__main__":
    from ratio_index import load_data
    df = load_data()
    print("Gini distribusi dokter (tertimbang populasi):", round(gini_coefficient(df["population"], df["doctors"]), 3))
