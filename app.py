import streamlit as st
import pandas as pd
import plotly.express as px

# ===============================
# KONFIGURASI HALAMAN
# ===============================
st.set_page_config(
    page_title="Aflahul Data Analytics Dashboard",
    page_icon="📊",
    layout="wide"
)

# ===============================
# HEADER
# ===============================
st.title("📊 Aflahul Data Analytics Dashboard")
st.markdown("### Dashboard Analisis Data Interaktif")
st.write("Silakan upload file CSV untuk mulai melakukan analisis data.")

# ===============================
# UPLOAD FILE
# ===============================
uploaded_file = st.file_uploader(
    "Upload File CSV",
    type=["csv"]
)

if uploaded_file is None:
    st.warning("Silakan upload dataset terlebih dahulu.")
    st.stop()

# Membaca data
df = pd.read_csv(uploaded_file)

# ===============================
# SIDEBAR
# ===============================
st.sidebar.title("Informasi Dataset")

st.sidebar.write(f"Jumlah Baris : {df.shape[0]}")
st.sidebar.write(f"Jumlah Kolom : {df.shape[1]}")

# ===============================
# DATASET
# ===============================
st.header("📄 Dataset")

st.dataframe(df)

# ===============================
# TIPE DATA
# ===============================
st.header("📌 Informasi Kolom")

info = pd.DataFrame({
    "Kolom": df.columns,
    "Tipe Data": df.dtypes.astype(str)
})

st.dataframe(info)

# ===============================
# STATISTIK
# ===============================
st.header("📈 Statistik Deskriptif")

st.dataframe(df.describe(include="all"))

# ===============================
# MISSING VALUE
# ===============================
st.header("🔍 Missing Value")

missing = pd.DataFrame({
    "Kolom": df.columns,
    "Missing": df.isnull().sum()
})

st.dataframe(missing)

# ===============================
# KOLOM NUMERIK
# ===============================
numeric_cols = df.select_dtypes(include=["number"]).columns.tolist()

# ===============================
# HISTOGRAM
# ===============================
if len(numeric_cols) > 0:

    st.header("📊 Histogram")

    kolom = st.selectbox(
        "Pilih Kolom",
        numeric_cols
    )

    fig = px.histogram(
        df,
        x=kolom,
        nbins=20,
        title=f"Histogram {kolom}"
    )

    st.plotly_chart(fig, use_container_width=True)

# ===============================
# SCATTER PLOT
# ===============================
if len(numeric_cols) >= 2:

    st.header("📉 Scatter Plot")

    col1 = st.selectbox(
        "Sumbu X",
        numeric_cols,
        key="x"
    )

    col2 = st.selectbox(
        "Sumbu Y",
        numeric_cols,
        index=1,
        key="y"
    )

    fig2 = px.scatter(
        df,
        x=col1,
        y=col2,
        title=f"{col1} vs {col2}"
    )

    st.plotly_chart(fig2, use_container_width=True)

# ===============================
# HEATMAP KORELASI
# ===============================
if len(numeric_cols) > 1:

    st.header("🔥 Heatmap Korelasi")

    corr = df[numeric_cols].corr()

    fig3 = px.imshow(
        corr,
        text_auto=True,
        color_continuous_scale="Blues",
        title="Korelasi Antar Variabel"
    )

    st.plotly_chart(fig3, use_container_width=True)

# ===============================
# DOWNLOAD DATASET
# ===============================
st.header("⬇ Download Dataset")

csv = df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download CSV",
    data=csv,
    file_name="hasil_analisis.csv",
    mime="text/csv"
)

# ===============================
# FOOTER
# ===============================
st.markdown("---")
st.markdown(
    "<center><h4>Aflahul Data Analytics Dashboard</h4>"
    "<p>Dibuat menggunakan Python & Streamlit</p></center>",
    unsafe_allow_html=True
)
