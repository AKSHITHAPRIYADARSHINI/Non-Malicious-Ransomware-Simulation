#!/usr/bin/env python3
"""
Ransomware Educational Simulator - Web Server
Complete standalone web interface for learning
"""

import http.server
import socketserver
import os
import json
from datetime import datetime
from pathlib import Path

PORT = 8888
TEMP_DIR = "/tmp/ransomware_demo"
os.makedirs(TEMP_DIR, exist_ok=True)

class RansomwareHandler(http.server.SimpleHTTPRequestHandler):
    
    def do_GET(self):
        if self.path == '/':
            self.send_response(200)
            self.send_header('Content-type', 'text/html; charset=utf-8')
            self.end_headers()
            self.wfile.write(self.get_html().encode('utf-8'))
        elif self.path == '/api/logs':
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            logs = self.get_logs()
            self.wfile.write(json.dumps(logs).encode())
        else:
            self.send_response(404)
            self.end_headers()
    
    def do_POST(self):
        if self.path == '/api/encrypt':
            content_length = int(self.headers.get('Content-Length', 0))
            body = self.rfile.read(content_length).decode()
            data = json.loads(body)
            result = self.simulate_encryption(data)
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps(result).encode())
        elif self.path == '/api/decrypt':
            content_length = int(self.headers.get('Content-Length', 0))
            body = self.rfile.read(content_length).decode()
            data = json.loads(body)
            result = self.simulate_decryption(data)
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps(result).encode())
        else:
            self.send_response(404)
            self.end_headers()
    
    def simulate_encryption(self, data):
        filename = data.get('filename', 'unknown')
        file_size = data.get('fileSize', 0)
        
        import secrets
        key = secrets.token_hex(32)
        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        
        result = {
            'status': 'encrypted',
            'filename': filename,
            'fileSize': file_size,
            'algorithm': 'RSA-2048 (Simulated)',
            'encryptionKey': key,
            'timestamp': timestamp,
            'ransomAmount': '0.5 BTC (~$21,000)',
            'timeLimit': '48 hours',
            'message': 'Your files have been encrypted'
        }
        
        self.log_action(f"Encrypted: {filename}")
        return result
    
    def simulate_decryption(self, data):
        filename = data.get('filename', 'unknown')
        key = data.get('decryptionKey', '')
        
        if len(key) < 10:
            return {'status': 'error', 'message': 'Invalid decryption key'}
        
        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        result = {
            'status': 'decrypted',
            'filename': filename,
            'timestamp': timestamp,
            'message': 'File successfully decrypted'
        }
        
        self.log_action(f"Decrypted: {filename}")
        return result
    
    def log_action(self, message):
        log_file = os.path.join(TEMP_DIR, 'activities.log')
        with open(log_file, 'a') as f:
            timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            f.write(f"[{timestamp}] {message}\n")
    
    def get_logs(self):
        log_file = os.path.join(TEMP_DIR, 'activities.log')
        if not os.path.exists(log_file):
            return []
        with open(log_file, 'r') as f:
            return f.readlines()[-20:]
    
    def get_html(self):
        return """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Ransomware Educational Simulator</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #1a1a1a 0%, #2d2d2d 100%);
            color: #fff;
            min-height: 100vh;
            padding: 20px;
        }
        .container { max-width: 1200px; margin: 0 auto; }
        header {
            text-align: center;
            margin-bottom: 40px;
            border-bottom: 2px solid #ff4444;
            padding-bottom: 20px;
        }
        header h1 {
            font-size: 2.5em;
            color: #ff6666;
            margin-bottom: 10px;
        }
        header p { color: #aaa; font-size: 1.1em; }
        .warning {
            background: #cc5500;
            border-left: 4px solid #ff9900;
            padding: 15px;
            margin-bottom: 30px;
            border-radius: 4px;
        }
        .grid {
            display: grid;
            grid-template-columns: 2fr 1fr;
            gap: 20px;
            margin-bottom: 30px;
        }
        .card {
            background: #1a1a1a;
            border: 1px solid #444;
            border-radius: 8px;
            padding: 20px;
            box-shadow: 0 4px 6px rgba(0,0,0,0.3);
        }
        .card h2 {
            color: #ff6666;
            margin-bottom: 15px;
            border-bottom: 1px solid #444;
            padding-bottom: 10px;
        }
        .file-upload {
            border: 2px dashed #666;
            border-radius: 8px;
            padding: 30px;
            text-align: center;
            cursor: pointer;
            transition: all 0.3s;
            margin-bottom: 20px;
        }
        .file-upload:hover {
            border-color: #ff6666;
            background: rgba(255, 102, 102, 0.1);
        }
        .file-upload input { display: none; }
        .button {
            background: #ff4444;
            color: white;
            border: none;
            padding: 12px 20px;
            border-radius: 4px;
            cursor: pointer;
            font-size: 1em;
            transition: all 0.3s;
            width: 100%;
            margin: 10px 0;
        }
        .button:hover { background: #ff6666; transform: translateY(-2px); }
        .button.success { background: #44aa44; }
        .button.success:hover { background: #66cc66; }
        .button.warning { background: #ff9900; }
        .button.warning:hover { background: #ffaa22; }
        .file-info {
            background: #2a2a2a;
            padding: 15px;
            border-left: 3px solid #44aa44;
            margin: 20px 0;
            border-radius: 4px;
        }
        .encryption-details {
            background: #4a2a2a;
            border-left: 3px solid #ff4444;
            padding: 15px;
            margin: 20px 0;
            border-radius: 4px;
            font-size: 0.9em;
        }
        .encryption-details code {
            background: #1a1a1a;
            padding: 4px 8px;
            border-radius: 3px;
            display: block;
            margin: 5px 0;
            word-break: break-all;
            color: #66ff66;
            font-family: 'Courier New', monospace;
        }
        .input-group {
            margin: 15px 0;
        }
        .input-group label {
            display: block;
            margin-bottom: 5px;
            color: #ccc;
        }
        .input-group input {
            width: 100%;
            padding: 10px;
            background: #2a2a2a;
            border: 1px solid #444;
            color: #fff;
            border-radius: 4px;
        }
        .logs {
            background: #000;
            border: 1px solid #444;
            border-radius: 4px;
            padding: 15px;
            max-height: 300px;
            overflow-y: auto;
            font-family: 'Courier New', monospace;
            font-size: 0.85em;
        }
        .log-entry {
            color: #66ff66;
            margin: 5px 0;
            word-break: break-all;
        }
        .ransom-note {
            background: #1a1a1a;
            border: 2px solid #ff4444;
            padding: 20px;
            margin: 20px 0;
            border-radius: 4px;
            font-family: 'Courier New', monospace;
            white-space: pre-wrap;
            word-wrap: break-word;
            max-height: 400px;
            overflow-y: auto;
            color: #ff6666;
            font-size: 0.9em;
        }
        .sidebar {
            display: flex;
            flex-direction: column;
            gap: 20px;
        }
        .status {
            padding: 15px;
            border-radius: 4px;
            text-align: center;
            font-weight: bold;
        }
        .status.initial { background: #2a2a4a; color: #88ccff; }
        .status.encrypted { background: #4a2a2a; color: #ff6666; }
        .status.decrypted { background: #2a4a2a; color: #66ff66; }
        @media (max-width: 768px) {
            .grid { grid-template-columns: 1fr; }
        }
    </style>
</head>
<body>
    <div class="container">
        <header>
            <h1>🔐 Ransomware Educational Simulator</h1>
            <p>Learn how ransomware works through simulation (Non-destructive)</p>
        </header>
        
        <div class="warning">
            <strong>⚠️ IMPORTANT:</strong> This is an educational simulation. No real encryption or file modification occurs.
        </div>
        
        <div class="grid">
            <div class="card">
                <h2>Simulation Control Panel</h2>
                
                <div class="file-upload" onclick="document.getElementById('fileInput').click()">
                    <p>📤 Click to upload or drag & drop</p>
                    <p style="font-size: 0.9em; color: #999;">Text or image files</p>
                    <input type="file" id="fileInput" accept=".txt,.md,.html,.csv,.jpg,.png" onchange="handleFileUpload(event)">
                </div>
                
                <div id="fileInfo" style="display: none;">
                    <div class="file-info">
                        <p><strong id="fileName"></strong></p>
                        <p style="color: #999; font-size: 0.9em;">Size: <span id="fileSize"></span> bytes</p>
                    </div>
                    <button class="button" onclick="simulateEncryption()">🔒 Simulate Encryption</button>
                </div>
                
                <div id="encryptionInfo" style="display: none;">
                    <div class="encryption-details">
                        <p><strong>✓ Encryption Simulated</strong></p>
                        <p>Algorithm: <strong>RSA-2048 (Simulated)</strong></p>
                        <p>Key: <code id="encryptionKey"></code></p>
                        <p>Timestamp: <span id="encryptionTime"></span></p>
                    </div>
                    
                    <button class="button warning" onclick="showRansomNote()">📄 Show Ransom Note</button>
                    
                    <div class="input-group">
                        <label>Decryption Key (10+ chars):</label>
                        <input type="password" id="decryptionKey" placeholder="Enter decryption key">
                    </div>
                    
                    <button class="button success" onclick="simulateDecryption()">🔓 Decrypt File</button>
                    <button class="button" onclick="reset()">Reset</button>
                </div>
                
                <div id="decryptionInfo" style="display: none;">
                    <div class="file-info" style="border-left-color: #66ff66;">
                        <p><strong>✅ File Successfully Decrypted</strong></p>
                        <p style="color: #99ff99; font-size: 0.9em;">Your file has been recovered</p>
                    </div>
                    <button class="button" onclick="reset()">Start Over</button>
                </div>
                
                <div id="ransomNoteContainer" style="display: none;">
                    <div class="ransom-note" id="ransomNote"></div>
                </div>
            </div>
            
            <div class="sidebar">
                <div class="card">
                    <h2>Status</h2>
                    <div id="status" class="status initial">READY</div>
                </div>
                
                <div class="card">
                    <h2>Activity Log</h2>
                    <div class="logs" id="logs">
                        <div class="log-entry">Waiting for user action...</div>
                    </div>
                </div>
                
                <div class="card">
                    <h2>ℹ️ Info</h2>
                    <ul style="list-style: none; font-size: 0.9em;">
                        <li>✓ No files encrypted</li>
                        <li>✓ Educational only</li>
                        <li>✓ Safe to use</li>
                        <li>✓ Learn concepts</li>
                    </ul>
                </div>
            </div>
        </div>
    </div>
    
    <script>
        let currentFile = null;
        let currentEncryptionKey = null;
        
        function handleFileUpload(event) {
            const file = event.target.files[0];
            if (!file) return;
            
            currentFile = { name: file.name, size: file.size };
            document.getElementById('fileName').textContent = file.name;
            document.getElementById('fileSize').textContent = file.size;
            document.getElementById('fileInfo').style.display = 'block';
            
            addLog(`File uploaded: ${file.name} (${file.size} bytes)`);
            updateStatus('READY TO ENCRYPT', 'initial');
        }
        
        function simulateEncryption() {
            if (!currentFile) return;
            
            currentEncryptionKey = Array.from(crypto.getRandomValues(new Uint8Array(32)))
                .map(b => b.toString(16).padStart(2, '0')).join('');
            
            const timestamp = new Date().toLocaleString();
            
            document.getElementById('encryptionKey').textContent = currentEncryptionKey;
            document.getElementById('encryptionTime').textContent = timestamp;
            
            document.getElementById('fileInfo').style.display = 'none';
            document.getElementById('encryptionInfo').style.display = 'block';
            
            addLog(`Encryption started: ${currentFile.name}`);
            addLog(`Key generated: ${currentEncryptionKey.substring(0, 32)}...`);
            updateStatus('ENCRYPTED', 'encrypted');
        }
        
        function showRansomNote() {
            const note = `╔════════════════════════════════════════════════════════════════╗
║                    RANSOMWARE SIMULATOR                        ║
║                 EDUCATIONAL DEMONSTRATION ONLY                 ║
╚════════════════════════════════════════════════════════════════╝

[!] YOUR FILES HAVE BEEN ENCRYPTED [!]

--- WHAT HAPPENED ---
Your files were encrypted using RSA-2048 encryption algorithm.

--- TIMELINE ---
Your decryption deadline: 48 hours from now
After deadline: Fee will DOUBLE

--- PAYMENT ---
Amount: 0.5 BTC (~$21,000)
Bitcoin Wallet: 1A2B3C4D5E6F (DEMO)
Contact: attacker@demo.onion

[WARNING]
This is an EDUCATIONAL SIMULATION.
No actual encryption has occurred.`;
            
            document.getElementById('ransomNote').textContent = note;
            document.getElementById('ransomNoteContainer').style.display = 'block';
            addLog('Ransom note displayed');
        }
        
        function simulateDecryption() {
            const key = document.getElementById('decryptionKey').value;
            
            if (!key) {
                alert('Please enter a decryption key');
                return;
            }
            
            if (key.length < 10) {
                alert('Key must be at least 10 characters');
                return;
            }
            
            addLog('Decryption key validated');
            addLog(`File decrypted: ${currentFile.name}`);
            
            document.getElementById('encryptionInfo').style.display = 'none';
            document.getElementById('ransomNoteContainer').style.display = 'none';
            document.getElementById('decryptionInfo').style.display = 'block';
            
            updateStatus('DECRYPTED', 'decrypted');
        }
        
        function reset() {
            currentFile = null;
            currentEncryptionKey = null;
            document.getElementById('decryptionKey').value = '';
            document.getElementById('fileInput').value = '';
            document.getElementById('fileInfo').style.display = 'none';
            document.getElementById('encryptionInfo').style.display = 'none';
            document.getElementById('decryptionInfo').style.display = 'none';
            document.getElementById('ransomNoteContainer').style.display = 'none';
            
            addLog('Simulation reset');
            updateStatus('READY', 'initial');
        }
        
        function addLog(message) {
            const timestamp = new Date().toLocaleTimeString();
            const logDiv = document.getElementById('logs');
            const entry = document.createElement('div');
            entry.className = 'log-entry';
            entry.textContent = `[${timestamp}] ${message}`;
            logDiv.appendChild(entry);
            logDiv.scrollTop = logDiv.scrollHeight;
        }
        
        function updateStatus(text, status) {
            const statusDiv = document.getElementById('status');
            statusDiv.textContent = text;
            statusDiv.className = `status ${status}`;
        }
    </script>
</body>
</html>
        """

if __name__ == '__main__':
    handler = RansomwareHandler
    with socketserver.TCPServer(("", PORT), handler) as httpd:
        print(f"""
╔════════════════════════════════════════════════════════════════╗
║         Ransomware Educational Simulator - Web Server          ║
╚════════════════════════════════════════════════════════════════╝

🌐 Server running at: http://localhost:{PORT}
📚 Educational Purpose: Learning ransomware concepts
⚠️  No real encryption or file modification occurs

Press Ctrl+C to stop the server
        """)
        httpd.serve_forever()
