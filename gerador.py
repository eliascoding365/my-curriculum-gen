import json
import os
from jinja2 import Environment, FileSystemLoader

try:
    from weasyprint import HTML
    HAS_WEASYPRINT = True
except ImportError:
    HAS_WEASYPRINT = False

def carregar_dados(caminho_json):
    with open(caminho_json, 'r', encoding='utf-8') as f:
        return json.load(f)

def gerar_html(dados, template_nome='template.html'):
    env = Environment(loader=FileSystemLoader('.'))
    template = env.get_template(template_nome)
    return template.render(dados)

def salvar_arquivos(html_content, output_name='curriculo.pdf'):
    output_dir = 'output'
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    
    pdf_path = os.path.join(output_dir, output_name)
    debug_path = os.path.join(output_dir, 'curriculo_debug.html')

    # Sempre salva o HTML de debug na pasta output
    with open(debug_path, 'w', encoding='utf-8') as f:
        f.write(html_content)
    print(f"HTML de visualização salvo em: {debug_path}")

    if HAS_WEASYPRINT:
        print(f"Gerando PDF: {pdf_path}...")
        # base_url aponta para o diretório atual para resolver fontes locais se necessário
        base_url = os.path.abspath('.')
        HTML(string=html_content, base_url=base_url).write_pdf(pdf_path)
        print(f"PDF gerado com sucesso em: {pdf_path}")
    else:
        print("\n[Aviso] WeasyPrint não está instalado. PDF não foi gerado.")
        print("Para gerar o PDF, execute: pip install weasyprint")

def main():
    json_path = 'curriculo.json'
    
    if not os.path.exists(json_path):
        print(f"Erro: Arquivo '{json_path}' não encontrado.")
        return

    dados = carregar_dados(json_path)
    html_res = gerar_html(dados)
    
    salvar_arquivos(html_res)

if __name__ == "__main__":
    main()
