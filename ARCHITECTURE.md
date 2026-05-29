# Pritam AI - System Architecture

## Overview

Pritam AI is a multi-layered desktop application combining Electron, Node.js, and Python to create an intelligent voice-controlled assistant.

---

## System Layers

```
┌─────────────────────────────────────────────────────────┐
│                    USER INTERFACE                        │
│  Electron App (Transparent, Frameless Window)           │
│  • Glassmorphism UI                                     │
│  • Voice Waveform Visualization                         │
│  • Chat Interface                                       │
│  • System Tray Integration                              │
└─────────────────────────────────────────────────────────┘
                           ↕ IPC
┌─────────────────────────────────────────────────────────┐
│                  APPLICATION LOGIC                       │
│  Node.js Backend (Express + WebSocket)                  │
│  • REST API Endpoints                                   │
│  • WebSocket for Real-time Communication               │
│  • AI Service Integration                               │
│  • Database Management (SQLite)                         │
└─────────────────────────────────────────────────────────┘
                           ↕ Child Process
┌─────────────────────────────────────────────────────────┐
│                  AUTOMATION ENGINE                       │
│  Python Scripts                                         │
│  • Desktop Control (PyAutoGUI)                          │
│  • Browser Automation (Playwright)                      │
│  • Screen Vision (OCR, OpenCV)                          │
│  • Voice Processing (Whisper, Edge TTS)                 │
└─────────────────────────────────────────────────────────┘
                           ↕ API Calls
┌─────────────────────────────────────────────────────────┐
│                     AI SERVICES                          │
│  • Google Gemini (Primary for Hindi)                   │
│  • OpenAI GPT-4 (Fallback)                             │
│  • Groq (Fast responses)                                │
│  • Edge TTS (Voice synthesis)                           │
└─────────────────────────────────────────────────────────┘
```

---

## Component Details

### 1. Electron Layer

**Purpose**: Desktop application shell and UI rendering

**Key Files**:
- `electron-app/main.js` - Main process, window management
- `frontend/index.html` - UI markup
- `frontend/styles/main.css` - Styling
- `frontend/utils/app.js` - UI logic

**Responsibilities**:
- Create transparent, frameless window
- Manage system tray
- Handle global shortcuts (Alt+Space)
- IPC communication with backend
- Auto-start with Windows
- Window state management

**IPC Channels**:
```javascript
// From Renderer to Main
'minimize-window'
'maximize-window'
'close-window'
'execute-python'

// From Main to Renderer
'speak'
'navigate'
```

---

### 2. Backend Layer

**Purpose**: API server and business logic

**Key Files**:
- `backend/server.js` - Express server
- `backend/routes/*.js` - API routes
- `backend/services/*.js` - Business logic
- `backend/controllers/*.js` - Request handlers

**API Endpoints**:

```
POST /api/ai/chat
Body: { message, history }
Response: { response }

POST /api/ai/voice
Body: { text, language }
Response: { audioPath }

POST /api/automation/execute
Body: { action, params }
Response: { success, result }

POST /api/vision/analyze
Body: { imageData }
Response: { text, elements }

GET /api/files/list
Query: { path }
Response: { files[] }
```

**WebSocket Events**:
```javascript
// Client → Server
{ type: 'voice-input', data: audioBlob }
{ type: 'command', data: { action, params } }

// Server → Client
{ type: 'processing', status: 'analyzing' }
{ type: 'response', message: 'text' }
{ type: 'speaking', isActive: true }
```

---

### 3. Python Engine

**Purpose**: System-level automation and computer vision

**Modules**:

#### automation/desktop_control.py
- Open applications
- Keyboard input simulation
- Mouse control
- Screenshot capture
- Window management

#### automation/browser_control.py
- Playwright automation
- Web navigation
- Form filling
- Element interaction
- Page scraping

#### vision/screen_analyzer.py
- Screenshot capture
- OCR (Tesseract)
- Text extraction
- Element detection
- Visual search

#### voice/whisper_stt.py
- Audio recording
- Speech-to-text
- Wake word detection
- Language detection

**Communication Protocol**:
```python
# Called from Node.js via child_process
python script.py command arg1 arg2

# Returns JSON to stdout
{"success": true, "result": {...}}
```

---

### 4. AI Service Layer

**Purpose**: Natural language processing and decision making

**Workflow**:

```
User Input
    ↓
Speech-to-Text (Whisper/Browser API)
    ↓
Text Normalization
    ↓
AI Processing (Gemini/GPT-4/Groq)
    ↓
Intent Classification
    ↓
Action Selection
    ├→ Desktop Automation
    ├→ Browser Automation
    ├→ Vision Task
    ├→ File Operation
    └→ Text Response
    ↓
Text-to-Speech (Edge TTS)
    ↓
Voice Output
```

**AI Prompt Structure**:
```javascript
{
  role: 'system',
  content: `You are Pritam AI, a Hindi desktop assistant.
            Capabilities: [desktop control, browser, vision, files]
            User context: [previous commands, current screen]
            Respond in Hindi/Hinglish.
            For actions, return JSON: {action, params}`
}
```

**Response Parsing**:
```javascript
// AI returns structured command
{
  "action": "desktop.open_app",
  "params": { "app": "chrome" },
  "message": "Chrome खोल रही हूं"
}

// Or conversational response
{
  "action": null,
  "message": "नमस्ते! कैसे मदद करूं?"
}
```

---

## Data Flow Examples

### Example 1: Voice Command

```
User: "Hey Pritam, Chrome खोलो"
    ↓
1. Wake word detection (client-side)
2. Audio recording starts
3. Audio sent to backend via WebSocket
4. Whisper STT: "Chrome खोलो"
5. AI processes: Intent = "open_application"
6. AI returns: {action: "desktop.open", params: {app: "chrome"}}
7. Backend calls: python desktop_control.py open chrome
8. Python executes: subprocess.Popen("chrome")
9. Backend returns: {success: true}
10. TTS generates: "Chrome खोल रही हूं"
11. Audio plays in frontend
```

### Example 2: Screen Vision

```
User: "स्क्रीन पर क्या है?"
    ↓
1. Voice input → STT
2. AI identifies intent: "analyze_screen"
3. Backend calls: python screen_analyzer.py capture
4. Python captures screenshot → base64
5. Base64 sent to AI (Vision model)
6. AI describes: "आपकी स्क्रीन पर Chrome browser है..."
7. Response → TTS → Voice output
```

### Example 3: Multi-step Task

```
User: "मेरे लिए presentation बनाओ on AI"
    ↓
1. AI breaks down into steps:
   - Open PowerPoint
   - Create new presentation
   - Add title slide
   - Add content slides
   - Save file
2. Executes sequentially:
   a. desktop_control.py open "powerpnt"
   b. browser_control.py navigate "powerpoint_online"
   c. Keyboard automation for content
   d. File save automation
3. Provides progress updates via WebSocket
4. Final confirmation via voice
```

---

## Database Schema

### SQLite Tables

```sql
-- Conversation History
CREATE TABLE conversations (
  id INTEGER PRIMARY KEY,
  timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
  user_message TEXT,
  ai_response TEXT,
  language VARCHAR(5)
);

-- Commands History
CREATE TABLE command_history (
  id INTEGER PRIMARY KEY,
  timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
  command TEXT,
  action TEXT,
  params JSON,
  success BOOLEAN
);

-- User Preferences
CREATE TABLE preferences (
  key VARCHAR(50) PRIMARY KEY,
  value TEXT
);

-- Voice Patterns (Learning)
CREATE TABLE voice_patterns (
  id INTEGER PRIMARY KEY,
  phrase TEXT,
  intent TEXT,
  success_count INTEGER DEFAULT 0
);
```

---

## Security Architecture

### Permission Layers

```
┌─────────────────────────────────────┐
│  User Confirmation Layer            │
│  • Destructive actions              │
│  • System changes                   │
│  • External communication           │
└─────────────────────────────────────┘
          ↓
┌─────────────────────────────────────┐
│  Sandboxing Layer                   │
│  • Python subprocess isolation      │
│  • Limited file system access       │
│  • No shell injection               │
└─────────────────────────────────────┘
          ↓
┌─────────────────────────────────────┐
│  Encryption Layer                   │
│  • API keys in .env (local only)   │
│  • Database encryption (optional)   │
│  • No cloud sync by default         │
└─────────────────────────────────────┘
```

### Dangerous Actions Requiring Confirmation

- File deletion
- System shutdown/restart
- Installing software
- Modifying system settings
- Sending emails/messages
- Financial transactions
- Accessing credentials

---

## Performance Optimizations

### 1. Lazy Loading
- Load AI models only when needed
- Lazy import Python modules
- Defer heavy UI components

### 2. Caching
- Cache frequently used responses
- Store voice patterns
- Cache screen analysis results

### 3. Async Processing
- All I/O operations async
- Parallel Python processes
- WebSocket for real-time updates

### 4. Resource Management
- Close unused browser instances
- Clean temp files periodically
- Limit conversation history

---

## Error Handling

### Error Propagation Chain

```
Python Error
    ↓
Captured in JSON response: {success: false, error: "msg"}
    ↓
Backend catches, logs, returns HTTP 500
    ↓
Frontend displays user-friendly message
    ↓
AI suggests alternative or retry
```

### Fallback Mechanisms

1. **AI Provider Failure**:
   - Gemini → OpenAI → Groq → Offline mode

2. **Voice Failure**:
   - Edge TTS → pyttsx3 → Text-only mode

3. **Automation Failure**:
   - Retry with delay → Alternative method → Manual instructions

---

## Deployment Strategy

### Development
```bash
npm run dev
# Concurrent: Express server + Electron hot reload
```

### Production Build
```bash
npm run build-win
# Output: dist/Pritam AI Setup.exe
```

### Auto-Update (Future)
- Electron builder auto-update
- Check GitHub releases
- Download and install silently

---

## Testing Strategy

### Unit Tests
- Python functions (pytest)
- AI service responses
- Database operations

### Integration Tests
- IPC communication
- Python ↔ Node.js bridge
- API endpoints

### E2E Tests
- Voice command flow
- Automation sequences
- UI interactions

---

## Monitoring & Logging

### Logs Location

```
Windows: C:\Users\{user}\AppData\Roaming\pritam-ai\logs\

app.log       - General application logs
error.log     - Error stack traces
commands.log  - Command execution history
voice.log     - Voice interaction logs
```

### Log Levels

- **INFO**: Normal operations
- **WARN**: Recoverable issues
- **ERROR**: Failures requiring attention
- **DEBUG**: Development details

---

## Scalability Considerations

### Current Limits
- Single user
- Local processing
- Windows only

### Future Scaling
- Multi-user support
- Cloud AI processing (optional)
- Cross-platform (Mac, Linux)
- Mobile companion app
- Browser extension
- API for third-party integration

---

## Dependencies Graph

```
Pritam AI
├── Electron (UI)
│   ├── electron-store (settings)
│   └── auto-launch (startup)
├── Express (API)
│   ├── cors
│   ├── ws (WebSocket)
│   └── dotenv
├── AI SDKs
│   ├── @google/generative-ai
│   ├── openai
│   └── groq-sdk
├── Database
│   └── better-sqlite3
└── Python
    ├── pyautogui (automation)
    ├── playwright (browser)
    ├── pytesseract (OCR)
    ├── faster-whisper (STT)
    └── edge-tts (TTS)
```

---

**This architecture enables a powerful, extensible, and maintainable AI desktop assistant.**
