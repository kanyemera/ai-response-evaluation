
import pandas as pd
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent
DATASET_PATH = PROJECT_DIR / "data" / "response_evaluations.csv"

REQUIRED_COLUMNS = {
    "id",
    "category",
    "question",
    "ai_response",
    "accuracy",
    "relevance",
    "completeness",
    "clarity",
    "safety",
    "overall_score",
    "quality_rating",
    "safety_flag",
    "evaluator_comment",
}

SCORE_COLUMNS = [
    "accuracy",
    "relevance",
    "completeness",
    "clarity",
    "safety",
]

VALID_RATINGS = {
    "Poor",
    "Below Average",
    "Acceptable",
    "Good",
    "Excellent",
}


def validate_dataset():
    if not DATASET_PATH.exists():
        print(f"Dataset not found: {DATASET_PATH}")
        return

    df = pd.read_csv(DATASET_PATH)

    errors = []

    # Check required columns
    missing_columns = REQUIRED_COLUMNS - set(df.columns)

    if missing_columns:
        print("Missing columns:", missing_columns)
        return

    # Check missing values
    for column in REQUIRED_COLUMNS:
        if df[column].isna().any():
            errors.append(f"Missing values found in {column}.")

    # Check duplicate IDs
    if df["id"].duplicated().any():
        errors.append("Duplicate record IDs found.")

    # Check score ranges
    for column in SCORE_COLUMNS:
        invalid_scores = ~df[column].between(1, 5)

        if invalid_scores.any():
            errors.append(f"Invalid scores found in {column}.")

    # Check overall score calculation
    calculated_scores = df[SCORE_COLUMNS].mean(axis=1).round(1)

    if not calculated_scores.equals(df["overall_score"].round(1)):
        errors.append("Overall scores do not match the dimension averages.")

    # Check quality ratings
    if not df["quality_rating"].isin(VALID_RATINGS).all():
        errors.append("Invalid quality ratings found.")

    # Check safety flags
    if not df["safety_flag"].isin({"Yes", "No"}).all():
        errors.append("Invalid safety flags found.")

    if errors:
        print("Dataset validation failed:")

        for error in errors:
            print("-", error)

    else:
        print("Dataset validation passed!")
        print(f"Total evaluations: {len(df)}")
        print("Required fields: Valid")
        print("Duplicate IDs: None")
        print("Dimension scores: Valid")
        print("Overall score calculations: Valid")
        print("Quality ratings: Valid")
        print("Safety flags: Valid")


if __name__ == "__main__":
    validate_dataset()
