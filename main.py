# -*- coding: utf-8 -*-
import sys
import os
import traceback

# Pastikan output console pakai utf-8 (menghindari UnicodeEncodeError di Windows)
try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    # fallback jika Python versi lama tidak support reconfigure
    pass

from PySide6.QtWidgets import QApplication, QMainWindow
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile, QObject


class Main(QMainWindow):
    def __init__(self, parent=None):
        super().__init__(parent)

        # Lokasi folder program
        self.base_path = os.path.dirname(os.path.abspath(__file__))

        # Simpan referensi form yang dibuka agar tidak garbage-collected
        self.opened_forms = []

        # Load form utama (file .ui)
        ui_path = os.path.join(self.base_path, "form.ui")
        self.formUtama = self.load_ui(ui_path)

        # Pasang widget utama & menubar dari loaded UI
        if hasattr(self.formUtama, "centralwidget"):
            self.setCentralWidget(self.formUtama.centralwidget)
        if hasattr(self.formUtama, "menubar"):
            self.setMenuBar(self.formUtama.menubar)

        # Atur ukuran jendela sama dengan yang dirancang di Qt Designer
        try:
            self.resize(self.formUtama.size())
        except Exception:
            pass

        # Hubungkan action/menu
        self.setupConnections()

    def load_ui(self, file_path):
        """Load .ui file and return the root widget"""
        if not os.path.exists(file_path):
            raise RuntimeError(f"UI file tidak ditemukan: {file_path}")

        ui_file = QFile(file_path)
        if not ui_file.open(QFile.ReadOnly):
            raise RuntimeError(f"Gagal membuka UI file: {file_path}")

        loader = QUiLoader()
        form = loader.load(ui_file)
        ui_file.close()
        if form is None:
            raise RuntimeError(f"Loader gagal memuat: {file_path}")
        return form

    def setupConnections(self):
        """
        Cari action di form.ui dan hubungkan ke handler.
        """
        # mapping actionName -> handler (dengan variasi nama yang mungkin)
        possible_actions = {
            "actionFormOperator": self.bukaFormOperator,
            "actionFormChecklistUnit": self.bukaFormCheckList,
            "actionFormCheckListUnit": self.bukaFormCheckList,  # variasi nama
            "actionFormHauling": self.bukaFormHauling,
            "actionFormHauling_2": self.bukaFormHauling,  # FIX: nama yang benar di UI!
            "actionFormToubleUnit": self.bukaFormTrouble,  # TYPO di form.ui: "Touble"
            "actionFormTroubleUnit": self.bukaFormTrouble,  # accommodate correct spelling
        }

        print("\n===== MENGECEK KONEKSI MENU =====")
        for name, func in possible_actions.items():
            action = self.formUtama.findChild(QObject, name)
            if action:
                try:
                    action.triggered.connect(func)
                    print(f"[OK] Berhasil connect: {name}")
                except Exception as e:
                    print(f"[ERROR] Gagal connect {name}: {e}")
            else:
                print(f"[WARNING] Tidak menemukan action: {name}")
        print("=================================\n")

    # --- Handlers untuk membuka form ---

    def bukaFormOperator(self):
        """Buka Form Operator"""
        print("[INFO] Membuka Form Operator...")
        try:
            # Prioritas 1: Import dari Operator.py
            try:
                from Operator import Operator
                print("[DEBUG] Berhasil import Operator dari Operator.py")
                form = Operator(self)
                self._show_and_register(form)
                print("[OK] Operator berhasil dibuka!")
                return
            except ImportError as ie:
                print(f"[WARN] Import Operator gagal: {ie}")

            # Prioritas 2: Import FormOperator
            try:
                from FormOperator import FormOperator
                print("[DEBUG] Berhasil import FormOperator dari FormOperator.py")
                form = FormOperator(self)
                self._show_and_register(form)
                return
            except ImportError as ie:
                print(f"[WARN] Import FormOperator gagal: {ie}")

            # Prioritas 3: Import dari crud_operator.py
            try:
                from crud_operator import FormOperator
                print("[DEBUG] Berhasil import FormOperator dari crud_operator.py")
                form = FormOperator(self)
                self._show_and_register(form)
                return
            except ImportError as ie:
                print(f"[WARN] Import dari crud_operator.py gagal: {ie}")

        except Exception as e:
            print(f"[ERROR] Semua upaya import FormOperator gagal: {e}")
            traceback.print_exc()

        # Fallback ke .ui file
        print("[INFO] Mencoba fallback ke FormOperator.ui...")
        ui_path = os.path.join(self.base_path, "FormOperator.ui")
        if os.path.exists(ui_path):
            self.openNewForm(ui_path)
        else:
            print(f"[ERROR] File FormOperator.ui juga tidak ditemukan!")

    def bukaFormCheckList(self):
        """Buka Form Checklist - ALL IN ONE VERSION"""
        print("[INFO] Membuka Form Checklist...")
        try:
            # ✅ Import ChecklistUnit (All-in-One: Entity + CRUD + Form)
            from ChecklistUnit import ChecklistUnit
            print("[DEBUG] Berhasil import ChecklistUnit dari ChecklistUnit.py")
            form = ChecklistUnit(self)
            self._show_and_register(form)
            print("[OK] ChecklistUnit berhasil dibuka!")
            return

        except ImportError as ie:
            print(f"[ERROR] Import ChecklistUnit gagal: {ie}")
            traceback.print_exc()
        except Exception as e:
            print(f"[ERROR] Error saat membuat ChecklistUnit: {e}")
            traceback.print_exc()

        # Fallback ke .ui file (jika ada)
        print("[INFO] Mencoba fallback ke FormChecklistUnit.ui...")
        ui_path = os.path.join(self.base_path, "FormChecklistUnit.ui")
        if os.path.exists(ui_path):
            self.openNewForm(ui_path)
        else:
            # Coba nama alternatif
            ui_path2 = os.path.join(self.base_path, "FormCheckListUnit.ui")
            if os.path.exists(ui_path2):
                self.openNewForm(ui_path2)
            else:
                print(f"[ERROR] File UI Checklist tidak ditemukan!")
                print("[ERROR] Form Checklist tidak dapat dibuka dengan cara apapun!")

    def bukaFormHauling(self):
        """Buka Form Hauling"""
        print("[INFO] Membuka Form Hauling...")
        try:
            # Prioritas 1: Import dari Hauling.py
            try:
                from Hauling import Hauling
                print("[DEBUG] Berhasil import Hauling dari Hauling.py")
                form = Hauling(self)
                self._show_and_register(form)
                print("[OK] Hauling berhasil dibuka!")
                return
            except ImportError as ie:
                print(f"[WARN] Import Hauling gagal: {ie}")

            # Prioritas 2: Import FormHauling
            try:
                from FormHauling import FormHauling
                print("[DEBUG] Berhasil import FormHauling dari FormHauling.py")
                form = FormHauling(self)
                self._show_and_register(form)
                return
            except ImportError as ie:
                print(f"[WARN] Import FormHauling gagal: {ie}")

            # Prioritas 3: Import dari crud_hauling.py
            try:
                from crud_hauling import FormHauling
                print("[DEBUG] Berhasil import FormHauling dari crud_hauling.py")
                form = FormHauling(self)
                self._show_and_register(form)
                return
            except ImportError as ie:
                print(f"[WARN] Import dari crud_hauling.py gagal: {ie}")

        except Exception as e:
            print(f"[ERROR] Semua upaya import FormHauling gagal!")
            print(f"[ERROR] Detail: {e}")
            traceback.print_exc()

        # Fallback ke .ui file
        print("[INFO] Mencoba fallback ke FormHauling.ui...")
        ui_path = os.path.join(self.base_path, "FormHauling.ui")
        if os.path.exists(ui_path):
            self.openNewForm(ui_path)
        else:
            print(f"[ERROR] File FormHauling.ui juga tidak ditemukan!")
            print("[ERROR] Form Hauling tidak dapat dibuka dengan cara apapun!")

    def bukaFormTrouble(self):
        """Buka Form Trouble Unit"""
        print("[INFO] Membuka Form Trouble Unit...")
        try:
            # Prioritas 1: Import dari TroubleUnit.py
            try:
                from TroubleUnit import TroubleUnit
                print("[DEBUG] Berhasil import TroubleUnit dari TroubleUnit.py")
                form = TroubleUnit(self)
                self._show_and_register(form)
                print("[OK] TroubleUnit berhasil dibuka!")
                return
            except ImportError as ie:
                print(f"[WARN] Import TroubleUnit gagal: {ie}")

            # Prioritas 2: Import FormTroubleUnit
            try:
                from FormTroubleUnit import FormTroubleUnit
                print("[DEBUG] Berhasil import FormTroubleUnit dari FormTroubleUnit.py")
                form = FormTroubleUnit(self)
                self._show_and_register(form)
                return
            except ImportError as ie:
                print(f"[WARN] Import FormTroubleUnit gagal: {ie}")

        except Exception as e:
            print(f"[ERROR] Semua upaya import TroubleUnit gagal!")
            print(f"[ERROR] Detail: {e}")
            traceback.print_exc()

        # Fallback ke .ui file
        print("[INFO] Mencoba fallback ke FormTroubleUnit.ui...")
        ui_path = os.path.join(self.base_path, "FormTroubleUnit.ui")
        if os.path.exists(ui_path):
            self.openNewForm(ui_path)
        else:
            print(f"[ERROR] File FormTroubleUnit.ui juga tidak ditemukan!")
            print("[ERROR] Form Trouble Unit tidak dapat dibuka dengan cara apapun!")

    def openNewForm(self, ui_path):
        """Generic loader untuk .ui file"""
        if not os.path.exists(ui_path):
            print(f"[ERROR] File tidak ditemukan: {ui_path}")
            return

        try:
            form_name = os.path.basename(ui_path).replace('.ui', '')
            print(f"[INFO] Loading UI file: {form_name}")
            form = self.load_ui(ui_path)
            self._show_and_register(form)
            print(f"[OK] Form ditampilkan: {form_name}")
        except Exception as e:
            print(f"[ERROR] Gagal membuka form: {e}")
            traceback.print_exc()

    def _show_and_register(self, form_widget):
        """Utility: simpan referensi dan tampilkan form"""
        if form_widget is None:
            print("[ERROR] form_widget is None, tidak dapat ditampilkan")
            return

        # Simpan referensi
        self.opened_forms.append(form_widget)

        print(f"[DEBUG] Menampilkan form: {form_widget.__class__.__name__}")
        print(f"[DEBUG] Form type: {type(form_widget)}")

        try:
            parent = form_widget.parent()
            print(f"[DEBUG] Form parent: {parent}")
        except Exception as e:
            print(f"[DEBUG] Form parent: (unable to get - {e})")

        # Tampilkan form
        try:
            form_widget.show()
            form_widget.raise_()
            form_widget.activateWindow()
            print(f"[OK] ✓ Form {form_widget.__class__.__name__} berhasil ditampilkan!")
        except Exception as e:
            print(f"[ERROR] Gagal menampilkan window: {e}")
            traceback.print_exc()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = Main()
    window.show()
    sys.exit(app.exec())
