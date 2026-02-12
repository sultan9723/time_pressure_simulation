import numpy as np

def generate_participant_accuracy(alpha, beta, n_participants):
    return np.random.beta(alpha, beta, size=n_participants)

def simulate_tasks(p_i, n_tasks):
    return np.random.binomial(1, p_i, size=n_tasks)

def participant_decision_quality(p_i, n_tasks):
    outcomes = simulate_tasks(p_i, n_tasks)
    return outcomes.mean()
