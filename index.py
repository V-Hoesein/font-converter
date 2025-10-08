import os
from fontTools.ttLib import TTFont
import sys

def convert_font(source_file, output_file):
    try:
        font = TTFont(source_file)
        font.flavor = None
        font.save(output_file)
        return True
    except Exception as e:
        return str(e)

def main():
    print("=== FONT CONVERTER ===")
    source_folder = input("Masukkan path folder sumber: ").strip('"')
    output_folder = input("Masukkan path folder output: ").strip('"')
    target_ext = input("Ingin ubah ke format apa? (contoh: ttf, otf, woff, woff2): ").lower().replace(".", "")

    if not os.path.isdir(source_folder):
        print("❌ Folder sumber tidak ditemukan.")
        sys.exit(1)

    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    log_path = os.path.join(output_folder, "conversion_errors.log")
    open(log_path, "w").close()

    supported_exts = (".ttf", ".otf", ".woff", ".woff2")
    files = [f for f in os.listdir(source_folder) if f.lower().endswith(supported_exts)]

    if not files:
        print("⚠️ Tidak ada file font yang ditemukan di folder sumber.")
        return

    print(f"🧩 Ditemukan {len(files)} file font. Mulai konversi...\n")

    for filename in files:
        source_path = os.path.join(source_folder, filename)
        base_name, _ = os.path.splitext(filename)
        output_path = os.path.join(output_folder, f"{base_name}.{target_ext}")

        print(f"🔄 Mengonversi: {filename} → {base_name}.{target_ext}")

        result = convert_font(source_path, output_path)

        if result is not True:
            with open(log_path, "a", encoding="utf-8") as log_file:
                log_file.write(f"{filename} gagal dikonversi: {result}\n")
            print(f"  ⚠️ Gagal: {result}")
        else:
            print("  ✅ Berhasil!")

    print("\n🎯 Proses selesai!")
    print(f"📂 File hasil: {output_folder}")
    print(f"📝 Log error (jika ada): {log_path}")

if __name__ == "__main__":
    main()
