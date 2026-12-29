"""Two independent business cases from the recovered analytics report."""
import json
from random import Random
from statistics import mean, stdev
from math import sqrt

# Monthly items. Each block starts a new series after the gap in the report.
BLOCKS = {
    "2022-01": [7116, 6832, 7871, 7436, 7864, 7612, 7698, 8210, 8130, 8135],
    "2024-12": [10198, 10219, 9366, 9798, 9673, 9866, 9817, 10459, 9700, 10236],
}
DEMAND = (5000, 9000, 13000, 16000)
WEIGHTS = (1, 4, 3, 2)
QUANTITIES = (7800, 9000, 12000)


def predict(history):
    if len(history) < 6:
        raise ValueError("Six observations required")
    level = history[0]
    for actual in history[1:]:
        level = .6 * actual + .4 * level
    return {"naive": history[-1], "ma6": mean(history[-6:]), "es": level}


def errors(series):
    records = []
    for values in series.values():
        for t in range(6, len(values)):
            if values[t] <= 0:
                raise ValueError("Percentage errors require positive observations")
            records.append({k: abs(v/values[t]-1)*100
                            for k, v in predict(values[:t]).items()})
    if not records:
        raise ValueError("Need at least one block with seven observations")
    return {k: round(mean(row[k] for row in records), 3) for k in records[0]}


def profit(q, demand):
    if q < 0 or demand < 0:
        raise ValueError("Negative units")
    sold = min(q, demand)
    return 100*sold + 30*(q-sold) - 80*q - 100000


def expected(q):
    return sum(w*profit(q, d) for d, w in zip(DEMAND, WEIGHTS))/sum(WEIGHTS)


def compare(draws=50000, seed=42):
    sample = Random(seed).choices(DEMAND, weights=WEIGHTS, k=draws)
    output = {}
    for q in QUANTITIES:
        values = [profit(q, d) for d in sample]
        output[str(q)] = dict(expected_gbp=expected(q),
                              loss_probability=sum(w for d, w in zip(DEMAND, WEIGHTS)
                                                   if profit(q, d) < 0)/sum(WEIGHTS),
                              simulated_gbp=round(mean(values), 2),
                              standard_error_gbp=round(stdev(values)/sqrt(draws), 2))
    return output


if __name__ == "__main__":
    print(json.dumps(dict(mape_pct=errors(BLOCKS), production=compare()), indent=2))
