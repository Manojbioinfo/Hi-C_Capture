#!/usr/bin/env python3
"""Teaching demo: join fabricated capture, expression, methylation, and metadata."""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
OUT = ROOT / "results"


def main():
    metadata = pd.read_csv(DATA / "sample_metadata.csv")
    baits = pd.read_csv(DATA / "capture_baits.tsv", sep="\t")
    contacts = pd.read_csv(DATA / "capture_interactions.tsv", sep="\t")
    expression = pd.read_csv(DATA / "gene_expression.tsv", sep="\t")
    methylation = pd.read_csv(DATA / "promoter_methylation.tsv", sep="\t")

    molecular = expression.merge(
        methylation, on=["sample_id", "gene_id"], how="inner", validate="one_to_one"
    )
    integrated = contacts.merge(
        molecular, left_on=["sample_id", "target_gene_id"],
        right_on=["sample_id", "gene_id"], how="left", validate="one_to_one"
    ).merge(metadata, on="sample_id", how="left", validate="many_to_one")
    integrated = integrated.merge(
        baits[["bait_id", "chromosome", "start", "end"]],
        on="bait_id", how="left", validate="many_to_one", suffixes=("", "_bait")
    )

    OUT.mkdir(exist_ok=True)
    dest = OUT / "combined_multiomics.tsv"
    integrated.to_csv(dest, sep="\t", index=False)
    print(f"Wrote {len(integrated)} synthetic joined rows to {dest.relative_to(ROOT)}")
    print("Rows by demo group:")
    print(integrated.groupby("demo_group").size().to_string())
    print("Reminder: all input data are fabricated and not suitable for biological inference.")


if __name__ == "__main__":
    main()
