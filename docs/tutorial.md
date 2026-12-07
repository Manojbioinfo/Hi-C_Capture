# Mini tutorial: linking capture and multiomics tables

## What is represented here?

This exercise uses fictional AML-labelled samples (`AML_SYN_001`–`AML_SYN_008`). Six placeholder genes each have a dummy capture bait. Per-sample tables contain simulated capture contact counts, expression values, and promoter methylation beta values. The target gene IDs provide the teaching join path. No genome browser, reference genome, or real patient information is involved.

## Table keys

- Sample metadata: `sample_id` (one row per sample).
- Baits: `bait_id`, with `target_gene_id` linking to the molecular tables.
- Interactions: `sample_id` + `bait_id` + `target_gene_id`.
- Expression and methylation: `sample_id` + `gene_id`.

## Run and inspect

From the repository root, run `python scripts/analyze_multiomics.py`. The script first joins expression to methylation on sample and gene, then joins capture interactions via `target_gene_id`, and finally annotates each record with sample metadata and bait coordinates. The result is written to `results/combined_multiomics.tsv`.

The output has one row per sample/gene/bait combination and is intended to demonstrate mechanics only. Contact counts are simulated counts; expression is in arbitrary units; methylation is a fabricated beta-like value from 0 to 1. None of these values represent real AML biology.

## Discussion prompts

- Which columns would need harmonization when combining real assays?
- What checks would you add for missing keys, duplicate rows, and assay-specific quality?
- Why would these synthetic values be inappropriate for drawing biological or clinical conclusions?
