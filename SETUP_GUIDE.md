# Pritam AI - Complete Setup Guide

> **Futuristic Hindi AI Desktop Assistant for Windows**

## 🚀 What You're Building

A Jarvis-like AI desktop assistant that:
- Runs continuously in the background
- Responds to "Hey Pritam" wake word
- Speaks in Hindi using natural female voice
- Controls your PC through voice commands
- Automates tasks, browses web, manages files
- Uses screen vision to understand what you're doing
- Premium glassmorphism UI with neon effects

---

## 📋 Prerequisites

### Required Software

1. **Node.js** (v18 or higher)
   - Download: https://nodejs.org/

2. **Python** (3.9-3.11)
   - Download: https://www.python.org/downloads/
   - ⚠️ Check "Add Python to PATH" during installation

3. **Git** (for cloning if needed)
   - Download: https://git-scm.com/

4. **Visual Studio Code** (recommended)
   - Download: https://code.visualstudio.com/

---

## 🔧 Installation Steps

### Step 1: Extract Project Files

Extract the PritamAI folder to your desired location (e.g., `C:\Projects\PritamAI`)

### Step 2: Install Node.js Dependencies

```bash
cd PritamAI
npm install
```

### Step 3: Install Python Dependencies

```bash
cd python-engine
pip install -r requirements.txt
```

For Playwright (browser automation):
```bash
playwright install
```

### Step 4: Configure API Keys

1. Copy `.env.example` to `.env`:
```bash
copy .env.example .env
```

2. Edit `.env` and add your API keys:

```env
# Get from: https://platform.openai.com/api-keys
OPENAI_API_KEY=sk-...

# Get from: https://aistudio.google.com/app/apikey
GEMINI_API_KEY=AIza...

# Get from: https://console.groq.com/keys
GROQ_API_KEY=gsk_...

# Optional: Get from https://elevenlabs.io/
ELEVENLABS_API_KEY=...
```

**Note**: You need at least ONE AI provider key (Gemini is free and recommended for Hindi)

---

## 🎯 Running the Application

### Development Mode

```bash
npm run dev
```

This starts both the backend server and Electron app.

### Production Mode

```bash
npm start
```

---

## 🏗️ Building Windows Executable

To create a standalone `.exe` file:

```bash
npm run build-win
```

The installer will be created in `dist/` folder.

---

## 🎨 Features Overview

### 1. Voice Assistant
- **Wake Word**: Say "Hey Pritam"
- **Hindi Voice**: Uses Microsoft Edge TTS (hi-IN-SwaraNeural)
- **Hinglish Support**: Understands mixed Hindi-English

### 2. Desktop Automation
Commands like:
- "Chrome खोलो" (Open Chrome)
- "Volume बढ़ाओ" (Increase volume)
- "Screenshot लो" (Take screenshot)
- "Music चलाओ" (Play music)

### 3. Browser Automation
- "YouTube पे गाना सर्च करो"
- "Google पे search करो"
- "Email भेजो"

### 4. Screen Vision
- "ये screen पे क्या है?" (What's on screen?)
- "इस button को click करो"
- "Text पढ़ो"

### 5. File Management
- "Documents folder खोलो"
- "PDF बनाओ"
- "Files organize करो"

---

## ⚙️ Configuration

### Auto-Start with Windows

The app will automatically:
1. Start when Windows boots (configurable in Settings)
2. Run in system tray
3. Listen for wake word in background

### Keyboard Shortcuts

- **Alt + Space**: Show/Hide Pritam AI
- **Ctrl + Shift + P**: Push-to-talk
- **Ctrl + Shift + S**: Take screenshot

### Settings Panel

Access via app sidebar to configure:
- AI Provider (OpenAI/Gemini/Groq)
- Voice settings
- Language preferences
- Auto-start behavior
- Wake word sensitivity

---

## 🔐 Security & Permissions

The app requires permissions for:
- Microphone access (voice input)
- Screen capture (vision features)
- Keyboard/mouse control (automation)
- File system access

**Important**: The app will ask for confirmation before:
- Deleting files
- Running system commands
- Opening external apps
- Sending emails

---

## 🐛 Troubleshooting

### "Python not found"
- Ensure Python is in PATH
- Restart terminal after Python installation
- Try `python --version` to verify

### "Module not found" errors
```bash
pip install -r python-engine/requirements.txt --upgrade
```

### Microphone not working
- Check Windows microphone permissions
- Settings > Privacy > Microphone > Allow apps

### Voice not speaking
- Ensure Edge TTS is working: `pip install edge-tts`
- Try changing voice in settings

### App won't start
```bash
npm install --force
npm start
```

---

## 📁 Project Structure

```
PritamAI/
├── electron-app/          # Electron main process
│   └── main.js           # Window management, tray, IPC
├── frontend/             # UI (HTML/CSS/JS)
│   ├── index.html       # Main window
│   ├── components/      # UI components
│   ├── styles/          # CSS files
│   └── utils/           # Helper functions
├── backend/             # Express server
│   ├── server.js        # API server
│   ├── routes/          # API routes
│   └── services/        # Business logic
├── python-engine/       # Python automation
│   ├── automation/      # Desktop control
│   ├── vision/          # Screen analysis
│   └── voice/           # Speech processing
├── ai-core/            # AI logic
│   └── agent.js        # AI decision making
├── database/           # SQLite storage
│   └── memory.db       # Conversation history
└── config/             # Configuration files
```

---

## 🎤 Hindi Voice Commands Examples

### General
- "Hey Pritam, नमस्ते"
- "मेरी मदद करो"
- "समय क्या है?"

### Automation
- "Notepad खोलो"
- "Volume बढ़ाओ"
- "Screenshot लो"

### Browser
- "YouTube खोलो"
- "Google search करो latest news"
- "मेरी Gmail खोलो"

### Files
- "Downloads folder खोलो"
- "New folder बनाओ"
- "ये file delete करो"

---

## 🚀 Next Steps

1. ✅ Install all dependencies
2. ✅ Configure API keys
3. ✅ Run `npm start`
4. ✅ Test voice with "Hey Pritam"
5. ✅ Explore automation features
6. ✅ Customize settings

---

## 📞 Support

If you encounter issues:
1. Check the troubleshooting section above
2. Verify all dependencies are installed
3. Check `.env` file has valid API keys
4. Look at console logs for errors

---

## 🔄 Updates & Customization

### Adding Custom Commands

Edit `ai-core/command-handler.js` to add your own voice commands.

### Changing Voice

Edit `.env`:
```env
# Female voices:
VOICE_NAME=hi-IN-SwaraNeural      # Default
VOICE_NAME=hi-IN-MadhurNeural     # Alternative

# Male voice:
VOICE_NAME=hi-IN-MadhurNeural
```

### Changing AI Model

In `.env`:
```env
AI_PROVIDER=gemini
AI_MODEL=gemini-pro              # Free, great for Hindi

# OR
AI_PROVIDER=openai
AI_MODEL=gpt-4-turbo-preview     # Most capable

# OR
AI_PROVIDER=groq
AI_MODEL=mixtral-8x7b-32768      # Fast, free
```

---

## 💡 Tips

1. **First Time**: Test with simple commands like "hello" or "समय बताओ"
2. **Wake Word**: Speak clearly, "Hey Pritam" works best
3. **Hindi + English**: Mix both languages naturally
4. **Background Mode**: App runs in system tray when minimized
5. **Privacy**: All voice processing can be done locally with Whisper

---

## ⚡ Performance Tips

- Use Groq for fastest responses
- Use local Whisper for privacy
- Disable vision features if not needed
- Clear chat history periodically

---

**Enjoy your futuristic AI assistant! 🚀**
