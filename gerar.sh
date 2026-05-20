#!/bin/bash

# Caminho para o Python da venv
PYTHON_VENV="./venv/bin/python"

# Verifica se a venv existe
if [ ! -f "$PYTHON_VENV" ]; then
    echo "Erro: Ambiente virtual não encontrado em ./venv"
    echo "Certifique-se de que a venv está criada e instalada."
    exit 1
fi

# Executa o gerador
$PYTHON_VENV gerador.py

# Verifica se o PDF foi gerado (opcional)
if [ $? -eq 0 ]; then
    echo "Pronto! Seu currículo foi atualizado."
else
    echo "Ocorreu um erro ao gerar o currículo."
fi
