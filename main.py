import os
import json
import zipfile
import pandas as pd
from kaggle.api.kaggle_api_extended import KaggleApi

DATASET = "gymprathap/synthetic-kubernetes-and-istio-logs"
DOWNLOAD_DIR = "k8s_logs_dataset"
OUTPUT_JSON = "k8s_logs_json.json"

def download_kaggle_dataset():
    api = KaggleApi()
    api.authenticate()
    print("Downloading Kaggle dataset…")
    api.dataset_download_files(DATASET, path=DOWNLOAD_DIR, unzip=False)
    print("Download complete.")

def extract_zip_files(root):
    for file in os.listdir(root):
        if file.endswith(".zip"):
            print(f"Extracting {file}…")
            with zipfile.ZipFile(os.path.join(root, file), "r") as z:
                z.extractall(root)
            print(f"Extracted: {file}")

def convert_csv_to_json(csv_path, json_path):
    print(f"Reading CSV file: {csv_path}")
    df = pd.read_csv(csv_path)

    print(f"Converting to JSON array with {len(df)} records")
    records = df.to_dict(orient='records')

    with open(json_path, 'w', encoding='utf-8') as f:
        json.dump(records, f, indent=2)
    print(f"JSON output saved to: {json_path}")

if __name__ == "__main__":
    os.makedirs(DOWNLOAD_DIR, exist_ok=True)

    download_kaggle_dataset()
    extract_zip_files(DOWNLOAD_DIR)

    csv_file_path = os.path.join(DOWNLOAD_DIR, "k8s_app_logs_1000.csv")
    if os.path.exists(csv_file_path):
        convert_csv_to_json(csv_file_path, OUTPUT_JSON)
    else:
        print(f"CSV file not found at {csv_file_path}. Check extraction.")
