# 🧰 Font Converter CLI (Python)

Sebuah script Python sederhana untuk mengonversi file font antar format, seperti `.woff2`, `.woff`, `.ttf`, dan `.otf`.  
Script ini secara otomatis memindai semua file font di folder sumber, mengonversinya ke format yang diinginkan, dan mencatat error yang terjadi tanpa menghentikan proses.

---

## ⚙️ Fitur
- 🔍 Deteksi otomatis semua file font di folder sumber  
- 🔄 Konversi massal ke format lain  
- 🧱 Membuat folder output otomatis  
- 📝 Log error otomatis untuk file yang gagal dikonversi  
- 🚫 Tidak berhenti meskipun ada error  

---

## 🪜 Cara Penggunaan

### 1️⃣ Install dependensi
Pastikan Python 3 sudah terinstal, lalu pilih salah satu cara:

**Opsi 1: Install manual**
```bash
pip install fonttools brotli
```

**Opsi 2: Install dari requirements.txt**
```bash
pip install -r requirements.txt
```

### 2️⃣ Jalankan script
```bash
python index.py
```

### 3️⃣ Contoh penggunaan
```
=== FONT CONVERTER ===
Masukkan path folder sumber: ./source_fonts
Masukkan path folder output: ./converted_fonts
Ingin ubah ke format apa? (contoh: ttf, otf, woff, woff2): ttf
```