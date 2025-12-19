import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Set page config
st.set_page_config(page_title="In Vivo Pharmacology Dashboard", layout="wide")

# Title and Header
st.title("In Vivo Pharmacology Study Data Dashboard")
st.markdown("""
This dashboard tracks animal usage, welfare metrics, and study outcomes for Oncology and Neuroscience studies.
""")

# Load Data
@st.cache_data
def load_data():
    # Try loading processed data, fallback to raw if not available
    processed_path = os.path.join('data', 'processed', 'cleaned_study_data.csv')
    raw_path = os.path.join('data', 'raw', 'study_data.csv')
    
    if os.path.exists(processed_path):
        return pd.read_csv(processed_path)
    elif os.path.exists(raw_path):
        st.warning("Processed data not found. Loading raw data.")
        return pd.read_csv(raw_path)
    else:
        st.error("No data found. Please run the pipeline first.")
        return None

df = load_data()

if df is not None:
    # Sidebar Filters
    st.sidebar.header("Filters")
    selected_study_type = st.sidebar.multiselect(
        "Select Study Type",
        options=df['StudyType'].unique(),
        default=df['StudyType'].unique()
    )
    
    selected_groups = st.sidebar.multiselect(
        "Select Treatment Groups",
        options=df['Group'].unique(),
        default=df['Group'].unique()
    )

    # Filter DataFrame
    filtered_df = df[
        (df['StudyType'].isin(selected_study_type)) & 
        (df['Group'].isin(selected_groups))
    ]

    # Key Metrics Row
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Total Subjects", filtered_df['SubjectID'].nunique())
    with col2:
        st.metric("Active Studies", filtered_df['StudyID'].nunique())
    with col3:
        avg_weight = filtered_df['Weight_g'].mean()
        st.metric("Avg Weight (g)", f"{avg_weight:.2f}")
    with col4:
        critical_cases = filtered_df[filtered_df['WelfareStatus'] == 'Critical']['SubjectID'].nunique()
        st.metric("Critical Welfare Cases", critical_cases, delta_color="inverse")

    # Visualizations
    st.subheader("Study Outcomes & Welfare")
    
    tab1, tab2, tab3 = st.tabs(["Pharmacokinetics", "Weight Trends", "Welfare Status"])

    with tab1:
        st.markdown("### Concentration vs Time")
        fig_pk, ax_pk = plt.subplots(figsize=(10, 5))
        sns.lineplot(data=filtered_df, x='Timepoint_hr', y='Concentration_ng_mL', hue='Group', style='StudyType', markers=True, ax=ax_pk)
        plt.title("PK Profiles by Group")
        st.pyplot(fig_pk)

    with tab2:
        st.markdown("### Body Weight Changes")
        if 'Weight_Change_Pct' in filtered_df.columns:
            fig_wt, ax_wt = plt.subplots(figsize=(10, 5))
            sns.boxplot(data=filtered_df, x='Group', y='Weight_Change_Pct', hue='StudyType', ax=ax_wt)
            plt.title("Weight Change Distribution (%)")
            st.pyplot(fig_wt)
        else:
            st.info("Weight change data not available. Run the pipeline to generate this metric.")

    with tab3:
        st.markdown("### Welfare Status Distribution")
        welfare_counts = filtered_df['WelfareStatus'].value_counts()
        fig_wel, ax_wel = plt.subplots()
        ax_wel.pie(welfare_counts, labels=welfare_counts.index, autopct='%1.1f%%', startangle=90)
        ax_wel.axis('equal')
        st.pyplot(fig_wel)

    # Data Table
    st.subheader("Raw Data View")
    st.dataframe(filtered_df)

else:
    st.info("Please ensure data is placed in 'data/raw' or 'data/processed'.")
