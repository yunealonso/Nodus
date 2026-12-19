
# NODUS — Dataset Inventory

## 1. Research scope

Disease: Vulvar cancer
Histology: All available histological subtypes
Prediction target: Regional lymph node metastasis
Prediction time: Preoperative

## 2. Dataset candidates

### 2.1 SEER

Source: National Cancer Institute
Website: https://seer.cancer.gov/

Type: Clinical and epidemiological cancer registry.

Potential variables:
- Age
- Histological type
- Tumor grade
- Tumor size
- Lymph node status
- TNM classification

Status: Under investigation.

Limitations:
- Access requires registration and approval.
- Available variables depend on the selected data product.
- Preoperative availability must be verified.

### 2.2 GEO — GSE28442

Source: NCBI Gene Expression Omnibus

Accession: GSE28442

Type: Gene expression microarray.

Disease: Vulvar squamous cell carcinoma.

Potential application:
Exploratory analysis of molecular markers
associated with lymph node metastasis.

Limitations:
- Small molecular dataset.
- Focuses on squamous cell carcinoma.
- Not suitable as the main clinical dataset
  for preoperative prediction.

Status: Identified.

### 2.3 ICCR

Source: International Collaboration on Cancer Reporting

Website: https://www.iccr-cancer.org/

Type: Standardized pathology reporting guidelines.

Potential application:
- Define clinical and pathological variables.
- Standardize measurement units.
- Improve data dictionary.

Status: Reference identified.

## 3. Initial decision

SEER will be investigated as the primary
candidate for clinical data.

GEO will be considered for complementary
molecular research.

ICCR will guide variable standardization.

## 4. Important methodological considerations

- All histological subtypes must be documented.
- Avoid mixing incompatible histological groups.
- Predictors must be available before the intended
  prediction moment.
- Postoperative variables cannot be used as
  preoperative predictors.
- Missing data must be documented.
- Dataset suitability must be assessed before
  model development.

## 5. Current status

Research and dataset identification phase.
No clinical model has been trained.