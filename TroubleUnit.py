# TroubleUnit.py
"""
TroubleUnit - All in One (FIXED: Ubah & Hapus + Cetak)
"""

import os
import sys
from datetime import datetime
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QFormLayout, QGroupBox,
    QLabel, QTextEdit, QComboBox, QPushButton, QTableWidget,
    QTableWidgetItem, QMessageBox, QHeaderView, QApplication, QFileDialog
)
from PySide6.QtCore import Qt
from PySide6.QtPrintSupport import QPrinter
from PySide6.QtGui import QTextDocument, QPageLayout, QPageSize
from database import Database


class TroubleUnit(QWidget):
    """Class TroubleUnit - All in One"""

    def __init__(self, parent=None):
        super().__init__(parent)
        print("[DEBUG] TroubleUnit.__init__ dipanggil")

        # Inisialisasi database
        self.db = Database()
        self.db.connect()

        # Variable untuk menyimpan ID saat edit
        self.current_id = None

        # Setup UI
        self.init_ui()

        # Load data
        self.load_operators()
        self.load_data()
        self.reset_form()

        print("[OK] TroubleUnit berhasil diinisialisasi")

    def init_ui(self):
        """Inisialisasi User Interface"""
        self.setWindowTitle("Trouble Unit")
        self.setMinimumSize(900, 600)

        # Main layout
        main_layout = QVBoxLayout(self)

        # Group box untuk input
        input_group = QGroupBox("Input Data")
        form_layout = QFormLayout()

        # Input fields
        self.textEdit = QTextEdit()
        self.textEdit.setPlaceholderText("Masukkan keterangan trouble unit...")
        self.textEdit.setMaximumHeight(100)

        self.cmbOperator = QComboBox()
        self.cmbOperator.setMinimumWidth(250)

        form_layout.addRow("Keterangan Unit:", self.textEdit)
        form_layout.addRow("Operator:", self.cmbOperator)

        input_group.setLayout(form_layout)
        main_layout.addWidget(input_group)

        # Button layout
        button_layout = QHBoxLayout()

        self.btnTambah = QPushButton("➕ Tambah")
        self.btnTambah.setMinimumWidth(100)
        self.btnTambah.setMinimumHeight(40)
        self.btnTambah.setStyleSheet("QPushButton { background-color: #27ae60; color: white; font-weight: bold; padding: 8px; }")
        self.btnTambah.clicked.connect(self.tambah_data)

        self.btnUbah = QPushButton("✏️ Ubah")
        self.btnUbah.setMinimumWidth(100)
        self.btnUbah.setMinimumHeight(40)
        self.btnUbah.setStyleSheet("QPushButton { background-color: #f39c12; color: white; font-weight: bold; padding: 8px; }")
        self.btnUbah.clicked.connect(self.ubah_data)

        self.btnHapus = QPushButton("🗑️ Hapus")
        self.btnHapus.setMinimumWidth(100)
        self.btnHapus.setMinimumHeight(40)
        self.btnHapus.setStyleSheet("QPushButton { background-color: #e74c3c; color: white; font-weight: bold; padding: 8px; }")
        self.btnHapus.clicked.connect(self.hapus_data)

        self.btnBatal = QPushButton("🔄 Batal")
        self.btnBatal.setMinimumWidth(100)
        self.btnBatal.setMinimumHeight(40)
        self.btnBatal.setStyleSheet("QPushButton { background-color: #3498db; color: white; font-weight: bold; padding: 8px; }")
        self.btnBatal.clicked.connect(self.reset_form)

        self.btnCetak = QPushButton("🖨️ Cetak")
        self.btnCetak.setMinimumWidth(100)
        self.btnCetak.setMinimumHeight(40)
        self.btnCetak.setStyleSheet("QPushButton { background-color: #9b59b6; color: white; font-weight: bold; padding: 8px; }")
        self.btnCetak.clicked.connect(self.cetak_clicked)

        button_layout.addWidget(self.btnTambah)
        button_layout.addWidget(self.btnUbah)
        button_layout.addWidget(self.btnHapus)
        button_layout.addWidget(self.btnBatal)
        button_layout.addWidget(self.btnCetak)
        button_layout.addStretch()

        main_layout.addLayout(button_layout)

        # Table widget
        self.tableView = QTableWidget()
        self.tableView.setColumnCount(4)
        self.tableView.setHorizontalHeaderLabels(["ID", "Keterangan Unit", "Operator ID", "Nama Operator"])

        # Set column widths
        self.tableView.setColumnWidth(0, 80)
        self.tableView.setColumnWidth(1, 400)
        self.tableView.setColumnWidth(2, 100)
        self.tableView.setColumnWidth(3, 200)

        # Table properties
        self.tableView.setAlternatingRowColors(True)
        self.tableView.setSelectionBehavior(QTableWidget.SelectRows)
        self.tableView.setSelectionMode(QTableWidget.SingleSelection)
        self.tableView.setSortingEnabled(False)

        # Style tabel
        self.tableView.setStyleSheet("""
            QTableWidget {
                gridline-color: #bdc3c7;
                background-color: white;
            }
            QTableWidget::item {
                padding: 5px;
            }
            QTableWidget::item:selected {
                background-color: #3498db;
                color: white;
            }
            QHeaderView::section {
                background-color: #34495e;
                color: white;
                padding: 8px;
                font-weight: bold;
            }
        """)

        # Auto resize last column
        header = self.tableView.horizontalHeader()
        header.setStretchLastSection(True)

        # Connect click event
        self.tableView.cellClicked.connect(self.on_row_clicked)

        main_layout.addWidget(self.tableView)

        # Status bar
        self.lblStatus = QLabel("Siap")
        self.lblStatus.setStyleSheet("color: #7f8c8d; padding: 5px;")
        main_layout.addWidget(self.lblStatus)

        print("[OK] UI berhasil dibuat")

    def load_operators(self):
        """Load data operator ke ComboBox"""
        try:
            self.cmbOperator.clear()
            self.cmbOperator.addItem("-- Pilih Operator --", 0)

            query = "SELECT id, nama FROM operator ORDER BY nama"
            operators = self.db.fetch_data(query)

            if operators:
                for operator in operators:
                    self.cmbOperator.addItem(operator[1], operator[0])
                print(f"[OK] Berhasil load {len(operators)} operator")
            else:
                print("[WARNING] Tidak ada data operator")
        except Exception as e:
            print(f"[ERROR] Gagal load operators: {e}")

    def load_data(self):
        """Menampilkan semua data ke table dengan JOIN ke operator"""
        try:
            query = """
                SELECT t.id, t.keteranganUnit, t.operator_id, o.nama
                FROM troubleunit t
                LEFT JOIN operator o ON t.operator_id = o.id
                ORDER BY t.id DESC
            """
            data = self.db.fetch_data(query)

            self.tableView.setSortingEnabled(False)
            self.tableView.setRowCount(0)

            if data:
                for row_idx, row_data in enumerate(data):
                    self.tableView.insertRow(row_idx)

                    for col_idx, value in enumerate(row_data):
                        # Tampilkan nama operator jika ada, jika tidak tampilkan "-"
                        if col_idx == 3 and not value:
                            value = "-"

                        item = QTableWidgetItem(str(value) if value else "")

                        # Center align ID column
                        if col_idx in [0, 2]:
                            item.setTextAlignment(Qt.AlignCenter)

                        # Make all items read-only
                        item.setFlags(item.flags() & ~Qt.ItemIsEditable)

                        self.tableView.setItem(row_idx, col_idx, item)

                self.lblStatus.setText(f"✓ {len(data)} data trouble dimuat")
                print(f"[OK] Berhasil load {len(data)} baris data")
            else:
                self.lblStatus.setText("Tidak ada data")
                print("[INFO] Tidak ada data")

            self.tableView.setSortingEnabled(True)

        except Exception as e:
            print(f"[ERROR] Gagal load data: {e}")
            import traceback
            traceback.print_exc()
            QMessageBox.critical(self, "Error", f"Gagal memuat data: {e}")

    def reset_form(self):
        """Reset form ke kondisi awal"""
        self.textEdit.clear()
        self.textEdit.setFocus()
        self.cmbOperator.setCurrentIndex(0)
        self.current_id = None

        # Update button states
        self.btnTambah.setText("➕ Tambah")
        self.btnTambah.setEnabled(True)
        self.btnUbah.setEnabled(False)
        self.btnHapus.setEnabled(False)

        self.tableView.clearSelection()
        self.lblStatus.setText("Form direset")

        print("[INFO] Form direset")

    def on_row_clicked(self, row, column):
        """Handler ketika row di-click"""
        try:
            print(f"[DEBUG] Row clicked: {row}, Column: {column}")

            # Ambil data dari row yang dipilih
            id_item = self.tableView.item(row, 0)
            keterangan_item = self.tableView.item(row, 1)
            operator_id_item = self.tableView.item(row, 2)

            if not id_item:
                print("[WARNING] ID item tidak ditemukan")
                return

            # Set current ID
            self.current_id = id_item.text()
            print(f"[INFO] Current ID set to: {self.current_id}")

            # Fill form - Keterangan
            if keterangan_item:
                keterangan_text = keterangan_item.text()
                self.textEdit.setPlainText(keterangan_text)
                print(f"[DEBUG] Keterangan loaded: {keterangan_text[:50]}...")
            else:
                self.textEdit.clear()

            # Fill form - Operator
            if operator_id_item and operator_id_item.text():
                try:
                    operator_id = int(operator_id_item.text())
                    print(f"[DEBUG] Looking for operator_id: {operator_id}")

                    found = False
                    for i in range(self.cmbOperator.count()):
                        if self.cmbOperator.itemData(i) == operator_id:
                            self.cmbOperator.setCurrentIndex(i)
                            found = True
                            print(f"[DEBUG] Operator found at index: {i}")
                            break

                    if not found:
                        print(f"[WARNING] Operator ID {operator_id} tidak ditemukan di combobox")
                        self.cmbOperator.setCurrentIndex(0)
                except ValueError as e:
                    print(f"[ERROR] Invalid operator_id: {e}")
                    self.cmbOperator.setCurrentIndex(0)
            else:
                self.cmbOperator.setCurrentIndex(0)

            # Update button states (mode edit)
            self.btnTambah.setText("➕ Baru")
            self.btnUbah.setEnabled(True)
            self.btnHapus.setEnabled(True)

            self.lblStatus.setText(f"Data ID {self.current_id} dipilih")

            print(f"[OK] Data berhasil dimuat untuk edit - ID: {self.current_id}")

        except Exception as e:
            print(f"[ERROR] Error on row click: {e}")
            import traceback
            traceback.print_exc()

    def validate_input(self):
        """Validasi input"""
        keterangan = self.textEdit.toPlainText().strip()
        operator_idx = self.cmbOperator.currentIndex()
        operator_id = self.cmbOperator.currentData()

        if not keterangan:
            QMessageBox.warning(self, "Validasi", "Keterangan Unit harus diisi!")
            self.textEdit.setFocus()
            return False

        if operator_idx == 0 or operator_id in (0, None):
            QMessageBox.warning(self, "Validasi", "Pilih Operator terlebih dahulu!")
            self.cmbOperator.setFocus()
            return False

        return True

    def tambah_data(self):
        """Tambah data baru atau reset untuk tambah baru"""
        try:
            # Jika sedang mode edit, reset form untuk tambah baru
            if self.current_id is not None:
                print("[INFO] Mode edit -> switching to add mode")
                self.reset_form()
                return

            print("[INFO] Mode tambah data baru")

            if not self.validate_input():
                return

            keterangan = self.textEdit.toPlainText().strip()
            operator_id = self.cmbOperator.currentData()

            query = "INSERT INTO troubleunit (keteranganUnit, operator_id) VALUES (%s, %s)"
            params = (keterangan, operator_id)

            success = self.db.execute_query(query, params)

            if success:
                QMessageBox.information(self, "Sukses", "✅ Data berhasil ditambahkan!")
                self.load_data()
                self.reset_form()
                self.lblStatus.setText(f"✓ Data trouble ditambahkan")
            else:
                QMessageBox.critical(self, "Error", "❌ Gagal menambahkan data!")

        except Exception as e:
            print(f"[ERROR] Error tambah data: {e}")
            import traceback
            traceback.print_exc()
            QMessageBox.critical(self, "Error", f"Terjadi kesalahan:\n{e}")

    def ubah_data(self):
        """Update data yang dipilih"""
        try:
            if self.current_id is None or str(self.current_id).strip() == "":
                QMessageBox.warning(self, "Peringatan", "Pilih data yang akan diubah!")
                return

            if not self.validate_input():
                return

            keterangan = self.textEdit.toPlainText().strip()
            operator_id = self.cmbOperator.currentData()

            keterangan_preview = keterangan[:100] + "..." if len(keterangan) > 100 else keterangan
            reply = QMessageBox.question(
                self, "Konfirmasi Ubah",
                f"Ubah data dengan ID {self.current_id}?",
                QMessageBox.Yes | QMessageBox.No,
                QMessageBox.No
            )

            if reply == QMessageBox.Yes:
                query = """
                    UPDATE troubleunit
                    SET keteranganUnit = %s, operator_id = %s
                    WHERE id = %s
                """
                params = (keterangan, operator_id, self.current_id)

                success = self.db.execute_query(query, params)

                if success:
                    QMessageBox.information(self, "Sukses", "✅ Data berhasil diubah!")
                    self.load_data()
                    self.reset_form()
                    self.lblStatus.setText(f"✓ Data ID {self.current_id} diubah")
                else:
                    QMessageBox.critical(self, "Error", "❌ Gagal mengubah data!")

        except Exception as e:
            print(f"[ERROR] Error ubah data: {e}")
            import traceback
            traceback.print_exc()
            QMessageBox.critical(self, "Error", f"Terjadi kesalahan:\n{e}")

    def hapus_data(self):
        """Hapus data yang dipilih"""
        try:
            if self.current_id is None or str(self.current_id).strip() == "":
                QMessageBox.warning(self, "Peringatan", "Pilih data yang akan dihapus!")
                return

            keterangan = self.textEdit.toPlainText().strip()
            keterangan_preview = keterangan[:100] + "..." if len(keterangan) > 100 else keterangan

            reply = QMessageBox.question(
                self, "Konfirmasi Hapus",
                f"HAPUS data dengan ID {self.current_id}?\n\n⚠️ Data yang dihapus tidak dapat dikembalikan!",
                QMessageBox.Yes | QMessageBox.No,
                QMessageBox.No
            )

            if reply == QMessageBox.Yes:
                query = "DELETE FROM troubleunit WHERE id = %s"
                success = self.db.execute_query(query, (self.current_id,))

                if success:
                    QMessageBox.information(self, "Sukses", "✅ Data berhasil dihapus!")
                    self.load_data()
                    self.reset_form()
                    self.lblStatus.setText(f"✓ Data ID {self.current_id} dihapus")
                else:
                    QMessageBox.critical(self, "Error", "❌ Gagal menghapus data!")

        except Exception as e:
            print(f"[ERROR] Error hapus data: {e}")
            import traceback
            traceback.print_exc()
            QMessageBox.critical(self, "Error", f"Terjadi kesalahan:\n{e}")

    def cetak_clicked(self):
        """Tombol CETAK diklik - Langsung save ke PDF"""
        try:
            # Ambil data dari database
            query = """
                SELECT t.id, t.keteranganUnit, o.nama
                FROM troubleunit t
                LEFT JOIN operator o ON t.operator_id = o.id
                ORDER BY t.id DESC
            """
            data = self.db.fetch_data(query)

            if not data:
                QMessageBox.warning(self, "Peringatan", "Tidak ada data untuk dicetak!")
                return

            # Dialog save file
            filename, _ = QFileDialog.getSaveFileName(
                self,
                "Simpan Laporan",
                f"Laporan_TroubleUnit_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf",
                "PDF Files (*.pdf)"
            )

            if not filename:
                return  # User cancel

            # Buat HTML
            html = self.generate_html_report(data)

            # Save to PDF menggunakan QPrinter
            printer = QPrinter(QPrinter.HighResolution)
            printer.setOutputFormat(QPrinter.PdfFormat)
            printer.setOutputFileName(filename)

            # Set landscape orientation (karena keterangan bisa panjang)
            page_layout = QPageLayout()
            page_layout.setOrientation(QPageLayout.Landscape)
            page_layout.setPageSize(QPageSize(QPageSize.A4))
            printer.setPageLayout(page_layout)

            # Print document
            document = QTextDocument()
            document.setHtml(html)
            document.print_(printer)

            QMessageBox.information(
                self, "Sukses",
                f"✅ Laporan berhasil disimpan!\n\n{filename}"
            )

            self.lblStatus.setText(f"✓ Laporan disimpan: {filename}")

        except Exception as e:
            QMessageBox.critical(self, "Error", f"Gagal mencetak:\n{e}")
            print(f"[ERROR] Cetak: {e}")
            import traceback
            traceback.print_exc()

    def generate_html_report(self, data):
        """Generate HTML report sederhana untuk trouble unit"""
        now = datetime.now().strftime("%d-%m-%Y %H:%M:%S")

        html = f"""
        <html>
        <head>
            <style>
                body {{ font-family: Arial; margin: 20px; }}
                h2 {{ text-align: center; }}
                table {{ width: 100%; border-collapse: collapse; margin-top: 20px; }}
                th {{ background-color: #333; color: white; padding: 8px; border: 1px solid black; }}
                td {{ padding: 6px; border: 1px solid black; }}
                .no-col {{ width: 50px; text-align: center; }}
                .operator-col {{ width: 150px; }}
            </style>
        </head>
        <body>
            <h2>LAPORAN TROUBLE UNIT</h2>
            <p>Tanggal: {now}</p>
            <table>
                <tr>
                    <th class="no-col">No</th>
                    <th>Keterangan Unit</th>
                    <th class="operator-col">Operator</th>
                </tr>
        """

        for idx, row in enumerate(data, 1):
            operator_name = row[2] if row[2] else "-"
            keterangan = row[1] if row[1] else ""
            html += f"""
                <tr>
                    <td class="no-col">{idx}</td>
                    <td>{keterangan}</td>
                    <td class="operator-col">{operator_name}</td>
                </tr>
            """

        html += f"""
            </table>
            <p>Total: {len(data)} trouble unit</p>
        </body>
        </html>
        """

        return html

    def closeEvent(self, event):
        """Handler saat form ditutup"""
        try:
            if hasattr(self, 'db'):
                self.db.disconnect()
                print("[INFO] Database connection closed")
        except Exception as e:
            print(f"[ERROR] Error closing database: {e}")

        event.accept()


# Test standalone
if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyle('Fusion')
    window = TroubleUnit()
    window.show()
    sys.exit(app.exec())
