import streamlit as st

# =========================================================
# MULTI RESTAURANT MENU SYSTEM – V6
# Ciri: Tampilan 3D | Klik Menu Masuk Troli | Hantar ke WhatsApp
# =========================================================

st.set_page_config(
    page_title="Multi Restaurant Menu",
    page_icon="🍽️",
    layout="wide"
)

# =========================================================
# DATA RESTORAN
# =========================================================

restoran = [
    {
        "id": 1,
        "nama": "Restoran Seri Makanan",
        "tagline": "Rasa Tradisi Warisan Kita 🍛",
        "lokasi": "Johor Bahru, Johor",
        "telefon": "+60137254042",
        "pemilik": "En. Ahmad",
        "gambar_utama": "https://images.unsplash.com/photo-1517248135467-4c7edcad34c4?w=800",
        "menu": [
            {"nama": "Nasi Lemak", "harga": 3.50, "gambar": "https://images.unsplash.com/photo-1601050690117-94f5f6fa8bd6?w=200"},
            {"nama": "Nasi Goreng Kampung", "harga": 5.00, "gambar": "https://images.unsplash.com/photo-1603133872878-684f208fb84b?w=200"},
            {"nama": "Ayam Goreng Berempah", "harga": 4.00, "gambar": "https://images.unsplash.com/photo-1598103442097-8b7446f7e518?w=200"},
            {"nama": "Teh Tarik", "harga": 2.50, "gambar": "https://images.unsplash.com/photo-1556679343-c7306c1976bc?w=200"}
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
# CSS TAMPILAN 3D
# =========================================================

st.markdown("""
<style>
    .main {
        background: linear-gradient(135deg, #fff9f5, #ffe8d6, #fff3e0);
        min-height: 100vh;
    }

    h1, h2, h3 {
        color: #e67e22;
        font-family: 'Segoe UI', sans-serif;
    }

    .judul-3d {
        text-align: center;
        font-size: 48px;
        font-weight: bold;
        color: #e67e22;
        text-shadow:
            1px 1px 0 #d35400,
            2px 2px 0 #d35400,
            3px 3px 10px rgba(0,0,0,0.15);
        margin-bottom: 10px;
    }

    .sub-3d {
        text-align: center;
        font-size: 20px;
        color: #7f8c8d;
        text-shadow: 1px 1px 3px rgba(0,0,0,0.08);
    }

    .resto-card-3d {
        background: white;
        border-radius: 20px;
        overflow: hidden;
        box-shadow:
            0 10px 30px rgba(0,0,0,0.08),
            0 5px 15px rgba(230, 126, 34, 0.1);
        transition: 0.4s ease;
        transform: perspective(1000px) rotateX(0deg);
        margin-bottom: 25px;
    }

    .resto-card-3d:hover {
        transform: perspective(1000px) rotateX(3deg) translateY(-8px);
        box-shadow:
            0 20px 40px rgba(0,0,0,0.12),
            0 10px 20px rgba(230, 126, 34, 0.2);
    }

    .resto-img-3d {
        width: 100%;
        height: 200px;
        object-fit: cover;
    }

    .resto-info-3d {
        padding: 22px;
    }

    .resto-nama-3d {
        font-size: 24px;
        font-weight: bold;
        color: #e67e22;
        text-shadow: 1px 1px 3px rgba(0,0,0,0.1);
        margin-bottom: 8px;
    }

    .menu-card-3d {
        background: white;
        border-radius: 16px;
        padding: 18px;
        margin-bottom: 15px;
        box-shadow:
            0 8px 20px rgba(0,0,0,0.06),
            0 4px 10px rgba(230, 126, 34, 0.08);
        transition: 0.3s ease;
        transform: perspective(800px) translateZ(0);
    }

    .menu-card-3d:hover {
        transform: perspective(800px) translateZ(8px) translateY(-5px);
        box-shadow:
            0 15px 30px rgba(0,0,0,0.1),
            0 8px 15px rgba(230, 126, 34, 0.15);
    }

    .menu-img-3d {
        width: 100%;
        height: 140px;
        object-fit: cover;
        border-radius: 12px;
        margin-bottom: 12px;
    }

    .menu-nama-3d {
        font-size: 18px;
        font-weight: 600;
        color: #2c3e50;
        margin-bottom: 8px;
    }

    .harga-3d {
        font-size: 20px;
        font-weight: bold;
        color: #27ae60;
        text-shadow: 1px 1px 2px rgba(0,0,0,0.08);
    }

    .troli-card-3d {
        background: white;
        border-radius: 20px;
        padding: 20px;
        box-shadow:
            0 10px 30px rgba(0,0,0,0.08),
            0 5px 15px rgba(39, 174, 96, 0.1);
        transition: 0.3s ease;
        transform: perspective(800px) translateZ(0);
    }

    .troli-card-3d:hover {
        transform: perspective(800px) translateZ(10px);
        box-shadow:
            0 18px 40px rgba(0,0,0,0.12),
            0 10px 20px rgba(39, 174, 96, 0.2);
    }

    .item-troli-3d {
        background: linear-gradient(135deg, #f8fff8, #fffdf5);
        border-radius: 12px;
        padding: 12px;
        margin-bottom: 10px;
        box-shadow: inset 0 0 0 1px rgba(39, 174, 96, 0.2);
    }

    .btn-3d {
        border: none;
        padding: 10px 20px;
        border-radius: 10px;
        font-size: 15px;
        font-weight: 600;
        width: 100%;
        box-shadow:
            0 4px 0 #d35400,
            0 8px 15px rgba(0,0,0,0.1);
        transition: 0.2s ease;
    }

    .btn-3d:active {
        transform: translateY(4px);
        box-shadow:
            0 0 0 #d35400,
            0 4px 10px rgba(0,0,0,0.1);
    }

    .btn-whatsapp-3d {
        background-color: #25d366;
        color: white;
        border: none;
        padding: 14px;
        border-radius: 12px;
        font-size: 17px;
        font-weight: bold;
        width: 100%;
        box-shadow:
            0 5px 0 #1ebe57,
            0 10px 25px rgba(37, 211, 102, 0.3);
        transition: 0.2s ease;
    }

    .btn-whatsapp-3d:active {
        transform: translateY(5px);
        box-shadow:
            0 0 0 #1ebe57,
            0 5px 15px rgba(37, 211, 102, 0.35);
    }

    .btn-buang-3d {
        background-color: #e74c3c;
        color: white;
        border: none;
        padding: 6px 12px;
        border-radius: 8px;
        font-size: 13px;
        box-shadow:
            0 3px 0 #c0392b,
            0 6px 10px rgba(0,0,0,0.1);
        transition: 0.2s ease;
    }

    .btn-buang-3d:active {
        transform: translateY(3px);
        box-shadow:
            0 0 0 #c0392b,
            0 3px 8px rgba(0,0,0,0.1);
    }

    .divider-3d {
        height: 4px;
        background: linear-gradient(90deg, #e67e22, #f39c12, #e67e22);
        border-radius: 2px;
        margin: 25px 0;
        box-shadow: 0 2px 5px rgba(0,0,0,0.1);
    }
</style>
""", unsafe_allow_html=True)

# =========================================================
# HALAMAN UTAMA
# =========================================================

if st.session_state.halaman == 'utama':

    st.markdown("""
    <div class='utama-bg'>
        <div class='judul-3d'>🍽️ Multi Restaurant Menu System</div>
        <div class='sub-3d'>Pilih restoran untuk melihat menu dan membuat pesanan</div>
    </div>
    <div class='divider-3d'></div>
    """, unsafe_allow_html=True)

    st.subheader("🏠 Senarai Restoran")

    for r in restoran:
        st.markdown(f"""
        <div class='resto-card-3d'>
            <img src="{r['gambar_utama']}" class='resto-img-3d' alt="Gambar Restoran">
            <div class='resto-info-3d'>
                <div class='resto-nama-3d'>{r['nama']}</div>
                <p style='color:#7f8c8d;'>📍 {r['lokasi']}</p>
                <p style='color:#7f8c8d;'>👤 Pemilik: {r['pemilik']}</p>
                <p style='color:#7f8c8d;'>📞 {r['telefon']}</p>
            </div>
        </div>
        """, unsafe_allow_html=True)

        if st.button(f"📜 Lihat Menu & Pesan", key=f"buka_{r['id']}"):
            buka_restoran(r['id'])

# =========================================================
# HALAMAN RESTORAN & MENU 3D + TROLI + WHATSAPP
# =========================================================

elif st.session_state.halaman == 'restoran':
    r = dapat_restoran(st.session_state.id_restoran)

    if st.button("⬅️ Kembali ke Halaman Utama", key="kembali_utama", type="secondary"):
        kembali_utama()

    st.markdown(f"""
    <div class='judul-3d' style='font-size:36px;'>{r['nama']}</div>
    <div class='sub-3d'>📍 {r['lokasi']} | 📞 {r['telefon']}</div>
    <div class='divider-3d'></div>
    """, unsafe_allow_html=True)

    col_menu, col_troli = st.columns([3, 2])

    with col_menu:
        st.subheader("📜 Menu Makanan")

        for m in r['menu']:
            st.markdown(f"""
            <div class='menu-card-3d'>
                <img src="{m['gambar']}" class='menu-img-3d' alt="{m['nama']}">
                <div class='menu-nama-3d'>🍽️ {m['nama']}</div>
                <div class='harga-3d'>RM {m['harga']:.2f}</div>
            </div>
            """, unsafe_allow_html=True)

            if st.button(f"✅ Tambah ke troli", key=f"menu_{m['nama']}"):
                tambah_ke_troli(m['nama'], m['harga'])
                st.toast(f"✅ {m['nama']} telah ditambah ke troli!", icon="✅")
                st.rerun()

    with col_troli:
        st.markdown("""
        <div class='troli-card-3d'>
            <h3 style='text-align:center;'>🛒 Troli Anda</h3>
        """, unsafe_allow_html=True)

        if len(st.session_state.troli) == 0:
            st.info("Troli kosong. Klik menu untuk menambah pesanan.")
        else:
            jumlah = 0
            for i, item in enumerate(st.session_state.troli):
                st.markdown(f"""
                <div class='item-troli-3d'>
                    <div style='font-weight:600; color:#2c3e50;'>{item['nama']}</div>
                    <div style='color:#27ae60; font-weight:bold;'>RM {item['harga']:.2f}</div>
                </div>
                """, unsafe_allow_html=True)

                col_buang, _ = st.columns([1, 4])
                with col_buang:
                    if st.button(f"❌", key=f"buang_{i}"):
                        buang_dari_troli(i)
                        st.rerun()

                jumlah += item['harga']

            st.markdown("---")
            st.markdown(f"### **Jumlah: RM {jumlah:.2f}**")

            # Bina mesej WhatsApp
            mesej = f"""ASSALAMUALAIKUM, saya ingin membuat pesanan:
━━━━━━━━━━━━━━━━
RESTORAN: {r['nama']}

📋 SENARAI PESANAN:
"""
            for item in st.session_state.troli:
                mesej += f"• {item['nama']} — RM {item['harga']:.2f}\n"
            mesej += f"━━━━━━━━━━━━━━━━\nJUMLAH: RM {jumlah:.2f}"

            nombor = r['telefon'].replace("+", "")
            pautan_whatsapp = f"https://wa.me/{nombor}?text={mesej.replace(' ', '%20').replace('\n', '%0A')}"

            st.markdown(f"""
            <a href="{pautan_whatsapp}" target="_blank">
                <button class='btn-whatsapp-3d'>📲 Hantar Pesanan melalui WhatsApp</button>
            </a>
            """, unsafe_allow_html=True)

            if st.button("🗑️ Kosongkan Troli", type="secondary"):
                kosongkan_troli()
                st.rerun()

        st.markdown("</div>", unsafe_allow_html=True)
