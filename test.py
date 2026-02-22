import google.generativeai as genai

genai.configure(api_key="PASTE_YOUR_KEY_HERE")

model = genai.GenerativeModel("gemini-pro")

response = model.generate_content("Explain AI")

print(response.text)