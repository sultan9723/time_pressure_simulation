from src.data_generation import generate_participant_accuracy, participant_decision_quality

def simulate_group(n_participants, alpha, beta, n_tasks):
    accuracies = generate_participant_accuracy(alpha, beta, n_participants)
    qualities = [
        participant_decision_quality(p, n_tasks) 
        for p in accuracies
    ]
    return qualities
