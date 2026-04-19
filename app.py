import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("💰 AI Finance Tracker (Real Dataset)")

uploaded_file = st.file_uploader("Upload your CSV file", type=["csv"])

if uploaded_file:

    # Load data safely
    df = pd.read_csv(uploaded_file)

    st.subheader("📄 Data Preview")
    st.write(df.head())

    st.subheader("📊 Columns in Dataset")
    st.write(list(df.columns))

    # Try to find numeric column automatically
    numeric_cols = df.select_dtypes(include=['float64', 'int64']).columns

    if len(numeric_cols) == 0:
        st.error("❌ No numeric column found for analysis")
    else:
        amount_col = numeric_cols[0]

        st.success(f"Using '{amount_col}' for analysis")

        # Summary
        st.subheader("📈 Basic Statistics")
        st.write(df[amount_col].describe())

        # If category-like column exists
        categorical_cols = df.select_dtypes(include=['object']).columns

        if len(categorical_cols) > 0:
            category_col = categorical_cols[0]

            st.subheader("📊 Category-wise Analysis")

            grouped = df.groupby(category_col)[amount_col].sum().sort_values(ascending=False)

            st.write(grouped)

            # Plot
            fig, ax = plt.subplots()
            grouped.head(10).plot(kind='bar', ax=ax)
            st.pyplot(fig)

        else:
            st.warning("No category column found for grouping")

else:
    st.info("👆 Upload a CSV file to start")