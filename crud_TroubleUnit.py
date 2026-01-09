# crud_TroubleUnit.py
"""
CRUD Operations untuk TroubleUnit
Simple version tanpa model
"""

from database import Database


class TroubleUnitCRUD:
    """Class CRUD untuk tabel troubleunit"""

    def __init__(self):
        """Inisialisasi database"""
        self.db = Database()
        self.db.connect()

    def tampil(self):
        """Menampilkan semua data"""
        try:
            query = "SELECT id, keteranganUnit, operator_id FROM troubleunit ORDER BY id DESC"
            data = self.db.fetch_data(query)
            return data if data else []
        except Exception as e:
            print(f"[ERROR] Gagal menampilkan data: {e}")
            return []

    def tambah(self, keterangan_unit, operator_id):
        """Menambah data baru"""
        try:
            if not keterangan_unit or not operator_id:
                print("[ERROR] Keterangan Unit dan operator_id harus diisi")
                return False

            query = "INSERT INTO troubleunit (keteranganUnit, operator_id) VALUES (%s, %s)"
            params = (keterangan_unit, operator_id)
            success = self.db.execute_query(query, params)

            if success:
                print(f"[OK] Data berhasil ditambahkan")
            else:
                print(f"[ERROR] Gagal menambahkan data")

            return success
        except Exception as e:
            print(f"[ERROR] Gagal menambah data: {e}")
            return False

    def ubah(self, id, keterangan_unit, operator_id):
        """Mengubah data berdasarkan ID"""
        try:
            if not id or not keterangan_unit or not operator_id:
                print("[ERROR] Semua field harus diisi")
                return False

            query = """
                UPDATE troubleunit
                SET keteranganUnit = %s, operator_id = %s
                WHERE id = %s
            """
            params = (keterangan_unit, operator_id, id)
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

            query = "DELETE FROM troubleunit WHERE id = %s"
            success = self.db.execute_query(query, (id,))

            if success:
                print(f"[OK] Data ID {id} berhasil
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
                                SELECT id, keteranganUnit, operator_id
                                FROM troubleunit
                                WHERE id LIKE %s OR keteranganUnit LIKE %s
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

                            query = "SELECT id, keteranganUnit, operator_id FROM troubleunit WHERE id = %s"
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

                            query = """
                                SELECT id, keteranganUnit, operator_id
                                FROM troubleunit
                                WHERE operator_id = %s
                                ORDER BY id DESC
                            """
                            data = self.db.fetch_data(query, (operator_id,))
                            return data if data else []
                        except Exception as e:
                            print(f"[ERROR] Gagal mengambil data: {e}")
                            return []

                    def simpan(self, id_val, keterangan_unit, operator_id):
                        """
                        Simpan data (INSERT jika id kosong, UPDATE jika id ada)
                        """
                        try:
                            if id_val in ("", None, 0, "0"):
                                # INSERT
                                return self.tambah(keterangan_unit, operator_id)
                            else:
                                # UPDATE
                                return self.ubah(id_val, keterangan_unit, operator_id)
                        except Exception as e:
                            print(f"[ERROR] Gagal menyimpan data: {e}")
                            return False

                    def __del__(self):
                        """Destructor - tutup koneksi"""
                        try:
                            if hasattr(self, 'db'):
                                self.db.disconnect()
                        except Exception as e:
                            print(f"[WARNING] Error saat menutup koneksi: {e}")


                # Test CRUD
                if __name__ == "__main__":
                    crud = TroubleUnitCRUD()

                    print("\n=== TEST CRUD TROUBLE UNIT ===")

                    # Test Tambah
                    print("\n1. Test Tambah:")
                    crud.tambah("Mesin mati mendadak", 1)
                    crud.tambah("Ban bocor", 2)

                    # Test Tampil
                    print("\n2. Test Tampil:")
                    data = crud.tampil()
                    for row in data:
                        print(row)

                    # Test Cari
                    print("\n3. Test Cari:")
                    hasil = crud.cari("mesin")
                    for row in hasil:
                        print(row)

                    # Test Get By ID
                    print("\n4. Test Get By ID:")
                    item = crud.get_by_id(1)
                    print(item)

                    # Test Get By Operator
                    print("\n5. Test Get By Operator:")
                    data_operator = crud.get_by_operator(1)
                    for row in data_operator:
                        print(row)

                    # Test Ubah
                    print("\n6. Test Ubah:")
                    crud.ubah(1, "Mesin mati mendadak (Updated)", 1)

                    # Test Hapus
                    print("\n7. Test Hapus:")
                    crud.hapus(1)

                    print("\n=== TEST SELESAI ===")
