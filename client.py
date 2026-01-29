import requests

URL = "http://127.0.0.1:8000"

while True:
    print("\nMENU CLIENT PERPUSTAKAAN")
    print("1. Tambah Buku")
    print("2. Lihat Buku")
    print("3. Pinjam Buku")
    print("4. Kembalikan Buku")
    print("5. Keluar")

    pilih = input("Pilih menu: ")

    if pilih == "1":
        judul = input("Judul: ")
        penulis = input("Penulis: ")
        r = requests.post(f"{URL}/buku", params={"judul": judul, "penulis": penulis})
        print(r.json())

    elif pilih == "2":
        r = requests.get(f"{URL}/buku")
        for b in r.json():
            print(b)

    elif pilih == "3":
        id_buku = int(input("ID Buku: "))
        r = requests.put(f"{URL}/pinjam/{id_buku}")
        print(r.json())

    elif pilih == "4":
        id_buku = int(input("ID Buku: "))
        r = requests.put(f"{URL}/kembali/{id_buku}")
        print(r.json())

    elif pilih == "5":
        break
