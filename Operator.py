# -*- coding: utf-8 -*-
from PySide6 import QtWidgets, QtGui
from PySide6.QtCore import Qt
from PySide6.QtPrintSupport import QPrinter
from PySide6.QtGui import QTextDocument, QPageLayout, QPageSize
from crud_operator import crud
from datetime import datetime

class Operator(QtWidgets.QWidget):
    def __init__(self, parent=None):
        super(Operator, self).__init__(parent)

        # Setup UI Manual (tanpa .ui file)
        self.setup_ui_manual()

        # Database
        self.db = crud()

        # Load data
        self.load_data()

    def setup_ui_manual(self):
        """Buat UI secara manual - GAMPANG!"""
        self.setWindowTitle("Operator")
        self.resize(600, 450)

        # Layout utama
        layout = QtWidgets.QVBoxLayout(self)
        layout.setContentsMargins(15, 15, 15, 15)
        layout.setSpacing(10)

        # Header
        header = QtWidgets.QLabel("DATA OPERATOR")
        header.setAlignment(Qt.AlignCenter)
        header.setStyleSheet("""
            QLabel {
                font-size: 18px;
                font-weight: bold;
                color: #2c3e50;
                padding: 10px;
                background-color: #ecf0f1;
                border-radius: 5px;
            }
        """)
        layout.addWidget(header)

        # Form input - Horizontal layout
        input_layout = QtWidgets.QHBoxLayout()
        label = QtWidgets.QLabel("Nama Operator:")
        label.setMinimumWidth(120)
        self.txtNama = QtWidgets.QLineEdit()
        self.txtNama.setMinimumHeight(35)
        self.txtNama.setPlaceholderText("Ketik nama operator...")
        input_layout.addWidget(label)
        input_layout.addWidget(self.txtNama)
        layout.addLayout(input_layout)

        # Tombol-tombol
        btn_layout = QtWidgets.QHBoxLayout()

        self.btnTambah = QtWidgets.QPushButton("➕ Tambah")
        self.btnTambah.setMinimumHeight(40)
        self.btnTambah.setStyleSheet("background-color: #27ae60; color: white; font-weight: bold;")
        self.btnTambah.clicked.connect(self.tambah_clicked)

        self.btnUbah = QtWidgets.QPushButton("✏️ Ubah")
        self.btnUbah.setMinimumHeight(40)
        self.btnUbah.setStyleSheet("background-color: #f39c12; color: white; font-weight: bold;")
        self.btnUbah.clicked.connect(self.ubah_clicked)

        self.btnHapus = QtWidgets.QPushButton("🗑️ Hapus")
        self.btnHapus.setMinimumHeight(40)
        self.btnHapus.setStyleSheet("background-color: #e74c3c; color: white; font-weight: bold;")
        self.btnHapus.clicked.connect(self.hapus_clicked)

        self.btnBersih = QtWidgets.QPushButton("🔄 Bersihkan")
        self.btnBersih.setMinimumHeight(40)
        self.btnBersih.setStyleSheet("background-color: #3498db; color: white; font-weight: bold;")
        self.btnBersih.clicked.connect(self.clear_form)

        self.btnCetak = QtWidgets.QPushButton("🖨️ Cetak")
        self.btnCetak.setMinimumHeight(40)
        self.btnCetak.setStyleSheet("background-color: #9b59b6; color: white; font-weight: bold;")
        self.btnCetak.clicked.connect(self.cetak_clicked)

        btn_layout.addWidget(self.btnTambah)
        btn_layout.addWidget(self.btnUbah)
        btn_layout.addWidget(self.btnHapus)
        btn_layout.addWidget(self.btnBersih)
        btn_layout.addWidget(self.btnCetak)
        layout.addLayout(btn_layout)

        # Tabel
        self.tblOperator = QtWidgets.QTableWidget()
        self.tblOperator.setColumnCount(2)
        self.tblOperator.setHorizontalHeaderLabels(['ID', 'Nama Operator'])
        self.tblOperator.setColumnWidth(0, 100)
        self.tblOperator.setColumnWidth(1, 450)
        self.tblOperator.setSelectionBehavior(QtWidgets.QAbstractItemView.SelectRows)
        self.tblOperator.setSelectionMode(QtWidgets.QAbstractItemView.SingleSelection)
        self.tblOperator.setAlternatingRowColors(True)
        self.tblOperator.clicked.connect(self.table_clicked)

        # Style tabel
        self.tblOperator.setStyleSheet("""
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

        layout.addWidget(self.tblOperator)

        # Status bar
        self.lblStatus = QtWidgets.QLabel("Siap")
        self.lblStatus.setStyleSheet("color: #7f8c8d; padding: 5px;")
        layout.addWidget(self.lblStatus)

        print("[OK] UI dibuat manual - 100% pasti jalan!")

    def load_data(self):
        """Load data dari database"""
        try:
            data = self.db.tampil()
            self.tblOperator.setRowCount(0)

            for row_data in data:
                row = self.tblOperator.rowCount()
                self.tblOperator.insertRow(row)
                self.tblOperator.setItem(row, 0, QtWidgets.QTableWidgetItem(str(row_data[0])))
                self.tblOperator.setItem(row, 1, QtWidgets.QTableWidgetItem(str(row_data[1])))

            self.lblStatus.setText(f"✓ {len(data)} data operator dimuat")
            print(f"[OK] Loaded {len(data)} data")
        except Exception as e:
            self.lblStatus.setText(f"✗ Error: {e}")
            print(f"[ERROR] Load data: {e}")
            QtWidgets.QMessageBox.critical(self, "Error Database", f"Gagal memuat data:\n{e}")

    def tambah_clicked(self):
        """Tombol TAMBAH diklik"""
        nama = self.txtNama.text().strip()

        if not nama:
            QtWidgets.QMessageBox.warning(self, "Validasi", "Nama operator harus diisi!")
            self.txtNama.setFocus()
            return

        try:
            # INSERT data baru
            self.db.simpan("", nama, "", "")
            QtWidgets.QMessageBox.information(self, "Sukses", f"Data '{nama}' berhasil ditambahkan!")
            self.load_data()
            self.clear_form()
            self.lblStatus.setText(f"✓ Data '{nama}' ditambahkan")
            print(f"[OK] Data '{nama}' berhasil ditambahkan")
        except Exception as e:
            QtWidgets.QMessageBox.critical(self, "Error", f"Gagal menambah data:\n{e}")
            self.lblStatus.setText(f"✗ Gagal menambah data")
            print(f"[ERROR] Tambah data: {e}")

    def ubah_clicked(self):
        """Tombol UBAH diklik"""
        row = self.tblOperator.currentRow()

        if row < 0:
            QtWidgets.QMessageBox.warning(self, "Validasi", "Pilih data yang akan diubah dari tabel!")
            return

        id_val = self.tblOperator.item(row, 0).text()
        nama = self.txtNama.text().strip()

        if not nama:
            QtWidgets.QMessageBox.warning(self, "Validasi", "Nama operator harus diisi!")
            self.txtNama.setFocus()
            return

        try:
            # UPDATE data
            self.db.simpan(id_val, nama, "", "")
            QtWidgets.QMessageBox.information(self, "Sukses", f"Data ID {id_val} berhasil diubah!")
            self.load_data()
            self.clear_form()
            self.lblStatus.setText(f"✓ Data ID {id_val} diubah")
            print(f"[OK] Data ID {id_val} diubah")
        except Exception as e:
            QtWidgets.QMessageBox.critical(self, "Error", f"Gagal mengubah data:\n{e}")
            self.lblStatus.setText(f"✗ Gagal mengubah data")
            print(f"[ERROR] Ubah data: {e}")

    def hapus_clicked(self):
        """Tombol HAPUS diklik"""
        row = self.tblOperator.currentRow()

        if row < 0:
            QtWidgets.QMessageBox.warning(self, "Validasi", "Pilih data yang akan dihapus dari tabel!")
            return

        id_val = self.tblOperator.item(row, 0).text()
        nama = self.tblOperator.item(row, 1).text()

        reply = QtWidgets.QMessageBox.question(
            self, 'Konfirmasi Hapus',
            f'Yakin ingin menghapus data ini?\n\nID: {id_val}\nNama: {nama}',
            QtWidgets.QMessageBox.Yes | QtWidgets.QMessageBox.No,
            QtWidgets.QMessageBox.No
        )

        if reply == QtWidgets.QMessageBox.Yes:
            try:
                self.db.hapus(id_val)
                QtWidgets.QMessageBox.information(self, "Sukses", "Data berhasil dihapus!")
                self.load_data()
                self.clear_form()
                self.lblStatus.setText(f"✓ Data ID {id_val} dihapus")
                print(f"[OK] Data ID {id_val} dihapus")
            except Exception as e:
                QtWidgets.QMessageBox.critical(self, "Error", f"Gagal menghapus data:\n{e}")
                self.lblStatus.setText(f"✗ Gagal menghapus data")
                print(f"[ERROR] Hapus data: {e}")

    def table_clicked(self):
        """Saat tabel diklik - isi form"""
        row = self.tblOperator.currentRow()
        if row >= 0:
            id_val = self.tblOperator.item(row, 0).text()
            nama = self.tblOperator.item(row, 1).text()
            self.txtNama.setText(nama)
            self.lblStatus.setText(f"Data ID {id_val} dipilih")

    def clear_form(self):
        """Bersihkan form"""
        self.txtNama.clear()
        self.tblOperator.clearSelection()
        self.lblStatus.setText("Form dibersihkan")
        self.txtNama.setFocus()

    def cetak_clicked(self):
        """Tombol CETAK diklik - Langsung save ke PDF"""
        try:
            # Ambil data dari tabel
            data = self.db.tampil()

            if not data:
                QtWidgets.QMessageBox.warning(self, "Peringatan", "Tidak ada data untuk dicetak!")
                return

            # Dialog save file
            filename, _ = QtWidgets.QFileDialog.getSaveFileName(
                self,
                "Simpan Laporan",
                f"Laporan_Operator_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf",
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

            # Set portrait orientation untuk operator (data lebih sedikit kolom)
            page_layout = QPageLayout()
            page_layout.setOrientation(QPageLayout.Portrait)
            page_layout.setPageSize(QPageSize(QPageSize.A4))
            printer.setPageLayout(page_layout)

            # Print document
            document = QTextDocument()
            document.setHtml(html)
            document.print_(printer)  # Gunakan print_ bukan print

            QtWidgets.QMessageBox.information(
                self, "Sukses",
                f"✅ Laporan berhasil disimpan!\n\n{filename}"
            )

            self.lblStatus.setText(f"✓ Laporan disimpan: {filename}")

        except Exception as e:
            QtWidgets.QMessageBox.critical(self, "Error", f"Gagal mencetak:\n{e}")
            print(f"[ERROR] Cetak: {e}")
            import traceback
            traceback.print_exc()

    def generate_html_report(self, data):
        """Generate HTML report sederhana untuk operator"""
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
            </style>
        </head>
        <body>
            <h2>LAPORAN DATA OPERATOR</h2>
            <p>Tanggal: {now}</p>
            <table>
                <tr>
                    <th>No</th>
                    <th>ID</th>
                    <th>Nama Operator</th>
                </tr>
        """

        for idx, row in enumerate(data, 1):
            html += f"""
                <tr>
                    <td style="text-align: center;">{idx}</td>
                    <td style="text-align: center;">{row[0]}</td>
                    <td>{row[1]}</td>
                </tr>
            """

        html += f"""
            </table>
            <p>Total: {len(data)} operator</p>
        </body>
        </html>
        """

        return html


# Main Program
if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)

    # Set style
    app.setStyle('Fusion')

    window = Operator()
    window.show()

    sys.exit(app.exec())
