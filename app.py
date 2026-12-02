from flask import Flask, jsonify, request
from models import Produk, ProdukMakanan

app = Flask(__name__)
data_produk = {}


def validasi(body, lengkap=True):
    """Mengembalikan pesan error (str) jika tidak valid, atau None jika valid."""
    if not body:
        return "Body JSON kosong atau formatnya tidak valid"
    if lengkap:
        for field in ("id", "nama", "harga", "stok"):
            if field not in body or body[field] in ("", None):
                return f"Field '{field}' wajib diisi"
    if "id" in body and (not isinstance(body["id"], int) or isinstance(body["id"], bool)):
        return "ID harus berupa bilangan bulat"
    if "nama" in body and not isinstance(body["nama"], str):
        return "Nama harus berupa teks"
    if "harga" in body and (not isinstance(body["harga"], (int, float))
                            or isinstance(body["harga"], bool) or body["harga"] < 0):
        return "Harga harus berupa angka >= 0"
    if "stok" in body and (not isinstance(body["stok"], int)
                           or isinstance(body["stok"], bool) or body["stok"] < 0):
        return "Stok harus berupa bilangan bulat >= 0"
    return None


@app.route("/produk", methods=["GET"])
def daftar_produk():
    try:
        return jsonify([p.info() for p in data_produk.values()]), 200
    except Exception as e:
        return jsonify({"error": "Kesalahan server", "detail": str(e)}), 500


@app.route("/produk/<int:id>", methods=["GET"])
def detail_produk(id):
    try:
        produk = data_produk.get(id)
        if produk is None:
            return jsonify({"error": "Produk tidak ditemukan"}), 404
        return jsonify(produk.info()), 200
    except Exception as e:
        return jsonify({"error": "Kesalahan server", "detail": str(e)}), 500


@app.route("/produk", methods=["POST"])
def tambah_produk():
    try:
        body = request.get_json(silent=True)
        pesan = validasi(body)
        if pesan:
            return jsonify({"error": pesan}), 400
        if body["id"] in data_produk:
            return jsonify({"error": "ID produk sudah digunakan"}), 400

        if body.get("kedaluwarsa"):
            produk = ProdukMakanan(body["id"], body["nama"], body["harga"],
                                   body["stok"], body["kedaluwarsa"])
        else:
            produk = Produk(body["id"], body["nama"], body["harga"], body["stok"])
        data_produk[produk.id] = produk
        return jsonify(produk.info()), 201
    except Exception as e:
        return jsonify({"error": "Kesalahan server", "detail": str(e)}), 500


@app.route("/produk/<int:id>", methods=["PUT"])
def ubah_produk(id):
    try:
        produk = data_produk.get(id)
        if produk is None:
            return jsonify({"error": "Produk tidak ditemukan"}), 404
        body = request.get_json(silent=True)
        pesan = validasi(body, lengkap=False)
        if pesan:
            return jsonify({"error": pesan}), 400

        produk.nama = body.get("nama", produk.nama)
        produk.harga = body.get("harga", produk.harga)
        if "stok" in body:
            produk.set_stok(body["stok"])
        return jsonify(produk.info()), 200
    except Exception as e:
        return jsonify({"error": "Kesalahan server", "detail": str(e)}), 500


@app.route("/produk/<int:id>", methods=["DELETE"])
def hapus_produk(id):
    try:
        if id not in data_produk:
            return jsonify({"error": "Produk tidak ditemukan"}), 404
        del data_produk[id]
        return jsonify({"pesan": "Produk berhasil dihapus"}), 200
    except Exception as e:
        return jsonify({"error": "Kesalahan server", "detail": str(e)}), 500


# TAMBAHAN: endpoint laporan dengan perulangan for
@app.route("/laporan", methods=["GET"])
def laporan_inventaris():
    try:
        total_nilai = 0
        total_item = 0
        for produk in data_produk.values():        # perulangan for
            total_nilai += produk.harga * produk.stok
            total_item += produk.stok
        return jsonify({"jumlah_jenis_produk": len(data_produk),
                        "total_item": total_item,
                        "total_nilai_inventaris": total_nilai}), 200
    except Exception as e:
        return jsonify({"error": "Kesalahan server", "detail": str(e)}), 500


@app.errorhandler(404)
def tidak_ditemukan(e):
    return jsonify({"error": "Endpoint tidak ditemukan"}), 404


@app.errorhandler(405)
def metode_salah(e):
    return jsonify({"error": "Metode HTTP tidak diizinkan"}), 405


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)