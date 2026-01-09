# -*- coding: utf-8 -*-
from database import Database

class HaulingCRUD:
    """Class CRUD untuk tabel hauling"""

    def __init__(self):
        """Inisialisasi database"""
        self.db = Database()
        self.db.connect()

    def tampil(self):
        """Menampilkan semua data hauling dengan join ke tabel operator"""
        query = """
            SELECT h.id, h.Loading, h.Dumping, h.LokasiLoading,
                   h.LokasiHauling, h.Waktu, h.operator_id, o.nama
            FROM hauling h
            LEFT JOIN operator o ON h.operator_id = o.id
            ORDER BY h.id DESC
        """
        data = self.db.fetch_data(query)
        return data

    def simpan(self, id, loading, dumping, lokasi_loading, lokasi_hauling, waktu, operator_id):
        """
        Menyimpan atau mengupdate data hauling
        - Jika ID kosong atau 0, maka INSERT (AUTO_INCREMENT)
        - Jika ID ada dan > 0, maka UPDATE
        """
        try:
            # Validasi input
            if not loading or not dumping or not lokasi_loading or not lokasi_hauling or not waktu or not operator_id:
                print("[ERROR] Semua field harus diisi!")
                return False

            # Validasi operator_id harus berupa angka
            try:
                operator_id = int(operator_id)
            except (ValueError, TypeError):
                print(f"[ERROR] Operator ID harus berupa angka, bukan '{operator_id}'")
                return False

            # Jika ID kosong atau "0", berarti data baru (INSERT)
            if not id or id == "" or id == "0":
                query = """
                    INSERT INTO hauling (Loading, Dumping, LokasiLoading, LokasiHauling, Waktu, operator_id)
                    VALUES (%s, %s, %s, %s, %s, %s)
                """
                params = (loading, dumping, lokasi_loading, lokasi_hauling, waktu, operator_id)
                success = self.db.execute_query(query, params)

                if success:
                    print(f"[OK] Data hauling berhasil ditambahkan")
                return success

            else:
                # UPDATE data yang sudah ada
                query = """
                    UPDATE hauling
                    SET Loading = %s, Dumping = %s, LokasiLoading = %s,
                        LokasiHauling = %s, Waktu = %s, operator_id = %s
                    WHERE id = %s
                """
                params = (loading, dumping, lokasi_loading, lokasi_hauling, waktu, operator_id, id)
                success = self.db.execute_query(query, params)

                if success:
                    print(f"[OK] Data hauling ID {id} berhasil diupdate")
                return success

        except Exception as e:
            print(f"[ERROR] Exception in simpan(): {str(e)}")
            import traceback
            traceback.print_exc()
            return False

    def hapus(self, id):
        """Menghapus data hauling berdasarkan ID"""
        query = "DELETE FROM hauling WHERE id = %s"
        success = self.db.execute_query(query, (id,))

        if success:
            print(f"[OK] Data hauling ID {id} berhasil dihapus")
        return success

    def cari(self, keyword):
        """Mencari data hauling berdasarkan keyword"""
        query = """
            SELECT h.id, h.Loading, h.Dumping, h.LokasiLoading,
                   h.LokasiHauling, h.Waktu, h.operator_id, o.nama
            FROM hauling h
            LEFT JOIN operator o ON h.operator_id = o.id
            WHERE h.id LIKE %s OR h.Loading LIKE %s OR h.Dumping LIKE %s
               OR h.LokasiLoading LIKE %s OR h.LokasiHauling LIKE %s OR o.nama LIKE %s
            ORDER BY h.id DESC
        """
        params = (f"%{keyword}%", f"%{keyword}%", f"%{keyword}%",
                 f"%{keyword}%", f"%{keyword}%", f"%{keyword}%")
        data = self.db.fetch_data(query, params)
        return data

    def get_by_id(self, id):
        """Mengambil data hauling berdasarkan ID"""
        query = """
            SELECT h.id, h.Loading, h.Dumping, h.LokasiLoading,
                   h.LokasiHauling, h.Waktu, h.operator_id, o.nama
            FROM hauling h
            LEFT JOIN operator o ON h.operator_id = o.id
            WHERE h.id = %s
        """
        data = self.db.fetch_one(query, (id,))
        return data

    def get_by_operator(self, operator_id):
        """Mengambil data hauling berdasarkan operator ID"""
        query = """
            SELECT h.id, h.Loading, h.Dumping, h.LokasiLoading,
                   h.LokasiHauling, h.Waktu, h.operator_id, o.nama
            FROM hauling h
            LEFT JOIN operator o ON h.operator_id = o.id
            WHERE h.operator_id = %s
            ORDER BY h.id DESC
        """
        data = self.db.fetch_data(query, (operator_id,))
        return data

    def __del__(self):
        """Destructor - tutup koneksi saat object dihapus"""
        if hasattr(self, 'db'):
            self.db.disconnect()


# Test CRUD
if __name__ == "__main__":
    print("\n===== TEST CRUD HAULING =====\n")

    crud = HaulingCRUD()

    # Test 1: Tampil data
    print("1. Tampil semua data:")
    data = crud.tampil()
    for row in data:
        print(f"   {row}")

    print("\n===== TEST SELESAI =====")
