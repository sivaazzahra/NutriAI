import streamlit as st
import google.generativeai as genai
import streamlit as st
import google.generativeai as genai
import pandas as pd
import matplotlib.pyplot as plt

# Masukkan API Key Gemini
API_KEY = st.secrets["GEMINI_API_KEY"]

# Konfigurasi Gemini
genai.configure(api_key=API_KEY)

# Pilih model Gemini
model = genai.GenerativeModel("gemini-2.5-flash")

# Judul dashboard
st.title("🥗 NutriAI")

st.subheader("Smart Healthy Food Dashboard")

st.info("💡 Aplikasi ini membantu menganalisis kandungan nutrisi makanan menggunakan AI Gemini.")

st.markdown("---")

st.caption("Project UAS - NutriAI")
# Input pengguna
nama = st.text_input("👤 Nama Pengguna")

# Input makanan
makanan = st.text_input("🍽️ Masukkan nama makanan")

if nama:
    st.success(f"Halo, {nama}! 👋")
# Tombol analisis
if st.button("Analisis"):

    prompt = f"""
    Analisis makanan berikut:

    {makanan}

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

    st.write(response.text)

    st.markdown("## 📈 Grafik Nutrisi")

data = {
    "Nutrisi": [
        "Protein",
        "Karbohidrat",
        "Lemak"
    ],
    "Jumlah": [
        15,
        70,
        25
    ]
}

df = pd.DataFrame(data)

fig, ax = plt.subplots()

ax.bar(df["Nutrisi"], df["Jumlah"])

ax.set_title("Grafik Nutrisi")

st.pyplot(fig)