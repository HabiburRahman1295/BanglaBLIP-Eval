# BanglaBLIP-Eval: Translation-Assisted Zero-Shot Evaluation of BLIP-2 for Low-Resource Bangla Visual Question Answering


BanglaBLIP-Eval is a research-oriented evaluation project that examines how a pretrained BLIP-2 vision-language model performs on Bangla visual question answering without additional fine-tuning. The project compares direct Bangla prompting, translation-assisted prompting, romanized Bangla, code-mixed Bangla, and an English oracle setting using a 500-sample subset of the VQAv2 validation split.

## Project Focus

This project focuses on low-resource multimodal evaluation. Instead of training a new Bangla VQA model, BanglaBLIP-Eval asks: **can a pretrained English-centric vision-language model answer Bangla image-based questions, and how much does translation help?**

The goal is to diagnose whether performance failure comes from visual reasoning, Bangla language understanding, answer normalization, or translation mismatch.

## Key Contributions

- Evaluation of pretrained BLIP-2 in a Bangla visual question answering setting.
- Translation-assisted evaluation pipeline for low-resource VQA.
- Comparison of direct Bangla, MT-English, English oracle, romanized Bangla, and code-mixed Bangla prompting.
- Question-type-wise performance analysis across yes/no, object, color, counting, action, relation, scene, and other question categories.
- Failure diagnosis covering language understanding errors, answer format errors, hallucination, object errors, attribute errors, counting errors, and translation errors.
- Ablation study on prompt template and answer matching strategy.
- Paper-ready tables, figures, qualitative examples, and draft paper material.

## Dataset and Model

**Dataset:** Official VQAv2 validation subset  
**Sample size:** 500 image-question pairs  
**Unique images:** 500  
**Model:** BLIP-2  
**Training:** No fine-tuning; zero-shot evaluation  
**Task:** Visual Question Answering  
**Language focus:** Bangla / low-resource VQA evaluation

## Evaluated Methods

- English Oracle
- MT-English / Translation-Assisted
- Translation-Assisted Bangla-side
- Romanized Bangla
- Code-Mixed Bangla
- Direct Bangla

## Main Result Summary

| Method | Accuracy | Correct | Total |
|---|---:|---:|---:|
| English Oracle | 0.540 | 270 | 500 |
| MT-English / Translation-Assisted | 0.472 | 236 | 500 |
| Romanized Bangla | 0.136 | 68 | 500 |
| Code-Mixed Bangla | 0.024 | 12 | 500 |
| Direct Bangla (Any-side) | 0.004 | 2 | 500 |

## Question-Type-Wise Summary

| Question Type | N | Direct Bangla | English Oracle | MT-English / Translation-Assisted | Romanized Bangla | Code-Mixed Bangla |
|---|---:|---:|---:|---:|---:|---:|
| action | 45 | 0.000 | 0.556 | 0.511 | 0.111 | 0.022 |
| attribute | 2 | 0.000 | 1.000 | 1.000 | 0.000 | 0.000 |
| color | 64 | 0.000 | 0.656 | 0.609 | 0.000 | 0.031 |
| counting | 57 | 0.000 | 0.333 | 0.246 | 0.000 | 0.088 |
| object | 73 | 0.000 | 0.507 | 0.479 | 0.027 | 0.000 |
| other | 75 | 0.013 | 0.360 | 0.240 | 0.080 | 0.027 |
| relation | 16 | 0.000 | 0.188 | 0.125 | 0.125 | 0.000 |
| scene | 3 | 0.000 | 0.667 | 0.000 | 0.000 | 0.000 |
| yes_no | 165 | 0.006 | 0.685 | 0.624 | 0.321 | 0.012 |

## Translation Effect Summary

| Translation Effect Category | Count | Percentage |
|---|---:|---:|
| Helped by Translation | 235 | 47.0% |
| Hurt by Translation | 1 | 0.2% |
| Both Correct | 1 | 0.2% |
| Both Wrong | 263 | 52.6% |

## Failure Diagnosis Highlights

| Method | Failure Type | Count | Percentage |
|---|---|---:|---:|
| Direct Bangla | Language Understanding Error | 288 | 57.6% |
| Direct Bangla | Answer Language/Format Error | 210 | 42.0% |
| Direct Bangla | Correct | 2 | 0.4% |
| MT-English / Translation-Assisted | Correct | 236 | 47.2% |
| MT-English / Translation-Assisted | Yes/No Error | 62 | 12.4% |
| MT-English / Translation-Assisted | Translation Error | 48 | 9.6% |
| MT-English / Translation-Assisted | Hallucination | 42 | 8.4% |
| English Oracle | Correct | 270 | 54.0% |

## Repository Structure

```text
BanglaBLIP-Eval/
├── README.md
├── requirements.txt
├── .gitignore
├── config/
│   └── banglablip_eval_config.json
│
├── notebooks/
│   └── BanglaBLIP_Eval.ipynb
│
├── figures/
│   ├── ablation_results.png
│   ├── failure_type_distribution.png
│   ├── overall_accuracy.png
│   ├── question_type_accuracy.png
│   └── translation_effect_distribution.png
│
├── results/
│   ├── ablation_results.csv
│   ├── blip2_inference_results.csv
│   ├── failure_diagnosis.csv
│   ├── overall_primary_results.csv
│   ├── overall_results.csv
│   ├── processed_vqav2_translated.csv
│   ├── processed_vqav2_typed.csv
│   ├── prompt_variants.csv
│   ├── qualitative_examples.csv
│   ├── question_type_results.csv
│   ├── translation_effect_per_sample.csv
│   ├── translation_effect_summary.csv
│   ├── translation_quality_check.csv
│   ├── visual_qualitative_examples.html
│   └── paper-ready table files
│
│
└── scripts/
    └── summarize_results.py
```

## Installation

```bash
pip install -r requirements.txt
```

For GPU-based experiments, install a PyTorch build compatible with your CUDA version from the official PyTorch installation page.

## How to Run

Open the notebook:

```text
notebooks/BanglaBLIP_Eval.ipynb
```

Then run the cells in order. If you run the notebook locally or on Google Colab, update the paths in the configuration cell or in:

```text
config/banglablip_eval_config.json
```

## Reproducing / Inspecting Existing Results

The repository already includes generated CSV reports under:

```text
results/
```

and paper-ready figures under:

```text
figures/
```

To print a compact result summary, run:

```bash
python scripts/summarize_results.py
```

## Important Notes

- Large raw VQAv2 image files are not included.
- Model checkpoints are not included.
- The notebook output has been cleared for a clean GitHub view.
- Generated reports and figures are included for inspection and paper writing.
- Do not commit private API keys, Hugging Face tokens, or local machine paths.
- If you use the official VQAv2 dataset, follow its license and redistribution rules.

## Technologies Used

Python, PyTorch, Hugging Face Transformers, BLIP-2, pandas, NumPy, Matplotlib, Pillow, VQAv2, visual question answering, multimodal AI evaluation, translation-assisted evaluation, and low-resource Bangla NLP.
