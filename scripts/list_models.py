import google.generativeai as genai
import os
from dotenv import load_dotenv

env_path = os.path.join('config', '.env')
if os.path.exists(env_path):
    load_dotenv(env_path)
else:
    load_dotenv()

API_KEY = os.getenv("GOOGLE_API_KEY")
if not API_KEY:
    print("API_KEY não encontrada.")
else:
    genai.configure(api_key=API_KEY)
    print("Modelos disponíveis:")
    try:
        for m in genai.list_models():
            if 'generateContent' in m.supported_generation_methods:
                print(f"- {m.name}")
    except Exception as e:
        print(f"Erro ao listar modelos: {e}")
