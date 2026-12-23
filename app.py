import streamlit as st

# =========================================================
# MULTI RESTAURANT MENU SYSTEM – V5
# Ciri: Klik menu masuk troli, butang WhatsApp hantar terus semua pesanan
# =========================================================

st.set_page_config(
    page_title="Multi Restaurant Menu",
    page_icon="🍽️",
    layout="wide"
)

# CSS Gaya
st.markdown("""
<style>
    .main { background-color: #fff9f5; }
    h1, h2, h3 { color: #e67e22; font-family: 'Segoe UI', sans-serif; }
    .card {
        background: linear-gradient(135deg, #fff8f0, #ffe8d6);
        padding: 25px;
        border-radius: 16px;
        border-left: 5px solid #e67e22;
        margin-bottom: 20px;
        transition: 0.3s;
    }
    .card:hover {
        transform: translateY(-3px);
        box-shadow: 0 4px 12px rgba(230, 126, 34, 0.15);
    }
    .menu-card {
        background-color: #ffffff;
        padding: 15px 20px;
        border-radius: 12px;
        border: 2px solid #ffebd8;
        margin-bottom: 12px;
        transition: 0.2s;
    }
    .menu-card:hover {
        border-color: #e67e22;
        background-color: #fff7ee;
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
    .stButton>button {
        background-color: #e67e22;
        color: white;
        border: none;
        padding: 8px 20px;
        border-radius: 8px;
        font-size: 15px;
        width: 100%;
    }
    .stButton>button:hover {
        background-color: #d35400;
    }
    .whatsapp-btn>button {
        background-color: #25d366 !important;
        font-size: 17px !important;
        padding: 12px !important;
    }
    .whatsapp-btn>button:hover {
        background-color: #1ebe57 !important;
    }
    .back-btn>button {
        background-color: #95a5a6;
    }
    .back-btn>button:hover {
        background-color: #7f8c8d;
    }
    .cart-card {
        background-color: #ffffff;
        padding: 15px;
        border-radius: 12px;
        border: 2px solid #27ae60;
    }
    .remove-btn>button {
        background-color: #e74c3c;
        padding: 4px 12px;
        font-size: 13px;
        width: auto;
    }
    .remove-btn>button:hover {
        background-color: #c0392b;
    }
</style>
""", unsafe_allow_html=True)

# =========================================================
# DATA RESTORAN
# =========================================================

restoran = [
    {
        "id": 1,
        "nama": "Restoran Seri Makanan",
        "lokasi": "Johor Bahru, Johor",
        "telefon": "+60137254042",
        "pemilik": "En. Ahmad",
        "menu": [
            {"nama": "Nasi Lemak", "harga": 3.50},
            {"nama": "Nasi Goreng Kampung", "harga": 5.00},
            {"nama": "Ayam Goreng Berempah", "harga": 4.00},
            {"nama": "Teh Tarik", "harga": 2.50}
        ]
    }
]

# =========================================================
# INISIALISASI SESI
# =========================================================

if 'halaman' not in st.session_state:
    st.session_state.halaman = 'utama'
if 'id_restoran' not in st.session_state:
    st.session_state.id_restoran = None
if 'troli' not in st.session_state:
    st.session_state.troli = []

# =========================================================
# FUNGSI
# =========================================================

def buka_restoran(id_restoran):
    st.session_state.id_restoran = id_restoran
    st.session_state.halaman = 'restoran'
    st.rerun()

def kembali_utama():
    st.session_state.halaman = 'utama'
    st.session_state.id_restoran = None
    st.rerun()

def tambah_ke_troli(nama, harga):
    st.session_state.troli.append({"nama": nama, "harga": harga})

def buang_dari_troli(index):
    st.session_state.troli.pop(index)

def kosongkan_troli():
    st.session_state.troli = []

def dapat_restoran(id_restoran):
    for r in restoran:
        if r["id"] == id_restoran:
            return r
    return None

# =========================================================
# HALAMAN UTAMA
# =========================================================

if st.session_state.halaman == 'utama':
    st.markdown("""
    <h1 style='text-align: center;'>🍽️ Multi Restaurant Menu System</h1>
    <p style='text-align: center; font-size: 18px; color: #666;'>Pilih restoran untuk melihat menu</p>
    <div class='divider-line'></div>
    """, unsafe_allow_html=True)

    st.subheader("🏠 Senarai Restoran")

    for r in restoran:
        st.markdown(f"""
        <div class='card'>
        <h3>{r['nama']}</h3>
        <p>📍 {r['lokasi']}</p>
        <p>👤 Pemilik: {r['pemilik']}</p>
        <p>📞 {r['telefon']}</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button(f"📜 Lihat Menu & Pesan", key=f"buka_{r['id']}"):
            buka_restoran(r['id'])

# =========================================================
# HALAMAN RESTORAN & MENU + TROLI + WHATSAPP
# =========================================================

elif st.session_state.halaman == 'restoran':
    r = dapat_restoran(st.session_state.id_restoran)
    
    # Butang Kembali
    if st.button("⬅️ Kembali ke Halaman Utama", key="kembali_utama", type="secondary"):
        kembali_utama()
    
    st.markdown(f"<h2>{r['nama']}</h2>", unsafe_allow_html=True)
    st.write(f"📍 {r['lokasi']}")
    st.markdown("<div class='divider-line'></div>", unsafe_allow_html=True)
    
    # Bahagian Kiri: Menu | Bahagian Kanan: Troli
    col_menu, col_troli = st.columns([3, 2])
    
    with col_menu:
        st.subheader("📜 Menu Makanan")
        for m in r['menu']:
            st.markdown(f"""
            <div class='menu-card'>
                <span style='font-size:17px; font-weight:500;'>🍽️ {m['nama']}</span>
                <span style='float:right;' class='price'>RM {m['harga']:.2f}</span>
            </div>
            """, unsafe_allow_html=True)
            if st.button(f"✅ Tambah ke troli", key=f"menu_{m['nama']}"):
                tambah_ke_troli(m['nama'], m['harga'])
                st.toast(f"✅ {m['nama']} telah ditambah ke troli!", icon="✅")
                st.rerun()
    
    with col_troli:
        st.markdown("<div class='cart-card'>", unsafe_allow_html=True)
        st.subheader("🛒 Troli Anda")
        
        if len(st.session_state.troli) == 0:
            st.info("Troli kosong. Klik menu untuk menambah pesanan.")
        else:
            jumlah = 0
            for i, item in enumerate(st.session_state.troli):
                col_nama, col_harga, col_buang = st.columns([3, 2, 1])
                with col_nama:
                    st.write(item['nama'])
                with col_harga:
                    st.write(f"RM {item['harga']:.2f}")
                with col_buang:
                    if st.button("❌", key=f"buang_{i}"):
                        buang_dari_troli(i)
                        st.rerun()
                jumlah += item['harga']
            
            st.markdown("---")
            st.markdown(f"### **Jumlah: RM {jumlah:.2f}**")
            
            # Bina Mesej WhatsApp
            mesej = f"""ASSALAMUALAIKUM, saya ingin membuat pesanan:
━━━━━━━━━━━━━━━━
RESTORAN: {r['nama']}

📋 SENARAI PESANAN:
"""
            for item in st.session_state.troli:
                mesej += f"• {item['nama']} — RM {item['harga']:.2f}\n"
            mesej += f"━━━━━━━━━━━━━━━━\nJUMLAH: RM {jumlah:.2f}"
            
            # Pautan WhatsApp
            nombor = r['telefon'].replace("+", "")
            pautan_whatsapp = f"https://wa.me/{nombor}?text={mesej.replace(' ', '%20').replace('\n', '%0A')}"
            
            st.markdown(f"""
            <a href="{pautan_whatsapp}" target="_blank">
                <button style="width:100%; background-color:#25d366; color:white; border:none; padding:14px; border-radius:8px; font-size:17px; font-weight:bold; cursor:pointer;">
                    📲 Hantar Pesanan melalui WhatsApp
                </button>
            </a>
            """, unsafe_allow_html=True)
            
            if st.button("🗑️ Kosongkan Troli", type="secondary"):
                kosongkan_troli()
                st.rerun()
        
        st.markdown("</div>", unsafe_allow_html=True)
