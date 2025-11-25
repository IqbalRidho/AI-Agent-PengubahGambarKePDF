from colorama import Fore, Style
from agent import ask_ai
from tools import image_to_pdf_converter
import os

print(Fore.CYAN + "AI Agent — Image to PDF Converter" + Style.RESET_ALL)

history = []

# Check API Key
if not os.getenv("OPENROUTER_API_KEY"):
    print(Fore.RED + "[ERROR] OPENROUTER_API_KEY tidak ditemukan di .env!" + Style.RESET_ALL)

def log_terminal(thinking_msg=None, tool_msg=None, final_msg=None):
    if thinking_msg:
        print(Fore.YELLOW + f"• [AI Thinking]: {thinking_msg}" + Style.RESET_ALL)
    if tool_msg:
        print(Fore.YELLOW + f"• [Tool Output]: {tool_msg}" + Style.RESET_ALL)
    if final_msg:
        print(Fore.CYAN + f"• [AI Final Answer]: {final_msg}" + Style.RESET_ALL)

while True:
    user_input = input(Fore.GREEN + "You: " + Style.RESET_ALL)
    lower_text = user_input.lower().strip()

    if lower_text in ["exit", "quit", "keluar"]:
        print(Fore.YELLOW + "Program dihentikan." + Style.RESET_ALL)
        break

    
    # Deteksi perintah konversi gambar menjadi PDF
    if any(keyword in lower_text for keyword in [
        "png", "jpg", "jpeg", "img",
        "image", "foto", "gambar",
        "convert", "konversi", "ubah", "jadikan",
        "ke pdf", "buat pdf", "jadi pdf", "pdf"
    ]):
        log_terminal(thinking_msg="User meminta konversi gambar menjadi PDF...")

        folder_name = input("Masukkan nama folder gambar (di dalam folder input): ").strip()
        output_name = input("Masukkan nama file PDF output (contoh: hasil.pdf): ").strip()

        full_path = os.path.join("input", folder_name)
        result = image_to_pdf_converter(full_path, output_name)


        log_terminal(
            tool_msg=result,
            final_msg="Konversi gambar ke PDF selesai!"
        )
        continue

    # Jika bukan perintah tool → lempar ke AI
    history.append({"role": "user", "content": user_input})
    log_terminal(thinking_msg="Mengirim pertanyaan ke AI")
    ai_reply = ask_ai(history)
    history.append({"role": "assistant", "content": ai_reply})
    log_terminal(final_msg=ai_reply)
