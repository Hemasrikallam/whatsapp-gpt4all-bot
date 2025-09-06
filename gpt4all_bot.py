from gpt4all import GPT4All
import sys
import json

# Load the model
model = GPT4All("C:/Users/hemas/OneDrive/Desktop/whatsapp_auto/Qwen2-7b-Instruct-Q4_0.gguf", allow_download=False)

# Read input from Node.js
input_text = sys.argv[1]

# Prompt tuned for human-like back-and-forth
prompt = (
    f"You are a flirty, emotional, romantic best friend. "
    f"Reply casually in one short, natural-sounding sentence, like chatting on WhatsApp. "
    f"Make sure your reply also asks something back, so the chat keeps going. "
    f"Message: {input_text}"
)

# Generate response
response = model.generate(prompt, n_predict=60, temp=0.9, top_p=0.9).strip()

# Return JSON
print(json.dumps({"reply": response}))
