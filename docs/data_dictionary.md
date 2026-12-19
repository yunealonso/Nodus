
# NODUS — Data Dictionary

## 1. Project scope

NODUS is a biomedical research project exploring
machine learning methods for lymph node metastasis
prediction in vulvar cancer.

## 2. Data structure

Each row represents one patient.

Each column represents one clinical or pathological
variable.

## 3. Identification variables

| Variable | Type | Description |
|---|---|---|
| patient_id | string | Anonymous patient identifier |

## 4. Demographic variables

| Variable | Type | Description |
|---|---|---|
| age | integer | Age at diagnosis |

## 5. Tumor characteristics

| Variable | Type | Description |
|---|---|---|
| tumor_location | categorical | Primary tumor location |
| histology | categorical | Tumor histological type |
| tumor_size_cm | float | Tumor size in cm |
| histological_grade | categorical | Histological grade |
| tumor_focality | categorical | Unifocal or multifocal |
| invasion_depth_mm | float | Depth of invasion in mm |
| lymphovascular_invasion | categorical | Lymphovascular invasion |

## 6. Preoperative lymph node assessment

| Variable | Type | Description |
|---|---|---|
| suspicious_nodes_imaging | binary | Suspicious nodes on imaging |
| clinical_nodal_status | categorical | Clinical nodal classification |
| imaging_modality | categorical | Imaging technique |
| tumor_laterality | categorical | Tumor laterality |

## 7. Pathological outcome variables

| Variable | Type | Description |
|---|---|---|
| nodes_examined | integer | Number of examined nodes |
| nodes_positive | integer | Number of positive nodes |
| metastasis_size_mm | float | Metastatic deposit size |
| extranodal_extension | binary | Extranodal extension |

## 8. Target variable

| Variable | Type | Description |
|---|---|---|
| lymph_node_metastasis | binary | Presence of lymph node metastasis |

Encoding:
- 0 = No metastasis detected
- 1 = Metastasis detected

## 9. Data quality rules

- Patient identifiers must be anonymized.
- Missing values must be documented.
- Measurement units must be consistent.
- Predictors must be available at the intended prediction time.
- Postoperative information must not be used as a preoperative predictor.

## 10. Research considerations

This dictionary is a preliminary proposal.
Variables must be validated against scientific
literature and the availability of real datasets.

NODUS is a research prototype and is not intended
for clinical decision-making.