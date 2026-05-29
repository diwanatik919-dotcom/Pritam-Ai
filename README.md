# 🤖 Pritam AI - Futuristic Desktop Assistant

<div align="center">

![Pritam AI](https://img.shields.io/badge/Pritam_AI-v1.0-00fff9?style=for-the-badge)
![Platform](https://img.shields.io/badge/Platform-Windows-0096ff?style=for-the-badge)
![Voice](https://img.shields.io/badge/Voice-Hindi-9d00ff?style=for-the-badge)

**A Next-Generation AI Desktop Assistant with Voice Control & Automation**

[Features](#-features) • [Installation](#-installation) • [Usage](#-usage) • [Screenshots](#-screenshots)

</div>

---

## ✨ Features

### 🎙️ Voice Assistant
- **Wake Word Detection**: "Hey Pritam"
- **Natural Hindi Voice**: Female AI voice (Microsoft Edge TTS)
- **Hinglish Support**: Mix Hindi and English naturally
- **Real-time Conversations**: Interrupt and continue seamlessly
- **Offline Mode**: Optional local Whisper integration

### 🖥️ Desktop Automation
- **App Control**: Open/close applications
- **Keyboard & Mouse**: Automated typing, clicking, shortcuts
- **Window Management**: Minimize, maximize, switch windows
- **Screenshot Capture**: Voice-activated screenshots
- **System Control**: Volume, brightness, power options

### 🌐 Browser Automation
- **Web Navigation**: Open websites by voice
- **Search Automation**: Google, YouTube searches
- **Form Filling**: Automated login and data entry
- **Tab Management**: Create, close, switch tabs
- **Web Scraping**: Extract information from websites

### 👁️ Screen Vision
- **OCR Text Reading**: Hindi + English text extraction
- **UI Understanding**: Identify buttons, menus, elements
- **Screen Summarization**: AI describes what's on screen
- **Smart Clicking**: "Click on the blue button"
- **Visual Search**: Find elements by description

### 📁 File Management
- **Voice Commands**: Create, delete, rename files
- **Smart Organization**: Auto-organize by type/date
- **Search**: Find files instantly
- **PDF/Doc Reading**: AI summarization
- **Bulk Operations**: Process multiple files

### 🧠 AI Brain
- **Multi-step Planning**: Break down complex tasks
- **Context Memory**: Remember past conversations
- **Intent Understanding**: Know what you really mean
- **Tool Selection**: Choose the right action automatically
- **Learning**: Improve from your usage patterns

### 🎨 Premium UI
- **Glassmorphism**: Frosted glass panels
- **Neon Glow**: Cyan/blue accent colors
- **Animated Orb**: Floating AI visualization
- **Voice Waveform**: Real-time audio visualization
- **Smooth Transitions**: Framer Motion effects
- **Holographic**: Futuristic hologram aesthetics

---

## 🚀 Installation

### Prerequisites

1. **Node.js** v18+ - [Download](https://nodejs.org/)
2. **Python** 3.9-3.11 - [Download](https://python.org/)
3. **Windows** 10/11

### Quick Start

```bash
# 1. Clone or extract project
cd PritamAI

# 2. Install Node dependencies
npm install

# 3. Install Python dependencies
cd python-engine
pip install -r requirements.txt
playwright install
cd ..

# 4. Configure API keys
copy .env.example .env
# Edit .env with your API keys

# 5. Run the app
npm start
```

**See [SETUP_GUIDE.md](SETUP_GUIDE.md) for detailed instructions**

---

## 🎯 Usage

### Basic Commands

```
"Hey Pritam, नमस्ते"           # Greet
"समय क्या है?"                # Ask time
"Chrome खोलो"                 # Open Chrome
"YouTube पे गाना search करो"   # Search YouTube
"Screenshot लो"               # Take screenshot
"Volume बढ़ाओ"                # Increase volume
"Email भेजो"                  # Send email
"Documents folder खोलो"       # Open folder
```

### Advanced Workflows

```
"मेरे लिए presentation बना दो"
→ Opens PowerPoint
→ Creates slides
→ Adds content
→ Saves file

"Today के news सुनाओ"
→ Opens browser
→ Searches news
→ Reads headlines
→ Summarizes

"Desktop organize कर दो"
→ Scans files
→ Creates folders
→ Moves files by type
→ Confirms
```

---

## 📸 Screenshots

### Main Chat Interface
```
┌──────────────────────────────────────────┐
│  ⚡ Pritam AI          [Listening...]    │
├──────────┬───────────────────────────────┤
│          │                               │
│  [Orb]   │   User: Hey Pritam, help me  │
│          │   AI: नमस्ते! कैसे मदद करूं? │
│  Chat    │                               │
│  Auto    │   [Voice Waveform ≈≈≈≈]       │
│  Vision  │                               │
│  Files   │   [Type message...]   [Send]  │
│  Tools   │                               │
│          │                               │
│ Settings │                               │
└──────────┴───────────────────────────────┘
```

---

## ⚙️ Configuration

### API Keys (Required)

Get at least ONE of these:

- **Gemini** (Recommended, Free): https://aistudio.google.com/app/apikey
- **OpenAI**: https://platform.openai.com/api-keys
- **Groq** (Fast, Free): https://console.groq.com/keys

### Settings

Edit `.env` file:

```env
# AI Provider
AI_PROVIDER=gemini          # or openai, groq
AI_MODEL=gemini-pro         # Model name

# Voice
VOICE_PROVIDER=edge-tts     # Free, works offline
VOICE_NAME=hi-IN-SwaraNeural  # Hindi female voice

# Language
DEFAULT_LANGUAGE=hi         # hi, en, or hi-en
WAKE_WORD=hey pritam        # Customizable

# Behavior
AUTO_START=true             # Start with Windows
START_MINIMIZED=false       # Start in tray
```

---

## 🏗️ Architecture

```
┌─────────────────────────────────────────┐
│         Electron App (UI Layer)         │
├─────────────────────────────────────────┤
│         Express Backend (API)           │
├─────────────────────────────────────────┤
│      Python Engine (Automation)         │
├─────────────────────────────────────────┤
│     AI Models (Gemini/OpenAI/Groq)      │
└─────────────────────────────────────────┘

Data Flow:
Voice Input → Speech-to-Text → AI Processing → 
Action Decision → Python Execution → 
Text Response → Text-to-Speech → Voice Output
```

### Tech Stack

**Frontend**:
- Electron.js
- HTML5 + Tailwind CSS
- Vanilla JavaScript
- WebSocket (real-time)

**Backend**:
- Node.js + Express
- SQLite (memory)
- WebSocket server

**Python Engine**:
- PyAutoGUI (desktop control)
- Playwright (browser automation)
- Pytesseract (OCR)
- OpenCV (vision)
- Faster-Whisper (speech)

**AI/Voice**:
- Google Gemini / OpenAI / Groq
- Edge TTS (Hindi voice)
- Whisper (speech recognition)

---

## 🔒 Security

### Permissions

The app requires:
- ✅ Microphone (voice input)
- ✅ Screen capture (vision)
- ✅ Keyboard/mouse control (automation)
- ✅ File system access

### Safety Features

- ✅ Confirmation for destructive actions
- ✅ Sandboxed Python execution
- ✅ Local data storage
- ✅ Encrypted API keys
- ✅ No telemetry/tracking

---

## 🐛 Troubleshooting

### Common Issues

**Problem**: Python not found
```bash
# Solution: Add Python to PATH, then restart terminal
python --version
```

**Problem**: Microphone not working
```
Settings → Privacy → Microphone → Allow
```

**Problem**: Voice not speaking
```bash
# Reinstall Edge TTS
pip install edge-tts --upgrade
```

**Problem**: Can't find Tesseract (OCR)
```bash
# Install from: https://github.com/UB-Mannheim/tesseract/wiki
# Set path in screen_analyzer.py
```

**Full troubleshooting**: See [SETUP_GUIDE.md](SETUP_GUIDE.md#-troubleshooting)

---

## 📦 Building for Production

### Create Windows Installer

```bash
npm run build-win
```

Output: `dist/Pritam AI Setup.exe`

### Portable Version

```bash
npm run build-win -- --portable
```

---

## 🎨 Customization

### Change Voice

```env
# Female voices
VOICE_NAME=hi-IN-SwaraNeural
VOICE_NAME=hi-IN-MadhurNeural

# Male voice
VOICE_NAME=hi-IN-MadhurNeural
```

[Full voice list](https://speech.microsoft.com/portal/voicegallery)

### Add Custom Commands

Edit `ai-core/command-handler.js`:

```javascript
if (message.includes("music play")) {
  return await executeCommand("open", "spotify");
}
```

### Change Theme Colors

Edit `frontend/styles/main.css`:

```css
:root {
  --neon-cyan: #00fff9;
  --neon-blue: #0096ff;
  --neon-purple: #9d00ff;
}
```

---

## 🗺️ Roadmap

- [ ] Mobile app companion
- [ ] WhatsApp integration
- [ ] Calendar sync
- [ ] Smart home control
- [ ] Multi-language expansion
- [ ] Plugin system
- [ ] Cloud sync (optional)
- [ ] Voice cloning

---

## 📝 License

MIT License - Use freely, modify, distribute

---

## 🤝 Contributing

Contributions welcome! Feel free to:
- Report bugs
- Suggest features
- Submit PRs
- Improve documentation

---

## 💡 Tips

1. **Speak clearly** for better recognition
2. **Use Hinglish** naturally (mixing is fine)
3. **Test wake word** sensitivity in Settings
4. **Start simple** with basic commands
5. **Check logs** if something fails
6. **Update regularly** for new features

---

## 📞 Support

- **Issues**: Open a GitHub issue
- **Email**: support@pritamai.com
- **Docs**: See SETUP_GUIDE.md

---

<div align="center">

**Built with ❤️ for the future of desktop computing**

[⬆ Back to Top](#-pritam-ai---futuristic-desktop-assistant)

</div>
```