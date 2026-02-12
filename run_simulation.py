import yaml
import csv
from src.power import estimate_power

with open("config/parameters.yaml") as f:
    params = yaml.safe_load(f)

results = []

for N in params["sample_sizes"]:
    power = estimate_power(
        N,
        params["groups"]["low_time_pressure"],
        params["groups"]["high_time_pressure"],
        params["n_tasks"],
        params["simulations"],
        params["alpha"]
    )
    print(f"N={N}, Estimated Power={power:.3f}")
    results.append([N, power])


with open("results/power_table.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["Total N", "Estimated Power"])
    writer.writerows(results)
