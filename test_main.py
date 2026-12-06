"""Unit test sederhana untuk fungsi utama MyCodeReport."""

import tempfile
import unittest
from pathlib import Path

from main import (
    LaporanFile,
    hitung_jarak,
    hitung_jumlah_fungsi,
    analisis_file,
    pindai_direktori,
    urutkan_laporan,
)


class TestMyCodeReport(unittest.TestCase):

    def test_hitung_jumlah_fungsi(self):
        kode = "def satu():\n    pass\n\nasync def dua():\n    pass\n"
        self.assertEqual(hitung_jumlah_fungsi(kode), 2)

    def test_analisis_file(self):
        with tempfile.TemporaryDirectory() as folder:
            file_py = Path(folder) / "contoh.py"
            file_py.write_text("def halo():\n    print('Hai')\n", encoding="utf-8")
            hasil = analisis_file(file_py)
            self.assertEqual(hasil.jumlah_baris, 2)
            self.assertEqual(hasil.jumlah_fungsi, 1)

    def test_dictionary_statistik(self):
        with tempfile.TemporaryDirectory() as folder:
            Path(folder, "a.py").write_text("print('A')\n", encoding="utf-8")
            laporan, statistik = pindai_direktori(folder)
            self.assertIn("a.py", statistik)
            self.assertEqual(statistik["a.py"], [1, 0])
            self.assertEqual(len(laporan), 1)

    def test_sorting(self):
        data = [
            LaporanFile("besar.py", 20, 2),
            LaporanFile("kecil.py", 5, 1),
        ]
        hasil = urutkan_laporan(data)
        self.assertEqual(hasil[0].nama_file, "kecil.py")

    def test_jarak_dua_vektor(self):
        self.assertAlmostEqual(hitung_jarak([3, 4], [0, 0]), 5.0)


if __name__ == "__main__":
    unittest.main()
