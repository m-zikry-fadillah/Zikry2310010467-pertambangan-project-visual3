# -*- coding: utf-8 -*-
import mysql.connector
from mysql.connector import Error

class Database:
    """Class untuk koneksi dan operasi database MySQL"""

    def __init__(self):
        """Inisialisasi koneksi database"""
        self.host = "localhost"
        self.user = "root"  # Ganti jika username berbeda
        self.password = ""  # Ganti dengan password MySQL Anda
        self.database = "pertambangan2"
        self.connection = None
        self.cursor = None

    def connect(self):
        """Membuat koneksi ke database"""
        try:
            self.connection = mysql.connector.connect(
                host=self.host,
                user=self.user,
                password=self.password,
                database=self.database
            )

            if self.connection.is_connected():
                self.cursor = self.connection.cursor()
                print("[OK] Koneksi ke database berhasil")
                return True
            else:
                print("[ERROR] Koneksi gagal")
                return False

        except Error as e:
            print(f"[ERROR] Koneksi database gagal: {e}")
            return False

    def disconnect(self):
        """Menutup koneksi database"""
        if self.connection and self.connection.is_connected():
            self.cursor.close()
            self.connection.close()
            print("[OK] Koneksi database ditutup")

    def execute_query(self, query, params=None):
        """Eksekusi query INSERT, UPDATE, DELETE"""
        try:
            if not self.connection or not self.connection.is_connected():
                self.connect()

            if params:
                self.cursor.execute(query, params)
            else:
                self.cursor.execute(query)

            self.connection.commit()
            print(f"[OK] Query berhasil: {self.cursor.rowcount} baris terpengaruh")
            return True

        except Error as e:
            print(f"[ERROR] Execute query gagal: {e}")
            self.connection.rollback()
            return False

    def fetch_data(self, query, params=None):
        """Eksekusi query SELECT dan return hasil"""
        try:
            if not self.connection or not self.connection.is_connected():
                self.connect()

            if params:
                self.cursor.execute(query, params)
            else:
                self.cursor.execute(query)

            result = self.cursor.fetchall()
            return result

        except Error as e:
            print(f"[ERROR] Fetch data gagal: {e}")
            return []

    def fetch_one(self, query, params=None):
        """Eksekusi query SELECT dan return 1 hasil"""
        try:
            if not self.connection or not self.connection.is_connected():
                self.connect()

            if params:
                self.cursor.execute(query, params)
            else:
                self.cursor.execute(query)

            result = self.cursor.fetchone()
            return result

        except Error as e:
            print(f"[ERROR] Fetch one gagal: {e}")
            return None


# Fungsi helper untuk test koneksi
def test_connection():
    """Test koneksi database"""
    db = Database()
    if db.connect():
        print("[TEST] Berhasil terkoneksi ke database pertambangan2")

        # Test query
        data = db.fetch_data("SELECT DATABASE()")
        print(f"[TEST] Database aktif: {data}")

        # Tampilkan tabel
        tables = db.fetch_data("SHOW TABLES")
        print(f"[TEST] Tabel yang tersedia: {tables}")

        db.disconnect()
    else:
        print("[TEST] Gagal terkoneksi ke database")


if __name__ == "__main__":
    test_connection()# This Python file uses the following encoding: utf-8

# if __name__ == "__main__":
#     pass
