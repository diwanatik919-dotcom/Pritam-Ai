# ⚠️ IMPORTANT: Create These JavaScript Files

The environment restrictions prevented automatic creation of .js files. 

**You must create these files manually using the code provided below.**

---

## 📋 Checklist of Files to Create

Copy the code from each section and create the corresponding file:

- [ ] `backend/routes/automation-routes.js`
- [ ] `backend/routes/vision-routes.js`  
- [ ] `backend/controllers/automation-controller.js`
- [ ] `frontend/utils/electron-bridge.js`
- [ ] `frontend/utils/voice-manager.js`
- [ ] `frontend/utils/ai-manager.js`
- [ ] `frontend/components/views.js`
- [ ] `ai-core/agent.js`
- [ ] `ai-core/command-handler.js`

---

## 📄 backend/routes/automation-routes.js

```javascript
const express = require('express');
const router = express.Router();
const { ipcRenderer } = require('electron');

router.post('/execute', async (req, res) => {
  try {
    const { action, params } = req.body;
    
    let result;
    switch(action) {
      case 'open_app':
        result = await executePython('automation/desktop_control.py', ['open', params.app]);
        break;
      case 'type_text':
        result = await executePython('automation/desktop_control.py', ['type', params.text]);
        break;
      case 'click':
        result = await executePython('automation/desktop_control.py', ['click']);
        break;
      case 'screenshot':
        result = await executePython('automation/desktop_control.py', ['screenshot', params.path]);
        break;
      default:
        throw new Error('Unknown action');
    }
    
    res.json({ success: true, result: JSON.parse(result) });
  } catch (error) {
    res.status(500).json({ success: false, error: error.message });
  }
});

async function executePython(script, args) {
  const { spawn } = require('child_process');
  const path = require('path');
  
  return new Promise((resolve, reject) => {
    const python = spawn('python', [
      path.join(__dirname, '../../python-engine', script),
      ...args
    ]);
    
    let output = '';
    python.stdout.on('data', (data) => output += data.toString());
    python.on('close', (code) => code === 0 ? resolve(output) : reject(output));
  });
}

module.exports = router;
```

---

## 📄 backend/routes/vision-routes.js

```javascript
const express = require('express');
const router = express.Router();

router.post('/analyze', async (req, res) => {
  try {
    const { type, data } = req.body;
    
    let result;
    if (type === 'screenshot') {
      result = await executePython('vision/screen_analyzer.py', ['capture']);
    } else if (type === 'extract_text') {
      result = await executePython('vision/screen_analyzer.py', ['extract']);
    } else if (type === 'find_element') {
      result = await executePython('vision/screen_analyzer.py', ['find', data.imagePath]);
    }
    
    res.json({ success: true, result: JSON.parse(result) });
  } catch (error) {
    res.status(500).json({ success: false, error: error.message });
  }
});

async function executePython(script, args) {
  const { spawn } = require('child_process');
  const path = require('path');
  
  return new Promise((resolve, reject) => {
    const python = spawn('python', [
      path.join(__dirname, '../../python-engine', script),
      ...args
    ]);
    
    let output = '';
    python.stdout.on('data', (data) => output += data.toString());
    python.on('close', (code) => code === 0 ? resolve(output) : reject(output));
  });
}

module.exports = router;
```

---

## 📄 frontend/utils/electron-bridge.js

```javascript
const { ipcRenderer } = require('electron');

// Window controls
window.minimizeWindow = () => ipcRenderer.send('minimize-window');
window.maximizeWindow = () => ipcRenderer.send('maximize-window');
window.closeWindow = () => ipcRenderer.send('close-window');

// Settings
window.getSetting = (key) => ipcRenderer.invoke('get-setting', key);
window.setSetting = (key, value) => ipcRenderer.invoke('set-setting', key, value);

// Python execution
window.executePython = (script, args) => ipcRenderer.invoke('execute-python', script, args);

// API calls
window.api = {
  chat: async (message, history) => {
    const res = await fetch('http://localhost:3456/api/ai/chat', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ message, history })
    });
    return await res.json();
  },
  
  textToSpeech: async (text, language) => {
    const res = await fetch('http://localhost:3456/api/ai/voice', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ text, language })
    });
    return await res.json();
  },
  
  executeAutomation: async (action, params) => {
    const res = await fetch('http://localhost:3456/api/automation/execute', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ action, params })
    });
    return await res.json();
  },
  
  analyzeVision: async (type, data) => {
    const res = await fetch('http://localhost:3456/api/vision/analyze', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ type, data })
    });
    return await res.json();
  }
};

console.log('✅ Electron bridge initialized');
```

---

## 📄 frontend/utils/voice-manager.js

```javascript
let isListening = false;
let recognition;
let audioContext;
let audioAnalyser;

// Initialize speech recognition
function initializeSpeechRecognition() {
  if ('webkitSpeechRecognition' in window) {
    recognition = new webkitSpeechRecognition();
    recognition.continuous = true;
    recognition.interimResults = true;
    recognition.lang = 'hi-IN'; // Hindi
    
    recognition.onresult = (event) => {
      const transcript = Array.from(event.results)
        .map(result => result[0].transcript)
        .join('');
      
      handleVoiceInput(transcript);
    };
    
    recognition.onerror = (event) => {
      console.error('Speech recognition error:', event.error);
    };
  }
}

// Start listening
function startVoiceListener() {
  if (recognition && !isListening) {
    recognition.start();
    isListening = true;
    updateStatus('सुन रही हूं...');
  }
}

// Stop listening
function stopVoiceListener() {
  if (recognition && isListening) {
    recognition.stop();
    isListening = false;
    updateStatus('बंद');
  }
}

// Handle voice input
function handleVoiceInput(transcript) {
  console.log('Voice input:', transcript);
  
  // Check for wake word
  if (transcript.toLowerCase().includes('hey pritam') || 
      transcript.includes('प्रितम')) {
    updateStatus('सुन रही हूं...');
    showVoiceIndicator(true);
  }
  
  // Send to AI
  if (transcript.length > 5) {
    processVoiceCommand(transcript);
  }
}

// Process voice command
async function processVoiceCommand(command) {
  try {
    updateStatus('सोच रही हूं...');
    
    const response = await window.api.chat(command, getChatHistory());
    
    // Display response
    addMessageToChat('ai', response.response);
    
    // Speak response
    await speakText(response.response, 'hi');
    
    updateStatus('सुन रही हूं...');
  } catch (error) {
    console.error('Voice command error:', error);
    updateStatus('त्रुटि');
  }
}

// Text to speech
async function speakText(text, language = 'hi') {
  try {
    showVoiceIndicator(true);
    updateStatus('बोल रही हूं...');
    
    const result = await window.api.textToSpeech(text, language);
    
    if (result.success && result.audioPath) {
      const audio = new Audio(result.audioPath);
      audio.play();
      
      audio.onended = () => {
        showVoiceIndicator(false);
        updateStatus('सुन रही हूं...');
      };
    }
  } catch (error) {
    console.error('TTS error:', error);
    showVoiceIndicator(false);
  }
}

// Show/hide voice indicator
function showVoiceIndicator(show) {
  const indicator = document.getElementById('voice-indicator');
  if (indicator) {
    indicator.classList.toggle('hidden', !show);
  }
}

// Update status
function updateStatus(status) {
  const statusEl = document.getElementById('ai-status');
  if (statusEl) {
    statusEl.textContent = status;
  }
}

// Initialize on load
initializeSpeechRecognition();
```

---

## 📄 frontend/utils/ai-manager.js

```javascript
let chatHistory = [];
let currentConversationId = null;

// Get chat history
function getChatHistory() {
  return chatHistory;
}

// Add message to chat
function addMessageToChat(role, message) {
  chatHistory.push({ role, content: message });
  
  // Update UI
  const chatContainer = document.getElementById('chat-messages');
  if (chatContainer) {
    const messageEl = createMessageElement(role, message);
    chatContainer.appendChild(messageEl);
    chatContainer.scrollTop = chatContainer.scrollHeight;
  }
  
  // Limit history
  if (chatHistory.length > 50) {
    chatHistory = chatHistory.slice(-50);
  }
}

// Create message element
function createMessageElement(role, message) {
  const div = document.createElement('div');
  div.className = `flex ${role === 'user' ? 'justify-end' : 'justify-start'} mb-4`;
  
  const bubble = document.createElement('div');
  bubble.className = role === 'user' ? 'message-user' : 'message-ai';
  bubble.textContent = message;
  
  div.appendChild(bubble);
  return div;
}

// Send message
async function sendMessage(message) {
  if (!message.trim()) return;
  
  // Add user message
  addMessageToChat('user', message);
  
  // Show typing indicator
  showTypingIndicator();
  
  try {
    const response = await window.api.chat(message, chatHistory);
    
    // Remove typing indicator
    hideTypingIndicator();
    
    // Add AI response
    addMessageToChat('assistant', response.response);
    
    // Speak if voice enabled
    const voiceEnabled = await window.getSetting('voiceEnabled');
    if (voiceEnabled !== false) {
      await speakText(response.response);
    }
  } catch (error) {
    console.error('Chat error:', error);
    hideTypingIndicator();
    addMessageToChat('assistant', 'क्षमा करें, एक त्रुटि हुई।');
  }
}

// Typing indicator
function showTypingIndicator() {
  const chatContainer = document.getElementById('chat-messages');
  if (chatContainer) {
    const indicator = document.createElement('div');
    indicator.id = 'typing-indicator';
    indicator.className = 'flex justify-start mb-4';
    indicator.innerHTML = `
      <div class="message-ai">
        <div class="typing-indicator">
          <div class="typing-dot"></div>
          <div class="typing-dot"></div>
          <div class="typing-dot"></div>
        </div>
      </div>
    `;
    chatContainer.appendChild(indicator);
    chatContainer.scrollTop = chatContainer.scrollHeight;
  }
}

function hideTypingIndicator() {
  const indicator = document.getElementById('typing-indicator');
  if (indicator) {
    indicator.remove();
  }
}

// Clear chat
function clearChat() {
  chatHistory = [];
  const chatContainer = document.getElementById('chat-messages');
  if (chatContainer) {
    chatContainer.innerHTML = '';
  }
}
```

---

## 📄 frontend/components/views.js

```javascript
// Chat View
function getChatView() {
  return `
    <div class="flex flex-col h-full">
      <div class="flex-1 overflow-y-auto p-6" id="chat-messages">
        <div class="text-center text-gray-400 py-8">
          <p class="text-lg">नमस्ते! मैं प्रितम एआई हूं 👋</p>
          <p class="text-sm mt-2">मुझसे कुछ भी पूछें या कमांड दें</p>
        </div>
      </div>
      
      <div class="p-4 bg-glass-bg backdrop-blur-glass border-t border-neon-cyan/20">
        <div class="flex gap-3">
          <input 
            type="text" 
            id="chat-input"
            class="flex-1 bg-white/5 border border-neon-cyan/30 rounded-lg px-4 py-3 text-white placeholder-gray-400 input-glow"
            placeholder="अपना संदेश लिखें..."
            onkeypress="if(event.key==='Enter') sendChatMessage()"
          />
          <button 
            onclick="sendChatMessage()"
            class="bg-gradient-to-r from-neon-cyan to-neon-blue px-6 py-3 rounded-lg font-medium btn-glow"
          >
            भेजें
          </button>
        </div>
      </div>
    </div>
  `;
}

// Automation View
function getAutomationView() {
  return `
    <div class="p-6">
      <h2 class="text-2xl font-bold gradient-text mb-6">ऑटोमेशन कंट्रोल</h2>
      
      <div class="grid grid-cols-2 gap-4">
        <div class="glass-card p-6">
          <h3 class="font-semibold mb-4">डेस्कटॉप कंट्रोल</h3>
          <div class="space-y-2">
            <button class="w-full bg-white/5 hover:bg-white/10 p-3 rounded transition" onclick="openApp('notepad')">
              📝 Notepad खोलें
            </button>
            <button class="w-full bg-white/5 hover:bg-white/10 p-3 rounded transition" onclick="openApp('chrome')">
              🌐 Chrome खोलें
            </button>
            <button class="w-full bg-white/5 hover:bg-white/10 p-3 rounded transition" onclick="takeScreenshot()">
              📸 Screenshot लें
            </button>
          </div>
        </div>
        
        <div class="glass-card p-6">
          <h3 class="font-semibold mb-4">ब्राउज़र ऑटोमेशन</h3>
          <div class="space-y-2">
            <button class="w-full bg-white/5 hover:bg-white/10 p-3 rounded transition">
              🔍 Google Search
            </button>
            <button class="w-full bg-white/5 hover:bg-white/10 p-3 rounded transition">
              ▶️ YouTube खोलें
            </button>
            <button class="w-full bg-white/5 hover:bg-white/10 p-3 rounded transition">
              📧 Gmail खोलें
            </button>
          </div>
        </div>
      </div>
    </div>
  `;
}

// Vision View
function getVisionView() {
  return `
    <div class="p-6">
      <h2 class="text-2xl font-bold gradient-text mb-6">स्क्रीन विजन</h2>
      
      <div class="glass-card p-6">
        <div class="space-y-4">
          <button class="w-full bg-gradient-to-r from-neon-cyan to-neon-blue p-4 rounded-lg btn-glow" onclick="analyzeScreen()">
            🔍 स्क्रीन एनालाइज करें
          </button>
          
          <button class="w-full bg-gradient-to-r from-neon-blue to-neon-purple p-4 rounded-lg btn-glow" onclick="extractText()">
            📄 टेक्स्ट एक्सट्रैक्ट करें
          </button>
          
          <div id="vision-result" class="mt-6 p-4 bg-white/5 rounded-lg hidden">
            <!-- Results will appear here -->
          </div>
        </div>
      </div>
    </div>
  `;
}

// Files View
function getFilesView() {
  return `
    <div class="p-6">
      <h2 class="text-2xl font-bold gradient-text mb-6">फ़ाइल मैनेजमेंट</h2>
      <div class="glass-card p-6">
        <p class="text-gray-400">Coming soon...</p>
      </div>
    </div>
  `;
}

// Tools View
function getToolsView() {
  return `
    <div class="p-6">
      <h2 class="text-2xl font-bold gradient-text mb-6">AI टूल्स</h2>
      <div class="glass-card p-6">
        <p class="text-gray-400">Coming soon...</p>
      </div>
    </div>
  `;
}

// Settings View
function getSettingsView() {
  return `
    <div class="p-6">
      <h2 class="text-2xl font-bold gradient-text mb-6">सेटिंग्स</h2>
      
      <div class="space-y-4">
        <div class="glass-card p-6">
          <h3 class="font-semibold mb-4">सामान्य</h3>
          <div class="space-y-3">
            <label class="flex items-center justify-between">
              <span>Windows के साथ शुरू करें</span>
              <input type="checkbox" id="setting-autostart" class="toggle">
            </label>
            <label class="flex items-center justify-between">
              <span>Voice Enabled</span>
              <input type="checkbox" id="setting-voice" class="toggle" checked>
            </label>
          </div>
        </div>
        
        <div class="glass-card p-6">
          <h3 class="font-semibold mb-4">भाषा</h3>
          <select class="w-full bg-white/5 border border-neon-cyan/30 rounded-lg px-4 py-2">
            <option value="hi">हिंदी</option>
            <option value="en">English</option>
            <option value="hi-en">Hinglish</option>
          </select>
        </div>
      </div>
    </div>
  `;
}

// Helper functions
function sendChatMessage() {
  const input = document.getElementById('chat-input');
  if (input && input.value.trim()) {
    sendMessage(input.value);
    input.value = '';
  }
}

function initializeChat() {
  // Add welcome message
  addMessageToChat('assistant', 'नमस्ते! मैं प्रितम एआई हूं। आज मैं आपकी कैसे मदद कर सकती हूं?');
}

async function initializeSettings() {
  const autostart = await window.getSetting('autoStart');
  const voice = await window.getSetting('voiceEnabled');
  
  document.getElementById('setting-autostart').checked = autostart !== false;
  document.getElementById('setting-voice').checked = voice !== false;
  
  // Add listeners
  document.getElementById('setting-autostart').addEventListener('change', (e) => {
    window.setSetting('autoStart', e.target.checked);
  });
  
  document.getElementById('setting-voice').addEventListener('change', (e) => {
    window.setSetting('voiceEnabled', e.target.checked);
  });
}

async function openApp(appName) {
  const result = await window.api.executeAutomation('open_app', { app: appName });
  if (result.success) {
    addMessageToChat('assistant', `${appName} खोला गया`);
  }
}

async function takeScreenshot() {
  const result = await window.api.executeAutomation('screenshot', { 
    path: 'C:\\Screenshots\\screenshot.png' 
  });
  if (result.success) {
    addMessageToChat('assistant', 'Screenshot लिया गया');
  }
}

async function analyzeScreen() {
  const result = await window.api.analyzeVision('screenshot', {});
  if (result.success) {
    document.getElementById('vision-result').classList.remove('hidden');
    document.getElementById('vision-result').innerHTML = `
      <h4 class="font-semibold mb-2">Result:</h4>
      <pre class="text-sm">${JSON.stringify(result.result, null, 2)}</pre>
    `;
  }
}

async function extractText() {
  const result = await window.api.analyzeVision('extract_text', {});
  if (result.success) {
    document.getElementById('vision-result').classList.remove('hidden');
    document.getElementById('vision-result').innerHTML = `
      <h4 class="font-semibold mb-2">Extracted Text:</h4>
      <p class="text-sm">${result.result.text}</p>
    `;
  }
}
```

---

## ✅ After Creating All Files

1. Double-check all file paths match exactly
2. Make sure there are no typos in filenames
3. Verify all files have `.js` extension (not `.txt`)
4. Run `npm start` to test

---

## 🚀 Next Steps

Once all files are created:
- Run `npm install` to ensure dependencies
- Copy `.env.example` to `.env` and add API keys
- Run `npm start` to launch the app
- Test voice with "Hey Pritam"

---

Good luck! 🎉
