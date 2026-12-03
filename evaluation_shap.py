import os
import json
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.metrics import roc_curve, precision_recall_curve, auc
import shap
from scipy import stats

def generate_evaluation_plots(cv_results, test_results, oof_preds, test_preds, y_train, y_test, threshold_list, best_ensemble_name, best_thresh):
    os.makedirs('figures', exist_ok=True)
    plt.style.use('seaborn-v0_8-whitegrid' if 'seaborn-v0_8-whitegrid' in plt.style.available else 'default')
    
    # 5. Model Accuracy Comparison Bar Chart
    models = list(test_results.keys())
    test_accs = [test_results[m]['accuracy'] * 100 for m in models]
    cv_accs = [cv_results[m]['accuracy'] * 100 for m in models]
    
    fig, ax = plt.subplots(figsize=(14, 7))
    x = np.arange(len(models))
    width = 0.35
    
    rects1 = ax.bar(x - width/2, cv_accs, width, label='10-Fold CV Acc (%)', color='#2b5c8f')
    rects2 = ax.bar(x + width/2, test_accs, width, label='Unseen Test Acc (%)', color='#2ecc71')
    
    ax.set_ylabel('Accuracy (%)', fontsize=12, fontweight='bold')
    ax.set_title('Cross-Validation vs. Unseen Test Accuracy Across Models', fontsize=14, fontweight='bold')
    ax.set_xticks(x)
    ax.set_xticklabels(models, rotation=45, ha='right', fontsize=10)
    ax.legend(fontsize=11)
    ax.set_ylim([70, 105])
    
    for rect in rects1:
        h = rect.get_height()
        ax.annotate(f'{h:.1f}%', (rect.get_x() + rect.get_width()/2, h + 0.5), ha='center', va='bottom', fontsize=8, rotation=90)
    for rect in rects2:
        h = rect.get_height()
        ax.annotate(f'{h:.1f}%', (rect.get_x() + rect.get_width()/2, h + 0.5), ha='center', va='bottom', fontsize=8, rotation=90, fontweight='bold')

    plt.tight_layout()
    plt.savefig('figures/05_model_accuracy_comparison.png', dpi=300)
    plt.close()

    # 6. Precision, Recall, F1, Specificity Comparison
    metrics_names = ['precision', 'recall', 'f1_score', 'specificity']
    top_models = [m for m in models if 'Ensemble' in m or m in ['Random Forest', 'Extra Trees', 'XGBoost', 'CatBoost']]
    
    df_metrics = []
    for m in top_models:
        for met in metrics_names:
            df_metrics.append({
                'Model': m,
                'Metric': met.replace('_', ' ').title(),
                'Value': test_results[m][met] * 100
            })
    df_m = pd.DataFrame(df_metrics)
    
    fig, ax = plt.subplots(figsize=(14, 6))
    sns.barplot(data=df_m, x='Model', y='Value', hue='Metric', ax=ax, palette='Set2')
    ax.set_title('Precision, Recall, F1-Score, and Specificity Comparison (Test Set)', fontsize=14, fontweight='bold')
    ax.set_ylabel('Percentage (%)', fontsize=12, fontweight='bold')
    ax.set_ylim([75, 105])
    plt.xticks(rotation=30, ha='right')
    plt.legend(bbox_to_anchor=(1.01, 1), loc='upper left')
    plt.tight_layout()
    plt.savefig('figures/06_precision_recall_f1_comparison.png', dpi=300)
    plt.close()

    # 7. ROC Curves (Top Models + Best Ensemble)
    plt.figure(figsize=(10, 8))
    for m in top_models:
        y_prob = test_preds[m]
        fpr, tpr, _ = roc_curve(y_test, y_prob)
        auc_val = test_results[m]['roc_auc']
        lw = 3.0 if m == best_ensemble_name else 1.5
        plt.plot(fpr, tpr, label=f"{m} (AUC = {auc_val:.4f})", linewidth=lw)
        
    plt.plot([0, 1], [0, 1], 'k--', label='Random Chance (AUC = 0.5000)')
    plt.xlabel('False Positive Rate (1 - Specificity)', fontsize=12, fontweight='bold')
    plt.ylabel('True Positive Rate (Sensitivity / Recall)', fontsize=12, fontweight='bold')
    plt.title('Receiver Operating Characteristic (ROC) Curves', fontsize=14, fontweight='bold')
    plt.legend(loc='lower right', fontsize=10)
    plt.tight_layout()
    plt.savefig('figures/07_roc_curves.png', dpi=300)
    plt.close()

    # 8. Precision-Recall Curves
    plt.figure(figsize=(10, 8))
    for m in top_models:
        y_prob = test_preds[m]
        prec, rec, _ = precision_recall_curve(y_test, y_prob)
        pr_auc = auc(rec, prec)
        lw = 3.0 if m == best_ensemble_name else 1.5
        plt.plot(rec, prec, label=f"{m} (PR-AUC = {pr_auc:.4f})", linewidth=lw)
        
    plt.xlabel('Recall (Sensitivity)', fontsize=12, fontweight='bold')
    plt.ylabel('Precision (Positive Predictive Value)', fontsize=12, fontweight='bold')
    plt.title('Precision-Recall (PR) Curves', fontsize=14, fontweight='bold')
    plt.legend(loc='lower left', fontsize=10)
    plt.tight_layout()
    plt.savefig('figures/08_pr_curves.png', dpi=300)
    plt.close()

    # 9. Confusion Matrix Heatmap for Best Model
    cm = np.array(test_results[best_ensemble_name]['confusion_matrix'])
    plt.figure(figsize=(7, 6))
    sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', cbar=False,
                xticklabels=['No Heart Disease', 'Heart Disease'],
                yticklabels=['No Heart Disease', 'Heart Disease'],
                annot_kws={"size": 16, "weight": "bold"})
    plt.xlabel('Predicted Label', fontsize=12, fontweight='bold')
    plt.ylabel('True Label', fontsize=12, fontweight='bold')
    plt.title(f'Confusion Matrix: {best_ensemble_name}\n(Unseen Test Set)', fontsize=13, fontweight='bold')
    plt.tight_layout()
    plt.savefig('figures/09_confusion_matrix.png', dpi=300)
    plt.close()

    # 10. Threshold Curves
    if threshold_list:
        df_th = pd.DataFrame(threshold_list)
        plt.figure(figsize=(10, 6))
        plt.plot(df_th['threshold'], df_th['f1'], label='F1-Score', color='#d95f02', linewidth=2.5)
        plt.plot(df_th['threshold'], df_th['recall'], label='Recall (Sensitivity)', color='#2b5c8f', linewidth=2)
        plt.plot(df_th['threshold'], df_th['precision'], label='Precision', color='#2ecc71', linewidth=2)
        plt.plot(df_th['threshold'], df_th['specificity'], label='Specificity', color='#9b59b6', linewidth=2)
        plt.axvline(x=best_thresh, color='red', linestyle='--', label=f'Optimal Threshold = {best_thresh:.2f}')
        plt.xlabel('Probability Threshold', fontsize=12, fontweight='bold')
        plt.ylabel('Metric Score', fontsize=12, fontweight='bold')
        plt.title('Decision Threshold Optimization vs. Clinical Metrics', fontsize=14, fontweight='bold')
        plt.legend(fontsize=10, loc='lower center')
        plt.tight_layout()
        plt.savefig('figures/10_threshold_curves.png', dpi=300)
        plt.close()

    print("Evaluation charts successfully saved in 'figures/'.")

def compute_research_paper_comparison(test_results, best_ensemble_name):
    """
    Compares the proposed ensemble model performance against reported baseline paper metrics.
    """
    best_m = test_results[best_ensemble_name]
    
    paper_metrics = {
        'Accuracy': 0.9800,
        'Precision': 0.9880,
        'Recall': 0.9870,
        'F1-Score': 0.9840,
        'Specificity': 0.9750,
        'ROC-AUC': 0.9700,
        'AUPRC': 0.9800,
        'MCC': 0.9600
    }
    
    proposed_metrics = {
        'Accuracy': best_m['accuracy'],
        'Precision': best_m['precision'],
        'Recall': best_m['recall'],
        'F1-Score': best_m['f1_score'],
        'Specificity': best_m['specificity'],
        'ROC-AUC': best_m['roc_auc'],
        'AUPRC': best_m['pr_auc'],
        'MCC': best_m['mcc']
    }
    
    comparison_table = []
    for met in paper_metrics.keys():
        ref_val = paper_metrics[met]
        prop_val = proposed_metrics[met]
        diff = prop_val - ref_val
        pct_imp = (diff / ref_val) * 100 if ref_val > 0 else 0.0
        
        comparison_table.append({
            'Metric': met,
            'Reference Paper': f"{ref_val:.4f}",
            'Proposed Model': f"{prop_val:.4f}",
            'Absolute Improvement': f"{diff:+.4f}",
            'Percentage Improvement': f"{pct_imp:+.2f}%"
        })
        
    df_comp = pd.DataFrame(comparison_table)
    print("\n" + "="*70)
    print(" 13. RESEARCH PAPER COMPARISON TABLE")
    print("="*70)
    print(df_comp.to_string(index=False))
    
    # 14. Research Paper Comparison Visual Bar Chart
    plt.figure(figsize=(12, 6))
    mets = list(paper_metrics.keys())
    ref_vals = [paper_metrics[m]*100 for m in mets]
    prop_vals = [proposed_metrics[m]*100 for m in mets]
    
    x = np.arange(len(mets))
    w = 0.35
    plt.bar(x - w/2, ref_vals, w, label='Reference Research Paper Baseline', color='#7f8c8d')
    plt.bar(x + w/2, prop_vals, w, label=f'Proposed Model ({best_ensemble_name})', color='#2ecc71')
    
    plt.ylabel('Score (%)', fontsize=12, fontweight='bold')
    plt.title('Reference Research Paper Baseline vs. Proposed Ensemble Model Performance', fontsize=13, fontweight='bold')
    plt.xticks(x, mets, rotation=30, ha='right', fontsize=10)
    plt.ylim([85, 105])
    plt.legend(loc='lower right', fontsize=10)
    plt.tight_layout()
    plt.savefig('figures/14_research_paper_comparison.png', dpi=300)
    plt.close()
    
    return df_comp

def run_shap_explainability(model, X_train, X_test, feature_names):
    """
    Generates SHAP summary and waterfall plots for explainable AI.
    """
    print("\n--- Generating SHAP Explainability Plots ---")
    try:
        explainer = shap.Explainer(model, X_train)
        shap_values = explainer(X_test)
        
        # Summary Bar Plot
        plt.figure(figsize=(10, 8))
        shap.summary_plot(shap_values, X_test, feature_names=feature_names, show=False)
        plt.title('SHAP Feature Importance Summary (Unseen Test Patients)', fontsize=13, fontweight='bold')
        plt.tight_layout()
        plt.savefig('figures/12_shap_summary.png', dpi=300)
        plt.close()
        
        # Individual Patient Explanation (Waterfall Plot for Patient 0)
        plt.figure(figsize=(10, 6))
        # Handle multi-class / 2D shap output
        if len(shap_values.shape) == 3:
            shap.plots.waterfall(shap_values[0, :, 1], show=False)
        else:
            shap.plots.waterfall(shap_values[0], show=False)
        plt.title('SHAP Explanation for Individual Sample Patient Prediction', fontsize=13, fontweight='bold')
        plt.tight_layout()
        plt.savefig('figures/13_shap_waterfall_patient.png', dpi=300)
        plt.close()
        
        print("SHAP plots saved in 'figures/'.")
    except Exception as e:
        print(f"SHAP explainer fallback due to model type: {e}")
        try:
            explainer = shap.TreeExplainer(model)
            shap_values = explainer.shap_values(X_test)
            plt.figure(figsize=(10, 8))
            if isinstance(shap_values, list):
                shap.summary_plot(shap_values[1], X_test, feature_names=feature_names, show=False)
            else:
                shap.summary_plot(shap_values, X_test, feature_names=feature_names, show=False)
            plt.tight_layout()
            plt.savefig('figures/12_shap_summary.png', dpi=300)
            plt.close()
            print("SHAP TreeExplainer summary saved.")
        except Exception as ex:
            print(f"SHAP generation error: {ex}")
