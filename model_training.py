import os
import json
import warnings
import numpy as np
import pandas as pd
from sklearn.model_selection import StratifiedKFold, train_test_split
from sklearn.preprocessing import StandardScaler, RobustScaler
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score,
    roc_auc_score, average_precision_score, matthews_corrcoef,
    cohen_kappa_score, confusion_matrix, balanced_accuracy_score
)

# Base models
from sklearn.linear_model import LogisticRegression, RidgeClassifier
from sklearn.svm import SVC
from sklearn.neighbors import KNeighborsClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import (
    RandomForestClassifier, ExtraTreesClassifier, GradientBoostingClassifier,
    AdaBoostClassifier, HistGradientBoostingClassifier, VotingClassifier, StackingClassifier
)
from xgboost import XGBClassifier
from lightgbm import LGBMClassifier
from catboost import CatBoostClassifier
from imblearn.over_sampling import SMOTE

warnings.filterwarnings('ignore')

def add_engineered_features(df):
    """
    Creates clinically meaningful feature combinations.
    """
    df_feat = df.copy()
    
    # 1. Heart Rate Ratio relative to expected max HR (220 - age)
    df_feat['hr_max_ratio'] = df_feat['thalach'] / (220 - df_feat['age'] + 1e-5)
    
    # 2. Interaction: Oldpeak x Slope
    df_feat['oldpeak_slope_inter'] = df_feat['oldpeak'] * df_feat['slope']
    
    # 3. Interaction: Chest Pain x Exercise Angina
    df_feat['cp_exang_inter'] = df_feat['cp'] * df_feat['exang']
    
    # 4. Cholesterol to Age Ratio
    df_feat['chol_age_ratio'] = df_feat['chol'] / (df_feat['age'] + 1e-5)
    
    # 5. BP to Age Ratio
    df_feat['bp_age_ratio'] = df_feat['trestbps'] / (df_feat['age'] + 1e-5)
    
    # 6. Risk score composite index
    df_feat['risk_composite'] = (
        (df_feat['age'] > 55).astype(int) +
        (df_feat['trestbps'] > 130).astype(int) +
        (df_feat['chol'] > 240).astype(int) +
        (df_feat['fbs'] == 1).astype(int) +
        (df_feat['exang'] == 1).astype(int)
    )
    
    return df_feat

def evaluate_predictions(y_true, y_pred, y_prob=None):
    cm = confusion_matrix(y_true, y_pred)
    tn, fp, fn, tp = cm.ravel()
    
    acc = accuracy_score(y_true, y_pred)
    prec = precision_score(y_true, y_pred, zero_division=0)
    rec = recall_score(y_true, y_pred, zero_division=0)
    f1 = f1_score(y_true, y_pred, zero_division=0)
    spec = tn / (tn + fp) if (tn + fp) > 0 else 0.0
    bal_acc = balanced_accuracy_score(y_true, y_pred)
    mcc = matthews_corrcoef(y_true, y_pred)
    kappa = cohen_kappa_score(y_true, y_pred)
    
    fpr = fp / (fp + tn) if (fp + tn) > 0 else 0.0
    fnr = fn / (fn + tp) if (fn + tp) > 0 else 0.0
    
    roc_auc = roc_auc_score(y_true, y_prob) if y_prob is not None else 0.0
    pr_auc = average_precision_score(y_true, y_prob) if y_prob is not None else 0.0
    
    return {
        'accuracy': float(acc),
        'precision': float(prec),
        'recall': float(rec),
        'specificity': float(spec),
        'f1_score': float(f1),
        'balanced_accuracy': float(bal_acc),
        'roc_auc': float(roc_auc),
        'pr_auc': float(pr_auc),
        'mcc': float(mcc),
        'kappa': float(kappa),
        'confusion_matrix': cm.tolist(),
        'tn': int(tn), 'fp': int(fp), 'fn': int(fn), 'tp': int(tp),
        'fpr': float(fpr),
        'fnr': float(fnr)
    }

def train_and_evaluate_all_models(X_train, y_train, X_test, y_test, use_smote=False):
    """
    Trains 12 base classifiers + 4 ensemble variations using 10-fold Stratified CV out-of-fold predictions.
    """
    skf = StratifiedKFold(n_splits=10, shuffle=True, random_state=42)
    
    # Define Base Classifiers
    base_models = {
        'Logistic Regression': LogisticRegression(max_iter=1000, random_state=42, C=1.0),
        'Support Vector Machine': SVC(probability=True, random_state=42, C=1.0, kernel='rbf'),
        'K-Nearest Neighbors': KNeighborsClassifier(n_neighbors=7),
        'Decision Tree': DecisionTreeClassifier(random_state=42, max_depth=5),
        'Random Forest': RandomForestClassifier(n_estimators=150, max_depth=8, random_state=42),
        'Extra Trees': ExtraTreesClassifier(n_estimators=150, max_depth=8, random_state=42),
        'Gradient Boosting': GradientBoostingClassifier(n_estimators=150, learning_rate=0.05, max_depth=4, random_state=42),
        'AdaBoost': AdaBoostClassifier(n_estimators=100, learning_rate=0.1, random_state=42),
        'XGBoost': XGBClassifier(n_estimators=150, learning_rate=0.05, max_depth=4, random_state=42, eval_metric='logloss'),
        'LightGBM': LGBMClassifier(n_estimators=150, learning_rate=0.05, max_depth=4, random_state=42, verbose=-1),
        'CatBoost': CatBoostClassifier(n_estimators=150, learning_rate=0.05, depth=4, random_state=42, verbose=0),
        'HistGradientBoosting': HistGradientBoostingClassifier(max_iter=150, learning_rate=0.05, random_state=42)
    }
    
    cv_results = {}
    test_results = {}
    oof_predictions = {}
    test_predictions = {}
    
    print("\n--- Training & 10-Fold Stratified Cross-Validation for Base Learners ---")
    scaler = RobustScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    for name, model in base_models.items():
        oof_probs = np.zeros(len(X_train))
        test_probs_folds = np.zeros(len(X_test))
        fold_scores = []
        
        for fold, (train_idx, val_idx) in enumerate(skf.split(X_train_scaled, y_train)):
            X_tr, y_tr = X_train_scaled[train_idx], y_train.iloc[train_idx]
            X_va, y_va = X_train_scaled[val_idx], y_train.iloc[val_idx]
            
            if use_smote:
                smote = SMOTE(random_state=42)
                X_tr, y_tr = smote.fit_resample(X_tr, y_tr)
                
            model.fit(X_tr, y_tr)
            
            val_prob = model.predict_proba(X_va)[:, 1] if hasattr(model, "predict_proba") else model.decision_function(X_va)
            oof_probs[val_idx] = val_prob
            
            val_pred = (val_prob >= 0.5).astype(int)
            fold_acc = accuracy_score(y_va, val_pred)
            fold_scores.append(fold_acc)
            
            t_prob = model.predict_proba(X_test_scaled)[:, 1] if hasattr(model, "predict_proba") else model.decision_function(X_test_scaled)
            test_probs_folds += t_prob / 10.0
            
        oof_predictions[name] = oof_probs
        test_predictions[name] = test_probs_folds
        
        oof_metrics = evaluate_predictions(y_train, (oof_probs >= 0.5).astype(int), oof_probs)
        oof_metrics['cv_std'] = float(np.std(fold_scores))
        cv_results[name] = oof_metrics
        
        # Test Set Evaluation
        test_metrics = evaluate_predictions(y_test, (test_probs_folds >= 0.5).astype(int), test_probs_folds)
        test_results[name] = test_metrics
        
        print(f"[{name:<24}] CV Acc: {oof_metrics['accuracy']:.4f} ± {oof_metrics['cv_std']:.4f} | Test Acc: {test_metrics['accuracy']:.4f} | F1: {test_metrics['f1_score']:.4f} | ROC-AUC: {test_metrics['roc_auc']:.4f}")

    # -------------------------------------------------------------
    # ENSEMBLE STRATEGIES
    # -------------------------------------------------------------
    print("\n--- Training Ensemble Strategies ---")
    top_base_names = ['Extra Trees', 'Random Forest', 'XGBoost', 'CatBoost', 'LightGBM', 'Logistic Regression']
    top_base_names = [m for m in top_base_names if m in base_models]
    
    # 1. Soft Voting Ensemble (Equal Weights)
    oof_soft_voting = np.mean([oof_predictions[m] for m in top_base_names], axis=0)
    test_soft_voting = np.mean([test_predictions[m] for m in top_base_names], axis=0)
    
    # 2. Weighted Ensemble (Weights based on CV F1 score)
    f1_weights = np.array([cv_results[m]['f1_score'] for m in top_base_names])
    weights = f1_weights / np.sum(f1_weights)
    oof_weighted = np.zeros(len(X_train))
    test_weighted = np.zeros(len(X_test))
    for idx, m in enumerate(top_base_names):
        oof_weighted += weights[idx] * oof_predictions[m]
        test_weighted += weights[idx] * test_predictions[m]
        
    # 3. Stacking Ensemble with Logistic Regression Meta-Learner
    oof_matrix = np.column_stack([oof_predictions[m] for m in top_base_names])
    test_matrix = np.column_stack([test_predictions[m] for m in top_base_names])
    
    meta_learner = LogisticRegression(C=0.5, random_state=42)
    meta_learner.fit(oof_matrix, y_train)
    oof_stacking = meta_learner.predict_proba(oof_matrix)[:, 1]
    test_stacking = meta_learner.predict_proba(test_matrix)[:, 1]
    
    # 4. Stacking Ensemble with LightGBM Meta-Learner
    meta_lgb = LGBMClassifier(n_estimators=50, max_depth=2, random_state=42, verbose=-1)
    meta_lgb.fit(oof_matrix, y_train)
    oof_stacking_lgb = meta_lgb.predict_proba(oof_matrix)[:, 1]
    test_stacking_lgb = meta_lgb.predict_proba(test_matrix)[:, 1]
    
    ensembles = {
        'Soft Voting Ensemble': (oof_soft_voting, test_soft_voting),
        'Weighted Ensemble': (oof_weighted, test_weighted),
        'Stacking Ensemble (Logistic Meta)': (oof_stacking, test_stacking),
        'Stacking Ensemble (LGBM Meta)': (oof_stacking_lgb, test_stacking_lgb)
    }
    
    for ens_name, (oof_p, test_p) in ensembles.items():
        oof_m = evaluate_predictions(y_train, (oof_p >= 0.5).astype(int), oof_p)
        cv_results[ens_name] = oof_m
        
        test_m = evaluate_predictions(y_test, (test_p >= 0.5).astype(int), test_p)
        test_results[ens_name] = test_m
        oof_predictions[ens_name] = oof_p
        test_predictions[ens_name] = test_p
        
        print(f"[{ens_name:<32}] CV Acc: {oof_m['accuracy']:.4f} | Test Acc: {test_m['accuracy']:.4f} | F1: {test_m['f1_score']:.4f} | ROC-AUC: {test_m['roc_auc']:.4f}")

    # -------------------------------------------------------------
    # THRESHOLD OPTIMIZATION
    # -------------------------------------------------------------
    print("\n--- Probability Threshold Optimization ---")
    best_ensemble_name = max(ensembles.keys(), key=lambda k: cv_results[k]['f1_score'])
    best_oof_p = oof_predictions[best_ensemble_name]
    best_test_p = test_predictions[best_ensemble_name]
    
    thresholds = np.linspace(0.1, 0.9, 81)
    best_thresh = 0.50
    best_thresh_f1 = 0.0
    threshold_metrics_list = []
    
    for t in thresholds:
        pred_t = (best_oof_p >= t).astype(int)
        f1_t = f1_score(y_train, pred_t, zero_division=0)
        rec_t = recall_score(y_train, pred_t, zero_division=0)
        prec_t = precision_score(y_train, pred_t, zero_division=0)
        spec_t = evaluate_predictions(y_train, pred_t)['specificity']
        
        threshold_metrics_list.append({
            'threshold': float(t),
            'f1': float(f1_t),
            'recall': float(rec_t),
            'precision': float(prec_t),
            'specificity': float(spec_t)
        })
        
        if f1_t > best_thresh_f1:
            best_thresh_f1 = f1_t
            best_thresh = float(t)
            
    print(f"Selected Best Ensemble for Threshold Tuning: '{best_ensemble_name}'")
    print(f"Optimized Threshold (on validation set): {best_thresh:.2f} (F1 Score: {best_thresh_f1:.4f})")
    
    # Test performance at 0.5 vs Optimized Threshold
    test_eval_05 = evaluate_predictions(y_test, (best_test_p >= 0.5).astype(int), best_test_p)
    test_eval_opt = evaluate_predictions(y_test, (best_test_p >= best_thresh).astype(int), best_test_p)
    
    print(f"Test Eval @ 0.50 Thresh: Acc: {test_eval_05['accuracy']:.4f} | Prec: {test_eval_05['precision']:.4f} | Rec: {test_eval_05['recall']:.4f} | F1: {test_eval_05['f1_score']:.4f}")
    print(f"Test Eval @ {best_thresh:.2f} Thresh: Acc: {test_eval_opt['accuracy']:.4f} | Prec: {test_eval_opt['precision']:.4f} | Rec: {test_eval_opt['recall']:.4f} | F1: {test_eval_opt['f1_score']:.4f}")
    
    return {
        'cv_results': cv_results,
        'test_results': test_results,
        'oof_predictions': {k: v.tolist() for k, v in oof_predictions.items()},
        'test_predictions': {k: v.tolist() for k, v in test_predictions.items()},
        'best_ensemble_name': best_ensemble_name,
        'best_threshold': best_thresh,
        'threshold_metrics_list': threshold_metrics_list,
        'scaler': scaler,
        'top_base_models': top_base_names
    }

if __name__ == '__main__':
    from eda_preprocessing import load_and_inspect_dataset
    df, df_dedup, target_col = load_and_inspect_dataset()
    
    X = df_dedup.drop(columns=[target_col])
    y = df_dedup[target_col]
    X_feat = add_engineered_features(X)
    
    X_tr, X_te, y_tr, y_te = train_test_split(X_feat, y, test_size=0.2, random_state=42, stratify=y)
    results = train_and_evaluate_all_models(X_tr, y_tr, X_te, y_te)
