"""Summarize docking scores from a CSV file.

Expected columns: ligand, score. Lower (more negative) scores are
reported first. This is a descriptive summary, not a binding-affinity
measurement or proof of biological activity.
"""
import argparse
import pandas as pd


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, help="Input CSV with ligand and score columns")
    parser.add_argument("--output", required=True, help="Output summary CSV")
    args = parser.parse_args()

    data = pd.read_csv(args.input)
    required = {"ligand", "score"}
    missing = required.difference(data.columns)
    if missing:
        parser.error(f"Missing required columns: {', '.join(sorted(missing))}")

    data["score"] = pd.to_numeric(data["score"], errors="coerce")
    data = data.dropna(subset=["ligand", "score"])
    summary = data.sort_values("score", ascending=True)
    summary.to_csv(args.output, index=False)
    print(f"Wrote {len(summary)} valid rows to {args.output}")


if __name__ == "__main__":
    main()
