#!/usr/bin/env bash
set -euo pipefail

if ! command -v ollama &> /dev/null; then
    echo "Ollama not found, installing..."
    curl -fsSL https://ollama.com/install.sh | sh
fi

echo "Pulling required models..."
ollama pull hf.co/CompendiumLabs/bge-base-en-v1.5-gguf
ollama pull hf.co/bartowski/Llama-3.2-1B-Instruct-GGUF

echo "Installing Python dependencies..."
uv sync

echo "Setup complete. Run 'uv run simple-rag-code-from-scratch' to start."
