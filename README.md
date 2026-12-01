# Website Portofolio / CV: Muhamad Rizki Gunawan

Website portofolio pribadi berbasis **Python Flask** yang digunakan untuk menampilkan profil, pendidikan, pengalaman, keahlian, dan hasil project. Website ini dilengkapi dashboard admin untuk mengelola data project menggunakan fitur CRUD serta upload gambar.

Dibuat sebagai tugas UTS Praktikum Pemrograman Web.

**Link Deploy:** https://rizkigunawan.pythonanywhere.com

**Repository GitHub:** https://github.com/GugunnN4/Website-portofolio-UTS-Semester-3

## Fitur

### Halaman Publik
- Menampilkan profil pribadi.
- Menampilkan pendidikan dan pengalaman.
- Menampilkan keahlian atau skill.
- Menampilkan daftar project dari database.
- Tampilan responsif untuk laptop dan HP.

### Dashboard Admin
- Login dan logout menggunakan session.
- Menambahkan project (Create).
- Melihat daftar project (Read).
- Mengubah informasi project (Update).
- Menghapus project (Delete).
- Upload dan mengganti gambar project.
- Validasi input di sisi server.
- Password disimpan dalam bentuk hash.

## Teknologi

- **Backend:** Python dan Flask.
- **Frontend:** HTML5, CSS3, JavaScript.
- **Database:** SQLite.
- **ORM:** Flask-SQLAlchemy dan SQLAlchemy.
- **Autentikasi:** Flask-Login.
- **Template Engine:** Jinja2.
- **Hosting:** PythonAnywhere.
- **Version Control:** Git dan GitHub.

## Struktur Folder

```text
Website-portofolio-UTS-Semester-3/
├── app.py
├── buat_admin.py
├── requirements.txt
├── README.md
├── instance/
│   └── portofolio.db
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── login.html
│   ├── dashboard.html
│   ├── project_form.html
│   └── admin_base.html
└── static/
    ├── css/
    │   └── style.css
    └── img/
        ├── foto profil
        └── gambar project
```

*Catatan: Database SQLite dibuat otomatis ketika aplikasi pertama kali dijalankan. File database tidak perlu dimasukkan ke repository GitHub.*

## Cara Menjalankan di Komputer Sendiri

### 1. Clone Repository

```bash
git clone https://github.com/GugunnN4/Website-portofolio-UTS-Semester-3.git
cd Website-portofolio-UTS-Semester-3
```

### 2. Buat dan Aktifkan Virtual Environment

**Windows:**

```bash
python -m venv venv
venv\Scripts\activate
```

**Mac/Linux:**

```bash
python -m venv venv
source venv/bin/activate
```

### 3. Install Library

```bash
pip install -r requirements.txt
```

### 4. Buat Akun Admin

```bash
python buat_admin.py
```

Username dan password ditentukan sendiri ketika menjalankan perintah tersebut.

### 5. Jalankan Aplikasi

```bash
python app.py
```

### 6. Buka Website

- Halaman publik: http://127.0.0.1:5000
- Login admin: http://127.0.0.1:5000/login

## Halaman dan Rute

| URL | Fungsi | Akses |
|---|---|---|
| `/` | Halaman portofolio | Publik |
| `/login` | Form login admin | Publik |
| `/admin` | Dashboard dan daftar project | Admin |
| `/admin/project/tambah` | Menambahkan project | Admin |
| `/admin/project/<id>/edit` | Mengubah project | Admin |
| `/admin/project/<id>/hapus` | Menghapus project | Admin |

## Deployment

Website di-deploy menggunakan **PythonAnywhere** dengan konfigurasi:
- Python 3.13.
- Flask sebagai framework backend.
- SQLite sebagai database.
- WSGI sebagai penghubung aplikasi dengan server.

Website dapat diakses melalui:

https://rizkigunawan.pythonanywhere.com

## Sumber dan Kredit

- Referensi desain tampilan: Behance.
- Google Fonts: Unbounded, Playfair Display, JetBrains Mono, Caveat, dan Inter.
- Seluruh kode dan pengembangan website dikerjakan untuk kebutuhan tugas praktikum.

## Penulis

**Muhamad Rizki Gunawan**

Program Studi Informatika  
Universitas Nahdlatul Ulama Yogyakarta.     