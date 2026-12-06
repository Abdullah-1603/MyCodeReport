import unittest
import tempfile
from pathlib import Path
from contextlib import redirect_stdout
from io import StringIO

from main import (
    hitung_jumlah_fungsi,
    pindai_direktori,
    simpan_laporan,
    LaporanFile,
    tampilkan_laporan
)


class TestTambahanMyCodeReport(unittest.TestCase):

    # Test 1: Folder kosong
    def test_folder_kosong(self):
        with tempfile.TemporaryDirectory() as folder:
            laporan, statistik = pindai_direktori(folder)

            self.assertEqual(len(laporan), 0)
            self.assertEqual(len(statistik), 0)

    # Test 2: Direktori tidak ditemukan
    def test_folder_tidak_ditemukan(self):
        with self.assertRaises(FileNotFoundError):
            pindai_direktori("folder_tidak_ada_12345")

    # Test 3: File dengan syntax error
    def test_syntax_error(self):
        kode = "def contoh(:\n    print('Hello')"
        hasil = hitung_jumlah_fungsi(kode)

        self.assertEqual(hasil, 0)

    # Test 4: Menyimpan laporan
    def test_simpan_laporan(self):
        with tempfile.TemporaryDirectory() as folder:
            data = [LaporanFile("contoh.py", 10, 2)]
            statistik = {"contoh.py": [10, 2]}

            lokasi = Path(folder) / "hasil.txt"
            simpan_laporan(data, statistik, lokasi)

            self.assertTrue(lokasi.exists())

            isi = lokasi.read_text(encoding="utf-8")
            self.assertIn("contoh.py", isi)
            self.assertIn("Total file Python", isi)

    # Test 5: Peringatan file lebih dari 150 baris
    def test_peringatan_150_baris(self):
        data = [LaporanFile("besar.py", 151, 5)]
        statistik = {"besar.py": [151, 5]}

        hasil = StringIO()

        with redirect_stdout(hasil):
            tampilkan_laporan(data, statistik)

        self.assertIn("PERINGATAN", hasil.getvalue())


if __name__ == "__main__":
    unittest.main()
