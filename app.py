import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Dashboard Data Siswa", layout="wide")

st.title("📊 Dashboard Analisis Data Siswa")

# Upload file
uploaded_file = st.file_uploader("Upload file Excel", type=["xlsx"])

if uploaded_file is not None:
    df = pd.read_excel(uploaded_file)

    st.subheader("📄 Data Preview")
    st.dataframe(df)

    # Info data
    st.subheader("📌 Informasi Data")
    st.write("Jumlah baris:", df.shape[0])
    st.write("Jumlah kolom:", df.shape[1])

    # Statistik deskriptif
    st.subheader("📈 Statistik Deskriptif")
    st.write(df.describe())

    # Pilih kolom numerik
    numeric_columns = df.select_dtypes(include=["int64", "float64"]).columns.tolist()

    if numeric_columns:
        selected_column = st.selectbox("Pilih kolom untuk visualisasi", numeric_columns)

        # Histogram
        st.subheader("📊 Histogram")
        fig1, ax1 = plt.subplots()
        ax1.hist(df[selected_column], bins=10)
        ax1.set_xlabel(selected_column)
        ax1.set_ylabel("Frekuensi")
        st.pyplot(fig1)

        # Bar chart (rata-rata per kolom)
        st.subheader("📉 Bar Chart (Rata-rata)")
        mean_values = df[numeric_columns].mean()

        fig2, ax2 = plt.subplots()
        ax2.bar(mean_values.index, mean_values.values)
        ax2.set_xticklabels(mean_values.index, rotation=90)
        ax2.set_ylabel("Rata-rata")
        st.pyplot(fig2)

        # Line chart
        st.subheader("📈 Line Chart")
        st.line_chart(df[selected_column])

        # Pie chart (distribusi kategori jika nilai unik < 10)
        if df[selected_column].nunique() <= 10:
            st.subheader("🥧 Pie Chart")
            value_counts = df[selected_column].value_counts()

            fig3, ax3 = plt.subplots()
            ax3.pie(value_counts, labels=value_counts.index, autopct='%1.1f%%')
            st.pyplot(fig3)

        # Korelasi
        st.subheader("🔗 Heatmap Korelasi")
        corr = df[numeric_columns].corr()

        fig4, ax4 = plt.subplots()
        cax = ax4.matshow(corr)
        fig4.colorbar(cax)
        ax4.set_xticks(range(len(corr.columns)))
        ax4.set_yticks(range(len(corr.columns)))
        ax4.set_xticklabels(corr.columns, rotation=90)
        ax4.set_yticklabels(corr.columns)
        st.pyplot(fig4)

else:
    st.info("Silakan upload file Excel terlebih dahulu.")