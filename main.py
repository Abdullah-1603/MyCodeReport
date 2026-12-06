"""
MyCodeReport
Aplikasi CLI sederhana untuk menganalisis file Python (.py).
"""

import argparse
import ast
import math
from pathlib import Path


class LaporanFile:
    """Menyimpan informasi hasil analisis satu file Python."""

    def __init__(self, nama_file, jumlah_baris, jumlah_fungsi):
        self.nama_file = str(nama_file)
        self.jumlah_baris = jumlah_baris
        self.jumlah_fungsi = jumlah_fungsi

    def tampilkan_info(self):
        """Mengembalikan informasi file dalam bentuk teks."""
        return (
            f"{self.nama_file} | "
            f"{self.jumlah_baris} baris | "
            f"{self.jumlah_fungsi} fungsi"
        )


def hitung_jumlah_fungsi(teks):
    """Menghitung fungsi def dan async def menggunakan modul AST."""
    try:
        pohon = ast.parse(teks)
    except SyntaxError:
        # File dengan sintaks belum valid tetap dapat dihitung barisnya.
        return 0

    return sum(
        1 for node in ast.walk(pohon)
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
    )


def analisis_file(path_file):
    """Menganalisis jumlah baris dan fungsi dari satu file Python."""
    path_file = Path(path_file)
    teks = path_file.read_text(encoding="utf-8", errors="replace")
    jumlah_baris = len(teks.splitlines())
    jumlah_fungsi = hitung_jumlah_fungsi(teks)

    return LaporanFile(
        nama_file=path_file,
        jumlah_baris=jumlah_baris,
        jumlah_fungsi=jumlah_fungsi
    )


def pindai_direktori(direktori):
    """
    Memindai direktori secara rekursif.
    Menghasilkan list objek laporan dan dictionary statistik.
    """
    direktori = Path(direktori)

    if not direktori.exists():
        raise FileNotFoundError(f"Direktori tidak ditemukan: {direktori}")
    if not direktori.is_dir():
        raise NotADirectoryError(f"Path bukan direktori: {direktori}")

    daftar_laporan = []
    statistik = {}

    for path_file in sorted(direktori.rglob("*.py")):
        try:
            laporan = analisis_file(path_file)
            nama_relatif = str(path_file.relative_to(direktori))
            daftar_laporan.append(
                LaporanFile(nama_relatif, laporan.jumlah_baris,
                            laporan.jumlah_fungsi)
            )
            # Dictionary menyimpan [jumlah_baris, jumlah_fungsi].
            statistik[nama_relatif] = [
                laporan.jumlah_baris,
                laporan.jumlah_fungsi
            ]
        except (OSError, UnicodeError) as error:
            print(f"[PERINGATAN] Gagal membaca {path_file}: {error}")

    return daftar_laporan, statistik


def urutkan_laporan(daftar_laporan):
    """Mengurutkan laporan dari jumlah baris paling sedikit."""
    return sorted(daftar_laporan, key=lambda item: item.jumlah_baris)


def hitung_jarak(file_a, file_b):
    """
    Menghitung jarak Euclidean antara dua file.
    Setiap file direpresentasikan sebagai vektor [baris, fungsi].
    """
    selisih_baris = file_a[0] - file_b[0]
    selisih_fungsi = file_a[1] - file_b[1]
    return math.sqrt(selisih_baris ** 2 + selisih_fungsi ** 2)


def tampilkan_laporan(daftar_laporan, statistik):
    """Menampilkan laporan analisis ke terminal."""
    print("\n========== HASIL ANALISIS MYCODEREPORT ==========")

    if not daftar_laporan:
        print("Tidak ditemukan file Python (.py) pada direktori tersebut.")
        return

    print(f"{'No.':<5}{'Nama File':<35}{'Baris':>10}{'Fungsi':>10}")
    print("-" * 60)

    for nomor, item in enumerate(urutkan_laporan(daftar_laporan), start=1):
        print(
            f"{nomor:<5}{item.nama_file:<35}"
            f"{item.jumlah_baris:>10}{item.jumlah_fungsi:>10}"
        )
        if item.jumlah_baris > 150:
            print(f"     [PERINGATAN] {item.nama_file} memiliki lebih dari 150 baris.")

    total_file = len(statistik)
    total_baris = sum(data[0] for data in statistik.values())
    total_fungsi = sum(data[1] for data in statistik.values())

    print("-" * 60)
    print(f"Total file Python : {total_file}")
    print(f"Total jumlah baris: {total_baris}")
    print(f"Total fungsi      : {total_fungsi}")


def simpan_laporan(daftar_laporan, statistik, lokasi_output):
    """Menyimpan laporan akhir ke file teks."""
    lokasi_output = Path(lokasi_output)
    lokasi_output.parent.mkdir(parents=True, exist_ok=True)

    baris_laporan = [
        "========== LAPORAN MYCODEREPORT ==========",
        ""
    ]

    if not daftar_laporan:
        baris_laporan.append("Tidak ditemukan file Python (.py).")
    else:
        for nomor, item in enumerate(urutkan_laporan(daftar_laporan), start=1):
            baris_laporan.append(
                f"{nomor}. {item.nama_file} | "
                f"{item.jumlah_baris} baris | "
                f"{item.jumlah_fungsi} fungsi"
            )
            if item.jumlah_baris > 150:
                baris_laporan.append(
                    f"   PERINGATAN: {item.nama_file} memiliki lebih dari 150 baris."
                )

    baris_laporan.extend([
        "",
        f"Total file Python : {len(statistik)}",
        f"Total jumlah baris: {sum(data[0] for data in statistik.values())}",
        f"Total fungsi      : {sum(data[1] for data in statistik.values())}",
    ])

    lokasi_output.write_text("\n".join(baris_laporan) + "\n", encoding="utf-8")
    return lokasi_output


def main():
    parser = argparse.ArgumentParser(
        description="MyCodeReport - alat analisis statistik file Python."
    )
    parser.add_argument(
        "direktori", nargs="?", default=".",
        help="Direktori yang akan dipindai (default: direktori saat ini)."
    )
    parser.add_argument(
        "--output", default="laporan/hasil_laporan.txt",
        help="Lokasi file laporan teks."
    )
    parser.add_argument(
        "--distance", nargs=2, metavar=("FILE_A", "FILE_B"),
        help="Hitung jarak dua file berdasarkan nama relatif hasil pemindaian."
    )
    args = parser.parse_args()

    try:
        daftar_laporan, statistik = pindai_direktori(args.direktori)
        tampilkan_laporan(daftar_laporan, statistik)
        hasil = simpan_laporan(daftar_laporan, statistik, args.output)
        print(f"\nLaporan berhasil disimpan ke: {hasil}")

        if args.distance:
            file_a, file_b = args.distance
            if file_a not in statistik or file_b not in statistik:
                print("\n[ERROR] Nama file tidak ditemukan dalam hasil pemindaian.")
                print("Gunakan nama relatif seperti: folder/contoh.py")
            else:
                jarak = hitung_jarak(statistik[file_a], statistik[file_b])
                print(f"\nJarak antara {file_a} dan {file_b}: {jarak:.2f}")

    except (FileNotFoundError, NotADirectoryError) as error:
        print(f"[ERROR] {error}")
        raise SystemExit(1)


if __name__ == "__main__":
    main()
