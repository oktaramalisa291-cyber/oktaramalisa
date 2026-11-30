import streamlit as st
import pandas as pd
from database import koneksi

def tampilkan_menu():
    st.sidebar.title("📦 Manajemen Barang")

    pilihan = st.sidebar.selectbox(
        "Pilih Menu",
        ["Beranda", "Daftar Barang", "Tambah Barang", "Logout"]
    )

    if pilihan == "Beranda":
        st.title("Halaman Beranda")
        st.success("Selamat Datang, " + st.session_state["username"])

    elif pilihan == "Daftar Barang":
        st.title("Daftar Barang")
        try:
            db = koneksi()
            data = pd.read_sql("SELECT * FROM barang", db)
            st.dataframe(data, use_container_width=True)
            st.write("Jumlah Barang:", len(data))
            db.close()
        except Exception as e:
            st.error("Gagal mengambil data barang:")
            st.write(e)

    elif pilihan == "Tambah Barang":
        st.title("Tambah Barang")

        with st.form("form_tambah_barang"):
            nama_barang = st.text_input("Nama Barang")
            kategori = st.selectbox("Kategori", ["Elektronik", "Alat Tulis", "Perabot", "Lainnya"])
            stok = st.number_input("Stok", min_value=0, step=1)
            harga = st.number_input("Harga", min_value=0, step=1000)
            simpan = st.form_submit_button("Simpan Barang")

            if simpan:
                if nama_barang.strip() == "" or harga <= 0:
                    st.warning("Nama barang dan harga harus diisi!")
                else:
                    try:
                        db = koneksi()
                        cursor = db.cursor()
                        cursor.execute(
                            "INSERT INTO barang (nama_barang, kategori, stok, harga) VALUES (%s, %s, %s, %s)",
                            (nama_barang, kategori, int(stok), int(harga))
                        )
                        db.commit()
                        cursor.close()
                        db.close()
                        st.success("Barang berhasil disimpan!")
                    except Exception as e:
                        st.error("Gagal menyimpan barang:")
                        st.write(e)

    elif pilihan == "Logout":
        st.session_state["login"] = False
        st.session_state["username"] = ""
        st.rerun()
