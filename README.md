# Sepsis Early Prediction — Flask + ML Web App

A machine learning web application for early sepsis prediction using XGBoost and SHAP explanations.

## ⚠️ WARNING: RESEARCH PROTOTYPE ONLY

**THIS SOFTWARE IS PROVIDED FOR RESEARCH AND EDUCATIONAL PURPOSES ONLY. IT IS NOT INTENDED FOR CLINICAL USE.**

- This is a demonstration prototype
- Not validated for clinical deployment
- Not approved by any regulatory body
- Use at your own risk

## Features

- **Early Sepsis Risk Prediction**: Predicts sepsis risk from patient vital signs and lab values
- **SHAP Explanations**: Provides interpretable explanations for each prediction
- **Web Interface**: User-friendly Bootstrap-based UI for uploading patient data
- **CSV/JSON Support**: Accepts patient data in multiple formats
- **Model Training Pipeline**: Complete training script for model development

## Project Structure

```
.
├── app.py                 # Flask application with prediction endpoints
├── model/
│   ├── train.py          # Model training script
│   ├── utils.py          # Preprocessing utilities
│   └── sepsis_model.pkl  # Trained model (generated after training)
├── templates/
│   └── index.html        # Web interface
├── requirements.txt      # Python dependencies
├── README.md            # This file
├── DATA.md              # Data source information
└── NOTES.md             # Additional notes on data, evaluation, ethics
```

## Installation

1. **Clone or download this repository**

2. **Create a virtual environment** (recommended):
   ```bash
   python -m venv venv
   
   # On Windows:
   venv\Scripts\activate
   
   # On Linux/Mac:
   source venv/bin/activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Running the Web Application

1. **Start the Flask server**:
   ```bash
   python app.py
   ```

2. **Open your browser** and navigate to:
   ```
   http://localhost:5000
   ```

3. **Upload patient data**:
   - Use the web interface to upload a CSV file
   - CSV should contain columns: `patient_id`, `time` (optional), and feature columns
   - Required features: `heart_rate`, `sysbp`, `diabp`, `spo2`, `temp`, `resp_rate`, `glucose`, `wbc`, `creatinine`, `lactate`, `platelets`, `bun`

### Training the Model

**Note**: You need to obtain and prepare your own dataset. See `DATA.md` for information on data sources.

1. **Prepare your data**:
   - Download data from PhysioNet/MIMIC (see `DATA.md`)
   - Preprocess using functions in `model/utils.py`
   - Save as CSV with features and labels

2. **Train the model**:
   ```bash
   python model/train.py
   ```

3. **Model will be saved** to `model/sepsis_model.pkl`

### Sample CSV Format

```csv
patient_id,heart_rate,sysbp,diabp,spo2,temp,resp_rate,glucose,wbc,creatinine,lactate,platelets,bun
1001,85,120,80,98,37.0,18,100,7.5,0.9,1.2,250,15
1002,95,110,70,96,38.1,22,110,8.2,1.1,1.8,200,18
```

## API Endpoints

### `GET /`
Main web interface

### `POST /predict`
Accepts CSV file or JSON data and returns sepsis risk predictions with SHAP explanations.

**Request**:
- File upload (multipart/form-data) with CSV file
- OR JSON body with patient data

**Response**:
```json
{
  "predictions": [
    {
      "patient_id": 1001,
      "risk": 0.75,
      "explain": [
        {
          "feature": "lactate",
          "shap": 0.15,
          "value": 2.5
        },
        ...
      ]
    }
  ]
}
```

### `GET /health`
Health check endpoint

### `GET /download_model`
Download the trained model file

## Model Details

- **Algorithm**: XGBoost (Gradient Boosting)
- **Features**: 12 clinical features (vitals + labs)
- **Output**: Binary classification probability (0-1)
- **Interpretability**: SHAP values for feature importance

## Dependencies

- Flask 3.0.0
- pandas 2.1.3
- numpy 1.26.2
- scikit-learn 1.3.2
- xgboost 2.0.3
- shap 0.43.0

## Data Sources

See `DATA.md` for detailed information on:
- PhysioNet Challenge 2019
- MIMIC-III / MIMIC-IV
- Data access requirements

## Evaluation & Validation

See `NOTES.md` for information on:
- Evaluation metrics (AUROC, AUPRC)
- Calibration requirements
- Clinical validation
- Regulatory considerations

## Ethics & Safety

**Critical**: This application is a research prototype only. Before any clinical use:

1. Retrospective validation on independent dataset
2. Prospective clinical trials
3. Regulatory review (FDA, CE marking, etc.)
4. Clinical integration and oversight
5. Continuous monitoring and improvement

See `NOTES.md` for detailed safety considerations.

## License

This project is provided for educational and research purposes only.

## Citation

If using PhysioNet Challenge 2019 data, please cite:
```
Reyna, M. A., et al. (2019). "Early Prediction of Sepsis from Clinical Data: The PhysioNet/Computing in Cardiology Challenge 2019."
```

If using MIMIC-III, please cite:
```
Johnson, A. E. W., et al. (2016). "MIMIC-III, a freely accessible critical care database."
```

## Contact & Support

For issues, questions, or contributions, please refer to the project repository.

---

**Remember**: This is research software. Not for clinical use.

