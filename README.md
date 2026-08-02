# simple-rag-code-from-scratch

A simple RAG (Retrieval-Augmented Generation) implementation built from scratch, using local models served by [Ollama](https://ollama.com).

## Quick start

```bash
./scripts/setup.sh
```

This installs Ollama if it's missing, pulls the required models, and runs `uv sync`. See below for what it does and how to do it manually.

## Prerequisites

### 1. Install Ollama

```bash
curl -fsSL https://ollama.com/install.sh | sh
```

(macOS users can alternatively download the app from [ollama.com/download](https://ollama.com/download).)

### 2. Pull the required models

This project uses a local embedding model and a local instruct model:

```bash
ollama pull hf.co/CompendiumLabs/bge-base-en-v1.5-gguf
ollama pull hf.co/bartowski/Llama-3.2-1B-Instruct-GGUF
```

### 3. Make sure Ollama is running

```bash
ollama serve
```

(On macOS/Linux installs via the script above, this usually runs automatically as a background service — run the command above only if `ollama list` fails to connect.)

## Project setup

This project uses [uv](https://docs.astral.sh/uv/) for dependency management.

```bash
uv sync
uv run simple-rag-code-from-scratch
```
