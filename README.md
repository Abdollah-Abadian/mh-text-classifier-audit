# MH-Text Classifier Audit

A small, model-free audit for text classifiers. Feed it your own model's predictions and it tells you:
- accuracy per **source** (where source gaps hide)
- accuracy vs **silver** labels vs **gold** labels (the silver-vs-gold gap)
- whether **explanation agreement** separates correct from wrong predictions (in TME-MH research, it did not)

## Why
In the TME-MH source-controlled benchmark (Zenodo DOI 10.5281/zenodo.24606701), models scoring 0.77–0.80 against silver labels collapsed to 0.30–0.34 against adjudicated gold labels, and IG/LIME explanations did not signal incorrect labels. This tool turns those three checks into a routine audit for any text-classification team.

## Input
CSV with columns: `source,silver_label,prediction` and optionally `gold_label,explanation_agreement`

## Scope
Text-classification evaluation methodology only. Not diagnosis, screening, or clinical decision support. No model weights and no research corpora are included; example data, when added, is synthetic.

## Author
Abdollah Abadian, CIC IPN, Mexico City — ORCID 0009-0004-6581-4053
