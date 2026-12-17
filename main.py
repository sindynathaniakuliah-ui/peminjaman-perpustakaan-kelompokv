
# Prompt AI:
# Buat tiga fungsi Python untuk sistem peminjaman buku perpustakaan,
# yaitu tambah_buku, tampilkan_buku, dan cari_buku.
# Gunakan dictionary, validasi masukan, dan docstring.

def tambah_buku(data_buku, id_buku, judul, penulis, stok):
    """
    Menambahkan buku baru ke dalam data perpustakaan.

    Prasyarat: ID belum terdaftar dan data harus valid.
    Return: True jika berhasil, False jika gagal.
    """
    if not id_buku or not judul or not penulis:
        return False

    if id_buku in data_buku:
        return False

    if not isinstance(stok, int) or stok < 0:
        return False

    data_buku[id_buku] = {
        "judul": judul,
        "penulis": penulis,
        "stok": stok
    }

    return True


def tampilkan_buku(data_buku):
    """
    Menampilkan seluruh data buku perpustakaan.

    Prasyarat: Data buku berbentuk dictionary.
    Return: Tidak mengembalikan nilai.
    """
    if not data_buku:
        print("Belum ada data buku.")
        return

    print("\n=== DAFTAR BUKU ===")

    for id_buku, buku in data_buku.items():
        print("ID Buku :", id_buku)
        print("Judul   :", buku["judul"])
        print("Penulis :", buku["penulis"])
        print("Stok    :", buku["stok"])
        print("------------------------")


def cari_buku(data_buku, kata_kunci):
    """
    Mencari buku berdasarkan ID atau judul.

    Prasyarat: Kata kunci tidak boleh kosong.
    Return: Data buku jika ditemukan, None jika tidak ditemukan.
    """
    if not kata_kunci.strip():
        return None

    kata_kunci = kata_kunci.lower()

    for id_buku, buku in data_buku.items():
        if (kata_kunci == id_buku.lower()
                or kata_kunci in buku["judul"].lower()):
            return buku

    return None



# Prompt AI:
# Perbaiki validasi peminjaman agar pesan kesalahan
# membedakan nama kosong, ID buku tidak ditemukan,
# dan stok buku habis.

def pinjam_buku(data_buku, data_peminjaman, id_buku, nama_peminjam):
    """
    Mencatat peminjaman buku dan mengurangi stok.

    Prasyarat: Buku terdaftar dan stok tersedia.
    Return: True jika berhasil, False jika gagal.
    """
    if not nama_peminjam.strip():
        print("Nama peminjam tidak boleh kosong.")
        return False

    if id_buku not in data_buku:
        print("Buku tidak ditemukan.")
        return False

    if data_buku[id_buku]["stok"] <= 0:
        print("Stok buku habis.")
        return False

    data_buku[id_buku]["stok"] -= 1

    data_peminjaman.append({
        "nama": nama_peminjam,
        "id_buku": id_buku
    })

    return True

# Prompt AI:
# Buat fungsi kembalikan_buku untuk sistem peminjaman buku.
# Fungsi harus memeriksa data peminjaman, menghapus catatan
# yang dikembalikan, dan menambah stok buku kembali.

def kembalikan_buku(data_buku, data_peminjaman, id_buku, nama_peminjam):
    """
    Mencatat pengembalian buku dan menambah stok.

    Prasyarat: Peminjaman harus tercatat dalam sistem.
    Return: True jika berhasil, False jika gagal.
    """
    if not nama_peminjam.strip():
        return False

    for peminjaman in data_peminjaman:
        if (peminjaman["id_buku"] == id_buku
                and peminjaman["nama"].lower() == nama_peminjam.lower()):

            if id_buku not in data_buku:
                return False

            data_buku[id_buku]["stok"] += 1
            data_peminjaman.remove(peminjaman)

            return True

    return False

# Prompt AI:
# Buat fungsi untuk menampilkan daftar peminjaman buku.
# Tampilkan nama peminjam, ID buku, dan judul buku.

def tampilkan_peminjaman(data_buku, data_peminjaman):
    """
    Menampilkan daftar buku yang sedang dipinjam.

    Prasyarat: Data peminjaman berbentuk list.
    Return: Tidak mengembalikan nilai.
    """
    if not data_peminjaman:
        print("Belum ada buku yang dipinjam.")
        return

    print("\n=== DAFTAR PEMINJAMAN ===")

    for peminjaman in data_peminjaman:
        id_buku = peminjaman["id_buku"]
        nama = peminjaman["nama"]

        print("Nama Peminjam :", nama)
        print("ID Buku       :", id_buku)
        print("Judul Buku    :", data_buku[id_buku]["judul"])
        print("--------------------------")

# Prompt AI:
# Buat fungsi untuk menyimpan data buku dan peminjaman
# ke dalam dua berkas teks menggunakan Python.

def simpan_data(data_buku, data_peminjaman):
    """
    Menyimpan data buku dan peminjaman ke berkas teks.

    Prasyarat: Data buku berbentuk dictionary dan
    data peminjaman berbentuk list.
    Return: True jika berhasil, False jika gagal.
    """
    try:
        with open("data_buku.txt", "w") as file:
            for id_buku, buku in data_buku.items():
                file.write(
                    f"{id_buku}|{buku['judul']}|"
                    f"{buku['penulis']}|{buku['stok']}\n"
                )

        with open("data_peminjaman.txt", "w") as file:
            for peminjaman in data_peminjaman:
                file.write(
                    f"{peminjaman['nama']}|"
                    f"{peminjaman['id_buku']}\n"
                )

        return True

    except OSError:
        return False

# Prompt AI:
# Buat fungsi untuk membaca data buku dan data peminjaman
# dari dua berkas teks. Tangani berkas yang belum tersedia.

def baca_data():
    """
    Membaca data buku dan peminjaman dari berkas teks.

    Prasyarat: Berkas teks tersedia atau belum dibuat.
    Return: Dictionary data buku dan list data peminjaman.
    """
    data_buku = {}
    data_peminjaman = []

    try:
        with open("data_buku.txt", "r") as file:
            for baris in file:
                bagian = baris.strip().split("|")

                if len(bagian) == 4:
                    id_buku, judul, penulis, stok = bagian

                    try:
                        data_buku[id_buku] = {
                            "judul": judul,
                            "penulis": penulis,
                            "stok": int(stok)
                        }
                    except ValueError:
                        continue

    except FileNotFoundError:
        pass

    try:
        with open("data_peminjaman.txt", "r") as file:
            for baris in file:
                bagian = baris.strip().split("|")

                if len(bagian) == 2:
                    nama, id_buku = bagian

                    if id_buku in data_buku:
                        data_peminjaman.append({
                            "nama": nama,
                            "id_buku": id_buku
                        })

    except FileNotFoundError:
        pass

    return data_buku, data_peminjaman

# Prompt AI:
# Buat menu utama sistem peminjaman buku perpustakaan
# yang menghubungkan seluruh fungsi program.
# Gunakan validasi input dan penyimpanan data.

def main():
    """
    Menjalankan menu utama sistem peminjaman buku.

    Prasyarat: Fungsi-fungsi pendukung sudah tersedia.
    Return: Tidak mengembalikan nilai.
    """
    data_buku, data_peminjaman = baca_data()

    while True:
        print("\n=== SISTEM PEMINJAMAN BUKU ===")
        print("1. Tambah Buku")
        print("2. Tampilkan Daftar Buku")
        print("3. Cari Buku")
        print("4. Pinjam Buku")
        print("5. Kembalikan Buku")
        print("6. Tampilkan Peminjaman")
        print("7. Simpan Data")
        print("8. Keluar")

        pilihan = input("Masukkan pilihan (1-8): ").strip()

        if pilihan == "1":
            id_buku = input("ID Buku: ").strip()
            judul = input("Judul Buku: ").strip()
            penulis = input("Nama Penulis: ").strip()

            try:
                stok = int(input("Jumlah Stok: "))
                if tambah_buku(data_buku, id_buku, judul, penulis, stok):
                    print("Buku berhasil ditambahkan.")
                else:
                    print("Gagal menambahkan buku. Periksa data.")
            except ValueError:
                print("Stok harus berupa angka.")

        elif pilihan == "2":
            tampilkan_buku(data_buku)

        elif pilihan == "3":
            kata_kunci = input("Masukkan ID atau judul buku: ")
            hasil = cari_buku(data_buku, kata_kunci)

            if hasil:
                print("Judul:", hasil["judul"])
                print("Penulis:", hasil["penulis"])
                print("Stok:", hasil["stok"])
            else:
                print("Buku tidak ditemukan.")

        elif pilihan == "4":
            id_buku = input("ID Buku: ").strip()
            nama = input("Nama Peminjam: ").strip()

            if pinjam_buku(data_buku, data_peminjaman, id_buku, nama):
                print("Peminjaman berhasil.")
                
        elif pilihan == "5":
            id_buku = input("ID Buku: ").strip()
            nama = input("Nama Peminjam: ").strip()

            if kembalikan_buku(data_buku, data_peminjaman, id_buku, nama):
                print("Buku berhasil dikembalikan.")
            else:
                print("Data peminjaman tidak ditemukan.")

        elif pilihan == "6":
            tampilkan_peminjaman(data_buku, data_peminjaman)

        elif pilihan == "7":
            if simpan_data(data_buku, data_peminjaman):
                print("Data berhasil disimpan.")
            else:
                print("Gagal menyimpan data.")

        elif pilihan == "8":
            if simpan_data(data_buku, data_peminjaman):
                print("Data berhasil disimpan.")
                print("Program selesai. Terima kasih!")
                break
            else:
                print("Data gagal disimpan. Program belum ditutup.")

        else:
            print("Pilihan tidak valid. Masukkan angka 1-8.")


if __name__ == "__main__":
    main()
