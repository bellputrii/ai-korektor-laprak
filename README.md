# 🤖 AI Korektor Laporan Praktikum

![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)
![Gemini AI](https://img.shields.io/badge/AI-Google%20Gemini-orange.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)
![Status](https://img.shields.io/badge/Status-Active-brightgreen.svg)

---

## 🚀 Overview

**AI Korektor Laporan Praktikum** adalah sistem berbasis *Google Gemini AI* yang dirancang untuk melakukan **koreksi otomatis laporan praktikum mahasiswa** dalam format PDF, DOCX, dan TXT.

Sistem ini mampu:
- Membaca banyak file laporan dalam satu folder
- Mengelompokkan file menjadi batch processing
- Mengirim isi laporan ke Gemini AI
- Menghasilkan evaluasi berbasis standar laporan ilmiah

---

## ⚙️ Features

✨ Multi-format file support (.pdf, .docx, .txt)  
✨ Batch processing otomatis  
✨ AI-based academic correction (Gemini 2.5 Flash)  
✨ Structured evaluation berdasarkan rubrik laporan  
✨ Folder-based processing system  
✨ Retry mechanism untuk API overload  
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
🧾 Text Aggregation per Batch
↓
🤖 Gemini AI Processing
↓
📊 Output Koreksi Akademik

````

---

## 📦 Installation

### 1. Clone Repository
```bash
git clone https://github.com/username/ai-korektor.git
cd ai-korektor
````

---

### 2. Install Dependencies

```bash
pip install google-genai python-dotenv pypdf python-docx
```

---

## 🔑 Environment Setup (.env)

Buat file `.env` di root project:

```env
GEMINI_API_KEY=your_api_key_here
```

---

## 🔐 How to Get Gemini API Key

1. Kunjungi Google AI Studio
   👉 [https://aistudio.google.com/](https://aistudio.google.com/)

2. Login dengan akun Google

3. Masuk menu:

   ```
   Get API Key
   ```

4. Klik:

   ```
   Create API Key
   ```

5. Copy API Key dan simpan di `.env`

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

### 📌 1. File Reading Engine

* PDF → PyPDF Reader
* DOCX → python-docx parser
* TXT → native file reader

---

### 📌 2. Batch Processing

```text
1 batch = 4 file laporan
```

Tujuan:

* Menghindari rate limit API
* Efisiensi request ke Gemini

---

### 📌 3. AI Processing (Gemini 2.5 Flash)

Setiap batch dikirim dengan format:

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

* Relevansi isi terhadap topik
* Konsistensi tujuan penelitian

### 🔬 Kualitas Ilmiah

* Validitas metode
* Ketepatan konsep teknis
* Logika eksperimen

### ✍️ Bahasa Akademik

* Formalitas penulisan
* Konsistensi istilah ilmiah
* Bebas bahasa non-formal

### 🔄 Alur Logika

* Flow penelitian runtut
* Tidak ada missing explanation

---

## ▶️ Run Project

```bash
python main.py
```

---

## 🧾 Input Example

```text
Masukkan judul praktikum acuan :
Analisis Drilling Activity dan Casing Trip Menggunakan Machine Learning

Masukkan folder laporan :
./laporan_praktikum
```

---

## 📤 Output Example

```
======================================
MEMPROSES BATCH 1
======================================

FILE:
- laporan_1.pdf
- laporan_2.docx

HASIL KOREKSI:
[AI evaluation + suggestions]
```

---

## ⚠️ Important Notes

* Gunakan API key pribadi (jangan di-push ke GitHub)
* Batch size default: 4 file
* Delay antar request: 3 detik
* Format file harus valid (.pdf/.docx/.txt)

---

## 🧰 Tech Stack

* Python 🐍
* Google Gemini AI 🤖
* PyPDF 📄
* python-docx 📝
* dotenv 🔐

---

## 📌 License

This project is licensed under the MIT License.

---

## ⭐ Purpose

Project ini dibuat untuk:

* Automasi koreksi laporan praktikum
* Membantu dosen/asisten praktikum
* Meningkatkan kualitas penulisan akademik mahasiswa