# crud_ChecklistUnit.py
"""
CRUD Operations untuk ChecklistUnit
Simple version tanpa model
"""

from database import Database


class ChecklistUnitCRUD:
    """Class CRUD untuk tabel checklistunit"""

    def __init__(self):
        """Inisialisasi database"""
        self.db = Database()
        self.db.connect()

    def tampil(self):
        """Menampilkan semua data"""
        try:
            query = "SELECT * FROM checklistunit ORDER BY id DESC"
            data = self.db.fetch_data(query)
            return data if data else []
        except Exception as e:
            print(f"[ERROR] Gagal menampilkan data: {e}")
            return []

    def tambah(self, list_unit, operator_id):
        """Menambah data baru"""
        try:
            if not list_unit or not operator_id:
                print("[ERROR] ListUnit dan operator_id harus diisi")
                return False

            query = "INSERT INTO checklistunit (ListUnit, operator_id) VALUES (%s, %s)"
            params = (list_unit, operator_id)
            success = self.db.execute_query(query, params)

            if success:
                print(f"[OK] Data '{list_unit}' berhasil ditambahkan")
            else:
                print(f"[ERROR] Gagal menambahkan data '{list_unit}'")

            return success
        except Exception as e:
            print(f"[ERROR] Gagal menambah data: {e}")
            return False

    def ubah(self, id, list_unit, operator_id):
        """Mengubah data berdasarkan ID"""
        try:
            if not id or not list_unit or not operator_id:
                print("[ERROR] Semua field harus diisi")
                return False

            query = """
                UPDATE checklistunit
                SET ListUnit = %s, operator_id = %s
                WHERE id = %s
            """
            params = (list_unit, operator_id, id)
            success = self.db.execute_query(query, params)

            if success:
                print(f"[OK] Data ID {id} berhasil diubah")
            else:
                print(f"[ERROR] Gagal mengubah data ID {id}")

            return success
        except Exception as e:
            print(f"[ERROR] Gagal mengubah data: {e}")
            return False

    def hapus(self, id):
        """Menghapus data berdasarkan ID"""
        try:
            if not id:
                print("[ERROR] ID harus diisi")
                return False

            query = "DELETE FROM checklistunit WHERE id = %s"
            success = self.db.execute_query(query, (id,))

            if success:
                print(f"[OK] Data ID {id} berhasil dihapus")
            else:
                print(f"[ERROR] Gagal menghapus data ID {id}")

            return success
        except Exception as e:
            print(f"[ERROR] Gagal menghapus data: {e}")
            return False

    def cari(self, keyword):
        """Mencari data berdasarkan keyword"""
        try:
            if not keyword:
                return self.tampil()

            query = """
                SELECT * FROM checklistunit
                WHERE id LIKE %s OR ListUnit LIKE %s
                ORDER BY id DESC
            """
            params = (f"%{keyword}%", f"%{keyword}%")
            data = self.db.fetch_data(query, params)
            return data if data else []
        except Exception as e:
            print(f"[ERROR] Gagal mencari data: {e}")
            return []

    def get_by_id(self, id):
        """Mengambil data berdasarkan ID"""
        try:
            if not id:
                return None

            query = "SELECT * FROM checklistunit WHERE id = %s"
            data = self.db.fetch_one(query, (id,))
            return data
        except Exception as e:
            print(f"[ERROR] Gagal mengambil data: {e}")
            return None

    def get_by_operator(self, operator_id):
        """Mengambil data berdasarkan operator ID"""
        try:
            if not operator_id:
                return []

            query = "SELECT * FROM checklistunit WHERE operator_id = %s ORDER BY id DESC"
            data = self.db.fetch_data(query, (operator_id,))
            return data if data else []
        except Exception as e:
            print(f"[ERROR] Gagal mengambil data: {e}")
            return []

    def __del__(self):
        """Destructor - tutup koneksi"""
        try:
            if hasattr(self, 'db'):
                self.db.disconnect()
        except Exception as e:
            print(f"[WARNING] Error saat menutup koneksi: {e}")


# Test CRUD
if __name__ == "__main__":
    crud = ChecklistUnitCRUD()

    print("\n=== TEST CRUD ===")

    # Test Tambah
    print("\n1. Test Tambah:")
    crud.tambah("Check Engine Oil", 1)

    # Test Tampil
    print("\n2. Test Tampil:")
    data = crud.tampil()
    for row in data:
        print(row)

    # Test Cari
    print("\n3. Test Cari:")
    hasil = crud.cari("Engine")
    for row in hasil:
        print(row)

    # Test Get By ID
    print("\n4. Test Get By ID:")
    item = crud.get_by_id(1)
    print(item)

    # Test Ubah
    print("\n5. Test Ubah:")
    crud.ubah(1, "Check Engine Oil (Updated)", 1)

    # Test Hapus
    print("\n6. Test Hapus:")
    crud.hapus(1)

    print("\n=== TEST SELESAI ===")
