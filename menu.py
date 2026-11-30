import streamlit as st
import pandas as pd
from database import koneksi

def tampilkan_menu():
    st.sidebar.title("Aplikasi Manajemen Barang 📦")

    pilihan = st.sidebar.selectbox(
        "Pilih Menu",
        ["Beranda", "Tambah Data", "Simpan Data", "Lihat Data", "Logout"]
    )

    # =========================
    # BERANDA
    # =========================
    if pilihan == "Beranda":
        st.title("Aplikasi Manajemen Barang 📦")
        st.success("Selamat Datang, " + st.session_state["username"] + "!")
        st.write("Aplikasi ini digunakan untuk mencatat dan melihat data barang.")
        st.write("Gunakan menu di samping: Tambah Data, Simpan Data, dan Lihat Data.")

    # =========================
    # TAMBAH DATA (isi form saja)
    # =========================
    elif pilihan == "Tambah Data":
        st.title("Tambah Data Barang")

        nama_barang = st.text_input("Nama Barang", key="input_nama")
        kategori = st.selectbox(
            "Kategori",
            ["Elektronik", "Alat Tulis", "Perabot", "Lainnya"],
            key="input_kategori"
        )
        stok = st.number_input("Stok", min_value=0, step=1, key="input_stok")
        harga = st.number_input("Harga", min_value=0, step=1000, key="input_harga")

        if st.button("Siapkan Data"):
            if nama_barang.strip() == "" or harga <= 0:
                st.warning("Nama barang dan harga harus diisi!")
            else:
                st.session_state["draft"] = {
                    "nama_barang": nama_barang,
                    "kategori": kategori,
                    "stok": int(stok),
                    "harga": int(harga),
                }
                st.success("Data sudah disiapkan. Buka menu 'Simpan Data' untuk menyimpannya ke database.")

    # =========================
    # SIMPAN DATA (INSERT ke database)
    # =========================
    elif pilihan == "Simpan Data":
        st.title("Simpan Data Barang")

        draft = st.session_state.get("draft")

        if draft is None:
            st.info("Belum ada data yang disiapkan. Isi dulu di menu 'Tambah Data'.")
        else:
            st.write("Data yang akan disimpan:")
            st.table(pd.DataFrame([{
                "Nama Barang": draft["nama_barang"],
                "Kategori": draft["kategori"],
                "Stok": draft["stok"],
                "Harga": draft["harga"],
            }]))

            if st.button("Simpan ke Database"):
                try:
                    db = koneksi()
                    cursor = db.cursor()
                    cursor.execute(
                        "INSERT INTO barang (nama_barang, kategori, stok, harga) VALUES (%s, %s, %s, %s)",
                        (draft["nama_barang"], draft["kategori"], draft["stok"], draft["harga"])
                    )
                    db.commit()
                    cursor.close()
                    db.close()
                    st.session_state["draft"] = None
                    st.success("Data barang berhasil disimpan ke database!")
                except Exception as e:
                    st.error("Gagal menyimpan data:")
                    st.write(e)

    # =========================
    # LIHAT DATA (SELECT dari database)
    # =========================
    elif pilihan == "Lihat Data":
        st.title("Data Barang")
        try:
            db = koneksi()
            cursor = db.cursor()
            cursor.execute("SELECT id, nama_barang, kategori, stok, harga FROM barang")
            baris = cursor.fetchall()
            cursor.close()
            db.close()

            data = pd.DataFrame(
                baris,
                columns=["ID", "Nama Barang", "Kategori", "Stok", "Harga"]
            )
            st.dataframe(data, use_container_width=True)
            st.write("Jumlah Barang:", len(data))
        except Exception as e:
            st.error("Gagal mengambil data barang:")
            st.write(e)

    # =========================
    # LOGOUT
    # =========================
    elif pilihan == "Logout":
        st.session_state["login"] = False
        st.session_state["username"] = ""
        st.session_state["draft"] = None
        st.rerun()
