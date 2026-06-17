from google import genai
from dotenv import load_dotenv
from pypdf import PdfReader
from docx import Document
from instruksi import buat_prompt
import os
import time
import math

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

# ==========================
# READ FILE FUNCTIONS
# ==========================

def baca_pdf(path):

    reader = PdfReader(path)
    text = ""

    for page in reader.pages:

        page_text = page.extract_text()

        if page_text:
            text += page_text + "\n"

    return text


def baca_docx(path):

    doc = Document(path)
    text = ""

    for para in doc.paragraphs:
        text += para.text + "\n"

    return text


def baca_txt(path):

    with open(path, "r", encoding="utf-8") as file:
        return file.read()


def baca_file(path):

    if path.endswith(".pdf"):
        return baca_pdf(path)

    elif path.endswith(".docx"):
        return baca_docx(path)

    elif path.endswith(".txt"):
        return baca_txt(path)

    else:
        raise Exception("Format file tidak didukung")


def buat_batch(data, batch_size=12):
    """Memecah list file jadi batch kecil"""
    for i in range(0, len(data), batch_size):
        yield data[i:i + batch_size]

# ==========================
# AI FUNCTION
# ==========================



def koreksi_laporan(teks_laporan, judul_acuan, retry=3):
    prompt = buat_prompt(judul_acuan, teks_laporan)

    for i in range(retry):
        try:
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=prompt
            )
            return response.text

        except Exception as e:
            if "503" in str(e):
                print(f"Model busy, retry {i+1}/{retry}...")
                time.sleep(3)
            else:
                raise e

    return "FAILED: model overloaded"


# ==========================
# PROCESS FOLDER FUNCTION
# ==========================

def proses_folder(folder_path, judul_acuan):

    daftar_file = []

    for root, dirs, files in os.walk(folder_path):
        for file in files:
            if file.endswith((".pdf", ".docx", ".txt")):
                full_path = os.path.join(root, file)
                daftar_file.append(full_path)

    if len(daftar_file) == 0:
        print("Tidak ada file laporan di folder.")
        return

    print(f"\nTotal file ditemukan: {len(daftar_file)}\n")

    # 🔥 BATCH SIZE = 12 FILE PER REQUEST
    batch_size = 4
    batches = list(buat_batch(daftar_file, batch_size))

    print(f"Total batch: {len(batches)} (1 batch = {batch_size} file)\n")

    for batch_index, batch_files in enumerate(batches, start=1):

        print("\n" + "="*60)
        print(f"MEMPROSES BATCH {batch_index}/{len(batches)}")
        print(f"JUMLAH FILE DALAM BATCH: {len(batch_files)}")
        print("="*60)

        # 🔥 GABUNG SEMUA FILE DALAM 1 PROMPT
        combined_text = ""

        file_names = []

        for path_file in batch_files:
            try:
                isi_laporan = baca_file(path_file)
                nama_file = os.path.basename(path_file)

                file_names.append(nama_file)

                combined_text += f"\n\n===== FILE: {nama_file} =====\n"
                combined_text += isi_laporan

            except Exception as error:
                print(f"Gagal baca file: {path_file} | {error}")

        print("\nMengirim batch ke Gemini...")

        try:
            hasil = koreksi_laporan(
                combined_text,
                judul_acuan
            )

            print("\n======================================")
            print("HASIL KOREKSI BATCH")
            print("FILE DALAM BATCH:")
            for name in file_names:
                print("-", name)

            print("\nHASIL:")
            print(hasil)
            print("======================================\n")

        except Exception as error:
            print(f"Gagal memproses batch {batch_index}")
            print(f"Error: {error}")

        # 🔥 penting: hindari rate limit
        time.sleep(3)

# ==========================
# MAIN PROGRAM
# ==========================

print("\n======================================")
print("AI KOREKTOR LAPORAN PRAKTIKUM")
print("======================================\n")

judul_acuan = input(
    "Masukkan judul praktikum acuan : "
)

folder_laporan = input(
    "Masukkan nama/path folder laporan : "
)

proses_folder(
    folder_laporan,
    judul_acuan
)

print("\n======================================")
print("SEMUA FILE SELESAI DIPROSES")
print("======================================\n")