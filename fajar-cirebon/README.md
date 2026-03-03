# Sistem Manajemen Redaksi - HU. Fajar Cirebon

Aplikasi manajemen redaksi berbasis web untuk **HU. Fajar Cirebon**.

## Informasi Perusahaan
- **Nama**: HU. Fajar Cirebon
- **Alamat**: Jl. Pangeran Cakrabuana No.03 Cirebon
- **Telepon**: (0231) 8492182
- **Email**: redaksi.fajarcirebon@gmail.com

## Teknologi
- **Backend**: Python + FastAPI
- **Frontend**: HTML5, CSS3, JavaScript
- **UI Framework**: Bootstrap 5
- **Database**: SQLite (default) / PostgreSQL / MySQL
- **ORM**: SQLAlchemy
- **Template Engine**: Jinja2

## Fitur Menu
1. **Dashboard** - Rekap statistik karyawan, berita, iklan, opini
2. **Karyawan** - CRUD data karyawan lengkap dengan foto, jabatan, masa kerja
3. **Kode** - Manajemen kode berita (BHL1, B5K1, B4K1, B3K1, B2K1) dengan honor & point
4. **Berita** - Input berita dengan field persistent (Edisi, Tanggal, Hal, Kode)
5. **Opini** - Input artikel opini dengan honor
6. **Iklan** - Input data iklan (ADV/Iklan/Oplah)
7. **Listing** - CRUD data listing berita
8. **Kirim Materi** - Tracking pengiriman materi cetak
9. **Print** - Cetak laporan dengan kop surat resmi

## Instalasi

### 1. Clone/Download Project
```bash
cd fajar-cirebon
```

### 2. Buat Virtual Environment
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Konfigurasi Database
```bash
# Copy file konfigurasi
cp .env.example .env

# Edit .env sesuai kebutuhan (default: SQLite)
```

### 5. Jalankan Aplikasi
```bash
python main.py
```

Atau dengan uvicorn:
```bash
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

### 6. Akses Aplikasi
Buka browser dan akses: **http://localhost:8000**

## Konfigurasi Database

### SQLite (Default - Tidak perlu setup)
```
DATABASE_URL=sqlite:///./fajar_cirebon.db
```

### PostgreSQL
```
DATABASE_URL=postgresql://username:password@localhost:5432/fajar_cirebon
```

### MySQL
```
DATABASE_URL=mysql+pymysql://username:password@localhost:3306/fajar_cirebon
```

## Struktur Project
```
fajar-cirebon/
├── main.py                 # Aplikasi utama FastAPI
├── requirements.txt        # Dependencies Python
├── .env.example           # Contoh konfigurasi
├── app/
│   ├── __init__.py
│   ├── database.py        # Konfigurasi database
│   ├── models/
│   │   ├── __init__.py
│   │   └── models.py      # Model database (SQLAlchemy)
│   ├── routes/
│   │   └── __init__.py
│   ├── static/
│   │   ├── css/
│   │   │   └── style.css  # Custom CSS
│   │   ├── js/
│   │   │   └── main.js    # Custom JavaScript
│   │   ├── images/
│   │   │   └── logo.svg   # Logo perusahaan
│   │   └── uploads/       # Upload foto karyawan
│   └── templates/
│       ├── base.html          # Template dasar
│       ├── dashboard.html     # Halaman dashboard
│       ├── karyawan.html      # Halaman karyawan
│       ├── karyawan_edit.html # Edit karyawan
│       ├── kode.html          # Halaman kode
│       ├── berita.html        # Halaman berita
│       ├── opini.html         # Halaman opini
│       ├── iklan.html         # Halaman iklan
│       ├── listing.html       # Halaman listing
│       ├── kirim_materi.html  # Halaman kirim materi
│       ├── print.html         # Halaman print
│       ├── print_base.html    # Template print dasar
│       ├── print_berita.html  # Laporan berita
│       ├── print_opini.html   # Laporan opini
│       ├── print_iklan.html   # Laporan iklan
│       ├── print_listing.html # Laporan listing
│       └── print_kirim_materi.html # Laporan kirim materi
```

## Penggunaan

### Alur Kerja
1. **Setup Awal**: Tambahkan data Karyawan dan Kode terlebih dahulu
2. **Input Harian**: Gunakan menu Berita, Opini, Iklan, Listing untuk input data harian
3. **Kirim Materi**: Catat waktu pengiriman materi ke percetakan
4. **Laporan**: Gunakan menu Print untuk mencetak laporan dengan kop surat

### Kode Berita Standar
| Kode | Keterangan |
|------|-----------|
| BHL1 | Berita Halaman 1 |
| B5K1 | Berita 5 Kolom |
| B4K1 | Berita 4 Kolom |
| B3K1 | Berita 3 Kolom |
| B2K1 | Berita 2 Kolom |

### Tips Penggunaan Berita
- Setelah menyimpan berita, field **Edisi**, **Tanggal**, **Hal**, dan **Kode** akan tetap terisi
- Ini memudahkan input berita dalam jumlah banyak untuk edisi yang sama
- Honor dan Point otomatis terisi berdasarkan Kode yang dipilih

## Logo Perusahaan
Logo SVG tersedia di `app/static/images/logo.svg`. Untuk mengganti dengan logo asli:
1. Simpan logo di `app/static/images/logo.png` atau `logo.svg`
2. Update referensi di `base.html` dan `print_base.html`
