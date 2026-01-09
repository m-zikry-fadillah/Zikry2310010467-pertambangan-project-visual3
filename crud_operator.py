# -*- coding: utf-8 -*-
from database import Database

class crud:
    """Class CRUD untuk tabel operator"""

    def __init__(self):
        """Inisialisasi database"""
        self.db = Database()
        self.db.connect()

    def tampil(self):
        """Menampilkan semua data operator"""
        query = "SELECT * FROM operator ORDER BY id"
        data = self.db.fetch_data(query)
        return data

    def simpan(self, id, nama, alamat="", telp=""):
        """
        Menyimpan atau mengupdate data operator
        - Jika ID kosong atau 0, maka INSERT (AUTO_INCREMENT)
        - Jika ID ada dan > 0, maka UPDATE
        """
        # Jika ID kosong atau "0", berarti data baru (INSERT)
        if not id or id == "" or id == "0":
            # INSERT data baru (ID auto increment)
            query = "INSERT INTO operator (nama) VALUES (%s)"
            params = (nama,)
            success = self.db.execute_query(query, params)

            if success:
                print(f"[OK] Data operator '{nama}' berhasil ditambahkan")
            return success

        else:
            # UPDATE data yang sudah ada
            query = "UPDATE operator SET nama = %s WHERE id = %s"
            params = (nama, id)
            success = self.db.execute_query(query, params)

            if success:
                print(f"[OK] Data operator ID {id} berhasil diupdate")
            return success

    def hapus(self, id):
        """Menghapus data operator berdasarkan ID"""
        query = "DELETE FROM operator WHERE id = %s"
        success = self.db.execute_query(query, (id,))

        if success:
            print(f"[OK] Data operator ID {id} berhasil dihapus")
        return success

    def cari(self, keyword):
        """Mencari data operator berdasarkan nama atau ID"""
        query = """
            SELECT * FROM operator
            WHERE id LIKE %s OR nama LIKE %s
            ORDER BY id
        """
        params = (f"%{keyword}%", f"%{keyword}%")
        data = self.db.fetch_data(query, params)
        return data

    def get_by_id(self, id):
        """Mengambil data operator berdasarkan ID"""
        query = "SELECT * FROM operator WHERE id = %s"
        data = self.db.fetch_one(query, (id,))
        return data

    def __del__(self):
        """Destructor - tutup koneksi saat object dihapus"""
        if hasattr(self, 'db'):
            self.db.disconnect()


# Test CRUD
if __name__ == "__main__":
    print("\n===== TEST CRUD OPERATOR =====\n")

    db_crud = crud()

    # Test 1: Tampil data
    print("1. Tampil semua data:")
    data = db_crud.tampil()
    for row in data:
        print(f"   {row}")

    # Test 2: Tambah data (ID kosong untuk auto increment)
    print("\n2. Tambah data baru (auto increment):")
    db_crud.simpan("", "Budi Santoso")

    # Test 3: Tampil lagi
    print("\n3. Tampil data setelah insert:")
    data = db_crud.tampil()
    for row in data:
        print(f"   {row}")

    # Test 4: Update data (gunakan ID dari insert sebelumnya)
    if data:
        last_id = data[-1][0]
        print(f"\n4. Update data ID {last_id}:")
        db_crud.simpan(str(last_id), "Budi Santoso Updated")

    # Test 5: Cari data
    print("\n5. Cari data (keyword: Budi):")
    hasil = db_crud.cari("Budi")
    for row in hasil:
        print(f"   {row}")

    # Test 6: Tampil data final
    print("\n6. Tampil data final:")
    data = db_crud.tampil()
    for row in data:
        print(f"   {row}")

    print("\n===== TEST SELESAI =====")
