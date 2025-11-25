from PIL import Image
import os

def image_to_pdf_converter(path, output_name="output.pdf"):
    # Jika path tidak ada
    if not os.path.exists(path):
        return f"[ERROR] Path '{path}' tidak ditemukan."

    # Jika user memasukkan file
    if os.path.isfile(path):
        if not path.lower().endswith((".png", ".jpg", ".jpeg")):
            return "[ERROR] File bukan gambar PNG/JPG/JPEG."

        img = Image.open(path).convert("RGB")

        os.makedirs("output", exist_ok=True)
        pdf_path = os.path.join("output", output_name)

        img.save(pdf_path)

        return f"[SUCCESS] 1 gambar berhasil dikonversi ke PDF: {pdf_path}"

    # Jika user memasukkan folder
    if os.path.isdir(path):
        images = []
        for file in sorted(os.listdir(path)):
            if file.lower().endswith((".png", ".jpg", ".jpeg")):
                try:
                    img = Image.open(os.path.join(path, file)).convert("RGB")
                    images.append(img)
                except:
                    return f"[ERROR] Gagal membuka file: {file}"

        if len(images) == 0:
            return "[ERROR] Tidak ada gambar JPEG/PNG di folder itu."

        os.makedirs("output", exist_ok=True)
        pdf_path = os.path.join("output", output_name)

        images[0].save(pdf_path, save_all=True, append_images=images[1:])

        return f"[SUCCESS] {len(images)} gambar berhasil dibuatkan PDF: {pdf_path}"

    return "[ERROR] Path tidak valid."
