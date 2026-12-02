class Produk:
    def __init__(self, id, nama, harga, stok):
        self.id = id
        self.nama = nama
        self.harga = harga
        self.__stok = stok            # Encapsulation: atribut private

    @property
    def stok(self):
        return self.__stok

    def set_stok(self, jumlah):
        if jumlah < 0:
            raise ValueError("Stok tidak boleh negatif")
        self.__stok = jumlah

    def tambah_stok(self, jumlah):
        if jumlah <= 0:
            raise ValueError("Jumlah harus lebih dari 0")
        self.__stok += jumlah

    def kurangi_stok(self, jumlah):
        if jumlah > self.__stok:
            raise ValueError("Stok tidak mencukupi")
        self.__stok -= jumlah

    def info(self):
        return {"id": self.id, "nama": self.nama,
                "harga": self.harga, "stok": self.__stok}

class ProdukMakanan(Produk):          # Inheritance
    def __init__(self, id, nama, harga, stok, kedaluwarsa):
        super().__init__(id, nama, harga, stok)
        self.kedaluwarsa = kedaluwarsa

    def info(self):                   # Polymorphism: override method
        data = super().info()
        data["kedaluwarsa"] = self.kedaluwarsa
        return data