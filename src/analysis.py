from scipy.stats import ttest_ind

def compare_groups(low_tp, high_tp, alpha=0.05):
    _, p_val = ttest_ind(low_tp, high_tp)
    return p_val < alpha
