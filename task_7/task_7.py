from __future__ import annotations

import random
from pathlib import Path
from typing import Dict, Tuple

from utils.visuals import save_bar_chart, save_csv


def roll_dice(rng: random.Random) -> int:
    return rng.randint(1, 6) + rng.randint(1, 6)


def simulate_rolls(trials: int, rng: random.Random | None = None) -> Tuple[Dict[int, int], Dict[int, float]]:
    rng = rng or random.Random()
    counts: Dict[int, int] = {total: 0 for total in range(2, 13)}
    for _ in range(trials):
        counts[roll_dice(rng)] += 1
    probabilities = {total: count / trials for total, count in counts.items()}
    return counts, probabilities


def analytic_probabilities() -> Dict[int, float]:
    combinations = {
        2: 1,
        3: 2,
        4: 3,
        5: 4,
        6: 5,
        7: 6,
        8: 5,
        9: 4,
        10: 3,
        11: 2,
        12: 1,
    }
    total_outcomes = 36
    return {total: count / total_outcomes for total, count in combinations.items()}


def format_table(probabilities: Dict[int, float]) -> str:
    lines = ["Sum | Probability", "---------------"]
    for total in range(2, 13):
        percent = probabilities[total] * 100
        lines.append(f"{total:>3} | {percent:6.2f}%")
    return "\n".join(lines)


def save_plots(probabilities: Dict[int, float], analytic: Dict[int, float], png_path: Path) -> Path:
    return save_bar_chart(probabilities, analytic, png_path)

if __name__ == "__main__":
    trials = 10000
    counts, probabilities = simulate_rolls(trials)
    analytic = analytic_probabilities()
    print(f"Simulated {trials} dice rolls.")
    print("Monte Carlo probabilities:")
    print(format_table(probabilities))
    print("\nAnalytic probabilities:")
    print(format_table(analytic))
    output_dir = Path(__file__).parent / "output"
    png_path = output_dir / "probabilities.png"
    csv_path = output_dir / "probabilities.csv"
    png_result = save_plots(probabilities, analytic, png_path)
    save_csv(probabilities, analytic, csv_path)
    print(f"Saved PNG: {png_result.resolve()}")
    print(f"Saved CSV: {csv_path.resolve()}")
