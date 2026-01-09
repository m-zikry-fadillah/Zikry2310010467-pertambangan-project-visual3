# -*- coding: utf-8 -*-
"""
SUPER DEBUG - Cek semuanya step by step
"""

print("=" * 60)
print("SUPER DEBUG TEST - CHECKLIST UNIT")
print("=" * 60)

# ========================================
# TEST 1: Import
# ========================================
print("\n[1] TEST IMPORT...")
try:
    from database import Database
    print("    ✅ Database")
except Exception as e:
    print(f"    ❌ Database: {e}")
    exit()

try:
    from checklistunit_crud import ChecklistUnitCRUD
    print("    ✅ ChecklistUnitCRUD")
except Exception as e:
    print(f"    ❌ ChecklistUnitCRUD: {e}")
    exit()

try:
    from crud_operator import crud as OperatorCRUD
    print("    ✅ OperatorCRUD")
except Exception as e:
    print(f"    ❌ OperatorCRUD: {e}")
    exit()

# ========================================
# TEST 2: Koneksi Database
# ========================================
print("\n[2] TEST KONEKSI DATABASE...")
try:
    db = Database()
    db.connect()
    print("    ✅ Koneksi berhasil")
except Exception as e:
    print(f"    ❌ Koneksi gagal: {e}")
    exit()

# ========================================
# TEST 3: Cek Tabel checklistunit
# ========================================
print("\n[3] CEK TABEL checklistunit...")
try:
    query = "SHOW TABLES LIKE 'checklistunit'"
    result = db.fetch_one(query)
    if result:
        print("    ✅ Tabel ditemukan")
    else:
        print("    ❌ Tabel TIDAK ADA!")
        print("\n    Buat tabel dengan SQL ini di PHPMyAdmin:")
        print("    " + "-" * 50)
        print("""
    CREATE TABLE checklistunit (
        id INT AUTO_INCREMENT PRIMARY KEY,
        ListUnit VARCHAR(255) NOT NULL,
        operator_id INT NOT NULL
    );
        """)
        print("    " + "-" * 50)
        exit()
except Exception as e:
    print(f"    ❌ Error: {e}")
    exit()

# ========================================
# TEST 4: Struktur Tabel
# ========================================
print("\n[4] CEK STRUKTUR TABEL...")
try:
    query = "DESCRIBE checklistunit"
    cols = db.fetch_data(query)
    print("    Kolom yang ada:")
    for col in cols:
        print(f"      - {col[0]} ({col[1]})")
except Exception as e:
    print(f"    ❌ Error: {e}")

# ========================================
# TEST 5: Cek Data Operator
# ========================================
print("\n[5] CEK DATA OPERATOR...")
try:
    op_crud = OperatorCRUD()
    operators = op_crud.tampil()

    if len(operators) == 0:
        print("    ❌ TIDAK ADA OPERATOR!")
        print("    Tambah operator dulu di Form Operator!")
        exit()
    else:
        print(f"    ✅ Ada {len(operators)} operator:")
        for op in operators[:3]:
            print(f"      - ID: {op[0]}, Nama: {op[1]}")

        # Simpan operator pertama untuk test
        test_operator_id = operators[0][0]
        test_operator_name = operators[0][1]
        print(f"\n    Akan pakai operator: ID={test_operator_id}, Nama={test_operator_name}")

except Exception as e:
    print(f"    ❌ Error: {e}")
    exit()

# ========================================
# TEST 6: Lihat Data Sekarang
# ========================================
print("\n[6] DATA CHECKLIST UNIT SEKARANG...")
try:
    crud = ChecklistUnitCRUD()
    data = crud.tampil()
    print(f"    Total: {len(data)} data")
    if len(data) > 0:
        for row in data:
            print(f"      - ID: {row[0]}, Unit: {row[1]}, Operator: {row[2]}")
    else:
        print("    (Tabel masih kosong)")
except Exception as e:
    print(f"    ❌ Error: {e}")

# ========================================
# TEST 7: INSERT LANGSUNG (Manual)
# ========================================
print("\n[7] TEST INSERT MANUAL...")
test_unit = "TEST EXCAVATOR 999"
print(f"    Mencoba insert: '{test_unit}' dengan operator_id={test_operator_id}")

try:
    # INSERT langsung pakai database
    query = "INSERT INTO checklistunit (ListUnit, operator_id) VALUES (%s, %s)"
    params = (test_unit, test_operator_id)

    print(f"    Query: {query}")
    print(f"    Params: {params}")

    success = db.execute_query(query, params)

    if success:
        print("    ✅ INSERT BERHASIL!")

        # Cek apakah benar-benar masuk
        check_query = "SELECT * FROM checklistunit WHERE ListUnit = %s"
        result = db.fetch_one(check_query, (test_unit,))

        if result:
            print(f"    ✅ Data ditemukan di database!")
            print(f"      - ID: {result[0]}")
            print(f"      - ListUnit: {result[1]}")
            print(f"      - operator_id: {result[2]}")
        else:
            print("    ❌ Data TIDAK ditemukan setelah INSERT!")
    else:
        print("    ❌ INSERT GAGAL!")

except Exception as e:
    print(f"    ❌ Exception: {e}")
    import traceback
    traceback.print_exc()

# ========================================
# TEST 8: INSERT via CRUD
# ========================================
print("\n[8] TEST INSERT VIA CRUD...")
test_unit2 = "TEST DUMP TRUCK 888"
print(f"    Mencoba insert via CRUD: '{test_unit2}'")

try:
    success = crud.simpan("", test_unit2, test_operator_id)

    if success:
        print("    ✅ CRUD INSERT BERHASIL!")
    else:
        print("    ❌ CRUD INSERT GAGAL!")

except Exception as e:
    print(f"    ❌ Exception: {e}")
    import traceback
    traceback.print_exc()

# ========================================
# TEST 9: Lihat Data Akhir
# ========================================
print("\n[9] DATA AKHIR...")
try:
    data = crud.tampil()
    print(f"    Total: {len(data)} data")
    for row in data[:5]:
        print(f"      - ID: {row[0]}, Unit: {row[1]}, Operator: {row[2]}")
except Exception as e:
    print(f"    ❌ Error: {e}")

# ========================================
# CLEANUP
# ========================================
print("\n[10] CLEANUP...")
try:
    # Hapus data test
    delete_query = "DELETE FROM checklistunit WHERE ListUnit LIKE 'TEST%'"
    db.execute_query(delete_query)
    print("    ✅ Data test dihapus")
except:
    pass

if hasattr(db, 'disconnect'):
    db.disconnect()

print("\n" + "=" * 60)
print("TEST SELESAI")
print("=" * 60)
print("\n📝 KESIMPULAN:")
print("   - Jika TEST 7 & 8 berhasil = Database OK, masalah di Form")
print("   - Jika TEST 7 berhasil tapi TEST 8 gagal = Masalah di CRUD")
print("   - Jika semua gagal = Masalah di database/koneksi")
print("=" * 60)# This Python file uses the following encoding: utf-8

# if __name__ == "__main__":
#     pass
