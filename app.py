import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os

# =====================================
# KONFIGURASI HALAMAN
# =====================================

st.set_page_config(
    page_title="SPK Smartphone SAW",
    page_icon="📱",
    layout="wide"
)

# =====================================
# CSS
# =====================================

st.markdown("""
<style>

.stApp{
    background-color:#f5f7fa;
}

h1,h2,h3{
    color:#0d6efd;
}

[data-testid="metric-container"]{
    background:white;
    border-radius:12px;
    padding:15px;
    box-shadow:0px 2px 8px rgba(0,0,0,0.1);
}

section[data-testid="stSidebar"]{
    background:#0d6efd;
}

section[data-testid="stSidebar"] *{
    color:white;
}

</style>
""", unsafe_allow_html=True)

# =====================================
# LOGIN
# =====================================

if "login" not in st.session_state:
    st.session_state.login = False

if not st.session_state.login:

    st.title("🔐 LOGIN SPK SMARTPHONE SAW")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):

        if username == "admin" and password == "123":

            st.session_state.login = True
            st.rerun()

        else:
            st.error("Username atau Password Salah")

    st.stop()

# =====================================
# FILE KRITERIA
# =====================================

if not os.path.exists("kriteria.csv"):

    pd.DataFrame({
        "Kriteria":[
            "Harga",
            "RAM",
            "Kamera",
            "Baterai",
            "Memori"
        ],
        "Bobot":[
            0.25,
            0.20,
            0.20,
            0.15,
            0.20
        ],
        "Jenis":[
            "Cost",
            "Benefit",
            "Benefit",
            "Benefit",
            "Benefit"
        ]
    }).to_csv("kriteria.csv", index=False)

# =====================================
# FILE ALTERNATIF
# =====================================

if not os.path.exists("alternatif.csv"):

    pd.DataFrame({
        "Alternatif":[
            "Samsung S24",
            "iPhone 15",
            "Xiaomi 14",
            "Oppo Reno 12",
            "Vivo V40",
            "Infinix GT 20",
            "Poco X6 Pro",
            "Realme GT Neo",
            "Redmi Note 14",
            "Samsung A55",
            "iPhone 14",
            "Vivo V30",
            "Oppo A98",
            "Tecno Camon 30",
            "Infinix Note 40"
        ]
    }).to_csv("alternatif.csv", index=False)

# =====================================
# FILE NILAI
# =====================================

if not os.path.exists("nilai.csv"):

    pd.DataFrame({
        "Alternatif":[
            "Samsung S24",
            "iPhone 15",
            "Xiaomi 14",
            "Oppo Reno 12",
            "Vivo V40",
            "Infinix GT 20",
            "Poco X6 Pro",
            "Realme GT Neo",
            "Redmi Note 14",
            "Samsung A55",
            "iPhone 14",
            "Vivo V30",
            "Oppo A98",
            "Tecno Camon 30",
            "Infinix Note 40"
        ],
        "Harga":[9,8,9,8,8,10,10,9,8,7,7,8,7,8,9],
        "RAM":[8,8,10,8,8,10,10,9,8,8,8,8,8,8,8],
        "Kamera":[10,10,9,8,8,8,8,8,8,8,9,8,7,8,7],
        "Baterai":[8,7,9,8,9,10,9,9,8,8,7,8,8,9,9],
        "Memori":[8,8,10,8,8,8,8,8,8,8,8,8,8,8,8]
    }).to_csv("nilai.csv", index=False)

# =====================================
# LOAD DATA
# =====================================

kriteria = pd.read_csv("kriteria.csv")
alternatif = pd.read_csv("alternatif.csv")
nilai = pd.read_csv("nilai.csv")
# =====================================
# SIDEBAR
# =====================================

st.sidebar.title("📱 SPK SAW")

menu = st.sidebar.radio(
    "PILIH MENU",
    [
        "Dashboard",
        "CRUD Kriteria",
        "CRUD Alternatif",
        "CRUD Nilai",
        "Matriks Keputusan",
        "Normalisasi",
        "Ranking"
    ]
)

if st.sidebar.button("🚪 Logout"):
    st.session_state.login = False
    st.rerun()

# =====================================
# DASHBOARD
# =====================================

if menu == "Dashboard":

    st.title("📱 SPK Pemilihan Smartphone Terbaik")
    st.subheader("Metode SAW")

    col1,col2,col3,col4 = st.columns(4)

    col1.metric("Kriteria", len(kriteria))
    col2.metric("Alternatif", len(alternatif))
    col3.metric("Data Nilai", len(nilai))
    col4.metric("Metode", "SAW")

    st.markdown("---")

    fig, ax = plt.subplots()

    ax.pie(
        kriteria["Bobot"],
        labels=kriteria["Kriteria"],
        autopct="%1.1f%%"
    )

    st.pyplot(fig)
elif menu == "CRUD Kriteria":

    st.header("📋 CRUD Kriteria")

    st.dataframe(kriteria, use_container_width=True)

    st.subheader("Tambah Kriteria")

    nama = st.text_input("Nama Kriteria")
    bobot = st.number_input("Bobot",0.0,1.0,0.1)
    jenis = st.selectbox("Jenis",["Benefit","Cost"])

    if st.button("Tambah Kriteria"):

        baru = pd.DataFrame({
            "Kriteria":[nama],
            "Bobot":[bobot],
            "Jenis":[jenis]
        })

        kriteria = pd.concat([kriteria,baru])
        kriteria.to_csv("kriteria.csv",index=False)

        st.success("Berhasil")
        st.rerun()

elif menu == "CRUD Alternatif":

    st.header("📱 CRUD Alternatif")

    st.subheader("Daftar Smartphone")

    st.dataframe(
        alternatif,
        use_container_width=True
    )

    st.markdown("---")

    # TAMBAH
    st.subheader("➕ Tambah Smartphone")

    nama_hp = st.text_input("Nama Smartphone Baru")

    if st.button("Tambah Smartphone"):

        alternatif = pd.concat([
            alternatif,
            pd.DataFrame({
                "Alternatif":[nama_hp]
            })
        ], ignore_index=True)

        alternatif.to_csv(
            "alternatif.csv",
            index=False
        )

        st.success("Smartphone berhasil ditambahkan")
        st.rerun()

    st.markdown("---")

    # HAPUS
    st.subheader("🗑️ Hapus Smartphone")

    hp_hapus = st.selectbox(
        "Pilih Smartphone",
        alternatif["Alternatif"]
    )

    if st.button("Hapus Smartphone"):

        alternatif = alternatif[
            alternatif["Alternatif"] != hp_hapus
        ]

        alternatif.to_csv(
            "alternatif.csv",
            index=False
        )

        st.success(
            f"{hp_hapus} berhasil dihapus"
        )

        st.rerun()

elif menu == "CRUD Nilai":

    st.header("📊 CRUD Nilai")

    edited = st.data_editor(
        nilai,
        use_container_width=True
    )

    if st.button("Simpan Nilai"):

        edited.to_csv(
            "nilai.csv",
            index=False
        )

        st.success("Berhasil Disimpan")
elif menu == "Matriks Keputusan":

    st.header("🔍 Matriks Keputusan")

    st.dataframe(
        nilai,
        use_container_width=True
    )

elif menu == "Normalisasi":

    st.header("📊 Matriks Normalisasi")

    R = nilai.copy()

    R["Harga"] = min(nilai["Harga"]) / nilai["Harga"]

    R["RAM"] = nilai["RAM"] / max(nilai["RAM"])
    R["Kamera"] = nilai["Kamera"] / max(nilai["Kamera"])
    R["Baterai"] = nilai["Baterai"] / max(nilai["Baterai"])
    R["Memori"] = nilai["Memori"] / max(nilai["Memori"])

    R.insert(
        0,
        "Kode",
        [f"A{i+1}" for i in range(len(R))]
    )

    st.dataframe(
        R.round(4),
        use_container_width=True
    )

elif menu == "Ranking":

    st.header("🏆 Ranking SAW")

    R = nilai.copy()

    R["Harga"] = min(nilai["Harga"]) / nilai["Harga"]

    R["RAM"] = nilai["RAM"] / max(nilai["RAM"])
    R["Kamera"] = nilai["Kamera"] / max(nilai["Kamera"])
    R["Baterai"] = nilai["Baterai"] / max(nilai["Baterai"])
    R["Memori"] = nilai["Memori"] / max(nilai["Memori"])

    bobot = kriteria["Bobot"].tolist()

    skor = (
        R["Harga"] * bobot[0] +
        R["RAM"] * bobot[1] +
        R["Kamera"] * bobot[2] +
        R["Baterai"] * bobot[3] +
        R["Memori"] * bobot[4]
    )

    hasil = pd.DataFrame({
        "Smartphone":nilai["Alternatif"],
        "Nilai SAW":skor
    })

    hasil = hasil.sort_values(
        by="Nilai SAW",
        ascending=False
    )

    st.dataframe(
        hasil,
        use_container_width=True
    )

    st.success(
        f"🏆 Smartphone Terbaik : "
        f"{hasil.iloc[0]['Smartphone']}"
    )

    fig, ax = plt.subplots(
        figsize=(12,5)
    )

    ax.bar(
        hasil["Smartphone"],
        hasil["Nilai SAW"]
    )

    plt.xticks(rotation=45)

    st.pyplot(fig)

    csv = hasil.to_csv(index=False)

    st.download_button(
        "📥 Download Ranking",
        csv,
        "ranking_saw.csv",
        "text/csv"
    )