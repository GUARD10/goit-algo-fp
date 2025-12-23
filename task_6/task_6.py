from __future__ import annotations

from typing import Dict, List, Tuple

items = {
    "pizza": {"cost": 50, "calories": 300},
    "hamburger": {"cost": 40, "calories": 250},
    "hot-dog": {"cost": 30, "calories": 200},
    "pepsi": {"cost": 10, "calories": 100},
    "cola": {"cost": 15, "calories": 220},
    "potato": {"cost": 25, "calories": 350},
}


def greedy_algorithm(menu: Dict[str, Dict[str, int]], budget: int) -> List[str]:
    sorted_items = sorted(
        menu.items(), key=lambda item: item[1]["calories"] / item[1]["cost"], reverse=True
    )
    remaining = budget
    chosen: List[str] = []
    for name, data in sorted_items:
        cost = data["cost"]
        if cost <= remaining:
            chosen.append(name)
            remaining -= cost
    return chosen


def dynamic_programming(menu: Dict[str, Dict[str, int]], budget: int) -> List[str]:
    names = list(menu.keys())
    n = len(names)
    dp: List[List[int]] = [[0] * (budget + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        name = names[i - 1]
        cost = menu[name]["cost"]
        calories = menu[name]["calories"]
        for b in range(budget + 1):
            dp[i][b] = dp[i - 1][b]
            if cost <= b:
                candidate = dp[i - 1][b - cost] + calories
                if candidate > dp[i][b]:
                    dp[i][b] = candidate

    chosen: List[str] = []
    b = budget
    for i in range(n, 0, -1):
        if dp[i][b] != dp[i - 1][b]:
            name = names[i - 1]
            chosen.append(name)
            b -= menu[name]["cost"]
    chosen.reverse()
    return chosen


if __name__ == "__main__":
    budget = 80
    print("Menu:", items)
    greedy_choice = greedy_algorithm(items, budget)
    dp_choice = dynamic_programming(items, budget)
    print(f"Greedy choice for budget {budget}:", greedy_choice)
    print(f"Dynamic programming choice for budget {budget}:", dp_choice)
