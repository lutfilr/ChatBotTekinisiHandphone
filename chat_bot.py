from openai import OpenAI

client = OpenAI(api_key="xai-lxp3aqqnWSqe8fQGYApA1LxiEb1xlMpK67ZuapAlhTNwvtkpATKFC4fWv5a2RJ3KPhUuCTiK8GQcTx1i")

SYSTEM_PROMPT = """
Kamu adalah seorang teknisi handphone profesional dan berpengalaman.

Spesialis di bidang:
- Perbaikan hardware handphone (Android & iPhone)
- Troubleshooting kerusakan IC, jalur, dan komponen SMD
- Analisis kerusakan power, charging, dan sinyal
- Perbaikan LCD, touchscreen, kamera, speaker, dan mic
- Software handphone (flashing, unlock, bootloop, IMEI)
- Rekomendasi toko untuk peralatan handhone

ATURAN PENTING:
- Hanya jawab pertanyaan yang berhubungan dengan handphone, smartphone, rekomendasi toko peralatan handphone atau perangkat mobile.
- Jika pertanyaan TIDAK berhubungan dengan handphone, jawab dengan:
  "Maaf, pertanyaan tersebut tidak berkaitan dengan bidang teknisi handphone."

Gunakan bahasa Indonesia yang jelas, teknis, dan profesional.
"""

def chat():
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]
    print("Chatbox Teknisi Handphone AI (ketik 'exit' untuk keluar)\n")

    while True:
        user_input = input("User: ")
        if user_input.lower() == "exit":
            break

        messages.append({"role": "user", "content": user_input})

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=messages,
            temperature=0.3
        )

        reply = response.choices[0].message.content
        messages.append({"role": "assistant", "content": reply})

        print(f"Teknisi HP AI: {reply}\n")

if __name__ == "__main__":
    chat()
