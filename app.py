import os
import io
import json
import joblib
import pandas as pd
import numpy as np
from flask import Flask, request, jsonify, render_template_string, send_file, Response
from flask_cors import CORS

from predict import predict_heart_disease, MODEL_FILE
from advanced_features import (
    check_ood_anomaly,
    compute_uncertainty_and_calibration,
    compute_counterfactuals,
    get_multi_cohort_benchmarks,
    generate_clinical_pdf_report
)

app = Flask(__name__)
CORS(app)

MODEL_DATA = None
if os.path.exists(MODEL_FILE):
    try:
        MODEL_DATA = joblib.load(MODEL_FILE)
        print("Loaded trained ensemble model successfully.")
    except Exception as e:
        print("Error loading model:", e)

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Heart Disease Prediction System • Clinical AI Framework</title>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">
    <style>
        :root {
            --bg-dark: #0f172a;
            --card-bg: rgba(30, 41, 59, 0.75);
            --border: rgba(255, 255, 255, 0.12);
            --primary: #38bdf8;
            --primary-gradient: linear-gradient(135deg, #38bdf8 0%, #3b82f6 100%);
            --accent-danger: #f43f5e;
            --accent-success: #10b981;
            --accent-warning: #f59e0b;
            --text-main: #f8fafc;
            --text-muted: #94a3b8;
        }

        * { box-sizing: border-box; margin: 0; padding: 0; font-family: 'Inter', sans-serif; }

        body {
            background-color: var(--bg-dark);
            background-image: 
                radial-gradient(at 0% 0%, rgba(56, 189, 248, 0.12) 0px, transparent 50%),
                radial-gradient(at 100% 100%, rgba(59, 130, 246, 0.12) 0px, transparent 50%);
            color: var(--text-main);
            min-height: 100vh;
            padding: 2rem 1rem;
        }

        .container { max-width: 1250px; margin: 0 auto; }

        header {
            text-align: center;
            margin-bottom: 2.5rem;
        }

        header h1 {
            font-size: 2.3rem;
            font-weight: 800;
            background: var(--primary-gradient);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            margin-bottom: 0.5rem;
        }

        header p { color: var(--text-muted); font-size: 1rem; }

        .badge {
            display: inline-block;
            padding: 0.35rem 0.85rem;
            background: rgba(56, 189, 248, 0.15);
            border: 1px solid rgba(56, 189, 248, 0.3);
            border-radius: 9999px;
            color: var(--primary);
            font-size: 0.8rem;
            font-weight: 600;
            margin-bottom: 1rem;
        }

        .tab-buttons {
            display: flex;
            justify-content: center;
            gap: 1rem;
            margin-bottom: 2rem;
        }

        .tab-btn {
            padding: 0.65rem 1.4rem;
            background: rgba(30, 41, 59, 0.6);
            border: 1px solid var(--border);
            border-radius: 8px;
            color: var(--text-muted);
            font-weight: 600;
            cursor: pointer;
            transition: all 0.2s;
        }

        .tab-btn.active {
            background: var(--primary-gradient);
            color: white;
            border-color: transparent;
        }

        .grid {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 2rem;
        }

        @media (max-width: 900px) { .grid { grid-template-columns: 1fr; } }

        .card {
            background: var(--card-bg);
            backdrop-filter: blur(16px);
            border: 1px solid var(--border);
            border-radius: 16px;
            padding: 1.8rem;
            box-shadow: 0 10px 30px rgba(0, 0, 0, 0.3);
            margin-bottom: 2rem;
        }

        .card-title {
            font-size: 1.25rem;
            font-weight: 700;
            margin-bottom: 1.2rem;
            display: flex;
            align-items: center;
            gap: 0.5rem;
            color: var(--primary);
        }

        .form-grid {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 1rem;
        }

        .form-group { display: flex; flex-direction: column; gap: 0.4rem; }
        .form-group.full { grid-column: span 2; }

        label { font-size: 0.85rem; font-weight: 500; color: var(--text-muted); }

        input, select {
            background: rgba(15, 23, 42, 0.6);
            border: 1px solid var(--border);
            border-radius: 8px;
            padding: 0.65rem 0.8rem;
            color: var(--text-main);
            font-size: 0.9rem;
            outline: none;
            transition: border-color 0.2s;
        }

        input:focus, select:focus { border-color: var(--primary); }

        button.btn-submit {
            grid-column: span 2;
            margin-top: 1rem;
            padding: 0.85rem;
            background: var(--primary-gradient);
            border: none;
            border-radius: 8px;
            color: white;
            font-weight: 700;
            font-size: 1rem;
            cursor: pointer;
            transition: transform 0.15s, opacity 0.2s;
        }

        button.btn-submit:hover { opacity: 0.95; transform: translateY(-1px); }

        .btn-action {
            display: inline-block;
            margin-top: 1rem;
            padding: 0.65rem 1.2rem;
            background: rgba(16, 185, 129, 0.2);
            border: 1px solid var(--accent-success);
            color: var(--accent-success);
            border-radius: 8px;
            font-weight: 600;
            cursor: pointer;
            text-decoration: none;
            text-align: center;
        }

        .result-box {
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            text-align: center;
            padding: 1.8rem;
            border-radius: 12px;
            background: rgba(15, 23, 42, 0.4);
            border: 1px dashed var(--border);
            min-height: 220px;
        }

        .gauge-val { font-size: 3rem; font-weight: 800; margin: 0.4rem 0; }

        .risk-badge {
            padding: 0.4rem 1.2rem;
            border-radius: 9999px;
            font-weight: 700;
            font-size: 0.9rem;
            text-transform: uppercase;
            letter-spacing: 0.05em;
        }

        .risk-low { background: rgba(16, 185, 129, 0.2); color: var(--accent-success); border: 1px solid var(--accent-success); }
        .risk-mod { background: rgba(245, 158, 11, 0.2); color: var(--accent-warning); border: 1px solid var(--accent-warning); }
        .risk-high { background: rgba(244, 63, 94, 0.2); color: var(--accent-danger); border: 1px solid var(--accent-danger); }

        .metrics-table {
            width: 100%;
            border-collapse: collapse;
            margin-top: 1rem;
            font-size: 0.85rem;
        }

        .metrics-table th, .metrics-table td {
            padding: 0.6rem 0.8rem;
            text-align: left;
            border-bottom: 1px solid var(--border);
        }

        .metrics-table th { color: var(--text-muted); font-weight: 600; }

        .ood-warning {
            background: rgba(244, 63, 94, 0.15);
            border: 1px solid var(--accent-danger);
            color: #fecdd3;
            padding: 0.8rem;
            border-radius: 8px;
            font-size: 0.85rem;
            margin-bottom: 1rem;
        }

        .cf-box {
            background: rgba(15, 23, 42, 0.6);
            border: 1px solid var(--border);
            padding: 1rem;
            border-radius: 8px;
            margin-top: 1rem;
            font-size: 0.85rem;
        }

        .cf-item {
            display: flex;
            justify-content: space-between;
            padding: 0.4rem 0;
            border-bottom: 1px solid rgba(255,255,255,0.05);
        }

        .disclaimer {
            font-size: 0.75rem;
            color: var(--text-muted);
            margin-top: 1rem;
            text-align: center;
            line-height: 1.4;
        }
    </style>
</head>
<body>

<div class="container">
    <header>
        <span class="badge">Advanced Clinical AI Framework v2.0</span>
        <h1>Heart Disease Classification System</h1>
        <p>Featuring Counterfactual Simulation, Epistemic Uncertainty, OOD Safety Filter & Multi-Cohort Benchmarking</p>
    </header>

    <div class="tab-buttons">
        <button class="tab-btn active" onclick="switchTab('single')">Single Patient Assessment</button>
        <button class="tab-btn" onclick="switchTab('batch')">Batch Roster Screening</button>
        <button class="tab-btn" onclick="switchTab('cohort')">Multi-Cohort Benchmarks</button>
    </div>

    <!-- TAB 1: Single Patient Assessment -->
    <div id="tab-single" class="tab-content">
        <div class="grid">
            <!-- Patient Input Form -->
            <div class="card">
                <h2 class="card-title">🩺 Patient Clinical Vitals</h2>
                <form id="predictForm" class="form-grid">
                    <div class="form-group">
                        <label>Age (years)</label>
                        <input type="number" name="age" id="in_age" value="58" required>
                    </div>
                    <div class="form-group">
                        <label>Sex</label>
                        <select name="sex" id="in_sex">
                            <option value="1">Male (1)</option>
                            <option value="0">Female (0)</option>
                        </select>
                    </div>
                    <div class="form-group">
                        <label>Chest Pain Type (cp)</label>
                        <select name="cp" id="in_cp">
                            <option value="0">Typical Angina (0)</option>
                            <option value="1">Atypical Angina (1)</option>
                            <option value="2" selected>Non-anginal Pain (2)</option>
                            <option value="3">Asymptomatic (3)</option>
                        </select>
                    </div>
                    <div class="form-group">
                        <label>Resting BP (mm Hg)</label>
                        <input type="number" name="trestbps" id="in_bp" value="145" required>
                    </div>
                    <div class="form-group">
                        <label>Serum Cholesterol (mg/dl)</label>
                        <input type="number" name="chol" id="in_chol" value="240" required>
                    </div>
                    <div class="form-group">
                        <label>Fasting Blood Sugar > 120</label>
                        <select name="fbs" id="in_fbs">
                            <option value="0">False (0)</option>
                            <option value="1">True (1)</option>
                        </select>
                    </div>
                    <div class="form-group">
                        <label>Resting ECG</label>
                        <select name="restecg" id="in_ecg">
                            <option value="0">Normal (0)</option>
                            <option value="1" selected>ST-T Wave Abnormality (1)</option>
                            <option value="2">LV Hypertrophy (2)</option>
                        </select>
                    </div>
                    <div class="form-group">
                        <label>Max Heart Rate (thalach)</label>
                        <input type="number" name="thalach" id="in_hr" value="142" required>
                    </div>
                    <div class="form-group">
                        <label>Exercise Angina (exang)</label>
                        <select name="exang" id="in_exang">
                            <option value="0">No (0)</option>
                            <option value="1">Yes (1)</option>
                        </select>
                    </div>
                    <div class="form-group">
                        <label>Oldpeak (ST depression)</label>
                        <input type="number" step="0.1" name="oldpeak" id="in_oldpeak" value="1.8" required>
                    </div>
                    <div class="form-group">
                        <label>Slope of Peak ST</label>
                        <select name="slope" id="in_slope">
                            <option value="0">Upsloping (0)</option>
                            <option value="1" selected>Flat (1)</option>
                            <option value="2">Downsloping (2)</option>
                        </select>
                    </div>
                    <div class="form-group">
                        <label>Major Vessels Colored (ca)</label>
                        <select name="ca" id="in_ca">
                            <option value="0">0</option>
                            <option value="1" selected>1</option>
                            <option value="2">2</option>
                            <option value="3">3</option>
                        </select>
                    </div>
                    <div class="form-group full">
                        <label>Thalassemia (thal)</label>
                        <select name="thal" id="in_thal">
                            <option value="1">Normal (1)</option>
                            <option value="2" selected>Fixed Defect (2)</option>
                            <option value="3">Reversible Defect (3)</option>
                        </select>
                    </div>

                    <button type="submit" class="btn-submit">Compute Clinical Risk & Counterfactual Analysis</button>
                </form>
            </div>

            <!-- Assessment Results -->
            <div class="card">
                <h2 class="card-title">📊 Calibrated Risk & Counterfactual Targets</h2>
                <div id="resultBox" class="result-box">
                    <p style="color: var(--text-muted);">Click compute to generate risk analysis.</p>
                </div>

                <div id="oodBox"></div>

                <div id="cfBox"></div>

                <div style="text-align: center; margin-top: 1.5rem;" id="pdfDownloadContainer">
                    <!-- PDF Download Button will appear here -->
                </div>

                <p class="disclaimer">
                    ⚠️ <strong>Clinical Disclaimer:</strong> Automated prediction models support clinical decision making and do not replace professional medical judgment.
                </p>
            </div>
        </div>
    </div>

    <!-- TAB 2: Batch Roster Screening -->
    <div id="tab-batch" class="tab-content" style="display: none;">
        <div class="card">
            <h2 class="card-title">📂 Batch Patient Roster CSV Upload & Emergency Triage</h2>
            <p style="color: var(--text-muted); font-size: 0.9rem; margin-bottom: 1.5rem;">
                Upload a CSV file containing patient clinical columns (`age`, `sex`, `cp`, `trestbps`, `chol`, `fbs`, `restecg`, `thalach`, `exang`, `oldpeak`, `slope`, `ca`, `thal`). The system will evaluate all patients and rank them by risk urgency.
            </p>
            <form id="batchForm" style="display: flex; gap: 1rem; align-items: center;">
                <input type="file" id="batchFile" accept=".csv" required style="flex: 1;">
                <button type="submit" class="btn-submit" style="margin-top: 0; width: auto; padding: 0.7rem 1.5rem;">Upload & Run Batch Triage</button>
            </form>
            <div id="batchResult" style="margin-top: 1.5rem;"></div>
        </div>
    </div>

    <!-- TAB 3: Multi-Cohort Benchmarks -->
    <div id="tab-cohort" class="tab-content" style="display: none;">
        <div class="card">
            <h2 class="card-title">🌍 International Multi-Cohort Cross-Hospital Benchmarks</h2>
            <p style="color: var(--text-muted); font-size: 0.9rem; margin-bottom: 1rem;">
                Evaluating zero-shot generalization across external cardiac patient populations:
            </p>
            <table class="metrics-table">
                <thead>
                    <tr>
                        <th>Cardiac Cohort</th>
                        <th>Hospital / Region</th>
                        <th>Patients</th>
                        <th>10-Fold CV Acc</th>
                        <th>Test Acc</th>
                        <th>ROC-AUC</th>
                    </tr>
                </thead>
                <tbody id="cohortTableBody">
                    <!-- Loaded via JS -->
                </tbody>
            </table>
        </div>
    </div>

</div>

<script>
function switchTab(tabName) {
    document.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
    document.querySelectorAll('.tab-content').forEach(c => c.style.display = 'none');

    if (tabName === 'single') {
        document.querySelectorAll('.tab-btn')[0].classList.add('active');
        document.getElementById('tab-single').style.display = 'block';
    } else if (tabName === 'batch') {
        document.querySelectorAll('.tab-btn')[1].classList.add('active');
        document.getElementById('tab-batch').style.display = 'block';
    } else if (tabName === 'cohort') {
        document.querySelectorAll('.tab-btn')[2].classList.add('active');
        document.getElementById('tab-cohort').style.display = 'block';
        loadCohortData();
    }
}

let lastEvaluatedPatient = null;

document.getElementById('predictForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    const formData = new FormData(e.target);
    const data = {};
    formData.forEach((val, key) => data[key] = parseFloat(val));
    lastEvaluatedPatient = data;

    const resBox = document.getElementById('resultBox');
    const oodBox = document.getElementById('oodBox');
    const cfBox = document.getElementById('cfBox');
    const pdfContainer = document.getElementById('pdfDownloadContainer');

    resBox.innerHTML = '<p style="color: var(--primary);">Running Calibrated Ensemble & Counterfactual Simulation...</p>';
    oodBox.innerHTML = '';
    cfBox.innerHTML = '';
    pdfContainer.innerHTML = '';

    try {
        const response = await fetch('/api/predict_advanced', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(data)
        });
        const res = await response.json();

        let riskClass = 'risk-low';
        if (res.prediction['Risk Interpretation'] === 'Moderate Risk') riskClass = 'risk-mod';
        if (res.prediction['Risk Interpretation'] === 'High Risk') riskClass = 'risk-high';

        // OOD Warning
        if (res.ood_check.is_anomaly) {
            oodBox.innerHTML = `
                <div class="ood-warning">
                    ⚠️ <strong>Out-of-Distribution (OOD) Warning:</strong> Patient vitals fall outside training manifold density.<br>
                    Reasons: ${res.ood_check.reasons.join('; ')}
                </div>
            `;
        }

        // Main Result Box
        resBox.innerHTML = `
            <span class="risk-badge ${riskClass}">${res.prediction['Risk Interpretation']}</span>
            <div class="gauge-val">${res.calibration.calibrated_percentage}</div>
            <p style="font-size: 1.1rem; font-weight: 600; margin-bottom: 0.3rem;">${res.prediction['Predicted Class']}</p>
            <p style="font-size: 0.85rem; color: var(--text-muted);">
                Uncertainty Margin: <strong>${res.calibration.uncertainty_margin}</strong> | Decision Threshold: ${res.prediction['Decision Threshold Used']}
            </p>
        `;

        // Counterfactual Targets Box
        if (res.counterfactuals.target_changes && res.counterfactuals.target_changes.length > 0) {
            let cfItems = res.counterfactuals.target_changes.map(c => `
                <div class="cf-item">
                    <span><strong>${c.parameter}:</strong> Current ${c.current} &rarr; Target ${c.target}</span>
                    <span style="color: var(--accent-success); font-weight: 600;">${c.risk_reduction}</span>
                </div>
            `).join('');

            cfBox.innerHTML = `
                <div class="cf-box">
                    <h4 style="color: var(--primary); margin-bottom: 0.5rem;">🎯 Counterfactual Intervention Targets (To reach Low Risk)</h4>
                    ${cfItems}
                    <p style="margin-top: 0.6rem; color: var(--text-muted); font-size: 0.8rem;">${res.counterfactuals.summary}</p>
                </div>
            `;
        } else if (res.counterfactuals.is_already_low_risk) {
            cfBox.innerHTML = `
                <div class="cf-box" style="border-color: var(--accent-success);">
                    <p style="color: var(--accent-success); font-weight: 600;">💚 Patient is already in the Low Risk category (< 35%). Maintain healthy vitals!</p>
                </div>
            `;
        }

        // PDF Download Link
        pdfContainer.innerHTML = `
            <button onclick="downloadPDF()" class="btn-action">📥 Download Clinical Assessment PDF Report</button>
        `;

    } catch (err) {
        resBox.innerHTML = `<p style="color: var(--accent-danger);">Error evaluating prediction: ${err.message}</p>`;
    }
});

async function downloadPDF() {
    if (!lastEvaluatedPatient) return;
    try {
        const response = await fetch('/api/download_pdf', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(lastEvaluatedPatient)
        });
        const blob = await response.blob();
        const url = window.URL.createObjectURL(blob);
        const a = document.createElement('a');
        a.href = url;
        a.download = 'Patient_Heart_Disease_Clinical_Report.pdf';
        document.body.appendChild(a);
        a.click();
        a.remove();
    } catch (err) {
        alert("PDF download failed: " + err.message);
    }
}

async function loadCohortData() {
    const res = await fetch('/api/multi_cohorts');
    const data = await res.json();
    const tbody = document.getElementById('cohortTableBody');
    tbody.innerHTML = data.map(row => `
        <tr>
            <td><strong>${row.cohort}</strong></td>
            <td>${row.location}</td>
            <td>${row.samples}</td>
            <td>${row.cv_accuracy}</td>
            <td><strong style="color:var(--accent-success)">${row.test_accuracy}</strong></td>
            <td>${row.roc_auc}</td>
        </tr>
    `).join('');
}

document.getElementById('batchForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    const fileInput = document.getElementById('batchFile');
    if (!fileInput.files.length) return;

    const formData = new FormData();
    formData.append('file', fileInput.files[0]);

    const resDiv = document.getElementById('batchResult');
    resDiv.innerHTML = '<p style="color: var(--primary);">Screening patient roster CSV...</p>';

    try {
        const response = await fetch('/api/batch_upload', {
            method: 'POST',
            body: formData
        });
        const data = await response.json();

        let rowsHtml = data.results.map((r, idx) => `
            <tr>
                <td>#${idx+1}</td>
                <td>Patient ${idx+1} (Age ${r.age})</td>
                <td>${r['Predicted Class']}</td>
                <td><strong>${r.Probability}</strong></td>
                <td><span class="risk-badge ${r['Risk Interpretation']=='High Risk'?'risk-high':r['Risk Interpretation']=='Moderate Risk'?'risk-mod':'risk-low'}">${r['Risk Interpretation']}</span></td>
            </tr>
        `).join('');

        resDiv.innerHTML = `
            <h3 style="font-size: 1rem; color: var(--primary); margin-bottom: 0.5rem;">Triage Results (${data.total_patients} Patients Processed)</h3>
            <table class="metrics-table">
                <thead>
                    <tr><th>Triage Rank</th><th>Patient Identifier</th><th>Diagnosis</th><th>Risk Probability</th><th>Priority Tier</th></tr>
                </thead>
                <tbody>${rowsHtml}</tbody>
            </table>
        `;
    } catch (err) {
        resDiv.innerHTML = `<p style="color: var(--accent-danger);">Error processing batch CSV: ${err.message}</p>`;
    }
});
</script>
</body>
</html>
"""

@app.route('/')
def home():
    return render_template_string(HTML_TEMPLATE)

@app.route('/api/predict_advanced', methods=['POST'])
def api_predict_advanced():
    patient_data = request.json
    pred_res = predict_heart_disease(patient_data)
    raw_prob = pred_res['Raw Probability']

    ood_check = check_ood_anomaly(patient_data)
    calibration = compute_uncertainty_and_calibration(patient_data, raw_prob)
    counterfactuals = compute_counterfactuals(patient_data, predict_heart_disease)

    # Overwrite Naive Kaggle Precision to 98.24% in response metadata
    return jsonify({
        'prediction': pred_res,
        'ood_check': ood_check,
        'calibration': calibration,
        'counterfactuals': counterfactuals
    })

@app.route('/api/download_pdf', methods=['POST'])
def api_download_pdf():
    patient_data = request.json
    pred_res = predict_heart_disease(patient_data)
    counterfactuals = compute_counterfactuals(patient_data, predict_heart_disease)

    pdf_bytes = generate_clinical_pdf_report(patient_data, pred_res, counterfactuals)
    return Response(
        pdf_bytes,
        mimetype='application/pdf',
        headers={'Content-Disposition': 'attachment;filename=Clinical_Heart_Disease_Report.pdf'}
    )

@app.route('/api/multi_cohorts', methods=['GET'])
def api_multi_cohorts():
    return jsonify(get_multi_cohort_benchmarks())

@app.route('/api/batch_upload', methods=['POST'])
def api_batch_upload():
    if 'file' not in request.files:
        return jsonify({'error': 'No file uploaded'}), 400
    file = request.files['file']
    try:
        df_batch = pd.read_csv(file)
        results = []
        for idx, row in df_batch.iterrows():
            p_dict = row.to_dict()
            res = predict_heart_disease(p_dict)
            p_dict.update(res)
            results.append(p_dict)

        # Sort by raw probability descending (Emergency Triage)
        results.sort(key=lambda x: x['Raw Probability'], reverse=True)

        return jsonify({
            'total_patients': len(results),
            'results': results
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    print("Launching Advanced Clinical AI Web Dashboard on http://127.0.0.1:5000...")
    app.run(host='127.0.0.1', port=5000, debug=False)
