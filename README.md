# Open Moderation BERT

This repository is the release surface for an open text-classification moderation model. It will publish model cards, dataset and base-model attribution, reproducible evaluation summaries, checksums, and only those model weights whose upstream licenses allow redistribution.

There are no released weights yet. The repository contains one non-distributable CUDA baseline evaluation in `evaluation/wiki-toxic-distilbert-baseline-20260731T213623Z/`. Its documentation is useful for tracking progress, but the candidate does not meet the release bar.

## Relationship to Training

Training happens in the companion [Content Moderation Lab](https://github.com/liminalblink/content-moderation-lab). A candidate run may be promoted here only after its complete provenance, evaluation artifacts, safety review, and license compatibility are recorded.

## License Boundary

The repository code and original release metadata are MIT licensed. A model artifact may have additional constraints from its base model and training datasets. Do not treat an MIT repository license as permission to redistribute arbitrary derived weights.

## Release Checklist

1. Complete `model-card.md`, `dataset-card.md`, and `evaluation/metrics.json`.
2. Record base model revision, license, and attribution.
3. Record every training/evaluation dataset license and source.
4. Include an `artifacts/manifest.yaml` with SHA-256 checksums and a distribution decision.
5. Run `uv run validate-model-release` before tagging a release.

## Intended Use and Limits

This model family is intended to assist with content-review workflows, not to make unreviewed high-impact decisions. It may produce false positives and false negatives, reflect data biases, and perform differently across languages, dialects, and contexts. Human review, appeals, and domain-specific evaluation remain necessary.