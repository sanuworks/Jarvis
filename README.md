
<div align="center">

```
     ██╗ █████╗ ██████╗ ██╗   ██╗██╗███████╗
     ██║██╔══██╗██╔══██╗██║   ██║██║██╔════╝
     ██║███████║██████╔╝██║   ██║██║███████╗
██   ██║██╔══██║██╔══██╗╚██╗ ██╔╝██║╚════██║
╚█████╔╝██║  ██║██║  ██║ ╚████╔╝ ██║███████║
 ╚════╝ ╚═╝  ╚═╝╚═╝  ╚═╝  ╚═══╝  ╚═╝╚══════╝
```

### *"At your service."*

> A Python-powered voice assistant that listens, thinks, and talks back —  
> built with real AI, real-time news, and a wake word that just feels right.

<br>

![Python](https://img.shields.io/badge/Python-3.11-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Groq](https://img.shields.io/badge/Groq-LLaMA_3.1-F55036?style=for-the-badge&logo=meta&logoColor=white)
![Speech](https://img.shields.io/badge/Voice-Activated-00C896?style=for-the-badge&logo=microphone&logoColor=white)
![Platform](https://img.shields.io/badge/Platform-Windows-0078D6?style=for-the-badge&logo=windows&logoColor=white)

</div>

---

## 🧠 What is Jarvis?

You talk. Jarvis listens. Then it *actually does something.*

Jarvis is a personal AI voice assistant built entirely in Python. Say the wake word, give a command, and watch it open websites, play music, read you the news, or hold a full AI conversation — all hands-free, all out loud.

No GUI. No clicking. Just your voice.

---

## ⚡ What Can It Do?

| Capability | What Happens |
|---|---|
| 🎙️ **Wake Word Detection** | Say *"Jarvis"* — it wakes up and says *"Ya"* |
| 🌐 **Open Websites** | Voice-launches Google, Instagram, LinkedIn & more |
| 🎵 **Play Music** | Streams any song straight to YouTube |
| 📰 **Live News** | Reads top headlines by category — Sports, Tech, Business, Health, Entertainment |
| 🤖 **AI Chat** | Powered by LLaMA 3.1 via Groq — ask it *anything* |
| 🔊 **Talks Back** | Every response is spoken aloud using TTS |

---

## 🗂️ Project Structure

```
jarvis/
│
├── 🚀  jarvis.py          # Entry point — listens for the wake word
├── ⚙️  functioning.py     # Routes and processes all voice commands
├── 🤖  client.py          # Groq AI API integration (LLaMA 3.1)
├── 📰  getnews.py         # NewsAPI — real-time headlines
├── 🎵  musiclibrary.py    # YouTube music playback via pywhatkit
├── 🔊  text2speech.py     # pyttsx3 text-to-speech engine
│
├── 🔐  .env               # Your API keys (never pushed to GitHub)
├── 🚫  .gitignore         # Keeps secrets safe
└── 📦  requirements.txt   # All dependencies, one file
```

---

## 🛠️ Tech Stack

```
🐍 Python 3.11         →   Core language
🎤 SpeechRecognition   →   Captures and decodes your voice
🔊 pyttsx3             →   Speaks responses out loud
🧠 Groq + LLaMA 3.1    →   Powers all AI conversations
📰 NewsAPI             →   Pulls live news headlines
▶️  pywhatkit           →   Plays music on YouTube
🔑 python-dotenv       →   Keeps API keys out of your code
```

---

## 🚀 Getting Started

### Step 1 — Clone it

```bash
git clone https://github.com/sanuworks/jarvis.git
cd jarvis
```

### Step 2 — Set up a virtual environment

```bash
py -3.11 -m venv venv
venv\Scripts\Activate
```

### Step 3 — Install dependencies

```bash
pip install speechrecognition pyttsx3 pywhatkit groq pyaudio requests python-dotenv
```

### Step 4 — Add your API keys

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key_here
NEWS_API_KEY=your_newsapi_key_here
```

> 🔑 Get your **Groq key** → [console.groq.com](https://console.groq.com)  
> 🔑 Get your **NewsAPI key** → [newsapi.org](https://newsapi.org)

### Step 5 — Wake it up

```bash
python jarvis.py
```

---

## 🎤 Try These Commands

Once Jarvis says *"Ya"*, you're in. Here's what to say:

```
"Open Google"              →   Launches google.com
"Open Instagram"           →   Launches instagram.com
"Play Blinding Lights"     →   Plays it on YouTube
"Read news"                →   Top headlines right now
"Sports news"              →   Latest sports stories
"Tech news"                →   What's happening in tech
"News about cricket"       →   Topic-specific headlines
"What is a black hole?"    →   Jarvis explains it to you
```

---

## ⚠️ Requirements

- 🪟 Windows OS (tested on Windows)
- 🐍 Python 3.11
- 🎙️ A working microphone
- 🌐 Active internet connection
- 🔑 Groq API key + NewsAPI key

---

## 🔐 Security Note

Your `.env` file holds your API keys and is **excluded from Git** via `.gitignore`.  
Never share it. Never push it. Jarvis keeps your secrets safe.

---

<div align="center">

*Built with Python, curiosity, and the belief that computers should just listen.*

**— [@sanuworks](https://github.com/sanuworks)**

</div>
