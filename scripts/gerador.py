import json
import os
import sys
import argparse
from jinja2 import Environment, FileSystemLoader

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

try:
    from weasyprint import HTML
    HAS_WEASYPRINT = True
except ImportError as e:
    print(f"Erro ao importar WeasyPrint: {e}")
    HAS_WEASYPRINT = False

def carregar_dados(caminho_json):
    with open(caminho_json, 'r', encoding='utf-8') as f:
        return json.load(f)

def gerar_html(dados, template_dir='templates', template_nome='template.html'):
    env = Environment(loader=FileSystemLoader(template_dir))
    template = env.get_template(template_nome)
    return template.render(dados)

def salvar_arquivos(html_content, dados, lang='pt'):
    output_dir = 'output'
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    
    nome_usuario = dados.get('dados_pessoais', {}).get('nome', 'Curriculo').replace(' ', '-')
    
    pdf_filename = f"{nome_usuario}-Curriculum-{lang.upper()}.pdf"
    debug_filename = f"{nome_usuario}-Curriculum-{lang.upper()}.html"
    
    pdf_path = os.path.join(output_dir, pdf_filename)
    debug_path = os.path.join(output_dir, debug_filename)

    with open(debug_path, 'w', encoding='utf-8') as f:
        f.write(html_content)
    print(f"HTML de visualização salvo em: {debug_path}")

    if HAS_WEASYPRINT:
        print(f"Gerando PDF: {pdf_path}...")
        base_url = os.path.abspath('.')
        HTML(string=html_content, base_url=base_url).write_pdf(pdf_path)
        print(f"PDF gerado com sucesso em: {pdf_path}")
    else:
        print("\n[Aviso] WeasyPrint não está instalado. PDF não foi gerado.")

def verificar_json(json_path, lang):
    """Avisa se o my-cv.json parece desatualizado ou em outro idioma."""
    avisos = []

    vaga_path = os.path.join('data', 'vaga.txt')
    if os.path.exists(vaga_path) and os.path.getmtime(vaga_path) > os.path.getmtime(json_path):
        avisos.append("'data/vaga.txt' é mais recente que 'data/my-cv.json' — o currículo NÃO foi adaptado à vaga atual.")

    meta_path = os.path.join('data', 'my-cv.meta.json')
    if os.path.exists(meta_path):
        try:
            with open(meta_path, 'r', encoding='utf-8') as f:
                lang_json = json.load(f).get('lang')
            if lang_json and lang_json != lang:
                avisos.append(f"O conteúdo de 'data/my-cv.json' foi gerado em {lang_json.upper()}, mas você pediu {lang.upper()} (só os títulos do template mudam).")
        except (OSError, ValueError):
            pass

    if avisos:
        print("\n[!] ATENÇÃO:")
        for a in avisos:
            print(f"    - {a}")
        print(f"    Para regenerar com IA: ./gerar.sh ia --lang {lang}\n")

def main():
    parser = argparse.ArgumentParser(description="Gerador de Currículo")
    parser.add_argument('--lang', choices=['pt', 'en'], default='pt', help="Idioma do currículo (pt ou en)")
    args = parser.parse_args()

    json_path = os.path.join('data', 'my-cv.json')
    template_dir = 'templates'
    template_nome = 'template_en.html' if args.lang == 'en' else 'template.html'
    
    if not os.path.exists(json_path):
        print(f"Erro: Arquivo '{json_path}' não encontrado.")
        return

    verificar_json(json_path, args.lang)

    dados = carregar_dados(json_path)
    html_res = gerar_html(dados, template_dir=template_dir, template_nome=template_nome)
    
    salvar_arquivos(html_res, dados, lang=args.lang)

if __name__ == "__main__":
    main()
