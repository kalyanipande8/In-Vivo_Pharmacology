# In Vivo Pharmacology Study Data Analysis
# This script performs statistical analysis on the processed study data.

# Load necessary libraries
# install.packages("tidyverse")
library(tidyverse)

# Define paths
data_path <- "../../data/processed/cleaned_study_data.csv"

# Check if file exists
if (file.exists(data_path)) {
  
  # Load data
  df <- read.csv(data_path)
  
  print("Data loaded successfully.")
  
  # 1. Summary Statistics by Group
  summary_stats <- df %>%
    group_by(Group, StudyType) %>%
    summarise(
      Mean_Weight = mean(Weight_g, na.rm = TRUE),
      SD_Weight = sd(Weight_g, na.rm = TRUE),
      Mean_Toxicity = mean(ToxicityScore, na.rm = TRUE),
      Count = n()
    )
  
  print("Summary Statistics:")
  print(summary_stats)
  
  # 2. Statistical Test: Compare Weight Change between Control and Treatment
  # Assuming 'Weight_Change_Pct' exists from the python pipeline
  if ("Weight_Change_Pct" %in% colnames(df)) {
    print("Performing T-test on Weight Change (Control vs Treatment A)...")
    
    control_group <- df %>% filter(Group == "Control") %>% pull(Weight_Change_Pct)
    treatment_a <- df %>% filter(Group == "Treatment_A") %>% pull(Weight_Change_Pct)
    
    if (length(control_group) > 0 && length(treatment_a) > 0) {
      t_test_result <- t.test(control_group, treatment_a)
      print(t_test_result)
    } else {
      print("Insufficient data for t-test.")
    }
  }
  
} else {
  print("Processed data file not found. Please run the Python pipeline first.")
}
