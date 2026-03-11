import csv
from calculations import normalize_capacity, normalize_delay, decision_score
from algorithms import adaptive_threshold

delay_history = []

print("\n--- LIVE DECISION OUTPUT ---\n")

with open("dataset.csv", "r") as file:
    reader = csv.DictReader(file)

    with open("results.csv", "w", newline="") as out:
        writer = csv.writer(out)
        writer.writerow([
            "priority",
            "passengers",
            "delay",
            "soc",
            "decision_score",
            "adaptive_threshold",
            "decision"
        ])

    for row in reader:
        P = int(row["priority"])
        np = int(row["passengers"])
        d = int(row["delay"])
        SOC = float(row["soc"])
        T = float(row["traffic"])

        C = normalize_capacity(np)
        Dt = normalize_delay(d)

        D = decision_score(P, C, Dt, SOC, T)
        delta = adaptive_threshold(delay_history)

        if P == 3 or D >= delta:
            decision = "ACCEPTED"
        else:
            decision = "REJECTED"

        delay_history.append(Dt)

        print(
            f"Priority={P} | Delay={d}s | "
            f"Score={round(D,3)} | "
            f"Threshold={round(delta,3)} | "
            f"Decision={decision}"
        )

        with open("results.csv", "a", newline="") as out:
            writer = csv.writer(out)
            writer.writerow([
                P, np, d, SOC,
                round(D, 3),
                round(delta, 3),
                decision
            ])
