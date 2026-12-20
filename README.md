# Nodus 

Machine learning program to predict and diagnose metastasis of vulvar cancer in the lymphatic system.

Open study/report.html for the real-data results. After installing requirements as described below, reproduce them with

    python public_study.py --out results/replication

The original demo and generic template below are a separate workflow. Do not convert the published categories into continuous values.

## Source and adaptations

Peñuelas, Sisuashvili et al. Plasmacytoid dendritic cells and M2 macrophages are associated with clinical outcomes in human papillomavirus–independent vulvar squamous cell carcinoma. Frontiers in Immunology (2026). https://doi.org/10.3389/fimmu.2026.1922286

[Dataset](https://doi.org/10.5281/zenodo.23954483) under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The public folder contains the unchanged clinical file, dictionary and data license from the [authors' repository](https://github.com/ISGLOBAL-Rakislova-Lab/VSCC_tumor_microenvironment/tree/d27867bcf430b5f64deb7996daca861422f49469/data). Nodus independently recodes four binary factors and analyzes recorded lymph node involvement. Stage is excluded because it can encode nodal involvement. No missing data in the selected fields. Positive code 1 matches published counts in both HPV strata. The source describes inguinal lymphadenectomy or sentinel biopsy but does not permit independent review of each patient's staging adequacy or micrometastasis classification.

## Findings

20 of 38 cases with invasion >5 mm were node positive versus 9 of 32 with invasion ≤5 mm. The adjusted odds ratio was 2.48 (bootstrap percentiles 0.91–7.65). All four ranges included 1. Discrimination was weak (random forest AUC 0.605, logistic AUC 0.578). Results depend on a small selected sample and one fold split. No reliable model superiority or clinical utility established. This secondary analysis requires independent replication.

# The idea
Which clinical and primary-tumor characteristics are associated with pathologically confirmed inguinofemoral lymph node metastasis in vulvar cancer?

The bundled demo uses invented distributions and a programmed relationship between predictors and outcome. It tests the software only. Open demo/report.html offline or regenerate it in a fresh directory.

## Run with Python 3.12
From the extracted project directory on macOS or Linux:

    python3 -m venv .venv
    source .venv/bin/activate
    python -m pip install -r requirements.txt
    python -m unittest -v
    python nodus.py --demo --out results/example

For approved data, work inside your authorized secure environment. Copy template.csv to private/cohort.csv after creating the private directory and fill it locally. Keep linkage keys separate. Do not upload identifiable records. Review outputs for small cells before sharing.

    python nodus.py --csv private/cohort.csv --out results/cohort01

Each run needs a new output directory. The report embeds its plots. The four accompanying CSVs contain aggregate results and should stay with their labeled report.

## Proposed cohort and dictionary
Default study population is adults with primary invasive vulvar squamous cell carcinoma and known pathological groin node status at initial staging. Confirm histology, assessment adequacy, time window, grade system and eligibility upstream. Use one row per patient. Record exclusions and reasons separately. Define an index lesion consistently for multifocal tumors before analysis.

| Field | Encoding |
|---|---|
| patient_id | Unique random study code, excluded from modeling |
| age_years | Age at diagnosis, 18–120 |
| diameter_mm | Greatest index tumor diameter, positive mm |
| invasion_mm | Stromal invasion depth, positive mm, consistent measurement method |
| lvsi | Lymphovascular space invasion, 1 present or 0 absent |
| multifocal | Multiple invasive foci 1, single focus 0 |
| grade | Histologic grade 1, 2 or 3 in ascending order |
| node_positive | 1 if either groin has pathologically confirmed micro- or macrometastasis, 0 if adequately assessed and negative |

Adjudicate isolated tumor cells separately and exclude unresolved cases. Never code unassessed nodes as negative. Leave missing predictors blank. Unknown outcomes, duplicate IDs and extra columns fail validation. Do not include nodal stage, overall FIGO stage or treatment as predictors.

## Analysis decisions
- Describe available observations by outcome. Fit a full-cohort adjusted L2 logistic model (C=1), with median imputation and standardization. Convert coefficients back to the listed contrasts. Grade assumes equal log-odds steps. Continuous effects assume linearity on the logit scale.
- Refit preprocessing and regression on 500 patient bootstrap samples. Skip single-outcome samples and those with a constant or entirely missing factor. Percentiles are descriptive and conditional on usable fits.
- Independently compare fixed logistic, random forest (200 trees, minimum leaf 5) and training prevalence models using the same five stratified folds. Fit preprocessing only on training rows. Seed 417. Report pooled discrimination, probability error and calibration in five equal-width bins. Empty bins are omitted. No model selection or patient-level outputs.
- Five observations per class is a software minimum for splitting. Assess sample adequacy independently. Examine missingness, verification bias, correlated factors, sparse categories and site differences. Consider sensitivity analyses with multiple imputation and alternative grade coding. Validate on independent sites or later dates before generalizing. Pathology may only be available after surgery, so this analysis cannot establish preoperative utility.
