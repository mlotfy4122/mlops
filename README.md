# Local AI Assistant

A specialized thinking/chat AI assistant that runs entirely on your local machine using [Ollama](https://ollama.com) and a [Gradio](https://www.gradio.app) interface.

## Model

| Item | Value |
|------|--------|
| Track | Thinking (chat) |
| Model name | `qwen3:14b` |
| Runtime | Ollama (local) |

## Prerequisites

1. [Ollama](https://ollama.com/download) installed and running
2. The model available locally:

```bash
ollama pull qwen3:14b
```

(If you already pulled it, skip this step.)

3. Python 3.10+

## Setup

```bash
pip install -r requirements.txt
```

## Run

Make sure Ollama is running, then start the app:

```bash
python app/main.py
```

Open the Gradio URL printed in the terminal (usually `http://127.0.0.1:7860`).

## Project structure

```
.
├── app/
│   └── main.py          # Gradio chat interface + Ollama client
├── requirements.txt
└── README.md
```

## Notes

- All inference stays on your machine; no cloud API keys are required.
- For the assignment screenshot, try a prompt such as:  
  *Write a Python function that checks if a number is prime and include a short explanation.*
