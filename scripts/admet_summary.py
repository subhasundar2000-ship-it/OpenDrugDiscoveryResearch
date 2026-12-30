"""Validate and summarize numeric ADMET columns from a CSV file.

The input should contain a 'compound' column and one or more numeric
prediction columns. Values retain the units and meaning supplied by the
source tool; this script does not classify compounds as safe or effective.
"""
import argparse
import pandas as pd


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, help="Input ADMET CSV")
    parser.add_argument("--output", required=True, help="Output descriptive-statistics CSV")
    args = parser.parse_args()

    data = pd.read_csv(args.input)
    if "compound" not in data.columns:
        parser.error("Input must contain a 'compound' column")

    numeric = data.drop(columns=["compound"]).apply(pd.to_numeric, errors="coerce")
    if numeric.shape[1] == 0 or numeric.notna().sum().sum() == 0:
        parser.error("No numeric ADMET prediction columns found")

    stats = numeric.describe().transpose()
    stats.index.name = "endpoint"
    stats.to_csv(args.output)
    print(f"Wrote descriptive statistics for {len(stats)} endpoints to {args.output}")


if __name__ == "__main__":
    main()
