# 🤖 Jarvis - AI Voice Assistant

A Python-based personal voice assistant that listens to your voice, understands commands, and responds intelligently. Built with speech recognition, AI integration, and real-time news fetching.

---

## ✨ Features

- 🎙️ **Voice Activation** — Wake up Jarvis by just saying *"Jarvis"*.
- 🌐 **Open Websites** — Open Google, Facebook, Instagram, LinkedIn, Discord, and Snapchat by voice.
- 🎵 **Play Music** — Play any song directly on YouTube by voice.
- 📰 **Read News** — Get top headlines by category (Sports, Tech, Business, Health, Entertainment).
- 🤖 **AI Conversations** — Ask anything and get intelligent responses powered by Groq (LLaMA 3.1).
- 🔊 **Text-to-Speech** — Jarvis speaks back every response out loud.

---

## 🗂️ Project Structure

```
jarvis/
├── jarvis.py          # Main entry point — listens for wake word
├── functioning.py     # Processes and routes all voice commands
├── client.py          # Groq AI API integration
├── getnews.py         # NewsAPI integration for headlines
├── musiclibrary.py    # YouTube music playback
├── text2speech.py     # Text-to-speech engine (pyttsx3)
├── .env               # API keys (never pushed to GitHub)
├── .gitignore         # Excludes sensitive files from Git
└── requirements.txt   # All dependencies
```

---

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python 3.11 | Core language |
| SpeechRecognition | Capturing and recognizing voice input |
| pyttsx3 | Converting text to speech |
| Groq API (LLaMA 3.1 8B) | AI-powered responses |
| NewsAPI | Fetching real-time news headlines |
| pywhatkit | Playing songs on YouTube |
| python-dotenv | Secure API key management |

---

## ⚙️ Setup & Installation

### 1. Clone the Repository
```bash
git clone https://github.com/sanuworks/jarvis.git
cd jarvis
```

### 2. Create & Activate Virtual Environment
```bash
py -3.11 -m venv venv
venv\Scripts\Activate
```

### 3. Install Dependencies
```bash
pip install speechrecognition pyttsx3 pywhatkit groq pyaudio requests python-dotenv
```

### 4. Setup API Keys
Create a `.env` file in the project root and add your API keys:
```
GROQ_API_KEY=your_groq_api_key_here
NEWS_API_KEY=your_newsapi_key_here
```

> Get your Groq API key from [console.groq.com](https://console.groq.com)  
> Get your NewsAPI key from [newsapi.org](https://newsapi.org)

### 5. Run Jarvis
```bash
python jarvis.py
```

---

## 🎤 How To Use

1. Run the program
2. Say **"Jarvis"** to wake it up
3. After it says *"Ya"*, give your command

### Example Commands

| What You Say | What Jarvis Does |
|---|---|
| `Open Google` | Opens google.com in browser |
| `Open Instagram` | Opens instagram.com in browser |
| `Play Believer` | Plays Believer on YouTube |
| `Read news` | Reads top general headlines |
| `Sports news` | Reads top sports headlines |
| `Tech news` | Reads top technology headlines |
| `News about cricket` | Reads news about a specific topic |
| `What is black hole?` | AI answers your question |

---

## 🔑 API Keys Required

- **Groq API** — For AI responses via LLaMA 3.1 8B Instant model.
- **NewsAPI** — For fetching real-time news headlines.

> ⚠️ Never share or push your `.env` file to GitHub. It is already excluded via `.gitignore`.

---

## 📋 Requirements

- Python 3.11
- Working microphone
- Internet connection
- Windows OS (tested on Windows)

---

## 👨‍💻 Author

**Sanu** — CSE Student, Accurate Institute of Management and Technology, Greater Noida
Passionate about AI, Machine Learning & Data Science

[![GitHub](https://img.shields.io/badge/GitHub-sanuworks-black?logo=github)](https://github.com/sanuworks)
