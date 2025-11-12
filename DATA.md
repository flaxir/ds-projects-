# Data Sources for Sepsis Early Prediction

This document provides information on publicly available datasets that can be used for training and evaluating sepsis prediction models.

## ⚠️ Important: Data Access Requirements

Most clinical datasets require:
- User registration and account approval
- Completion of data use agreements (DUAs)
- Completion of required training (e.g., CITI training)
- Compliance with data sharing restrictions

**Always check the current requirements on the official websites.**

---

## 1. PhysioNet Challenge 2019: Early Prediction of Sepsis

### Overview
The PhysioNet/Computing in Cardiology Challenge 2019 focused on early sepsis prediction using clinical data. This is one of the most commonly used benchmarks for sepsis prediction research.

### Access
- **Website**: https://physionet.org/content/challenge-2019/1.0.0/
- **Requires**: PhysioNet account, completion of required training
- **Format**: CSV files with time-series patient data

### Data Description
- Training set: 40,336 patients
- Test set: 24,819 patients
- Features: Vital signs, laboratory values, demographics
- Labels: Sepsis-3 based definition (binary)

### Citation
```
Reyna, M. A., et al. (2019). "Early Prediction of Sepsis from Clinical Data: 
The PhysioNet/Computing in Cardiology Challenge 2019." 
Computing in Cardiology, 45.
```

### Getting Started
1. Create account at https://physionet.org/
2. Complete required training (if needed)
3. Request access to Challenge 2019 dataset
4. Download training and test sets
5. Extract features using provided code or `model/utils.py`

---

## 2. MIMIC-III (Medical Information Mart for Intensive Care)

### Overview
MIMIC-III is a large, freely-available database comprising de-identified health-related data associated with over 40,000 patients who stayed in critical care units.

### Access
- **Website**: https://physionet.org/content/mimiciii/1.4/
- **Requires**: 
  - Completion of CITI training (required by many institutions)
  - Data use agreement
  - Institutional approval (varies by location)
- **Format**: PostgreSQL database (SQL dumps)

### Data Description
- 40,000+ ICU stays
- Comprehensive clinical data including:
  - Vital signs (chart events)
  - Laboratory measurements
  - Medications
  - Procedures
  - Diagnoses (ICD codes)
- Time-series data at various resolutions

### Sepsis Cohorts
Several published studies have created sepsis cohorts from MIMIC-III:
- **Sepsis-3 definition**: SOFA ≥ 2 + suspected infection
- **Sepsis-2 definition**: SIRS + infection
- Example extraction code available from various research groups

### Citation
```
Johnson, A. E. W., et al. (2016). "MIMIC-III, a freely accessible critical care database." 
Scientific Data, 3:160035.
```

### Getting Started
1. Complete CITI training (https://www.citiprogram.org/)
2. Apply for access at https://mimic.mit.edu/docs/gettingstarted/
3. Sign data use agreement
4. Download database dumps
5. Set up PostgreSQL database
6. Extract sepsis cohort using SQL queries

### Useful Resources
- MIMIC Code Repository: https://github.com/MIT-LCP/mimic-code
- Example sepsis extraction: https://github.com/microsoft/mimic_sepsis

---

## 3. MIMIC-IV

### Overview
MIMIC-IV is the newer version of MIMIC-III with updated data and improved structure.

### Access
- **Website**: https://physionet.org/content/mimiciv/2.2/
- **Requirements**: Similar to MIMIC-III

### Data Description
- More recent data (2008-2019)
- Improved data structure
- Enhanced modularity

### Citation
```
Johnson, A. E. W., et al. (2023). "MIMIC-IV, a freely accessible electronic health record dataset." 
Scientific Data, 10:1.
```

---

## 4. eICU Collaborative Research Database

### Overview
Multi-center database with over 200,000 ICU admissions from 2014-2015.

### Access
- **Website**: https://eicu-crd.mit.edu/
- **Requires**: Registration and DUA

### Citation
```
Pollard, T. J., et al. (2018). "The eICU Collaborative Research Database, 
a freely available multi-center database for critical care research." 
Scientific Data, 5:180178.
```

---

## Data Preprocessing

### Using `model/utils.py`

The provided `model/utils.py` includes functions for:
- Loading CSV data
- Creating aggregated features from time-series
- Handling missing values
- Creating time windows for early prediction

### Example Workflow

```python
from model.utils import load_physionet_data, create_features, handle_missing_values

# Load data
df = load_physionet_data('data/challenge_data.csv')

# Create features (if working with time-series)
feature_df = create_features(df, patient_col='patient_id', time_col='time')

# Handle missing values
feature_df = handle_missing_values(feature_df, method='mean')

# Save for training
feature_df.to_csv('data/train_features.csv')
```

---

## Label Definitions

### Sepsis-3 Definition
The current clinical standard (Singer et al., 2016):
- **Sepsis**: Life-threatening organ dysfunction caused by a dysregulated host response to infection
- **Operational definition**: SOFA score ≥ 2 points AND suspected/confirmed infection
- **Septic shock**: Sepsis + vasopressor requirement + lactate ≥ 2 mmol/L

### Citation
```
Singer, M., et al. (2016). "The Third International Consensus Definitions 
for Sepsis and Septic Shock (Sepsis-3)." JAMA, 315(8):801-810.
```

### PhysioNet Challenge Labels
The Challenge 2019 uses a modified Sepsis-3 definition. See the challenge documentation for exact criteria.

---

## Ethical Considerations

1. **Patient Privacy**: All datasets are de-identified, but still require careful handling
2. **Data Sharing**: Follow all data use agreements
3. **Publication**: Check requirements for acknowledging data sources
4. **Reproducibility**: Document your exact preprocessing steps

---

## Additional Resources

- **PhysioNet**: https://physionet.org/ - Central repository for physiological data
- **MIMIC Documentation**: https://mimic.mit.edu/ - Comprehensive guides and tutorials
- **Clinical Informatics**: Various research papers on sepsis prediction modeling

---

## Notes

- Data access can take several days to weeks for approval
- Always use the most recent data version when available
- Keep detailed records of your data preprocessing pipeline
- Consider data quality issues (missing values, outliers, etc.)

---

**Last Updated**: Project creation date

