import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.preprocessing import StandardScaler, RobustScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer

# Create figures directory
os.makedirs('figures', exist_ok=True)

def load_and_inspect_dataset(filepath='heart.csv'):
    print("="*60)
    print(" 1. DATASET ANALYSIS & INSPECTION")
    print("="*60)
    df = pd.read_csv(filepath)
    print(f"Original Dataset Shape: {df.shape[0]} rows, {df.shape[1]} columns")
    print("\nColumns and Data Types:")
    print(df.dtypes)
    print("\nMissing Values per Column:")
    print(df.isnull().sum())
    
    # Target column identification
    target_col = 'target' if 'target' in df.columns else df.columns[-1]
    print(f"\nTarget Column identified: '{target_col}'")
    print("Target Distribution:")
    print(df[target_col].value_counts(normalize=False))
    print(df[target_col].value_counts(normalize=True).map(lambda x: f"{x:.2%}"))
    
    # Duplicate Analysis
    exact_duplicates = df.duplicated().sum()
    print(f"\nExact Duplicate Rows: {exact_duplicates} ({exact_duplicates/len(df):.2%})")
    
    # Features excluding target
    feature_cols = [c for c in df.columns if c != target_col]
    dup_patients = df.duplicated(subset=feature_cols).sum()
    print(f"Duplicate Patient Feature Records (ignoring target): {dup_patients}")
    
    # Create De-duplicated Dataset
    df_dedup = df.drop_duplicates(subset=feature_cols).copy()
    print(f"\nDe-duplicated Dataset Shape: {df_dedup.shape[0]} rows, {df_dedup.shape[1]} columns")
    print("De-duplicated Target Distribution:")
    print(df_dedup[target_col].value_counts(normalize=False))
    print(df_dedup[target_col].value_counts(normalize=True).map(lambda x: f"{x:.2%}"))
    
    # Descriptive Statistics
    print("\nDescriptive Statistics (De-duplicated Dataset):")
    print(df_dedup.describe().T)
    
    # Generate EDA Figures
    generate_eda_plots(df, df_dedup, target_col)
    
    return df, df_dedup, target_col

def generate_eda_plots(df, df_dedup, target_col):
    plt.style.use('seaborn-v0_8-whitegrid' if 'seaborn-v0_8-whitegrid' in plt.style.available else 'default')
    palette = sns.color_palette("deep")
    
    # 1. Target Distribution Comparison
    fig, ax = plt.subplots(1, 2, figsize=(12, 5))
    sns.countplot(data=df, x=target_col, ax=ax[0], palette=['#2b5c8f', '#d95f02'])
    ax[0].set_title('Raw Kaggle Dataset (1,025 Rows)\nTarget Distribution', fontsize=12, fontweight='bold')
    ax[0].set_xticklabels(['No Disease (0)', 'Heart Disease (1)'])
    for p in ax[0].patches:
        ax[0].annotate(f'{int(p.get_height())} ({p.get_height()/len(df):.1%})', 
                        (p.get_x() + p.get_width() / 2., p.get_height() / 2),
                        ha='center', va='center', fontsize=11, color='white', fontweight='bold')

    sns.countplot(data=df_dedup, x=target_col, ax=ax[1], palette=['#2b5c8f', '#d95f02'])
    ax[1].set_title('De-duplicated Unique Patients (302 Rows)\nTarget Distribution', fontsize=12, fontweight='bold')
    ax[1].set_xticklabels(['No Disease (0)', 'Heart Disease (1)'])
    for p in ax[1].patches:
        ax[1].annotate(f'{int(p.get_height())} ({p.get_height()/len(df_dedup):.1%})', 
                        (p.get_x() + p.get_width() / 2., p.get_height() / 2),
                        ha='center', va='center', fontsize=11, color='white', fontweight='bold')

    plt.tight_layout()
    plt.savefig('figures/01_target_distribution.png', dpi=300)
    plt.close()
    
    # 2. Feature Distributions
    num_cols = ['age', 'trestbps', 'chol', 'thalach', 'oldpeak']
    num_cols = [c for c in num_cols if c in df_dedup.columns]
    
    fig, axes = plt.subplots(2, 3, figsize=(15, 10))
    axes = axes.flatten()
    for idx, col in enumerate(num_cols):
        sns.histplot(data=df_dedup, x=col, hue=target_col, kde=True, ax=axes[idx], palette=['#2b5c8f', '#d95f02'], element='step')
        axes[idx].set_title(f'Distribution of {col}', fontsize=11, fontweight='bold')
    
    # Hide empty 6th subplot
    if len(num_cols) < 6:
        axes[5].set_visible(False)
        
    plt.tight_layout()
    plt.savefig('figures/02_feature_distributions.png', dpi=300)
    plt.close()
    
    # 3. Correlation Heatmap
    plt.figure(figsize=(12, 10))
    corr = df_dedup.corr()
    mask = np.triu(np.ones_like(corr, dtype=bool))
    sns.heatmap(corr, mask=mask, annot=True, fmt=".2f", cmap='coolwarm', vmin=-1, vmax=1, linewidths=0.5)
    plt.title('Feature Correlation Matrix (De-duplicated Dataset)', fontsize=14, fontweight='bold')
    plt.tight_layout()
    plt.savefig('figures/03_correlation_heatmap.png', dpi=300)
    plt.close()
    
    # 4. Duplicate Record Analysis Visual
    fig, ax = plt.subplots(figsize=(8, 5))
    categories = ['Total Raw Rows', 'Duplicate Records', 'Unique Patient Records']
    values = [len(df), df.duplicated().sum(), len(df_dedup)]
    colors = ['#2b5c8f', '#e74c3c', '#2ecc71']
    bars = ax.bar(categories, values, color=colors, width=0.5)
    ax.set_title('Kaggle Heart Disease Dataset Duplicate Analysis', fontsize=13, fontweight='bold')
    ax.set_ylabel('Number of Samples')
    for bar in bars:
        yval = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2, yval + 15, f'{yval}', ha='center', va='bottom', fontweight='bold', fontsize=11)
    plt.tight_layout()
    plt.savefig('figures/04_duplicate_analysis.png', dpi=300)
    plt.close()
    
    print("\nEDA plots saved to 'figures/' directory.")

def get_preprocessing_pipeline(num_cols, cat_cols):
    num_pipeline = Pipeline([
        ('imputer', SimpleImputer(strategy='median')),
        ('scaler', RobustScaler())
    ])
    
    cat_pipeline = Pipeline([
        ('imputer', SimpleImputer(strategy='most_frequent')),
        ('encoder', OneHotEncoder(handle_unknown='ignore', sparse_output=False))
    ])
    
    preprocessor = ColumnTransformer(
        transformers=[
            ('num', num_pipeline, num_cols),
            ('cat', cat_pipeline, cat_cols)
        ],
        remainder='passthrough'
    )
    return preprocessor

if __name__ == '__main__':
    load_and_inspect_dataset()
