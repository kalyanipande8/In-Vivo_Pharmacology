# In Vivo Pharmacology Study Data Pipeline

## Project Overview
This project implements an automated data pipeline and visualization dashboard for In Vivo Pharmacology studies. It processes pharmacokinetic (PK) and toxicology data from rodent subjects, providing real-time insights into animal welfare and study outcomes.

## Features
- **Automated ETL Pipeline**: Python scripts to clean, process, and aggregate raw study data.
- **Interactive Dashboard**: Streamlit-based dashboard for visualizing PK profiles, weight trends, and welfare status.
- **Statistical Analysis**: R scripts for performing statistical comparisons between treatment groups.
- **Scalability**: Designed to handle data from 600+ subjects across multiple study types (Oncology, Neuroscience).

## Project Structure
```
.
├── data
│   ├── raw             # Raw input CSV files
│   └── processed       # Cleaned and enriched data
├── src
│   ├── pipeline        # Python ETL scripts
│   ├── dashboard       # Streamlit dashboard application
│   └── analysis        # R scripts for statistical analysis
├── notebooks           # Jupyter notebooks for exploration
├── requirements.txt    # Python dependencies
└── README.md           # Project documentation
```

## Setup & Usage

### Prerequisites
- Python 3.8+
- R (optional, for analysis scripts)

### Installation
1. Install Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```

### Running the Pipeline
Process the raw data to generate cleaned datasets:
```bash
python src/pipeline/etl.py
```

### Launching the Dashboard
Start the interactive dashboard:
```bash
streamlit run src/dashboard/app.py
```

### Running Analysis
Execute the R analysis script (requires R installed):
```bash
Rscript src/analysis/stats.R
```

## Data Description
The pipeline expects a CSV file with the following columns:
- `SubjectID`: Unique identifier for the animal
- `StudyID`: Identifier for the specific study
- `Group`: Treatment group (e.g., Control, Treatment_A)
- `Timepoint_hr`: Time of measurement in hours
- `Concentration_ng_mL`: Drug concentration
- `ToxicityScore`: Observed toxicity score
- `Weight_g`: Body weight in grams
- `WelfareStatus`: Health status (Normal, Monitor, Critical)
- `StudyType`: Therapeutic area (Oncology, Neuroscience)
