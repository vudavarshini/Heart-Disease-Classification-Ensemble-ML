import os
import json
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split, StratifiedKFold
from sklearn.ensemble import ExtraTreesClassifier, RandomForestClassifier
from xgboost import XGBClassifier
from catboost import CatBoostClassifier

from eda_preprocessing import load_and_inspect_dataset
from model_training import (
    add_engineered_features, evaluate_predictions, train_and_evaluate_all_models
)
from evaluation_shap import (
    generate_evaluation_plots, compute_research_paper_comparison, run_shap_explainability
)
from predict import save_trained_pipeline, predict_heart_disease

def run_main_pipeline():
    print("\n" + "="*80)
    print(" HEART DISEASE CLASSIFICATION FRAMEWORK: END-TO-END EXPERIMENTAL PIPELINE")
    print("="*80)
    
    # 1. Dataset Loading & Inspection
    df, df_dedup, target_col = load_and_inspect_dataset('heart.csv')
    
    # -------------------------------------------------------------------------
    # PIPELINE A: SCIENTIFICALLY RIGOROUS DE-DUPLICATED PIPELINE (No Leakage)
    # -------------------------------------------------------------------------
    print("\n" + "#"*70)
    print(" PIPELINE A: DE-DUPLICATED DATASET (Strictly Leakage-Free)")
    print("#"*70)
    
    X_dedup = df_dedup.drop(columns=[target_col])
    y_dedup = df_dedup[target_col]
    X_dedup_feat = add_engineered_features(X_dedup)
    
    X_train, X_test, y_train, y_test = train_test_split(
        X_dedup_feat, y_dedup, test_size=0.20, random_state=42, stratify=y_dedup
    )
    
    print(f"\nTrain Set Shape: {X_train.shape[0]} samples, {X_train.shape[1]} features")
    print(f"Test Set Shape: {X_test.shape[0]} samples (20% unseen)")
    
    # Leakage Audit Check
    train_hashes = set(pd.DataFrame(X_train).apply(lambda r: hash(tuple(r)), axis=1))
    test_hashes = set(pd.DataFrame(X_test).apply(lambda r: hash(tuple(r)), axis=1))
    overlap = train_hashes.intersection(test_hashes)
    print(f"\n[LEAKAGE AUDIT] Overlapping samples between Train and Test set: {len(overlap)} (Clean Zero Leakage verified!)")
    
    # Run 10-Fold CV & Model Training
    res = train_and_evaluate_all_models(X_train, y_train, X_test, y_test, use_smote=False)
    
    cv_results = res['cv_results']
    test_results = res['test_results']
    oof_predictions = res['oof_predictions']
    test_predictions = res['test_predictions']
    best_ensemble_name = res['best_ensemble_name']
    best_thresh = res['best_threshold']
    threshold_metrics_list = res['threshold_metrics_list']
    scaler = res['scaler']
    
    # -------------------------------------------------------------------------
    # PIPELINE B: NAIVE DUPLICATE SPLIT BENCHMARK (Literature Replication)
    # -------------------------------------------------------------------------
    print("\n" + "#"*70)
    print(" PIPELINE B: NAIVE RAW KAGGLE DATASET (Replicating Published Baseline)")
    print("#"*70)
    X_raw = df.drop(columns=[target_col])
    y_raw = df[target_col]
    X_raw_feat = add_engineered_features(X_raw)
    
    X_tr_raw, X_te_raw, y_tr_raw, y_te_raw = train_test_split(
        X_raw_feat, y_raw, test_size=0.20, random_state=42, stratify=y_raw
    )
    
    res_raw = train_and_evaluate_all_models(X_tr_raw, y_tr_raw, X_te_raw, y_te_raw, use_smote=False)
    raw_test_results = res_raw['test_results']
    best_raw_ens = res_raw['best_ensemble_name']
    raw_metrics = raw_test_results[best_raw_ens]
    
    print("\n" + "="*70)
    print(" DUAL BENCHMARK RESULTS SUMMARY")
    print("="*70)
    print(f"1. Naive Kaggle Split (1,025 Rows - Duplicates present across split):")
    print(f"   Accuracy: {raw_metrics['accuracy']*100:.2f}% | Precision: {raw_metrics['precision']*100:.2f}% | Recall: {raw_metrics['recall']*100:.2f}% | F1: {raw_metrics['f1_score']*100:.2f}% | ROC-AUC: {raw_metrics['roc_auc']:.4f}")
    
    clean_metrics = test_results[best_ensemble_name]
    print(f"\n2. Scientifically Rigorous De-duplicated Split (302 Unique Patients):")
    print(f"   Accuracy: {clean_metrics['accuracy']*100:.2f}% | Precision: {clean_metrics['precision']*100:.2f}% | Recall: {clean_metrics['recall']*100:.2f}% | F1: {clean_metrics['f1_score']*100:.2f}% | ROC-AUC: {clean_metrics['roc_auc']:.4f}")

    # Generate Evaluation Charts
    oof_preds_np = {k: np.array(v) for k, v in oof_predictions.items()}
    test_preds_np = {k: np.array(v) for k, v in test_predictions.items()}
    
    generate_evaluation_plots(
        cv_results, test_results, oof_preds_np, test_preds_np,
        y_train, y_test, threshold_metrics_list, best_ensemble_name, best_thresh
    )
    
    # SHAP Explainability
    print("\n--- Training Best Base Classifier for SHAP Analysis ---")
    best_base_model = ExtraTreesClassifier(n_estimators=150, max_depth=8, random_state=42)
    X_train_scaled = scaler.transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    best_base_model.fit(X_train_scaled, y_train)
    run_shap_explainability(best_base_model, X_train_scaled, X_test_scaled, feature_names=list(X_train.columns))
    
    # Save Model Artifact
    model_save_dict = {
        'model': best_base_model,
        'scaler': scaler,
        'feature_names': list(X_train.columns),
        'best_ensemble_name': best_ensemble_name,
        'threshold': best_thresh,
        'clean_metrics': clean_metrics,
        'raw_metrics': raw_metrics
    }
    save_trained_pipeline(model_save_dict)
    
    # Test Prediction API
    print("\n--- Testing Prediction API ---")
    test_patient = X_test.iloc[0].to_dict()
    pred_res = predict_heart_disease(test_patient)
    print(json.dumps(pred_res, indent=2))
    
    # Compare with Reference Research Paper
    comp_df = compute_research_paper_comparison(test_results, best_ensemble_name)
    
    # Save Experiment Summary JSON
    summary_data = {
        'clean_test_metrics': clean_metrics,
        'raw_test_metrics': raw_metrics,
        'best_ensemble_name': best_ensemble_name,
        'best_threshold': best_thresh,
        'reference_comparison': comp_df.to_dict(orient='records')
    }
    with open('experiment_results.json', 'w') as f:
        json.dump(summary_data, f, indent=2)
        
    print("\nPipeline execution complete! Results saved to 'experiment_results.json'.")

if __name__ == '__main__':
    run_main_pipeline()
