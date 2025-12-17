import streamlit as st
import pandas as pd
from scoring.scoring_engine import calculate_score

# -------------------------------
# Page config
# -------------------------------
st.set_page_config(
    page_title="Advanced Lead Scoring Agent",
    layout="wide"
)

st.title("🔬 Advanced Lead Scoring Agent")
st.caption("Identification • Enrichment • Propensity Scoring")

# -------------------------------
# File uploader
# -------------------------------
uploaded_file = st.file_uploader(
    "Upload CSV",
    type=["csv"]
)

if uploaded_file is not None:
    try:
        # -------------------------------
        # Read CSV safely
        # -------------------------------
        df = pd.read_csv(uploaded_file)

        # Normalize column names (safety)
        df.columns = [str(c).strip() for c in df.columns]

        # -------------------------------
        # Apply scoring safely
        # -------------------------------
        df["propensity_score"] = df.apply(
            lambda row: calculate_score(row.to_dict()),
            axis=1
        )

        # -------------------------------
        # Rank leads
        # -------------------------------
        df = df.sort_values(
            by="propensity_score",
            ascending=False
        ).reset_index(drop=True)

        df["rank"] = df.index + 1

        # -------------------------------
        # Filters
        # -------------------------------
        min_score = st.slider(
            "Minimum Propensity Score",
            min_value=0,
            max_value=100,
            value=0
        )

        df_filtered = df[df["propensity_score"] >= min_score]

        # -------------------------------
        # Display table
        # -------------------------------
        st.subheader("📊 Ranked Leads")

        st.dataframe(
            df_filtered,
            use_container_width=True
        )

        # -------------------------------
        # Download button
        # -------------------------------
        st.download_button(
            label="⬇️ Download Scored CSV",
            data=df_filtered.to_csv(index=False),
            file_name="scored_leads.csv",
            mime="text/csv"
        )

    except Exception as e:
        st.error("❌ Error processing the uploaded file")
        st.exception(e)

else:
    st.info("📂 Upload a CSV file to begin scoring leads.")
