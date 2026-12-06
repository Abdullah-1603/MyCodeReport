# MyCodeReport

MyCodeReport adalah aplikasi command-line (CLI) berbasis Python untuk memindai direktori, menghitung statistik dasar file Python (`.py`), mengurutkan hasil, dan menyimpan laporan ke file teks.

## Fitur

1. **CLI** untuk menerima direktori yang akan dianalisis.
2. **Dictionary** untuk menyimpan statistik `[jumlah_baris, jumlah_fungsi]` setiap file.
3. **Sorting** laporan berdasarkan jumlah baris, dari paling sedikit.
4. **OOP** menggunakan class `LaporanFile`.
5. **Penyimpanan teks** ke `laporan/hasil_laporan.txt`.
6. **Git dan unit testing** melalui repository Git dan `unittest`.
7. **Peringatan** jika file memiliki lebih dari 150 baris.
8. **Jarak vektor 2D** menggunakan rumus Euclidean.
9. **Program C terpisah** pada `hello.c`.
10. **Multithreading** sederhana pada `test_thread.py`.

## Persyaratan

- Python 3.8 atau lebih baru.
- Compiler C, misalnya GCC, untuk menjalankan `hello.c`.
- Git untuk pengelolaan versi.

Tidak ada pustaka Python eksternal yang perlu diinstal.

## Cara menjalankan

Buka terminal pada folder proyek, lalu jalankan:

```bash
python main.py
```

Untuk memindai folder tertentu:

```bash
python main.py path/ke/folder
```

Untuk menentukan lokasi laporan:

```bash
python main.py path/ke/folder --output laporan/hasil_laporan.txt
```

Untuk menghitung jarak dua file yang ditemukan:

```bash
python main.py . --distance main.py test_main.py
```

Nama file pada opsi `--distance` mengikuti path relatif dari direktori yang dipindai.

## Menjalankan unit test

```bash
python -m unittest -v
```

## Menjalankan simulasi thread

```bash
python test_thread.py
```

## Menjalankan program C

Dengan GCC:

```bash
gcc hello.c -o hello
```

Jalankan hasil kompilasi:

- Windows: `hello.exe`
- Linux/macOS: `./hello`

## Inisialisasi Git

Jalankan perintah berikut dari folder proyek:

```bash
git init
git add .
git commit -m "Initial commit MyCodeReport"
```

Jika Git meminta identitas, atur nama dan email terlebih dahulu:

```bash
git config --global user.name "Nama Kamu"
git config --global user.email "email@example.com"
```

## Catatan perhitungan

- Jumlah baris dihitung dari baris teks yang terbaca (`splitlines()`).
- Jumlah fungsi dihitung dari definisi `def` dan `async def` menggunakan modul `ast`.
- File yang memiliki kesalahan sintaks tetap dihitung jumlah barisnya, tetapi jumlah fungsinya menjadi 0.
- Jarak dua file menggunakan vektor `[jumlah_baris, jumlah_fungsi]` dan rumus:

  `jarak = sqrt((baris_A - baris_B)^2 + (fungsi_A - fungsi_B)^2)`

## Struktur folder

```text
MyCodeReport/
├── main.py
├── test_main.py
├── test_thread.py
├── hello.c
├── README.md
├── .gitignore
├── laporan/
└── tests/
```
