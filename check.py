import os
import google.generativeai as genai

# Paste your GOOGLE_API_KEY here directly to test
os.environ["GOOGLE_API_KEY"] = "AIzaSyA8lnB42ifxtBPjrJJHGJ1m_yNs5ToyByg"

genai.configure(api_key=os.environ["GOOGLE_API_KEY"])

print("🔍 Checking available models for your API Key...")
try:
    for m in genai.list_models():
        if 'generateContent' in m.supported_generation_methods:
            print(f"✅ FOUND: {m.name}")
except Exception as e:
    print(f"❌ Error: {e}")
    print("⚠️ Hint: Ensure your API Key is from aistudio.google.com, NOT Google Cloud Console.")