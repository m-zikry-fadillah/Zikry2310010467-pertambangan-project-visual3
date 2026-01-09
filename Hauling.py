# -*- coding: utf-8 -*-
from PySide6 import QtWidgets, QtGui
from PySide6.QtCore import Qt, QDateTime
from PySide6.QtPrintSupport import QPrinter
from PySide6.QtGui import QTextDocument, QPageLayout, QPageSize
from crud_hauling import HaulingCRUD
from crud_operator import crud as OperatorCRUD
from datetime import datetime

class Hauling(QtWidgets.QWidget):
    def __init__(self, parent=None):
        super(Hauling, self).__init__(parent)

        # Setup UI Manual
        self.setup_ui_manual()

        # Database
        try:
            self.db = HaulingCRUD()
            self.operator_db = OperatorCRUD()
            print("[OK] Database initialized")
        except Exception as e:
            print(f"[ERROR] Database init: {e}")
            QtWidgets.QMessageBox.critical(self, "Error", f"Gagal koneksi database:\n{e}")
            return

        # Load data
        self.load_operators()
        self.load_data()

    def setup_ui_manual(self):
        """Buat UI secara manual"""
        self.setWindowTitle("Hauling")
        self.resize(900, 600)

        # Layout utama
        layout = QtWidgets.QVBoxLayout(self)
        layout.setContentsMargins(15, 15, 15, 15)
        layout.setSpacing(10)

        # Header
        header = QtWidgets.QLabel("DATA HAULING")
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

        # Form Input (Grid Layout)
        form_group = QtWidgets.QGroupBox("Form Input")
        form_layout = QtWidgets.QGridLayout()

        # Row 0
        form_layout.addWidget(QtWidgets.QLabel("Loading:"), 0, 0)
        self.txtLoading = QtWidgets.QLineEdit()
        self.txtLoading.setPlaceholderText("Contoh: Loading Point A")
        form_layout.addWidget(self.txtLoading, 0, 1)

        form_layout.addWidget(QtWidgets.QLabel("Dumping:"), 0, 2)
        self.txtDumping = QtWidgets.QLineEdit()
        self.txtDumping.setPlaceholderText("Contoh: Dumping Area B")
        form_layout.addWidget(self.txtDumping, 0, 3)

        # Row 1
        form_layout.addWidget(QtWidgets.QLabel("Lokasi Loading:"), 1, 0)
        self.txtLokasiLoading = QtWidgets.QLineEdit()
        self.txtLokasiLoading.setPlaceholderText("Contoh: Pit A")
        form_layout.addWidget(self.txtLokasiLoading, 1, 1)

        form_layout.addWidget(QtWidgets.QLabel("Lokasi Hauling:"), 1, 2)
        self.txtLokasiHauling = QtWidgets.QLineEdit()
        self.txtLokasiHauling.setPlaceholderText("Contoh: Disposal C")
        form_layout.addWidget(self.txtLokasiHauling, 1, 3)

        # Row 2
        form_layout.addWidget(QtWidgets.QLabel("Waktu:"), 2, 0)
        self.dtWaktu = QtWidgets.QDateTimeEdit()
        self.dtWaktu.setDateTime(QDateTime.currentDateTime())
        self.dtWaktu.setDisplayFormat("dd-MM-yyyy HH:mm:ss")
        self.dtWaktu.setCalendarPopup(True)
        form_layout.addWidget(self.dtWaktu, 2, 1)

        form_layout.addWidget(QtWidgets.QLabel("Operator:"), 2, 2)
        self.cmbOperator = QtWidgets.QComboBox()
        self.cmbOperator.setMinimumHeight(30)
        form_layout.addWidget(self.cmbOperator, 2, 3)

        form_group.setLayout(form_layout)
        layout.addWidget(form_group)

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
        self.tblHauling = QtWidgets.QTableWidget()
        self.tblHauling.setColumnCount(8)
        self.tblHauling.setHorizontalHeaderLabels([
            'ID', 'Loading', 'Dumping', 'Lok. Loading',
            'Lok. Hauling', 'Waktu', 'ID Operator', 'Nama Operator'
        ])

        # Set column widths
        self.tblHauling.setColumnWidth(0, 50)   # ID
        self.tblHauling.setColumnWidth(1, 120)  # Loading
        self.tblHauling.setColumnWidth(2, 120)  # Dumping
        self.tblHauling.setColumnWidth(3, 100)  # Lok Loading
        self.tblHauling.setColumnWidth(4, 100)  # Lok Hauling
        self.tblHauling.setColumnWidth(5, 150)  # Waktu
        self.tblHauling.setColumnWidth(6, 80)   # ID Operator
        self.tblHauling.setColumnWidth(7, 150)  # Nama Operator

        self.tblHauling.setSelectionBehavior(QtWidgets.QAbstractItemView.SelectRows)
        self.tblHauling.setSelectionMode(QtWidgets.QAbstractItemView.SingleSelection)
        self.tblHauling.setAlternatingRowColors(True)
        self.tblHauling.clicked.connect(self.table_clicked)

        # Style tabel
        self.tblHauling.setStyleSheet("""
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

        layout.addWidget(self.tblHauling)

        # Status bar
        self.lblStatus = QtWidgets.QLabel("Siap")
        self.lblStatus.setStyleSheet("color: #7f8c8d; padding: 5px;")
        layout.addWidget(self.lblStatus)

        print("[OK] UI dibuat manual")

    def load_operators(self):
        """Load daftar operator ke ComboBox"""
        try:
            operators = self.operator_db.tampil()
            self.cmbOperator.clear()
            self.cmbOperator.addItem("-- Pilih Operator --", None)

            if not operators:
                QtWidgets.QMessageBox.warning(
                    self, "Peringatan",
                    "⚠️ Tidak ada operator di database!\n\n"
                    "Silakan tambahkan operator terlebih dahulu di Form Operator."
                )
                return

            for op in operators:
                operator_id = op[0]
                operator_name = op[1]
                self.cmbOperator.addItem(operator_name, operator_id)

            print(f"[OK] Loaded {len(operators)} operators")

        except Exception as e:
            print(f"[ERROR] Load operators: {e}")
            QtWidgets.QMessageBox.warning(self, "Error", f"Gagal load operator:\n{e}")

    def load_data(self):
        """Load data hauling dari database"""
        try:
            data = self.db.tampil()
            self.tblHauling.setRowCount(0)

            for row_data in data:
                row = self.tblHauling.rowCount()
                self.tblHauling.insertRow(row)

                # ID
                self.tblHauling.setItem(row, 0, QtWidgets.QTableWidgetItem(str(row_data[0])))
                # Loading
                self.tblHauling.setItem(row, 1, QtWidgets.QTableWidgetItem(str(row_data[1])))
                # Dumping
                self.tblHauling.setItem(row, 2, QtWidgets.QTableWidgetItem(str(row_data[2])))
                # Lokasi Loading
                self.tblHauling.setItem(row, 3, QtWidgets.QTableWidgetItem(str(row_data[3])))
                # Lokasi Hauling
                self.tblHauling.setItem(row, 4, QtWidgets.QTableWidgetItem(str(row_data[4])))
                # Waktu
                self.tblHauling.setItem(row, 5, QtWidgets.QTableWidgetItem(str(row_data[5])))
                # ID Operator
                self.tblHauling.setItem(row, 6, QtWidgets.QTableWidgetItem(str(row_data[6])))
                # Nama Operator
                operator_name = row_data[7] if row_data[7] else "-"
                self.tblHauling.setItem(row, 7, QtWidgets.QTableWidgetItem(operator_name))

            self.lblStatus.setText(f"✓ {len(data)} data hauling dimuat")
            print(f"[OK] Loaded {len(data)} data")

        except Exception as e:
            self.lblStatus.setText(f"✗ Error: {e}")
            print(f"[ERROR] Load data: {e}")
            QtWidgets.QMessageBox.critical(self, "Error", f"Gagal memuat data:\n{e}")

    def tambah_clicked(self):
        """Tombol TAMBAH diklik"""
        loading = self.txtLoading.text().strip()
        dumping = self.txtDumping.text().strip()
        lokasi_loading = self.txtLokasiLoading.text().strip()
        lokasi_hauling = self.txtLokasiHauling.text().strip()
        waktu = self.dtWaktu.dateTime().toString("yyyy-MM-dd HH:mm:ss")
        operator_id = self.cmbOperator.currentData()

        # Validasi
        if not loading:
            QtWidgets.QMessageBox.warning(self, "Validasi", "Loading harus diisi!")
            self.txtLoading.setFocus()
            return

        if not dumping:
            QtWidgets.QMessageBox.warning(self, "Validasi", "Dumping harus diisi!")
            self.txtDumping.setFocus()
            return

        if not lokasi_loading:
            QtWidgets.QMessageBox.warning(self, "Validasi", "Lokasi Loading harus diisi!")
            self.txtLokasiLoading.setFocus()
            return

        if not lokasi_hauling:
            QtWidgets.QMessageBox.warning(self, "Validasi", "Lokasi Hauling harus diisi!")
            self.txtLokasiHauling.setFocus()
            return

        if operator_id is None:
            QtWidgets.QMessageBox.warning(self, "Validasi", "Silakan pilih operator!")
            self.cmbOperator.setFocus()
            return

        try:
            success = self.db.simpan("", loading, dumping, lokasi_loading, lokasi_hauling, waktu, operator_id)

            if success:
                QtWidgets.QMessageBox.information(self, "Sukses", "✅ Data berhasil ditambahkan!")
                self.load_data()
                self.clear_form()
                self.lblStatus.setText(f"✓ Data '{loading}' ditambahkan")
            else:
                QtWidgets.QMessageBox.critical(self, "Error", "❌ Gagal menambah data!")

        except Exception as e:
            QtWidgets.QMessageBox.critical(self, "Error", f"Error:\n{e}")
            print(f"[ERROR] Tambah: {e}")

    def ubah_clicked(self):
        """Tombol UBAH diklik"""
        row = self.tblHauling.currentRow()

        if row < 0:
            QtWidgets.QMessageBox.warning(self, "Validasi", "Pilih data yang akan diubah!")
            return

        id_val = self.tblHauling.item(row, 0).text()
        loading = self.txtLoading.text().strip()
        dumping = self.txtDumping.text().strip()
        lokasi_loading = self.txtLokasiLoading.text().strip()
        lokasi_hauling = self.txtLokasiHauling.text().strip()
        waktu = self.dtWaktu.dateTime().toString("yyyy-MM-dd HH:mm:ss")
        operator_id = self.cmbOperator.currentData()

        # Validasi
        if not loading or not dumping or not lokasi_loading or not lokasi_hauling:
            QtWidgets.QMessageBox.warning(self, "Validasi", "Semua field harus diisi!")
            return

        if operator_id is None:
            QtWidgets.QMessageBox.warning(self, "Validasi", "Silakan pilih operator!")
            return

        try:
            success = self.db.simpan(id_val, loading, dumping, lokasi_loading, lokasi_hauling, waktu, operator_id)

            if success:
                QtWidgets.QMessageBox.information(self, "Sukses", f"✅ Data ID {id_val} berhasil diubah!")
                self.load_data()
                self.clear_form()
                self.lblStatus.setText(f"✓ Data ID {id_val} diubah")
            else:
                QtWidgets.QMessageBox.critical(self, "Error", "❌ Gagal mengubah data!")

        except Exception as e:
            QtWidgets.QMessageBox.critical(self, "Error", f"Error:\n{e}")

    def hapus_clicked(self):
        """Tombol HAPUS diklik"""
        row = self.tblHauling.currentRow()

        if row < 0:
            QtWidgets.QMessageBox.warning(self, "Validasi", "Pilih data yang akan dihapus!")
            return

        id_val = self.tblHauling.item(row, 0).text()
        loading = self.tblHauling.item(row, 1).text()

        reply = QtWidgets.QMessageBox.question(
            self, 'Konfirmasi Hapus',
            f'Yakin ingin menghapus data ini?\n\nID: {id_val}\nLoading: {loading}',
            QtWidgets.QMessageBox.Yes | QtWidgets.QMessageBox.No,
            QtWidgets.QMessageBox.No
        )

        if reply == QtWidgets.QMessageBox.Yes:
            try:
                success = self.db.hapus(id_val)
                if success:
                    QtWidgets.QMessageBox.information(self, "Sukses", "✅ Data berhasil dihapus!")
                    self.load_data()
                    self.clear_form()
                    self.lblStatus.setText(f"✓ Data ID {id_val} dihapus")
            except Exception as e:
                QtWidgets.QMessageBox.critical(self, "Error", f"Error:\n{e}")

    def table_clicked(self):
        """Saat tabel diklik - isi form"""
        row = self.tblHauling.currentRow()
        if row >= 0:
            # Ambil data dari tabel
            id_val = self.tblHauling.item(row, 0).text()
            loading = self.tblHauling.item(row, 1).text()
            dumping = self.tblHauling.item(row, 2).text()
            lok_loading = self.tblHauling.item(row, 3).text()
            lok_hauling = self.tblHauling.item(row, 4).text()
            waktu_str = self.tblHauling.item(row, 5).text()
            operator_id = self.tblHauling.item(row, 6).text()

            # Isi form
            self.txtLoading.setText(loading)
            self.txtDumping.setText(dumping)
            self.txtLokasiLoading.setText(lok_loading)
            self.txtLokasiHauling.setText(lok_hauling)

            # Parse waktu
            try:
                waktu_dt = QDateTime.fromString(waktu_str, "yyyy-MM-dd HH:mm:ss")
                self.dtWaktu.setDateTime(waktu_dt)
            except:
                pass

            # Set operator
            for i in range(self.cmbOperator.count()):
                if str(self.cmbOperator.itemData(i)) == str(operator_id):
                    self.cmbOperator.setCurrentIndex(i)
                    break

            self.lblStatus.setText(f"Data ID {id_val} dipilih")

    def clear_form(self):
        """Bersihkan form"""
        self.txtLoading.clear()
        self.txtDumping.clear()
        self.txtLokasiLoading.clear()
        self.txtLokasiHauling.clear()
        self.dtWaktu.setDateTime(QDateTime.currentDateTime())
        self.cmbOperator.setCurrentIndex(0)
        self.tblHauling.clearSelection()
        self.lblStatus.setText("Form dibersihkan")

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
                f"Laporan_Hauling_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf",
                "PDF Files (*.pdf)"
            )

            if not filename:
                return  # User cancel

            # Buat HTML
            html = self.generate_html_report(data)

            # Save to PDF menggunakan QPrinter
            from PySide6.QtPrintSupport import QPrinter
            from PySide6.QtGui import QTextDocument, QPageLayout, QPageSize

            printer = QPrinter(QPrinter.HighResolution)
            printer.setOutputFormat(QPrinter.PdfFormat)
            printer.setOutputFileName(filename)

            # Set landscape orientation
            page_layout = QPageLayout()
            page_layout.setOrientation(QPageLayout.Landscape)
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
        """Generate HTML report sederhana"""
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
            <h2>LAPORAN DATA HAULING</h2>
            <p>Tanggal: {now}</p>
            <table>
                <tr>
                    <th>No</th>
                    <th>Loading</th>
                    <th>Dumping</th>
                    <th>Lok. Loading</th>
                    <th>Lok. Hauling</th>
                    <th>Waktu</th>
                    <th>Operator</th>
                </tr>
        """

        for idx, row in enumerate(data, 1):
            operator_name = row[7] if row[7] else "-"
            html += f"""
                <tr>
                    <td>{idx}</td>
                    <td>{row[1]}</td>
                    <td>{row[2]}</td>
                    <td>{row[3]}</td>
                    <td>{row[4]}</td>
                    <td>{row[5]}</td>
                    <td>{operator_name}</td>
                </tr>
            """

        html += f"""
            </table>
            <p>Total: {len(data)} data</p>
        </body>
        </html>
        """

        return html




# Main Program
if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    app.setStyle('Fusion')
    window = Hauling()
    window.show()
    sys.exit(app.exec())
