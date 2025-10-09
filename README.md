# 🧠 FactCheckerAI

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python)](https://www.python.org/)
[![Fast Whisper](https://img.shields.io/badge/Faster--Whisper-Transcription-orange)](https://github.com/SYSTRAN/faster-whisper)
[![Gemini](https://img.shields.io/badge/Google-Gemini_API-brightgreen?logo=google)](https://ai.google.dev/)
[![yt-dlp](https://img.shields.io/badge/yt--dlp-Downloader-yellow)](https://github.com/yt-dlp/yt-dlp)
[![FastAPI](https://img.shields.io/badge/FastAPI-Web_Interface-009688?logo=fastapi)](https://fastapi.tiangolo.com/)
[![License](https://img.shields.io/badge/License-MIT-lightgrey)](LICENSE)

> **FactCheckerAI** is a lightweight Python tool that analyzes short videos or audio clips  
> (YouTube Shorts, TikToks, Instagram Reels, etc.) and evaluates the factual accuracy  
> of what is being said — using Google's **Gemini API** and local **speech-to-text** processing.

---

## 📌 Overview

FactCheckerAI can now be used in two modes:

1️⃣ **CLI Mode** – command-line pipeline with real-time progress indicators.  
2️⃣ **Web Mode** – interactive FastAPI-based interface with animated feedback and results visualization.

Both share the same AI logic and models, so you can choose how you want to run the analysis.

---

## 🧩 Technologies

| Layer | Technology |
|-------|-------------|
| **Downloader** | [yt-dlp](https://github.com/yt-dlp/yt-dlp) |
| **Transcription** | [Faster-Whisper](https://github.com/SYSTRAN/faster-whisper) |
| **AI Reasoning** | [Google Gemini API](https://ai.google.dev/) |
| **Web Interface** | [FastAPI](https://fastapi.tiangolo.com/) + HTML/CSS/JS |
| **CLI UX** | [Rich](https://github.com/Textualize/rich) |
| **Environment Management** | `dotenv`, `venv`, `Makefile` |
| **Language** | Python 3.10 or higher |

---

## ⚙️ Setup (with Makefile)

FactCheckerAI includes a `Makefile` to simplify setup and execution.

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/FactCheckerAI.git
cd FactCheckerAI
```

### 2. Setup and installation

```bash
make install
```

### 3. Configure your Gemini API key

Get your free Gemini API key from [Google AI Studio](https://aistudio.google.com/app/apikey).  
Create a `.env` file in the project root and add:

```
GEMINI_API_KEY=your_api_key_here
```

> Never commit your `.env` file — it’s ignored by `.gitignore`.

---

## 🚀 Usage (with Makefile)

### CLI Mode — Run the full pipeline (Download → Transcribe → Analyze)

```bash
make run-cli URL="https://www.youtube.com/shorts/7i8ueCZMeeQ"
```

### Web Mode — Start the interactive interface (localhost:8000)

```bash
make run-web
```

Then open your browser at **http://127.0.0.1:8000**.

### Clean temporary and cache files

```bash
make clean
```

### Show available commands

```bash
make help
```

---

## 📊 Example Output (CLI)

```
─────────────────────────────────────
FactCheckerAI Pipeline
─────────────────────────────────────
✓ [1/3] Downloading audio...
✓ [2/3] Transcribing audio...
✓ [3/3] Analyzing with Gemini...

Transcript preview:
"The moon is made of cheese." ...

─────────────────────────────────────
Accuracy: 0.00
Comment: The moon is not made of cheese; it is made of silicate rocks.
Total time: 12.3s
─────────────────────────────────────
```

---

## 🧠 Prompt System

All model instructions are stored in `prompts/factcheck_master.txt`,  
allowing you to fully customize how claims are evaluated.  
You can adjust prompt tone, output schema, or switch models easily.

---

## 🧪 Project Structure

```
FactCheckerAI/
├── factcheckerai/
│   ├── ai/
│   │   ├── client.py           # Gemini / AI integration
│   │   ├── factchecker.py      # Core factual analysis
│   │   ├── schemas.py          # Request/response dataclasses
│   ├── io/
│   │   └── downloader.py       # yt-dlp audio downloader
│   ├── nlp/
│   │   └── transcriber.py      # Faster-Whisper transcription
│   ├── web/
│   │   ├── server.py           # FastAPI web backend
│   │   ├── templates/          # HTML templates
│   │   └── static/             # CSS / JS files
│   ├── cli.py                  # Main command-line interface
│   └── prompts/
│       └── factcheck_master.txt
│
├── tests/
│   └── manual/                 # Simple test scripts
│
├── .env.example
├── .gitignore
├── Makefile
├── requirements.txt
└── README.md
```

---

## 🧰 Requirements

- Python 3.10 or higher  
- ffmpeg installed (required by yt-dlp and Whisper)  
  ```bash
  brew install ffmpeg        # macOS
  sudo apt install ffmpeg    # Ubuntu / Debian
  ```

---

## 🪶 Development Notes

- Runs locally with no paid dependencies (Gemini free tier)  
- Modular design → `AIClient` can be extended to use GPT, Claude, etc.  
- Web interface and CLI share the same backend logic  
- Temporary files stored in `./tmp/`, automatically cleaned up  
- Compatible with macOS, Linux, and Windows

---

## 🔮 Future Development

- [ ] Web dashboard for fact-check reports  
- [ ] Multiple model adapters (Gemini, OpenAI, Claude)  
- [ ] Batch video and article analysis  
- [ ] JSON API output for external integrations  
- [ ] Bias and misinformation detection  

---

## 🪪 License

MIT License © 2025 **NodeGreen**  
Feel free to use, modify, and contribute.

---

### 💬 Support

If you find this project useful, give it a ⭐ on GitHub  
and share it with others who care about **truth in content**.

> _“The first step toward truth is to listen carefully.”_  
> — **FactCheckerAI**
