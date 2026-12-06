import streamlit as st

# Konfigurasi halaman
st.set_page_config(
    page_title="Kalkulator Kesehatan: IMT & Kalori",
    page_icon="🩺",
    layout="centered"
)

st.title("🩺 Kalkulator Kesehatan Terpadu")
st.write("Aplikasi penghitung **Indeks Massa Tubuh (IMT/BMI)** dan **Kebutuhan Kalori Harian (BMR & TDEE)**.")

# Membuat tab navigasi
tab1, tab2 = st.tabs(["⚖️ Kalkulator IMT / BMI", "🔥 Kalkulator Kalori (BMR & TDEE)"])

# ==========================================
# TAB 1: KALKULATOR IMT / BMI
# ==========================================
with tab1:
    st.subheader("Hitung Indeks Massa Tubuh (IMT / BMI)")
    
    standar = st.selectbox(
        "Pilih Standar Klasifikasi:",
        ["Kemenkes RI / Asia-Pasifik (Rekomendasi Indonesia)", "WHO Global (Internasional)"]
    )
    
    col1, col2 = st.columns(2)
    with col1:
        berat_bmi = st.number_input("Berat Badan (kg)", min_value=20.0, max_value=300.0, value=60.0, step=0.5, key="bb_bmi")
    with col2:
        tinggi_bmi = st.number_input("Tinggi Badan (cm)", min_value=100.0, max_value=250.0, value=165.0, step=0.5, key="tb_bmi")
        
    if st.button("Hitung IMT / BMI", type="primary", use_container_width=True):
        tinggi_m = tinggi_bmi / 100
        bmi = berat_bmi / (tinggi_m ** 2)
        
        max_normal = 22.9 if "Kemenkes RI" in standar else 24.9
        bb_ideal_min = 18.5 * (tinggi_m ** 2)
        bb_ideal_max = max_normal * (tinggi_m ** 2)
        
        # Penentuan Kategori & Saran
        if "Kemenkes RI" in standar:
            if bmi < 18.5:
                kategori, warna = "Berat Badan Kurang (Underweight)", "info"
                saran = "Disarankan menambah asupan kalori bergizi seimbang dan latihan kekuatan untuk mencapai berat ideal."
            elif bmi <= 22.9:
                kategori, warna = "Normal (Ideal)", "success"
                saran = "Berat badan Anda berada pada rentang ideal. Pertahankan pola makan sehat dan olahraga rutin."
            elif bmi <= 24.9:
                kategori, warna = "Kelebihan Berat Badan (Overweight)", "warning"
                saran = "Mulai perhatikan porsi makan, kurangi gula/lemak jenuh, dan tingkatkan aktivitas kardio."
            elif bmi <= 29.9:
                kategori, warna = "Obesitas Tingkat I", "error"
                saran = "Risiko kesehatan metabolik meningkat. Disarankan mengatur defisit kalori bertahap dan rutin berolahraga."
            else:
                kategori, warna = "Obesitas Tingkat II", "error"
                saran = "Sangat disarankan berkonsultasi dengan dokter atau ahli gizi untuk program penurunan berat badan yang aman."
        else:
            if bmi < 18.5:
                kategori, warna = "Berat Badan Kurang (Underweight)", "info"
                saran = "Disarankan menambah asupan kalori bergizi seimbang untuk mencapai berat ideal."
            elif bmi <= 24.9:
                kategori, warna = "Normal (Ideal)", "success"
                saran = "Berat badan Anda ideal. Pertahankan gaya hidup aktif dan pola makan seimbang."
            elif bmi <= 29.9:
                kategori, warna = "Kelebihan Berat Badan (Pre-obesitas)", "warning"
                saran = "Disarankan menjaga pola makan dan meningkatkan aktivitas fisik untuk mencegah obesitas."
            else:
                kategori, warna = "Obesitas", "error"
                saran = "Disarankan berkonsultasi dengan tenaga medis untuk rencana pengelolaan berat badan."
                
        st.divider()
        st.metric(label="Skor IMT / BMI Anda", value=f"{bmi:.1f}")
        
        if warna == "success":
            st.success(f"**Kategori:** {kategori}")
        elif warna == "info":
            st.info(f"**Kategori:** {kategori}")
        elif warna == "warning":
            st.warning(f"**Kategori:** {kategori}")
        else:
            st.error(f"**Kategori:** {kategori}")
            
        st.info(f"🎯 **Rentang Berat Badan Ideal Anda:** `{bb_ideal_min:.1f} kg – {bb_ideal_max:.1f} kg`")
        st.write(f"**Saran Kesehatan:** {saran}")

# ==========================================
# TAB 2: KALKULATOR KALORI (BMR & TDEE)
# ==========================================
with tab2:
    st.subheader("Hitung Kebutuhan Kalori Harian (BMR & TDEE)")
    
    gender = st.radio("Jenis Kelamin", ["Pria", "Wanita"], horizontal=True)
    
    col3, col4, col5 = st.columns(3)
    with col3:
        usia = st.number_input("Usia (tahun)", min_value=15, max_value=100, value=20)
    with col4:
        berat_cal = st.number_input("Berat (kg)", min_value=30.0, max_value=300.0, value=60.0, step=0.5, key="bb_cal")
    with col5:
        tinggi_cal = st.number_input("Tinggi (cm)", min_value=100.0, max_value=250.0, value=165.0, step=0.5, key="tb_cal")
        
    aktivitas = st.selectbox(
        "Tingkat Aktivitas Harian",
        [
            "Sangat Jarang Olahraga / Pekerjaan kantoran (1.2)",
            "Olahraga Ringan 1–3 hari/minggu (1.375)",
            "Olahraga Sedang 3–5 hari/minggu (1.55)",
            "Olahraga Berat 6–7 hari/minggu (1.725)",
            "Sangat Berat / Atlet / Kerja fisik berat (1.9)"
        ]
    )
    
    if st.button("Hitung Kalori", type="primary", use_container_width=True):
        # Ambil angka pengali dari teks pilihan
        pengali = float(aktivitas.split("(")[1].replace(")", ""))
        
        # Rumus Mifflin-St Jeor
        bmr = (10 * berat_cal) + (6.25 * tinggi_cal) - (5 * usia)
        bmr += 5 if gender == "Pria" else -161
        tdee = bmr * pengali
        
        # Batas aman minimum kalori harian (1200 kkal)
        kalori_defisit = max(1200, int(tdee - 500))
        
        st.divider()
        c1, c2 = st.columns(2)
        c1.metric("BMR (Kalori Dasar)", f"{int(bmr):,} kkal/hari")
        c2.metric("TDEE (Total Harian)", f"{int(tdee):,} kkal/hari")
        
        st.write("### 🎯 Rekomendasi Target Kalori:")
        st.write(f"- **Menurunkan Berat Badan (-500 kkal):** `{kalori_defisit:,} kkal/hari`")
        st.write(f"- **Mempertahankan Berat Badan:** `{int(tdee):,} kkal/hari`")
        st.write(f"- **Menambah Berat Badan (+500 kkal):** `{int(tdee + 500):,} kkal/hari`")
        st.caption("*Perhitungan menggunakan rumus Mifflin-St Jeor sebagai estimasi untuk orang dewasa.")

# Footer
st.divider()
st.caption("⚠️ Catatan: Hasil perhitungan bersifat edukatif dan bukan pengganti saran medis atau ahli gizi. | Tugas PTI 12")
