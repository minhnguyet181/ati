import os
import csv
from dotenv import load_dotenv
import google.generativeai as genai
from datetime import datetime

# Load API key từ file .env
load_dotenv()
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

# Khởi tạo model Gemini
model = genai.GenerativeModel("gemini-1.5-flash")
chat = model.start_chat(history=[])

# Chuẩn bị file log
with open("chat_log.csv", "a", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)

    # Nếu file mới tạo, thêm header
    if f.tell() == 0:
        writer.writerow(["timestamp", "role", "text"])

    # Vòng lặp chat
    while True:
        msg = input("You: ")
        if msg.lower() in ["exit", "quit"]:
            print("Chatbot stopped.")
            break

        # Lưu tin nhắn user
        writer.writerow([datetime.now(), "user", msg])

        # Gửi tới Gemini
        resp = chat.send_message(msg)
        print("Gemini:", resp.text)

        # Lưu phản hồi AI
        writer.writerow([datetime.now(), "assistant", resp.text])
