import streamlit as st

# =========================================================
# MULTI RESTAURANT MENU SYSTEM – VERSI CANTIK
# =========================================================

st.set_page_config(
    page_title="Multi Restaurant Menu",
    page_icon="🍽️",
    layout="wide"
)

# CSS Gaya Sendiri
st.markdown("""
<style>
    .main { background-color: #fff9f5; }
    h1, h2, h3 { color: #e67e22; font-family: 'Segoe UI', sans-serif; }
    .resto-card {
        background: linear-gradient(135deg, #fff8f0, #ffe8d6);
        padding: 25px;
        border-radius: 16px;
        border-left: 5px solid #e67e22;
        margin-bottom: 25px;
    }
    .menu-item {
        padding: 14px 18px;
        border-radius: 10px;
        margin-bottom: 10px;
        background-color: #ffffff;
        border: 1px solid #ffebd8;
        transition: 0.2s;
    }
    .menu-item:hover {
        background-color: #fff7ee;
        border-left: 4px solid #e67e22;
    }
    .price {
        font-size: 18px;
        font-weight: bold;
        color: #27ae60;
    }
    .divider-line {
        height: 3px;
        background: linear-gradient(90deg, #e67e22, #f39c12, #e67e22);
        border-radius: 2px;
        margin: 20px 0;
    }
</style>
""", unsafe_allow_html=True)

# Pangkalan Data Restoran
restoran = [
    {
        "id": 1,
        "nama": "Restoran Seri Makanan",
        "lokasi": "Johor Bahru, Johor",
        "telefon": "+60137254042",
        "gambar_logo": "",
        "menu": [
            {"nama": "Nasi Lemak", "harga": 3.50, "gambar": ""},
            {"nama": "Nasi Goreng Kampung", "harga": 5.00, "gambar": ""},
            {"nama": "Ayam Goreng Berempah", "harga": 4.00, "gambar": ""},
            {"nama": "Teh Tarik", "harga": 2.50, "gambar": ""}
        ]
    },
    {
        "id": 2,
        "nama": "Warung Selera",
        "lokasi": "Skudai, Johor",
        "telefon": "+6019 876 5432",
        "gambar_logo": "",
        "menu": [
            {"nama": "Mee Goreng Mamak", "harga": 4.50, "gambar": ""},
            {"nama": "Lontong Kuah Lodeh", "harga": 3.00, "gambar": ""},
            {"nama": "Satay Ayam", "harga": 0.60, "gambar": ""},
            {"nama": "Kopi O Panas", "harga": 2.00, "gambar": ""}
        ]
    }
]

# Tajuk Utama
st.markdown("""
<h1 style='text-align: center;'>🍽️ Multi Restaurant Menu System</h1>
<p style='text-align: center; font-size: 18px; color: #666;'>Pilih restoran & lihat menu dengan mudah</p>
<div class='divider-line'></div>
""", unsafe_allow_html=True)

# Pilih Restoran
pilihan_nama = [r["nama"] for r in restoran]
restoran_pilihan = st.selectbox("🏷️ Pilih Restoran", pilihan_nama)

# Papar Maklumat Restoran
for r in restoran:
    if r["nama"] == restoran_pilihan:
        st.markdown(f"""
        <div class='resto-card'>
            <h2>{r['nama']}</h2>
            <p style='font-size: 17px;'>📍 <strong>Lokasi:</strong> {r['lokasi']}</p>
            <p style='font-size: 17px;'>📞 <strong>Hubungi:</strong> {r['telefon']}</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("<h3>📜 Menu Makanan</h3>", unsafe_allow_html=True)
        
        for m in r["menu"]:
            col1, col2 = st.columns([4, 1])
            with col1:
                st.markdown(f"<p style='font-size: 17px; margin:0;'>🍽️ {m['nama']}</p>", unsafe_allow_html=True)
            with col2:
                st.markdown(f"<p class='price' style='margin:0;'>RM {m['harga']:.2f}</p>", unsafe_allow_html=True)
        
        st.markdown("<div class='divider-line'></div>", unsafe_allow_html=True)
        
        # Butang WhatsApp
        nombor_tel = r['telefon'].replace(" ", "").replace("+", "")
        st.markdown(f"""
        <a href='https://wa.me/{nombor_tel}' target='_blank' style='text-decoration: none;'>
        <button style='background-color:#25d366; color:white; border:none; padding:12px 24px; 
        border-radius:8px; font-size:16px; cursor:pointer;'>📲 Pesan Melalui WhatsApp</button>
        </a>
        """, unsafe_allow_html=True)
