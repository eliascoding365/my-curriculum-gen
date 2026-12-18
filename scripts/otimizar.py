import os
import json
import sys
import argparse
import google.generativeai as genai
from dotenv import load_dotenv
import subprocess

env_path = os.path.join('config', '.env')
if os.path.exists(env_path):
    load_dotenv(env_path)
else:
    load_dotenv()

API_KEY = os.getenv("GOOGLE_API_KEY")

if not API_KEY:
    print("Erro: GOOGLE_API_KEY não encontrada. Verifique config/.env")
    exit(1)

genai.configure(api_key=API_KEY)

def otimizar_curriculo(descricao_vaga, perfil_mestre, lang='pt'):
    model = genai.GenerativeModel('gemini-flash-latest')
    
    prompt_path = os.path.join('config', 'prompt.txt')
    if os.path.exists(prompt_path):
        with open(prompt_path, 'r', encoding='utf-8') as f:
            prompt_template = f.read()
    else:
        print("Aviso: prompt.txt não encontrado. Usando prompt padrão.")
        prompt_template = "Adapte este perfil {master_profile} para esta vaga {descricao_vaga} e retorne apenas o JSON. Responda no idioma: {idioma}."

    prompt = prompt_template.format(
        master_profile=json.dumps(perfil_mestre, indent=2, ensure_ascii=False),
        descricao_vaga=descricao_vaga,
        idioma='Inglês' if lang == 'en' else 'Português'
    )

    response = model.generate_content(prompt)
    
    json_text = response.text.strip()
    if json_text.startswith("```json"):
        json_text = json_text[7:-3].strip()
    elif json_text.startswith("```"):
        json_text = json_text[3:-3].strip()
        
    try:
        return json.loads(json_text)
    except Exception as e:
        print(f"Erro ao parsear JSON da IA: {e}")
        return None

def main():
    parser = argparse.ArgumentParser(description="Otimizador de Currículo")
    parser.add_argument('--lang', choices=['pt', 'en'], default='pt', help="Idioma do currículo (pt ou en)")
    args = parser.parse_args()

    profile_path = os.path.join('data', 'master_profile.json')
    vaga_path = os.path.join('data', 'vaga.txt')
    output_cv_json = os.path.join('data', 'my-cv.json')

    if not os.path.exists(profile_path):
        print(f"Erro: {profile_path} não encontrado.")
        return
        
    with open(profile_path, 'r', encoding='utf-8') as f:
        perfil_mestre = json.load(f)

    if not os.path.exists(vaga_path):
        print(f"Erro: Crie o arquivo '{vaga_path}' com a descrição da vaga.")
        return
        
    with open(vaga_path, 'r', encoding='utf-8') as f:
        descricao_vaga = f.read()

    print(f"Otimizando currículo em {args.lang.upper()} com IA...")
    dados_otimizados = otimizar_curriculo(descricao_vaga, perfil_mestre, lang=args.lang)

    if dados_otimizados:
        with open(output_cv_json, 'w', encoding='utf-8') as f:
            json.dump(dados_otimizados, f, indent=2, ensure_ascii=False)
        with open(os.path.join('data', 'my-cv.meta.json'), 'w', encoding='utf-8') as f:
            json.dump({'lang': args.lang}, f)
        print(f"Currículo otimizado com sucesso em {output_cv_json}! Gerando PDF...")
        
        subprocess.run([sys.executable, "scripts/gerador.py", "--lang", args.lang])
    else:
        print("Falha na otimização.")

if __name__ == "__main__":
    main()
