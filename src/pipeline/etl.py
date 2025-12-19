import pandas as pd
import numpy as np
import os

def process_data(input_path, output_path):
    """
    Reads raw study data, performs cleaning and feature engineering,
    and saves the processed data.
    """
    print(f"Loading data from {input_path}...")
    try:
        df = pd.read_csv(input_path)
    except FileNotFoundError:
        print("Error: Input file not found.")
        return

    # 1. Data Cleaning
    # Ensure numeric columns are valid
    numeric_cols = ['Concentration_ng_mL', 'ToxicityScore', 'Weight_g']
    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors='coerce')
    
    df.dropna(subset=numeric_cols, inplace=True)

    # 2. Feature Engineering
    # Calculate % Weight Change from baseline (Timepoint 0) for each subject
    # First, get baseline weights
    baseline_weights = df[df['Timepoint_hr'] == 0][['SubjectID', 'Weight_g']].rename(columns={'Weight_g': 'Baseline_Weight'})
    df = df.merge(baseline_weights, on='SubjectID', how='left')
    
    df['Weight_Change_Pct'] = ((df['Weight_g'] - df['Baseline_Weight']) / df['Baseline_Weight']) * 100

    # 3. Aggregations
    # Calculate AUC (Area Under Curve) for PK data (Trapezoidal rule approximation)
    # Simplified: Just grouping by Subject and taking mean concentration for this demo
    pk_summary = df.groupby('SubjectID')['Concentration_ng_mL'].mean().reset_index(name='Mean_Concentration')
    
    # Merge summary back if needed, or just keep the enriched dataframe
    
    print("Data processing complete.")
    print(f"Processed {len(df)} records.")

    # Save to processed folder
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df.to_csv(output_path, index=False)
    print(f"Saved processed data to {output_path}")

if __name__ == "__main__":
    # Define paths relative to the script or project root
    # Assuming script is run from project root
    raw_data_path = os.path.join('data', 'raw', 'study_data.csv')
    processed_data_path = os.path.join('data', 'processed', 'cleaned_study_data.csv')
    
    process_data(raw_data_path, processed_data_path)
