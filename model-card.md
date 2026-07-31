# Model Card: Wiki Toxic DistilBERT Baseline Candidate

## Model Details

- **Name:** `wiki-toxic-distilbert-baseline`
- **Version:** `0.1.0-candidate`
- **Architecture:** DistilBERT sequence classifier
- **Base model and revision:** `distilbert/distilbert-base-uncased` at `main`
- **Release status:** Candidate only. No weights are distributed.

## Intended Use

Assist human content-review workflows by scoring text for the label definitions documented in the release. This model is not a replacement for policy, human review, appeals, or context-sensitive decision making.

## Training and Evaluation Data

This candidate trained for one epoch on 4,096 rows from the `balanced_train` split of `OxAISH-AL-LLM/wiki_toxic` and evaluated on 2,048 rows from its validation split. See `dataset-card.md` and `evaluation/wiki-toxic-distilbert-baseline-20260731T213623Z/provenance.json`.

## Metrics

On the bounded validation sample, the toxic class had precision 0.5398, recall 0.9170, and F1 0.6796. Overall accuracy was 0.9033. See the immutable metrics JSON, confusion matrix, and ROC curve under `evaluation/wiki-toxic-distilbert-baseline-20260731T213623Z/`.

This result has not been evaluated on the dataset's full validation or test splits, has no threshold-selection policy, and does not establish release readiness.

## Limitations and Risks

- Moderation labels can encode subjective policy choices.
- Performance can vary by language, dialect, context, and evolving terminology.
- The model can produce false positives and false negatives.
- Do not use the model as the sole basis for high-impact decisions about people.
- This candidate has high toxic-class recall but comparatively low precision, so it would over-flag content if used without a review layer.
- The dataset card lacks complete source, annotation, and bias documentation; that blocks weight distribution pending additional review.