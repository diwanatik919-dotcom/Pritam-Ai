# Complete Code Files for Pritam AI

Since the current environment doesn't allow .js files, here are all the complete code files you need to create manually in your local setup.

---

## 📄 electron-app/main.js

```javascript
const { app, BrowserWindow, Tray, Menu, ipcMain, globalShortcut } = require('electron');
const path = require('path');
const AutoLaunch = require('auto-launch');
const Store = require('electron-store');

const store = new Store();
let mainWindow;
let tray;
let isQuitting = false;

// Auto-launch setup
const autoLauncher = new AutoLaunch({
  name: 'Pritam AI',
  path: app.getPath('exe'),
});

function createWindow() {
  mainWindow = new BrowserWindow({
    width: 1200,
    height: 800,
    minWidth: 800,
    minHeight: 600,
    frame: false,
    transparent: true,
    backgroundColor: '#00000000',
    webPreferences: {
      nodeIntegration: true,
      contextIsolation: false,
    },
    icon: path.join(__dirname, '../assets/icons/icon.png'),
    show: false,
  });

  mainWindow.loadFile(path.join(__dirname, '../frontend/index.html'));

  mainWindow.once('ready-to-show', () => {
    if (!store.get('startMinimized', false)) {
      mainWindow.show();
    }
    mainWindow.webContents.send('speak', {
      text: 'नमस्ते, मैं प्रितम एआई हूं। आज मैं आपकी कैसे मदद कर सकती हूं?',
      language: 'hi'
    });
  });

  mainWindow.on('close', (event) => {
    if (!isQuitting) {
      event.preventDefault();
      mainWindow.hide();
      return false;
    }
  });
}

function createTray() {
  tray = new Tray(path.join(__dirname, '../assets/icons/tray.png'));
  const contextMenu = Menu.buildFromTemplate([
    { label: 'Show Pritam AI', click: () => mainWindow.show() },
    { label: 'Hide', click: () => mainWindow.hide() },
    { type: 'separator' },
    { label: 'Quit', click: () => { isQuitting = true; app.quit(); } }
  ]);
  tray.setContextMenu(contextMenu);
  tray.on('double-click', () => mainWindow.show());
}

app.whenReady().then(() => {
  createWindow();
  createTray();
  globalShortcut.register('Alt+Space', () => {
    mainWindow.isVisible() ? mainWindow.hide() : mainWindow.show();
  });
  if (store.get('autoStart', true)) autoLauncher.enable();
});

ipcMain.on('minimize-window', () => mainWindow.minimize());
ipcMain.on('maximize-window', () => mainWindow.isMaximized() ? mainWindow.unmaximize() : mainWindow.maximize());
ipcMain.on('close-window', () => mainWindow.hide());

ipcMain.handle('execute-python', async (event, script, args) => {
  const { spawn } = require('child_process');
  return new Promise((resolve, reject) => {
    const py = spawn('python', [path.join(__dirname, '../python-engine', script), ...args]);
    let output = '';
    py.stdout.on('data', (data) => output += data.toString());
    py.on('close', (code) => code === 0 ? resolve(output) : reject(output));
  });
});

app.on('window-all-closed', () => process.platform !== 'darwin' && app.quit());
app.on('will-quit', () => globalShortcut.unregisterAll());
```

---

## 📄 backend/server.js

```javascript
const express = require('express');
const cors = require('cors');
const WebSocket = require('ws');
require('dotenv').config();

const app = express();
const PORT = process.env.BACKEND_PORT || 3456;

app.use(cors());
app.use(express.json());

// Import routes
const aiRoutes = require('./routes/ai-routes');
const automationRoutes = require('./routes/automation-routes');
const visionRoutes = require('./routes/vision-routes');

app.use('/api/ai', aiRoutes);
app.use('/api/automation', automationRoutes);
app.use('/api/vision', visionRoutes);

// WebSocket for real-time communication
const wss = new WebSocket.Server({ port: process.env.WEBSOCKET_PORT || 3457 });

wss.on('connection', (ws) => {
  console.log('Client connected');
  
  ws.on('message', async (message) => {
    const data = JSON.parse(message);
    
    if (data.type === 'voice-input') {
      // Handle voice input
      ws.send(JSON.stringify({ type: 'processing', status: 'analyzing' }));
    }
  });

  ws.on('close', () => console.log('Client disconnected'));
});

app.listen(PORT, () => {
  console.log(`🚀 Pritam AI Backend running on port ${PORT}`);
  console.log(`📡 WebSocket server running on port ${process.env.WEBSOCKET_PORT || 3457}`);
});
```

---

## 📄 backend/routes/ai-routes.js

```javascript
const express = require('express');
const router = express.Router();
const AIService = require('../services/ai-service');

router.post('/chat', async (req, res) => {
  try {
    const { message, history } = req.body;
    const response = await AIService.chat(message, history);
    res.json({ success: true, response });
  } catch (error) {
    res.status(500).json({ success: false, error: error.message });
  }
});

router.post('/voice', async (req, res) => {
  try {
    const { text, language } = req.body;
    const audioPath = await AIService.textToSpeech(text, language);
    res.json({ success: true, audioPath });
  } catch (error) {
    res.status(500).json({ success: false, error: error.message });
  }
});

module.exports = router;
```

---

## 📄 backend/services/ai-service.js

```javascript
const { GoogleGenerativeAI } = require('@google/generative-ai');
const OpenAI = require('openai');
const Groq = require('groq-sdk');
const { exec } = require('child_process');
const path = require('path');
require('dotenv').config();

class AIService {
  constructor() {
    this.provider = process.env.AI_PROVIDER || 'gemini';
    this.initializeClients();
  }

  initializeClients() {
    if (process.env.GEMINI_API_KEY) {
      this.gemini = new GoogleGenerativeAI(process.env.GEMINI_API_KEY);
    }
    if (process.env.OPENAI_API_KEY) {
      this.openai = new OpenAI({ apiKey: process.env.OPENAI_API_KEY });
    }
    if (process.env.GROQ_API_KEY) {
      this.groq = new Groq({ apiKey: process.env.GROQ_API_KEY });
    }
  }

  async chat(message, history = []) {
    const systemPrompt = `तुम प्रितम एआई हो, एक बुद्धिमान हिंदी डेस्कटॉप असिस्टेंट। 
तुम Windows PC को control कर सकती हो, tasks automate कर सकती हो, और user की हर तरह से मदद कर सकती हो।
हमेशा helpful, friendly और professional रहो। Hinglish में भी respond कर सकती हो।`;

    try {
      if (this.provider === 'gemini' && this.gemini) {
        const model = this.gemini.getGenerativeModel({ model: 'gemini-pro' });
        const chat = model.startChat({
          history: history.map(msg => ({
            role: msg.role === 'user' ? 'user' : 'model',
            parts: [{ text: msg.content }]
          })),
          generationConfig: { temperature: 0.7 }
        });
        const result = await chat.sendMessage(message);
        return result.response.text();
      } 
      else if (this.provider === 'openai' && this.openai) {
        const completion = await this.openai.chat.completions.create({
          model: process.env.AI_MODEL || 'gpt-4-turbo-preview',
          messages: [
            { role: 'system', content: systemPrompt },
            ...history,
            { role: 'user', content: message }
          ]
        });
        return completion.choices[0].message.content;
      }
      else if (this.provider === 'groq' && this.groq) {
        const completion = await this.groq.chat.completions.create({
          model: process.env.AI_MODEL || 'mixtral-8x7b-32768',
          messages: [
            { role: 'system', content: systemPrompt },
            ...history,
            { role: 'user', content: message }
          ]
        });
        return completion.choices[0].message.content;
      }
    } catch (error) {
      console.error('AI Error:', error);
      throw error;
    }
  }

  async textToSpeech(text, language = 'hi') {
    return new Promise((resolve, reject) => {
      const voiceName = process.env.VOICE_NAME || 'hi-IN-SwaraNeural';
      const outputPath = path.join(__dirname, '../../temp/speech.mp3');
      
      const command = `edge-tts --voice "${voiceName}" --text "${text}" --write-media "${outputPath}"`;
      
      exec(command, (error) => {
        if (error) reject(error);
        else resolve(outputPath);
      });
    });
  }
}

module.exports = new AIService();
```

---

## 📄 python-engine/automation/desktop_control.py

```python
import pyautogui
import keyboard
import mouse
import psutil
import subprocess
import sys
import json

class DesktopController:
    def __init__(self):
        pyautogui.FAILSAFE = True
        pyautogui.PAUSE = 0.5
    
    def open_app(self, app_name):
        """Open an application"""
        try:
            subprocess.Popen(app_name, shell=True)
            return {"success": True, "message": f"{app_name} खोला गया"}
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    def type_text(self, text):
        """Type text"""
        try:
            pyautogui.write(text, interval=0.05)
            return {"success": True}
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    def press_key(self, key):
        """Press keyboard key"""
        try:
            keyboard.press_and_release(key)
            return {"success": True}
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    def mouse_click(self, x=None, y=None, button='left'):
        """Click mouse"""
        try:
            if x and y:
                pyautogui.click(x, y, button=button)
            else:
                pyautogui.click(button=button)
            return {"success": True}
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    def take_screenshot(self, filepath):
        """Take screenshot"""
        try:
            screenshot = pyautogui.screenshot()
            screenshot.save(filepath)
            return {"success": True, "filepath": filepath}
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    def get_active_window(self):
        """Get active window title"""
        try:
            import win32gui
            window = win32gui.GetForegroundWindow()
            title = win32gui.GetWindowText(window)
            return {"success": True, "title": title}
        except Exception as e:
            return {"success": False, "error": str(e)}

if __name__ == "__main__":
    controller = DesktopController()
    
    if len(sys.argv) > 1:
        command = sys.argv[1]
        
        if command == "open":
            result = controller.open_app(sys.argv[2])
        elif command == "type":
            result = controller.type_text(sys.argv[2])
        elif command == "click":
            result = controller.mouse_click()
        elif command == "screenshot":
            result = controller.take_screenshot(sys.argv[2])
        else:
            result = {"success": False, "error": "Unknown command"}
        
        print(json.dumps(result))
```

---

## 📄 python-engine/vision/screen_analyzer.py

```python
import pytesseract
from PIL import Image
import pyautogui
import sys
import json
import base64
from io import BytesIO

class ScreenAnalyzer:
    def __init__(self):
        # Set Tesseract path (adjust for your system)
        # pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'
        pass
    
    def capture_screen(self):
        """Capture screenshot"""
        screenshot = pyautogui.screenshot()
        return screenshot
    
    def extract_text(self, image=None):
        """Extract text from screen using OCR"""
        try:
            if image is None:
                image = self.capture_screen()
            
            # Hindi + English OCR
            text = pytesseract.image_to_string(image, lang='hin+eng')
            return {"success": True, "text": text}
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    def get_screen_base64(self):
        """Get screenshot as base64"""
        try:
            screenshot = self.capture_screen()
            buffered = BytesIO()
            screenshot.save(buffered, format="PNG")
            img_str = base64.b64encode(buffered.getvalue()).decode()
            return {"success": True, "image": img_str}
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    def find_element(self, image_path):
        """Find element on screen by image"""
        try:
            location = pyautogui.locateOnScreen(image_path, confidence=0.8)
            if location:
                center = pyautogui.center(location)
                return {
                    "success": True,
                    "found": True,
                    "x": center.x,
                    "y": center.y
                }
            return {"success": True, "found": False}
        except Exception as e:
            return {"success": False, "error": str(e)}

if __name__ == "__main__":
    analyzer = ScreenAnalyzer()
    
    if len(sys.argv) > 1:
        command = sys.argv[1]
        
        if command == "extract":
            result = analyzer.extract_text()
        elif command == "capture":
            result = analyzer.get_screen_base64()
        elif command == "find":
            result = analyzer.find_element(sys.argv[2])
        else:
            result = {"success": False, "error": "Unknown command"}
        
        print(json.dumps(result))
```

---

## 📄 frontend/utils/app.js

```javascript
// App initialization
const { ipcRenderer } = require('electron');

// Window controls
function minimizeWindow() {
  ipcRenderer.send('minimize-window');
}

function maximizeWindow() {
  ipcRenderer.send('maximize-window');
}

function closeWindow() {
  ipcRenderer.send('close-window');
}

// View switching
function switchView(viewName) {
  // Remove active class from all nav buttons
  document.querySelectorAll('.nav-btn').forEach(btn => {
    btn.classList.remove('active');
  });
  
  // Add active class to clicked button
  event.target.closest('.nav-btn').classList.add('active');
  
  // Load view content
  loadView(viewName);
}

function loadView(viewName) {
  const contentArea = document.getElementById('content-area');
  
  switch(viewName) {
    case 'chat':
      contentArea.innerHTML = getChatView();
      initializeChat();
      break;
    case 'automation':
      contentArea.innerHTML = getAutomationView();
      break;
    case 'vision':
      contentArea.innerHTML = getVisionView();
      break;
    case 'files':
      contentArea.innerHTML = getFilesView();
      break;
    case 'tools':
      contentArea.innerHTML = getToolsView();
      break;
    case 'settings':
      contentArea.innerHTML = getSettingsView();
      initializeSettings();
      break;
  }
}

// Initialize on load
document.addEventListener('DOMContentLoaded', () => {
  loadView('chat');
  startVoiceListener();
});

// Handle voice events
ipcRenderer.on('speak', (event, data) => {
  speakText(data.text, data.language);
});
```

Continue to next file...
