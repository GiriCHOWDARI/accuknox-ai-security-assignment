import requests
import matplotlib

matplotlib.use("Agg")  # no display on this machine, render straight to a file
import matplotlib.pyplot as plt

API_URL = "http://127.0.0.1:5050/api/scores"
CHART_PATH = "average_scores_chart.png"


def fetch_scores(api_url: str) -> list[dict]:
    response = requests.get(api_url, timeout=5)
    response.raise_for_status()
    return response.json()


def calculate_average(scores: list[dict]) -> float:
    values = [s["score"] for s in scores]
    return sum(values) / len(values)


def plot_bar_chart(scores: list[dict], average: float, out_path: str) -> None:
    names = [s["student"] for s in scores]
    values = [s["score"] for s in scores]

    fig, ax = plt.subplots(figsize=(9, 5))
    bars = ax.bar(names, values, color="#4C72B0")

    # dashed line showing the class average so you can tell at a glance
    # who's above/below it
    ax.axhline(average, color="#C44E52", linestyle="--", linewidth=1.5,
               label=f"Average = {average:.1f}")

    # number on top of each bar
    for bar, value in zip(bars, values):
        ax.text(bar.get_x() + bar.get_width() / 2, value + 1, str(value),
                 ha="center", va="bottom", fontsize=9)

    ax.set_ylim(0, 100)
    ax.set_ylabel("Score (out of 100)")
    ax.set_title("Student Test Scores")
    ax.legend()
    fig.tight_layout()
    fig.savefig(out_path, dpi=150)
    print(f"Chart saved to {out_path}")


def main():
    scores = fetch_scores(API_URL)
    print(f"Fetched {len(scores)} student records from the API.")

    average = calculate_average(scores)
    print(f"Average score: {average:.2f}")

    plot_bar_chart(scores, average, CHART_PATH)


if __name__ == "__main__":
    main()
