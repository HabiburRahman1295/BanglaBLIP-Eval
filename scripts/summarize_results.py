"""Print a compact summary of BanglaBLIP-Eval result files."""

from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "results"

def print_table(title: str, filename: str, max_rows: int = 20) -> None:
    path = RESULTS / filename
    if not path.exists():
        print(f"\n[{title}] Missing: {path}")
        return
    df = pd.read_csv(path)
    print(f"\n=== {title} ===")
    print(df.head(max_rows).to_string(index=False))

def main() -> None:
    print_table("Main Result Summary", "overall_primary_results.csv")
    print_table("Question-Type-Wise Accuracy", "question_type_results.csv")
    print_table("Translation Effect Summary", "translation_effect_summary.csv")
    print_table("Failure Diagnosis", "failure_diagnosis.csv")
    print_table("Ablation Results", "ablation_results.csv")

if __name__ == "__main__":
    main()
