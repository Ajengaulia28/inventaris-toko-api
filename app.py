from flask import Flask, jsonify, request
from models import Produk, ProdukMakanan

app = Flask(__name__)
data_produk = {}      # Dictionary sebagai penyimpanan sementara

@app.route("/produk", methods=["GET"])
def daftar_produk():
    return jsonify([p.info() for p in data_produk.values()]), 200

@app.route("/produk/<int:id>", methods=["GET"])
def detail_produk(id):
    produk = data_produk.get(id)
    if produk is None:
        return jsonify({"error": "Produk tidak ditemukan"}), 404
    return jsonify(produk.info()), 200

@app.route("/produk", methods=["POST"])
def tambah_produk():
    body = request.get_json()
    if body.get("kedaluwarsa"):
        produk = ProdukMakanan(body["id"], body["nama"], body["harga"],
                               body["stok"], body["kedaluwarsa"])
    else:
        produk = Produk(body["id"], body["nama"], body["harga"], body["stok"])
    data_produk[produk.id] = produk
    return jsonify(produk.info()), 201

@app.route("/produk/<int:id>", methods=["PUT"])
def ubah_produk(id):
    produk = data_produk.get(id)
    if produk is None:
        return jsonify({"error": "Produk tidak ditemukan"}), 404
    body = request.get_json()
    produk.nama = body.get("nama", produk.nama)
    produk.harga = body.get("harga", produk.harga)
    if "stok" in body:
        produk.set_stok(body["stok"])
    return jsonify(produk.info()), 200

@app.route("/produk/<int:id>", methods=["DELETE"])
def hapus_produk(id):
    if id not in data_produk:
        return jsonify({"error": "Produk tidak ditemukan"}), 404
    del data_produk[id]
    return jsonify({"pesan": "Produk berhasil dihapus"}), 200
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)