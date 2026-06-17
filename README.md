# 🤖 AI Korektor Laporan Praktikum

![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)
![Gemini AI](https://img.shields.io/badge/AI-Google%20Gemini-orange.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)
![Status](https://img.shields.io/badge/Status-Active-brightgreen.svg)

---

## 🚀 Overview

**AI Korektor Laporan Praktikum** adalah sistem berbasis **Google Gemini AI** untuk melakukan koreksi otomatis laporan praktikum mahasiswa dalam format `.pdf`, `.docx`, dan `.txt`.

Sistem ini mampu:

* Membaca banyak file dalam satu folder
* Melakukan batch processing otomatis
* Mengirim data ke Gemini AI
* Menghasilkan evaluasi berbasis standar laporan ilmiah

---

## ⚙️ Features

✨ Multi-format support (.pdf, .docx, .txt)
✨ Batch processing otomatis
✨ AI-powered academic correction (Gemini 2.5 Flash)
✨ Evaluation berbasis rubrik ilmiah
✨ Folder-based processing system
✨ Retry handling untuk API overload
✨ Rate-limit safe execution

---

## 🧠 System Workflow

```
📁 Folder Laporan
      ↓
📄 File Reader (PDF / DOCX / TXT)
      ↓
🔗 Batch Generator (4 file/batch)
      ↓
🧾 Text Aggregation
      ↓
🤖 Gemini AI Processing
      ↓
📊 Output Koreksi Akademik
```

---

## 📦 Installation

### 1. Clone Repository

```bash
git clone https://github.com/username/ai-korektor.git
cd ai-korektor
```

---

## 🐍 Setup Virtual Environment (RECOMMENDED)

### 2. Buat virtual environment

```bash
python -m venv venv
```

---

### 3. Aktifkan venv

#### Windows:

```bash
venv\Scripts\activate
```

#### Mac / Linux:

```bash
source venv/bin/activate
```

---

### 4. Install dependencies

```bash
pip install google-genai python-dotenv pypdf python-docx
```

---

### 5. (Optional) Simpan requirements

```bash
pip freeze > requirements.txt
```

---

## 🔑 Environment Setup (.env)

Buat file `.env` di root project:

```env
GEMINI_API_KEY=your_api_key_here
```

---

## 🔐 Cara Mendapatkan Gemini API Key

1. Buka Google AI Studio
   👉 [https://aistudio.google.com/](https://aistudio.google.com/)

2. Login dengan akun Google

3. Pilih menu:

   ```
   Get API Key
   ```

4. Klik:

   ```
   Create API Key
   ```

5. Copy API key dan masukkan ke `.env`

---

## 📁 Supported File Structure

```
/laporan
 ├── laporan_1.pdf
 ├── laporan_2.docx
 ├── laporan_3.txt
```

---

## 🧪 How It Works

### 1. File Reader

* PDF → PyPDF
* DOCX → python-docx
* TXT → native reader

---

### 2. Batch Processing

```
1 batch = 4 file
```

Tujuan:

* Menghindari rate limit API
* Efisiensi request Gemini

---

### 3. AI Processing (Gemini 2.5 Flash)

Format input ke AI:

```
===== FILE: nama_file =====
isi laporan...
```

---

## 📊 Evaluation Rubric (AI Instruction)

AI melakukan koreksi berdasarkan:

### 🧾 Struktur Laporan

* Abstrak
* Pendahuluan
* Metode
* Hasil & Pembahasan
* Kesimpulan

### 🎯 Kesesuaian Judul

* Relevansi isi
* Konsistensi tujuan

### 🔬 Kualitas Ilmiah

* Validitas metode
* Ketepatan konsep
* Logika eksperimen

### ✍️ Bahasa Akademik

* Formalitas bahasa
* Konsistensi istilah
* Gaya ilmiah

### 🔄 Alur Logika

* Struktur runtut
* Tidak ada missing flow

---

## ▶️ Run Project

```bash
python main.py
```

---

## 🧾 Input Example

```
Masukkan judul praktikum acuan:
Analisis Drilling Activity dan Casing Trip Menggunakan Machine Learning

Masukkan folder laporan:
./laporan_praktikum
```

---

## 📤 Output Example

```
MEMPROSES BATCH 1
====================

FILES:
- laporan_1.pdf
- laporan_2.docx

HASIL KOREKSI:
[AI evaluation + suggestions]
```

---

## ⚠️ Important Notes

* Jangan commit `.env` ke GitHub
* Gunakan API key pribadi
* Batch size default: 4 file
* Delay antar request: 3 detik
* Pastikan format file valid

---

## 🧰 Tech Stack

* Python 🐍
* Google Gemini AI 🤖
* PyPDF 📄
* python-docx 📝
* dotenv 🔐
* venv 🧪

---

## 📌 License

MIT License

---

## ⭐ Purpose

* Automasi koreksi laporan praktikum
* Membantu dosen/asisten praktikum
* Standarisasi laporan akademik mahasiswa
