# /// script
# requires-python = ">=3.12"
# dependencies = ["matplotlib"]
# ///
"""Plot the human ratings and the token and time cost of each setup into scores.png."""

import json
from pathlib import Path

import matplotlib.pyplot as plt

HERE = Path(__file__).parent
# Task_N folder that holds the answers of each setup.
SETUP_TASK = {"basic": 1, "rude": 2, "agents_md": 3, "grep": 4}
QUESTIONS = ["q1", "q2", "q3", "q4"]


def main() -> None:
    ratings = json.loads((HERE / "ratings.json").read_text())["ratings"]
    totals = {
        setup: json.loads((HERE.parent / f"Task_{task}" / "results.json").read_text())[
            "totals"
        ]
        for setup, task in SETUP_TASK.items()
    }

    fig, (scores_ax, cost_ax) = plt.subplots(1, 2, figsize=(12, 4.5))

    width = 0.2
    for i, setup in enumerate(SETUP_TASK):
        xs = [q + (i - 1.5) * width for q in range(len(QUESTIONS))]
        scores = [ratings[setup][q]["score"] for q in QUESTIONS]
        scores_ax.bar(xs, scores, width, label=setup)
    scores_ax.set_xticks(range(len(QUESTIONS)), QUESTIONS)
    scores_ax.set_ylim(0, 12)
    scores_ax.set_yticks(range(0, 11, 2))
    scores_ax.set_ylabel("hodnotenie (0-10)")
    scores_ax.set_title("Hodnotenie odpovedi")
    scores_ax.legend(loc="upper center", ncols=4)

    setups = list(SETUP_TASK)
    tokens = [totals[s]["tokens"]["total"] / 1e6 for s in setups]
    times = [totals[s]["inference_time_s"] for s in setups]
    cost_ax.bar(setups, tokens, color="tab:gray")
    cost_ax.set_ylabel("tokeny spolu (mil.)")
    cost_ax.set_title("Cena za 4 otazky")
    time_ax = cost_ax.twinx()
    time_ax.plot(setups, times, "o-", color="tab:red")
    time_ax.set_ylabel("cas inferencie (s)", color="tab:red")
    time_ax.set_ylim(0, max(times) * 1.15)

    fig.tight_layout()
    fig.savefig(HERE / "scores.png", dpi=150)


if __name__ == "__main__":
    main()
