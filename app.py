import streamlit as st
import google.generativeai as genai
import pandas as pd
import matplotlib.pyplot as plt

# API Key dari Streamlit Secrets (untuk deploy nanti)
API_KEY = st.secrets["GEMINI_API_KEY"]

# Konfigurasi Gemini
genai.configure(api_key=API_KEY)

# Model Gemini
model = genai.GenerativeModel("gemini-2.5-flash")

# =========================
# UI DASHBOARD
# =========================
st.title("🥗 NutriAI")
st.subheader("Smart Healthy Food Dashboard")
st.info("💡 Aplikasi ini membantu menganalisis kandungan nutrisi makanan menggunakan AI Gemini.")
st.markdown("---")

# =========================
# INPUT USER
# =========================
nama = st.text_input("👤 Nama Pengguna")

gender = st.selectbox("🚻 Gender", ["Laki-laki", "Perempuan"])

umur = st.number_input("🎂 Umur", min_value=1, max_value=120)

berat = st.number_input("⚖️ Berat Badan (kg)", min_value=1)

tinggi = st.number_input("📏 Tinggi Badan (cm)", min_value=1)

aktivitas = st.selectbox("🏃‍♂️ Aktivitas Olahraga", ["Tidak Aktif", "Aktif Olahraga"])

makanan = st.text_input("🍽️ Masukkan nama makanan")

# =========================
# GREETING USER
# =========================
if nama:
    st.success(f"Halo, {nama}! 👋")
    st.write(f"""
    **Profil Pengguna:**
    - Gender: {gender}  
    - Umur: {umur} tahun  
    - Berat: {berat} kg  
    - Tinggi: {tinggi} cm  
    - Aktivitas: {aktivitas}
    """)

# =========================
# ANALISIS GEMINI
# =========================
if st.button("Analisis"):

    prompt = f"""
    Analisis makanan berikut berdasarkan data pengguna:

    Nama: {nama}
    Gender: {gender}
    Umur: {umur}
    Berat: {berat} kg
    Tinggi: {tinggi} cm
    Aktivitas: {aktivitas}

    Makanan: {makanan}

    Berikan:
    1. Estimasi kalori
    2. Protein
    3. Karbohidrat
    4. Lemak
    5. Manfaat kesehatan
    6. Saran konsumsi

    Gunakan bahasa Indonesia.
    """

    response = model.generate_content(prompt)

    st.markdown("## 🤖 Hasil Analisis AI")
    st.write(response.text)

    # =========================
    # GRAFIK NUTRISI
    # =========================
    st.markdown("## 📈 Grafik Nutrisi")

    data = {
        "Nutrisi": ["Protein", "Karbohidrat", "Lemak"],
        "Jumlah": [15, 70, 25]
    }

    df = pd.DataFrame(data)

    fig, ax = plt.subplots()
    ax.bar(df["Nutrisi"], df["Jumlah"])

    ax.set_title("Grafik Nutrisi")
    ax.set_ylabel("Jumlah (gram)")

    st.pyplot(fig)

# =========================
# FOOTER
# =========================
st.markdown("---")
st.caption("Project UAS - NutriAI | Streamlit + Gemini AI")