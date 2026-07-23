import streamlit as st
import pandas as pd
import numpy as np

# Konfigurasi Halaman & Layout Wajib di Paling Atas
st.set_page_config(page_title="PaneliQ - Green Crowdfunding", page_icon="☀", layout="wide")

# --- HEADER BRANDING ---
st.title("☀ PaneliQ Platform")
st.markdown("*Platform Securities Crowdfunding (SCF) Khusus Proyek Energi Terbarukan (Solar PV & BESS)*")

# Inisialisasi State Navigasi & Pilihan Proyek di Memory Session
if 'current_page' not in st.session_state:
    st.session_state['current_page'] = "Home"
if 'selected_project' not in st.session_state:
    st.session_state['selected_project'] = None

st.divider()

# --- TOP NAVIGATION BAR (Menu Bejejer di Atas) ---
nav_col1, nav_col2, nav_col3, nav_col4 = st.columns(4)

with nav_col1:
    if st.button("🏠 Home / Dashboard", use_container_width=True):
        st.session_state['current_page'] = "Home"
        st.session_state['selected_project'] = None
with nav_col2:
    if st.button("📈 Marketplace Proyek", use_container_width=True):
        st.session_state['current_page'] = "Marketplace"
        st.session_state['selected_project'] = None
with nav_col3:
    if st.button("💰 Simulasi & Portofolio", use_container_width=True):
        st.session_state['current_page'] = "Simulasi"
        st.session_state['selected_project'] = None
with nav_col4:
    if st.button("🌱 ESG & Impact Tracking", use_container_width=True):
        st.session_state['current_page'] = "ESG"
        st.session_state['selected_project'] = None

st.markdown("---")

# Data Dummy Proyek Konsisten
projects_df = pd.DataFrame({
    "ID": ["SV-001", "SV-002", "SV-003", "SV-004", "SV-005"],
    "Issuer": ["PT Cakra Manufaktur Indonesia", "Hotel Nirwana Group", "Mal Sentosa Prima", "Kawasan Industri Cikande", "PT Tekstil Sejahtera Abadi"],
    "Sektor": ["Manufaktur", "Hotel", "Mal / Retail", "Kawasan Industri", "Manufaktur"],
    "Kapasitas": ["150 kWp + 179 kWh", "900 kWp + 842 kWh", "500 kWp + 639 kWh", "200 kWp + 127 kWh", "200 kWp + 217 kWh"],
    "Target Dana (Rp)": [1760201334, 11112864424, 6405589047, 2336738965, 2302683188],
    "Yield": ["11.5% p.a.", "12.0% p.a.", "11.2% p.a.", "11.8% p.a.", "11.4% p.a."],
    "Tenor": ["10 Tahun", "5 Tahun", "7 Tahun", "7 Tahun", "6 Tahun"],
    "Status": ["Beroperasi", "Beroperasi", "Beroperasi", "Beroperasi", "Beroperasi"]
})


# --- FUNGSI TAMPILAN DETAIL PROYEK ---
def render_project_detail(proj_id):
    proj_data = projects_df[projects_df['ID'] == proj_id].iloc[0]

    if st.button("← Kembali"):
        st.session_state['selected_project'] = None
        st.rerun()

    st.subheader(f"🔍 Detail Proyek: {proj_data['Issuer']}")
    
    d_col1, d_col2 = st.columns(2)
    with d_col1:
        st.markdown(f"- **ID Proyek:** {proj_data['ID']}")
        st.markdown(f"- **Sektor Industri:** {proj_data['Sektor']}")
        st.markdown(f"- **Spesifikasi Aset:** {proj_data['Kapasitas']}")
        st.markdown(f"- **Tenor Pembiayaan:** {proj_data['Tenor']}")
        st.markdown(f"- **Estimasi Imbal Hasil:** {proj_data['Yield']}")
    with d_col2:
        st.markdown(f"- **Target Kebutuhan Dana:** Rp {proj_data['Target Dana (Rp)']:,}")
        st.markdown(f"- **Status Proyek:** {proj_data['Status']}")
        st.markdown("- **Skema Pendanaan:** *Zero-CapEx Power Purchase Agreement (PPA)*")
        st.markdown("- **Mitra Pelaksana (EPC):** Terverifikasi OJK & Kementerian ESDM")

    st.divider()
    st.subheader("💰 Simulasi & Konfirmasi Pendanaan Proyek Ini")
    
    # Pakai text_input agar format ribuan koma/titik bisa ditampilkan custom
    inv_input_str = st.text_input("Masukkan Nominal Patungan (Rp)", value="5,000,000")
    
    # Bersihkan string dari koma/titik untuk diubah jadi angka perhitungan
    try:
        inv_amount = int(inv_input_str.replace(",", "").replace(".", "").replace("Rp", "").strip())
    except:
        inv_amount = 5000000 # Default fallback jika user salah ketik huruf
        
    st.caption(f"Nominal Terbaca Sistem: **Rp {inv_amount:,.0f}**")
    
    rate_val = float(proj_data['Yield'].replace('% p.a.', '')) / 100
    tenor_val = int(proj_data['Tenor'].replace(' Tahun', ''))
    
    cuan_proyeksi = inv_amount * rate_val * tenor_val
    total_terima = inv_amount + cuan_proyeksi

    st.write(f"Estimasi total imbal hasil yang akan Anda terima selama {proj_data['Tenor']}: **Rp {cuan_proyeksi:,.0f}**")
    
    if st.button("🚀 Konfirmasi & Danai Proyek Sekarang", type="primary"):
        st.balloons()
        st.success(f"🎉 Sukses! Anda berhasil mendanai {proj_data['Issuer']} sebesar Rp {inv_amount:,.0f}. Sertifikat efek akan segera diterbitkan melalui KSEI.")


# --- KONDISI HALAMAN 1: HOME ---
if st.session_state['current_page'] == "Home":
    if st.session_state['selected_project'] is None:
        st.subheader("📊 Ringkasan Kinerja Platform (Executive Summary)")
        
        col1, col2, col3, col4 = st.columns(4)
        col1.metric("Total Nilai Proyek Terdanai", "Rp 152.15 M", "+20% QoQ")
        col2.metric("Funding Success Rate", "92%", "Target: 80%")
        col3.metric("Investor Ritel Aktif", "33 Akun", "90 Hari Terakhir")
        col4.metric("Kapasitas Terpasang", "12.25 MWp", "Solar PV & BESS")

        st.subheader("⚡ Proyek Pilihan Utama (Featured Projects)")
        st.markdown("Klik tombol detail pada proyek di bawah ini untuk melihat portofolio secara mendalam:")

        for index, row in projects_df.head(3).iterrows():
            with st.container(border=True):
                h_col1, h_col2, h_col3 = st.columns([3, 2, 1])
                with h_col1:
                    st.markdown(f"### {row['Issuer']}")
                    st.caption(f"Sektor: {row['Sektor']} | Kapasitas: {row['Kapasitas']}")
                with h_col2:
                    st.markdown(f"**Target Dana:** Rp {row['Target Dana (Rp)']:,}")
                    st.markdown(f"**Est. Yield:** {row['Yield']}")
                with h_col3:
                    st.write("")
                    if st.button(f"Lihat Detail", key=f"home_{row['ID']}"):
                        st.session_state['selected_project'] = row['ID']
                        st.rerun()
    else:
        render_project_detail(st.session_state['selected_project'])


# --- KONDISI HALAMAN 2: MARKETPLACE ---
elif st.session_state['current_page'] == "Marketplace":
    if st.session_state['selected_project'] is None:
        st.subheader("📈 Marketplace Efek Berbasis Proyek")
        st.markdown("Pilih dan klik salah satu proyek di bawah ini untuk melihat dokumen *Due Diligence* dan lembar investasi:")

        for index, row in projects_df.iterrows():
            with st.container(border=True):
                col_m1, col_m2, col_m3 = st.columns([3, 2, 1])
                with h_col1 if 'h_col1' in locals() else col_m1: # fallback
                    st.markdown(f"### {row['Issuer']}")
                    st.caption(f"Sektor: {row['Sektor']} | Kapasitas: {row['Kapasitas']}")
                with col_m2:
                    st.markdown(f"**Target Dana:** Rp {row['Target Dana (Rp)']:,}")
                    st.markdown(f"**Est. Yield / Tenor:** {row['Yield']} ({row['Tenor']})")
                with col_m3:
                    st.write("")
                    if st.button(f"Lihat Detail", key=f"market_{row['ID']}"):
                        st.session_state['selected_project'] = row['ID']
                        st.rerun()
    else:
        render_project_detail(st.session_state['selected_project'])


# --- KONDISI HALAMAN 3: SIMULASI & PORTOFOLIO SAYA ---
elif st.session_state['current_page'] == "Simulasi":
    st.subheader("💼 Portofolio Aktif Saya (My Investment Portfolio)")
    st.markdown("Berikut adalah daftar kepemilikan efek berbasis proyek yang saat ini aktif di akun Anda:")

    my_portfolio_df = pd.DataFrame({
        "ID Proyek": ["SV-001", "SV-003"],
        "Nama Issuer": ["PT Cakra Manufaktur Indonesia", "Mal Sentosa Prima"],
        "Sektor": ["Manufaktur", "Mal / Retail"],
        "Nilai Investasi": ["Rp 5,000,000", "Rp 10,000,000"],
        "Est. Yield": ["11.5% p.a.", "11.2% p.a."],
        "Status Dividen": ["Lancar (Performing)", "Lancar (Performing)"]
    })
    st.dataframe(my_portfolio_df, use_container_width=True)

    p_col1, p_col2 = st.columns(2)
    p_col1.metric("Total Modal Tertanam", "Rp 15,000,000", "2 Proyek Aktif")
    p_col2.metric("Estimasi Total Kupon / Tahun", "Rp 1,705,000", "Rata-rata 11.3% p.a.")

    st.divider()
    
    st.subheader("🧮 Kalkulator Simulasi Portofolio Tambahan")
    st.markdown("Ingin merencanakan penambahan modal investasi baru? Gunakan simulasi kalkulator di bawah ini:")
    
    modal_input_str = st.text_input("Rencana Tambahan Modal Disiapkan (Rp)", value="10,000,000")
    try:
        modal_awal = int(modal_input_str.replace(",", "").replace(".", "").replace("Rp", "").strip())
    except:
        modal_awal = 10000000
        
    st.caption(f"Modal Dipilih: **Rp {modal_awal:,.0f}**")
    
    tenor_sim = st.slider("Rencana Tenor (Tahun)", min_value=3, max_value=10, value=5)
    yield_sim = st.slider("Target Rata-rata Yield (% p.a.)", min_value=8.0, max_value=15.0, value=11.5, step=0.5)

    cuan_tahunan = modal_awal * (yield_sim / 100)
    total_akumulasi_cuan = cuan_tahunan * tenor_sim

    sim_col1, sim_col2 = st.columns(2)
    sim_col1.metric("Estimasi Kupon Diterima per Tahun", f"Rp {cuan_tahunan:,.0f}")
    sim_col2.metric(f"Total Imbal Hasil ({tenor_sim} Tahun)", f"Rp {total_akumulasi_cuan:,.0f}")


# --- KONDISI HALAMAN 4: ESG & IMPACT ---
elif st.session_state['current_page'] == "ESG":
    st.subheader("🌱 Dampak Lingkungan & ESG Real-Time")
    
    col_e1, col_e2 = st.columns(2)
    col_e1.metric("Total Emisi Karbon Terhindarkan", "12,480 Ton CO2", "Setara 500,000 Pohon")
    col_e2.metric("Total Kapasitas Hijau Terbiayai", "12.25 MWp", "100% Energi Bersih C&I")
    
    st.markdown("Grafik akumulasi penurunan emisi karbon kumulatif dari seluruh portofolio proyek aktif PaneliQ.")
    chart_data = pd.DataFrame(np.random.randint(800, 1500, size=(12, 1)), columns=['Ton CO2 Saved'], index=["Jan", "Feb", "Mar", "Apr", "Mei", "Jun", "Jul", "Ags", "Sep", "Okt", "Nov", "Des"])
    st.line_chart(chart_data)


# Footer Minimalis
st.divider()
st.caption("PaneliQ v2.5 - Berizin & Diawasi OJK (POJK No. 57/2020) | Final Exam AKWP2014")