# Dataset Card: Wiki Toxic Baseline Candidate

For every training, validation, and test dataset, record:

| Field | Required value |
| --- | --- |
| Name and version | `OxAISH-AL-LLM/wiki_toxic`, accessed 2026-07-31 |
| Source URL | https://huggingface.co/datasets/OxAISH-AL-LLM/wiki_toxic |
| License | CC0-1.0 as listed by the Hugging Face dataset repository |
| Attribution text | OxAISH-AL-LLM/wiki_toxic; the card identifies it as a cleaned modification of the Jigsaw Toxic Comment Classification dataset |
| Access or use restrictions | Must be independently reviewed before redistributing derived weights; the hosted card does not fully document upstream source terms |
| Languages and domains | English Wikipedia forum comments |
| Label definitions | `0` non-toxic, `1` toxic according to the hosted dataset card |
| Known biases and gaps | The hosted card leaves curation rationale, annotation process, sensitive-data review, and bias analysis as “More Information Needed” |
| Split methodology | Candidate trained on the first 4,096 rows of `balanced_train`; evaluated on the first 2,048 rows of `validation` |

No model artifact should be released while the upstream provenance and licensing questions remain unresolved.