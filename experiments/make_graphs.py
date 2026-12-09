import csv
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

def read_csv(path):
    rows = []
    with open(path) as f:
        for r in csv.DictReader(f):
            rows.append(r)
    return rows

def save_bar(lbls, vals, ylab, ttl, path, line_at=None):
    plt.figure(figsize=(7, 4))
    plt.bar(lbls, vals)
    if line_at is not None:
        plt.axhline(line_at, linestyle="--")
    plt.ylabel(ylab)
    plt.title(ttl)
    plt.xticks(rotation=15)
    plt.tight_layout()
    plt.savefig(path, dpi=200)
    plt.close()

def plot_matches():
    rows = read_csv("results/results.csv")
    lbls = []
    wins = []
    secs = []
    for r in rows:
        lbls.append(r["agent_a"] + " vs " + r["agent_b"])
        wins.append(float(r["a_win_percent"]))
        secs.append(float(r["seconds"]))
    save_bar(lbls, wins, "Win rate of first agent (%)", "Win rates", "results/win_rates.png", 50)
    save_bar(lbls, secs, "Total time (seconds)", "Execution time", "results/time.png")

def plot_depth():
    rows = read_csv("results/depth_study.csv")
    lbls = []
    wins = []
    nodes = []

    for r in rows:
        lbls.append("depth " + r["depth"])
        wins.append(float(r["a_win_percent"]))
        nodes.append(float(r["nodes_expanded"]) / float(r["games"]))
    save_bar(lbls, wins, "Expectimax win rate vs Greedy (%)", "Effect of depth on win rate", "results/depth_win_rate.png", 50)
    save_bar(lbls, nodes, "Nodes expanded per game", "Effect of depth on nodes", "results/depth_nodes.png")

def run():
    if os.path.exists("results/results.csv"):
        plot_matches()
        print("match graphs saved in results")
    if os.path.exists("results/depth_study.csv"):
        plot_depth()
        print("depth graphs saved in results")
if __name__ == "__main__":
    run()