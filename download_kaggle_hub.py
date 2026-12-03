import kagglehub
import shutil
import os

try:
    print("Downloading johnsmith88/heart-disease-dataset via kagglehub...")
    path = kagglehub.dataset_download("johnsmith88/heart-disease-dataset")
    print("Path to dataset files:", path)
    for root, dirs, files in os.walk(path):
        for f in files:
            if f.endswith('.csv'):
                csv_path = os.path.join(root, f)
                shutil.copy(csv_path, 'heart.csv')
                print(f"Copied {csv_path} to heart.csv")
                with open('heart.csv', 'r') as fp:
                    lines = fp.readlines()
                    print("Rows count:", len(lines)-1)
except Exception as e:
    print("Error downloading via kagglehub:", e)
