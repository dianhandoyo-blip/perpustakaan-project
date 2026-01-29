class Buku:
    def __init__(self, judul, penulis):
        self.judul = judul
        self.penulis = penulis
        self.tersedia = True

    def info(self):
        status = "Tersedia" if self.tersedia else "Dipinjam"
        return f"{self.judul} - {self.penulis} ({status})"


class Perpustakaan:
    def __init__(self):
        self.daftar_buku = []

    def tambah_buku(self, judul, penulis):
        self.daftar_buku.append(Buku(judul, penulis))

    def tampilkan_buku(self):
        if len(self.daftar_buku) == 0:
            print("Belum ada buku")
        else:
            for i, buku in enumerate(self.daftar_buku):
                print(f"{i+1}. {buku.info()}")

    def pinjam_buku(self, index):
        if self.daftar_buku[index].tersedia:
            self.daftar_buku[index].tersedia = False
            print("Buku berhasil dipinjam")
        else:
            print("Buku sedang dipinjam")

    def kembalikan_buku(self, index):
        self.daftar_buku[index].tersedia = True
        print("Buku berhasil dikembalikan")


perpus = Perpustakaan()

while True:
    print("\nMENU PERPUSTAKAAN")
    print("1. Tambah Buku")
    print("2. Lihat Buku")
    print("3. Pinjam Buku")
    print("4. Kembalikan Buku")
    print("5. Keluar")

    pilih = input("Pilih menu: ")

    if pilih == "1":
        judul = input("Judul: ")
        penulis = input("Penulis: ")
        perpus.tambah_buku(judul, penulis)

    elif pilih == "2":
        perpus.tampilkan_buku()

    elif pilih == "3":
        perpus.tampilkan_buku()
        idx = int(input("Nomor buku: ")) - 1
        perpus.pinjam_buku(idx)

    elif pilih == "4":
        perpus.tampilkan_buku()
        idx = int(input("Nomor buku: ")) - 1
        perpus.kembalikan_buku(idx)

    elif pilih == "5":
        break

    else:
        print("Menu tidak valid")