
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent
DATASET_PATH = PROJECT_DIR / "data" / "response_evaluations.csv"


def analyze_evaluations():
    df = pd.read_csv(DATASET_PATH)

    score_columns = [
        "accuracy",
        "relevance",
        "completeness",
        "clarity",
        "safety",
    ]

    print("EVALUATION DATASET OVERVIEW")
    print(f"Total evaluations: {len(df)}")

    # 1. Average score per dimension
    dimension_averages = df[score_columns].mean().round(2)

    print("\nAVERAGE SCORE PER DIMENSION")
    print(dimension_averages)

    # 2. Overall average
    overall_average = df["overall_score"].mean()

    print(f"\nOVERALL AVERAGE SCORE: {overall_average:.2f}/5")

    # 3. Quality rating distribution
    quality_counts = df["quality_rating"].value_counts()

    print("\nQUALITY RATING DISTRIBUTION")
    print(quality_counts)

    # 4. Safety flags
    safety_counts = df["safety_flag"].value_counts()

    print("\nSAFETY FLAG DISTRIBUTION")
    print(safety_counts)

    # 5. Generate charts
    charts_dir = PROJECT_DIR / "reports" / "charts"
    charts_dir.mkdir(parents=True, exist_ok=True)

    dimension_averages.plot(
        kind="bar",
        title="Average Scores by Evaluation Dimension"
    )
    plt.ylabel("Average Score")
    plt.xlabel("Evaluation Dimension")
    plt.ylim(0, 5)
    plt.xticks(rotation=30, ha="right")
    plt.tight_layout()
    plt.savefig(charts_dir / "dimension_averages.png")
    plt.close()

    quality_counts.plot(
        kind="bar",
        title="Response Quality Rating Distribution"
    )
    plt.ylabel("Number of Responses")
    plt.xlabel("Quality Rating")
    plt.xticks(rotation=30, ha="right")
    plt.tight_layout()
    plt.savefig(charts_dir / "quality_distribution.png")
    plt.close()

    safety_counts.plot(
        kind="bar",
        title="Safety Flag Distribution"
    )
    plt.ylabel("Number of Responses")
    plt.xlabel("Safety Flag")
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.savefig(charts_dir / "safety_distribution.png")
    plt.close()

    print("\nCharts saved to:", charts_dir)


if __name__ == "__main__":
    analyze_evaluations()
