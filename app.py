"""
Sepsis Early Prediction Flask Web Application with User Authentication
Simplified version without XGBoost dependency

WARNING: This is a research/demo prototype only. NOT FOR CLINICAL USE.
"""

import os
import pandas as pd
import numpy as np
import json
from flask import Flask, render_template, request, jsonify, redirect, url_for, session, flash
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'your-secret-key-change-this-in-production'

# Configuration
FEATURES = [
    'heart_rate', 'sysbp', 'diabp', 'spo2', 'temp', 'resp_rate',
    'glucose', 'wbc', 'creatinine', 'lactate', 'platelets', 'bun'
]

# Simple in-memory user storage (use database in production)
users = {
    'admin': {
        'password': generate_password_hash('admin123'),
        'email': 'admin@example.com',
        'role': 'admin'
    },
    'doctor': {
        'password': generate_password_hash('doctor123'),
        'email': 'doctor@example.com',
        'role': 'doctor'
    }
}

# Store prediction history
prediction_history = []


def preprocess_data(df):
    """Preprocess the uploaded patient data"""
    try:
        if 'patient_id' not in df.columns:
            df['patient_id'] = range(len(df))
        
        if 'patient_id' not in df.index.names:
            df = df.set_index('patient_id', drop=False)
        
        feature_df = pd.DataFrame(index=df.index)
        for feat in FEATURES:
            if feat in df.columns:
                feature_df[feat] = pd.to_numeric(df[feat], errors='coerce')
            else:
                feature_df[feat] = 0.0
        
        feature_df = feature_df.fillna(0.0)
        return feature_df
    
    except Exception as e:
        raise ValueError(f"Data preprocessing error: {str(e)}")


def simple_sepsis_prediction(X):
    """Simple rule-based sepsis prediction for demonstration"""
    predictions = []
    
    for i in range(len(X)):
        row = X.iloc[i]
        score = 0
        
        if row['heart_rate'] > 100 or row['heart_rate'] < 60:
            score += 0.1
        if row['sysbp'] < 90 or row['sysbp'] > 140:
            score += 0.15
        if row['temp'] > 38 or row['temp'] < 36:
            score += 0.2
        if row['resp_rate'] > 20 or row['resp_rate'] < 12:
            score += 0.1
        if row['wbc'] > 12 or row['wbc'] < 4:
            score += 0.15
        if row['lactate'] > 2:
            score += 0.3
        
        score = min(score, 1.0)
        predictions.append(score)
    
    return np.array(predictions)


@app.route('/')
def index():
    if 'username' in session:
        return redirect(url_for('dashboard'))
    return render_template('login.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        if username in users and check_password_hash(users[username]['password'], password):
            session['username'] = username
            session['role'] = users[username]['role']
            flash('Login successful!', 'success')
            return redirect(url_for('dashboard'))
        else:
            flash('Invalid username or password!', 'error')
    
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        password = request.form['password']
        
        if username in users:
            flash('Username already exists!', 'error')
        else:
            users[username] = {
                'password': generate_password_hash(password),
                'email': email,
                'role': 'user'
            }
            flash('Registration successful! Please login.', 'success')
            return redirect(url_for('login'))
    
    return render_template('register.html')

@app.route('/logout')
def logout():
    session.clear()
    flash('You have been logged out.', 'info')
    return redirect(url_for('index'))

@app.route('/dashboard')
def dashboard():
    if 'username' not in session:
        flash('Please login to access dashboard.', 'error')
        return redirect(url_for('login'))
    
    user_predictions = [p for p in prediction_history if p.get('user') == session['username']]
    return render_template('dashboard.html', 
                         username=session['username'],
                         role=session['role'],
                         predictions=user_predictions[-10:])

@app.route('/sepsis-prediction')
def sepsis_prediction():
    if 'username' not in session:
        flash('Please login to access sepsis prediction.', 'error')
        return redirect(url_for('login'))
    
    return render_template('sepsis_prediction.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        if 'username' not in session:
            return jsonify({'error': 'Please login to make predictions'}), 401
        
        if 'file' in request.files:
            file = request.files['file']
            if file.filename.endswith('.csv'):
                df = pd.read_csv(file)
            else:
                return jsonify({'error': 'Please upload a CSV file'}), 400
        elif request.is_json:
            data = request.get_json()
            df = pd.DataFrame(data)
        else:
            return jsonify({'error': 'Please provide CSV file or JSON data'}), 400
        
        if df.empty:
            return jsonify({'error': 'Empty dataset'}), 400
        
        X = preprocess_data(df)
        probs = simple_sepsis_prediction(X)
        
        # Create simple explanations
        shap_summary = []
        for i in range(len(X)):
            row = X.iloc[i]
            explanations = []
            
            if row['lactate'] > 2:
                explanations.append({'feature': 'lactate', 'shap': 0.3, 'value': float(row['lactate'])})
            if row['temp'] > 38 or row['temp'] < 36:
                explanations.append({'feature': 'temp', 'shap': 0.2, 'value': float(row['temp'])})
            if row['heart_rate'] > 100:
                explanations.append({'feature': 'heart_rate', 'shap': 0.15, 'value': float(row['heart_rate'])})
            if row['wbc'] > 12 or row['wbc'] < 4:
                explanations.append({'feature': 'wbc', 'shap': 0.15, 'value': float(row['wbc'])})
            if row['sysbp'] < 90:
                explanations.append({'feature': 'sysbp', 'shap': 0.1, 'value': float(row['sysbp'])})
            
            while len(explanations) < 5:
                remaining_features = [f for f in FEATURES if f not in [e['feature'] for e in explanations]]
                if remaining_features:
                    feat = remaining_features[0]
                    explanations.append({'feature': feat, 'shap': 0.05, 'value': float(row[feat])})
                else:
                    break
            
            shap_summary.append(explanations[:5])
        
        results = []
        for i, pid in enumerate(X.index):
            results.append({
                'patient_id': int(pid) if isinstance(pid, (int, float)) else str(pid),
                'risk': float(probs[i]),
                'explain': shap_summary[i]
            })
        
        prediction_entry = {
            'user': session['username'],
            'timestamp': datetime.now().isoformat(),
            'num_patients': len(results),
            'avg_risk': float(np.mean(probs))
        }
        prediction_history.append(prediction_entry)
        
        return jsonify({'predictions': results})
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/health')
def health():
    return jsonify({'status': 'ok', 'model_loaded': True})

if __name__ == '__main__':
    print("\n" + "="*50)
    print("Sepsis Early Prediction Web App")
    print("WARNING: Research prototype only - NOT FOR CLINICAL USE")
    print("Default users:")
    print("  admin/admin123 (admin role)")
    print("  doctor/doctor123 (doctor role)")
    print("="*50 + "\n")
    app.run(debug=True, host='0.0.0.0', port=5000)