from src.simulation import simulate_group
from src.analysis import compare_groups

def estimate_power(
    n_participants,
    params_low,
    params_high,
    n_tasks,
    simulations,
    alpha
):
    rejections = 0

    for _ in range(simulations):
        low = simulate_group(
            n_participants // 2,
            params_low["alpha"],
            params_low["beta"],
            n_tasks
        )
        high = simulate_group(
            n_participants // 2,
            params_high["alpha"],
            params_high["beta"],
            n_tasks
        )

        if compare_groups(low, high, alpha):
            rejections += 1

    return rejections / simulations
