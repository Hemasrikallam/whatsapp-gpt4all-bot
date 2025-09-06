# WhatsApp GPT4All Bot 🤖💬

A WhatsApp bot powered by [whatsapp-web.js](https://github.com/pedroslopez/whatsapp-web.js) and [GPT4All](https://github.com/nomic-ai/gpt4all).  
It lets you chat with a **local AI model** on WhatsApp – no paid API keys required!  

---

## ✨ Features
- Runs completely **offline** using GPT4All with `.gguf` models  
- WhatsApp automation with **whatsapp-web.js**  
- Example prompt style: emotional, flirty, romantic best friend 💕  
- Free to use (no API costs)  

---
🚀 Usage

Run the bot:
->python main.py
->Scan the QR code with your WhatsApp.
->Start chatting with your local AI bestie 💬💕

⚡ Notes

The first response may take longer while the model loads.

Use smaller quantized models if your device has low RAM.

For custom personalities, tweak the prompt style in the code.

This project is for educational and personal use only.
## 📦 Setup

### 1. Clone the repo
```bash
git clone https://github.com/Hemasrikallam/whatsapp-gpt4all-bot.git
cd whatsapp-gpt4all-bot
Install Node.js dependencies:

npm install whatsapp-web.js qrcode-terminal


Install Python dependencies:

pip install gpt4all
Download a GGUF model

You need a quantized .gguf model compatible with GPT4All.
Download from Hugging Face:
https://huggingface.co/GPT4All-Community/Qwen2-7B-Instruct-GGUF/tree/main/Qwen2-7b-Instruct-Q4_0.gguf
👉 Qwen2-7B-Instruct-GGUF
