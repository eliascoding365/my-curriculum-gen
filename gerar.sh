#!/bin/bash

# Configurações
PYTHON_EXE="python3"
VENV_DIR="./venv"
PYTHON_VENV="$VENV_DIR/bin/python"
PIP_VENV="$VENV_DIR/bin/pip"
REQS_FILE="requirements.txt"

echo "=== Gerador de Currículo v2.0 ==="

# 1. Verifica/Cria ambiente virtual
if [ ! -d "$VENV_DIR" ]; then
    echo "[-] Ambiente virtual não encontrado. Criando em $VENV_DIR..."
    $PYTHON_EXE -m venv $VENV_DIR
    if [ $? -ne 0 ]; then
        echo "[!] Erro ao criar venv. Verifique se python3-venv está instalado."
        exit 1
    fi
    echo "[+] venv criada com sucesso."
fi

# 2. Verifica/Instala dependências
if [ -f "$REQS_FILE" ]; then
    # Faz uma instalação rápida (se já estiver instalado, ele pula)
    $PIP_VENV install -r $REQS_FILE --quiet
    if [ $? -ne 0 ]; then
        echo "[!] Erro ao instalar dependências."
        exit 1
    fi
else
    echo "[!] Aviso: $REQS_FILE não encontrado. Pulando instalação."
fi

# 3. Execução
if [ "$1" == "ia" ]; then
    echo "[-] Iniciando otimização com IA (Google Gemini)..."
    $PYTHON_VENV scripts/otimizar.py "${@:2}"
else
    echo "[-] Gerando currículo padrão (data/my-cv.json)..."
    $PYTHON_VENV scripts/gerador.py "$@"
fi

# 4. Resultado final
if [ $? -eq 0 ]; then
    echo "Finalizado."
else
    echo "[X] Ocorreu um erro durante o processo."
    exit 1
fi
