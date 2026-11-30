import streamlit as st
import mysql.connector
import pandas as pd

# KONEKSI DATABASE
def koneksi():
    return mysql.connector.connect(
        host="localhost",
        port=3306,
        user="root",
        password="",
        database="db_barang"
    )


# MENU APLIKASI
def tampilkan_menu():

    st.sidebar.title(" Aplikasi Manajemen Barang 📦")

    pilihan = st.sidebar.selectbox(
        "Pilih Menu",
        ["Beranda", "Tambah Data", "Simpan Data", "Lihat Data", "Logout"]
    )

    # BERANDA
    if pilihan == "Beranda":

        st.title("🏠 Halaman Beranda")
        st.success("Selamat Datang, " + st.session_state["username"])
        st.write("Aplikasi Manajemen Barang")
        st.write("Silakan pilih menu di sebelah kiri.")

    # TAMBAH DATA
    elif pilihan == "Tambah Data":

        st.title("Tambah Data Barang")

        kode = st.text_input("Kode Barang")
        nama = st.text_input("Nama Barang")
        kategori = st.text_input("Kategori")
        stok = st.number_input("Stok", min_value=0, step=1)
        harga = st.number_input("Harga", min_value=0, step=500)

        if st.button("Tambah Data"):

            if kode.strip() == "" or nama.strip() == "" or kategori.strip() == "":
                st.warning("Kode, nama, dan kategori tidak boleh kosong!")

            else:
                st.session_state["data_barang"] = {
                    "kode": kode.strip(),
                    "nama": nama.strip(),
                    "kategori": kategori.strip(),
                    "stok": stok,
                    "harga": harga
                }

                st.success("Data berhasil ditambahkan! Silakan buka menu Simpan Data.")

    # SIMPAN DATA
    elif pilihan == "Simpan Data":

        st.title("Simpan Data Barang")

        if "data_barang" in st.session_state:

            data = st.session_state["data_barang"]

            st.write("Kode Barang:", data["kode"])
            st.write("Nama Barang:", data["nama"])
            st.write("Kategori:", data["kategori"])
            st.write("Stok:", data["stok"])
            st.write("Harga:", data["harga"])

            if st.button("Simpan ke Data"):

                db = koneksi()
                cursor = db.cursor()

                sql = """
                INSERT INTO menu
                (Kode_barang, Nama_barang, Kategori, Stok, Harga)
                VALUES (%s, %s, %s, %s, %s)
                """

                cursor.execute(sql, (
                    data["kode"],
                    data["nama"],
                    data["kategori"],
                    data["stok"],
                    data["harga"]
                ))

                db.commit()
                cursor.close()
                db.close()

                del st.session_state["data_barang"]

                st.success("Data berhasil disimpan ke database!")
                st.rerun()

        else:
            st.info("Data berhasil disimpan.")

    # LIHAT DATA
    elif pilihan == "Lihat Data":

        st.title("Daftar Data Barang")

        db = koneksi()

        data = pd.read_sql(
            "SELECT * FROM menu",
            db
        )

        db.close()

        if not data.empty:

            st.dataframe(data, use_container_width=True, hide_index=True)

            st.write("Jumlah Barang:", len(data))

        else:
            st.info("Belum ada data barang.")

    # LOGOUT
    elif pilihan == "Logout":

        st.session_state["login"] = False
        st.session_state["username"] = ""

        if "data_barang" in st.session_state:
            del st.session_state["data_barang"]

        st.success("Anda berhasil logout!")
        st.rerun()