from __future__ import annotations

from pathlib import Path
from typing import Dict, Iterable

import matplotlib.pyplot as plt
import networkx as nx


def ensure_parent(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)


def render_graph_png(adj: Dict[str, Dict[str, float]], path: Path, title: str = "Graph") -> Path:
    g = nx.Graph()
    for source, targets in adj.items():
        for target, weight in targets.items():
            if g.has_edge(target, source):
                continue
            g.add_edge(source, target, weight=weight)

    pos = nx.spring_layout(g, seed=42)
    degrees = dict(g.degree())
    sizes = [300 + 120 * degrees[node] for node in g.nodes]
    colors = [degrees[node] for node in g.nodes]

    ensure_parent(path)
    plt.figure(figsize=(8, 6))
    nx.draw_networkx(
        g,
        pos=pos,
        with_labels=False,
        node_size=sizes,
        node_color=colors,
        cmap=plt.cm.Blues,
        edge_color="#555",
        linewidths=1.2,
    )
    edge_labels = nx.get_edge_attributes(g, "weight")
    nx.draw_networkx_edge_labels(g, pos=pos, edge_labels=edge_labels, font_size=7, font_color="#222")
    label_pos = {node: (coords[0], coords[1] + 0.08) for node, coords in pos.items()}
    nx.draw_networkx_labels(
        g,
        pos=label_pos,
        font_size=8,
        font_color="#000",
        bbox=dict(facecolor="white", edgecolor="none", alpha=0.6, pad=0.2),
    )
    plt.title(title, fontsize=11)
    plt.tight_layout()
    plt.savefig(path, dpi=200)
    plt.close()
    return path


def save_bar_chart(probabilities: Dict[int, float], analytic: Dict[int, float], png_path: Path) -> Path:
    totals = list(range(2, 13))
    x = range(len(totals))
    width = 0.4
    monte_vals = [probabilities[t] for t in totals]
    analytic_vals = [analytic[t] for t in totals]
    ensure_parent(png_path)
    plt.figure(figsize=(8, 4))
    plt.bar([i - width / 2 for i in x], monte_vals, width=width, label="Monte Carlo", color="#4C72B0")
    plt.bar([i + width / 2 for i in x], analytic_vals, width=width, label="Analytic", color="#55A868", alpha=0.8)
    plt.xticks(x, totals)
    plt.ylabel("Probability")
    plt.ylim(0, 0.2)
    plt.title("Dice sum probabilities")
    plt.legend()
    plt.tight_layout()
    plt.savefig(png_path, dpi=200)
    plt.close()
    return png_path


def save_csv(probabilities: Dict[int, float], analytic: Dict[int, float], path: Path) -> Path:
    ensure_parent(path)
    lines = ["sum,monte_carlo,analytic"]
    for total in range(2, 13):
        lines.append(f"{total},{probabilities[total]:.6f},{analytic[total]:.6f}")
    path.write_text("\n".join(lines), encoding="utf-8")
    return path
