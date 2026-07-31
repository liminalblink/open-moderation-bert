# Model Card: Pending First Release

## Model Details

- **Name:** Pending
- **Version:** Pending
- **Architecture:** Pending BERT-style sequence classifier
- **Base model and revision:** Pending
- **License for released weights:** Pending compatibility review

## Intended Use

Assist human content-review workflows by scoring text for the label definitions documented in the release. This model is not a replacement for policy, human review, appeals, or context-sensitive decision making.

## Training and Evaluation Data

See `dataset-card.md`. Do not release model weights until all contributing data sources, terms, and attribution requirements are complete.

## Metrics

Add the validation and held-out test metrics from `evaluation/metrics.json`, including per-class precision, recall, F1, confusion matrix, threshold policy, and known error patterns.

## Limitations and Risks

- Moderation labels can encode subjective policy choices.
- Performance can vary by language, dialect, context, and evolving terminology.
- The model can produce false positives and false negatives.
- Do not use the model as the sole basis for high-impact decisions about people.