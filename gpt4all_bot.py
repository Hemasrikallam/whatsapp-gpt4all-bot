from gpt4all import GPT4All
import sys
import json

# Load the model (adjust the path to your .gguf file)
model = GPT4All("C:/Users/hemas/OneDrive/Desktop/whatsapp_auto/Qwen2-7b-Instruct-Q4_0.gguf", allow_download=False)

# Read input from Node.js
input_text = sys.argv[1]

# Add instruction for short reply
prompt = f"You are a emotional ,flirty ,romantic Best Friend. Reply briefly and casually with creativity to: {input_text}"

# Limit output length (n_predict)
response = model.generate(prompt, n_predict=100)  # short response

# Return as JSON
print(json.dumps({"reply": response.strip()}))
