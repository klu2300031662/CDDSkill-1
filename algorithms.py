import statistics

def adaptive_threshold(delay_history):
    if len(delay_history) < 3:
        return 0.55

    mu = statistics.mean(delay_history)
    sigma = statistics.stdev(delay_history)

    delta = 0.55 + 0.3 * (mu + sigma)
    return max(0.4, min(delta, 0.75))
