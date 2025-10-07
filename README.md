# 🧠 FactCheckerAI

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python)](https://www.python.org/)
[![Fast Whisper](https://img.shields.io/badge/Faster--Whisper-Transcription-orange)](https://github.com/SYSTRAN/faster-whisper)
[![Gemini](https://img.shields.io/badge/Google-Gemini_API-brightgreen?logo=google)](https://ai.google.dev/)
[![yt-dlp](https://img.shields.io/badge/yt--dlp-Downloader-yellow)](https://github.com/yt-dlp/yt-dlp)
[![License](https://img.shields.io/badge/License-MIT-lightgrey)](LICENSE)

> **FactCheckerAI** is a lightweight Python tool that analyzes short videos or audio clips  
> (YouTube Shorts, TikToks, Instagram Reels, etc.) and evaluates the factual accuracy  
> of what is being said — using Google's **Gemini** and local **speech-to-text** processing.

---

## 📌 Overview

FactCheckerAI runs a complete pipeline in three simple steps:

1️⃣ **Download audio** from a given video URL (YouTube, TikTok, Instagram, etc.)  
2️⃣ **Transcribe** the audio to text using **Faster-Whisper**  
3️⃣ **Analyze factual accuracy** using **Gemini 2.0 Flash** (or any supported model)

The tool provides a clean CLI with real-time progress indicators and outputs
a structured accuracy score with an explanatory comment.

---

## 🧩 Technologies

| Layer | Technology |
|-------|-------------|
| **Downloader** | [yt-dlp](https://github.com/yt-dlp/yt-dlp) |
| **Transcription** | [Faster-Whisper](https://github.com/SYSTRAN/faster-whisper) |
| **AI Reasoning** | [Google Gemini API](https://ai.google.dev/) |
| **CLI UX** | [Rich](https://github.com/Textualize/rich) |
| **Environment Management** | `dotenv`, `venv` |
| **Language** | Python 3.10 or higher |

---

## ⚙️ Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/FactCheckerAI.git
cd FactCheckerAI
```

### 2. Create and activate a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate   # macOS / Linux
# or
.\.venv\Scripts\activate    # Windows
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure your Gemini API key

FactCheckerAI requires a free **Gemini API key** to analyze transcripts.

- Visit [https://aistudio.google.com/app/apikey](https://aistudio.google.com/app/apikey)
- Copy your API key
- Create a `.env` file in the project root:

```bash
touch .env
```

Add this line inside:

```
GEMINI_API_KEY=your_api_key_here
```

> 🔒 Never commit your `.env` file — it’s already ignored by `.gitignore`.

---

## 🚀 Usage

You can run the pipeline directly from the command line.

### Full Pipeline (Download → Transcribe → Analyze)

```bash
python -m factcheckerai.cli -i "https://www.youtube.com/shorts/7i8ueCZMeeQ"
```

### Transcription Only (Skip AI analysis)

```bash
python -m factcheckerai.cli -i "https://www.youtube.com/watch?v=dQw4w9WgXcQ" --skip-ai
```

### Save intermediate files (for debugging)

```bash
python -m factcheckerai.cli -i "https://www.youtube.com/watch?v=dQw4w9WgXcQ" --save
```

---

## 📊 Example Output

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
│   ├── cli.py                  # Main command-line interface
│   └── prompts/
│       └── factcheck_master.txt
│
├── tests/
│   └── manual/                 # Simple test scripts
│
├── .env.example
├── .gitignore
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
- Silent core modules (only CLI manages output)  
- Temporary files stored in `./tmp/`, automatically cleaned up  
- Compatible with macOS, Linux, and Windows

---

## 🔮 Future Development

FactCheckerAI currently focuses on **video and audio fact-checking**.  
In upcoming versions, it will support **written content** analysis as well, such as:

- 📰 Fact-checking **articles, blogs, and news sites** via intelligent web scraping  
- 📄 Analyzing **PDFs and text documents**  
- 🌐 Assessing factual accuracy of **online posts and social media content**  
- 🧠 Cross-verifying claims against trusted knowledge sources  
- ⚙️ Unified pipeline for any content type (video, text, web)

---

## 🧑‍💻 Roadmap

- [ ] Web dashboard for fact-check reports  
- [ ] Multiple model adapters (Gemini, OpenAI, Claude)  
- [ ] Batch video and article analysis  
- [ ] JSON output for API integration  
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
