# Synthetic Hi-C Capture + Multiomics in AML — Teaching Repository

This tiny repository is a self-contained teaching example for joining capture Hi-C-style interaction data with gene expression, promoter methylation, and sample metadata in an acute myeloid leukemia (AML) setting. It is intended for practicing table inspection, keys, and basic multiomics integration—not for biological inference.

> **Synthetic data only.** Every sample ID, gene ID, coordinate, measurement, and interaction count in this repository is fabricated for demonstration. The data do not describe real people, patient samples, or validated genomic regions. Coordinates and gene labels are placeholders and must not be interpreted as real genomic annotations.

## Repository layout

- `data/sample_metadata.csv` — eight fabricated sample records.
- `data/capture_baits.tsv` — six dummy capture baits and their placeholder target genes.
- `data/capture_interactions.tsv` — simulated per-sample bait-to-target contact counts.
- `data/gene_expression.tsv` — simulated expression values for each sample and target gene.
- `data/promoter_methylation.tsv` — simulated promoter methylation beta values.
- `config/dummy_capture_panel.yaml` — example panel configuration.
- `scripts/analyze_multiomics.py` — loads the tables, joins them, and writes an integrated output.
- `docs/tutorial.md` — brief walkthrough of the data model and run steps.

## Quick start

Requirements: Python 3 and pandas (`python -m pip install pandas`). From the repository root, run:

```bash
python scripts/analyze_multiomics.py
```

The script writes `results/combined_multiomics.tsv` and prints a small summary. This analysis is deliberately descriptive and does not test a medical or scientific hypothesis.

## Suggested exercises

1. Check that each table's join keys are unique where expected.
2. Compare contact counts, expression, and methylation for a selected fake sample.
3. Add plots or a quality-control report, while preserving the synthetic-data disclaimer.

See `docs/tutorial.md` for more detail.
