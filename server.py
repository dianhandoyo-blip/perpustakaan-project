from fastapi import FastAPI

app = FastAPI()

class Buku:
    def __init__(self, id, judul, penulis):
        self.id = id
        self.judul = judul
        self.penulis = penulis
        self.tersedia = True

buku_db = []

@app.get("/")
def home():
    return {"message": "Server Perpustakaan Aktif"}

@app.post("/buku")
def tambah_buku(judul: str, penulis: str):
    buku = Buku(len(buku_db)+1, judul, penulis)
    buku_db.append(buku)
    return {"message": "Buku ditambahkan"}

@app.get("/buku")
def lihat_buku():
    return [
        {
            "id": b.id,
            "judul": b.judul,
            "penulis": b.penulis,
            "tersedia": b.tersedia
        }
        for b in buku_db
    ]

@app.put("/pinjam/{id}")
def pinjam_buku(id: int):
    for b in buku_db:
        if b.id == id:
            if b.tersedia:
                b.tersedia = False
                return {"message": "Buku dipinjam"}
            return {"message": "Buku sudah dipinjam"}
    return {"message": "Buku tidak ditemukan"}

@app.put("/kembali/{id}")
def kembalikan_buku(id: int):
    for b in buku_db:
        if b.id == id:
            b.tersedia = True
            return {"message": "Buku dikembalikan"}
    return {"message": "Buku tidak ditemukan"}
