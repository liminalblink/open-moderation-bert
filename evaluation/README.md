# Evaluation Artifacts

Add the immutable evaluation outputs promoted from a Content Moderation Lab run:

- `metrics.json`
- `confusion-matrix.png`
- `roc-curve.png` for binary releases
- threshold-selection rationale
- error-analysis summary

The first released model must include a held-out evaluation set and class-level metrics.

## Candidate: Wiki Toxic DistilBERT Baseline

`wiki-toxic-distilbert-baseline-20260731T213623Z/` contains the report promoted from the training framework: metrics, a confusion matrix, ROC curve, and provenance. It is a one-epoch, bounded GPU smoke-test baseline, not a public model release.