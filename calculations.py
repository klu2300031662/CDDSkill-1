def normalize_capacity(np, n_max=50):
    return 1 - (np / n_max)


def normalize_delay(d, d_max=300):
    return d / d_max


def decision_score(P, C, Dt, S, T):
    return (
        0.35 * P +
        0.25 * C +
        0.20 * (1 - Dt) +
        0.15 * S +
        0.05 * T
    )
