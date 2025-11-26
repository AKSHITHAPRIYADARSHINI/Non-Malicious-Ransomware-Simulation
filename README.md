# 🔐 Ransomware Educational Simulator

**A safe, non-destructive educational tool to understand how ransomware works.**

## ⚠️ IMPORTANT DISCLAIMER

- This is 100% **EDUCATIONAL SIMULATION**
- **NO real files are encrypted**
- **NO data is modified**
- **COMPLETELY SAFE** to use
- For learning purposes only

---

## 🚀 QUICKEST START (2 Minutes)

### Step 1: Open Terminal
```bash
# Navigate to the folder with these files
cd /path/to/ransomware-simulator
```

### Step 2: Make Scripts Executable
```bash
chmod +x ransomware_simulator.sh
chmod +x ransomware_web_server.py
```

### Step 3: Start Web Server
```bash
python3 ransomware_web_server.py
```

### Step 4: Open Browser
Go to: **http://localhost:8888**

### Step 5: Start Learning
- Upload a text file
- Click "Simulate Encryption"
- View encryption details
- Try decryption
- Learn how ransomware works

---

## 📦 What's Included

| File | Purpose | Type |
|------|---------|------|
| `ransomware_web_server.py` | Beautiful web interface | Python executable |
| `ransomware_simulator.sh` | Command-line simulator | Bash script |
| `README.md` | This file | Documentation |
| `USAGE.md` | Detailed usage guide | Documentation |
| `EXERCISES.md` | Learning exercises | Documentation |

---

## 💻 Two Ways to Use

### Option 1: Web Interface (Easiest)

```bash
python3 ransomware_web_server.py
```

Then visit: `http://localhost:8888`

**Features:**
- Upload files visually
- See encryption in action
- Download ransom notes
- Test decryption
- Activity logs
- Real-time feedback

### Option 2: Command-Line

```bash
# Show help
./ransomware_simulator.sh

# Display ransom note
./ransomware_simulator.sh ransom_note

# Simulate encryption
./ransomware_simulator.sh encrypt test.txt output text

# View encryption details
cat /tmp/ransomware_demo/encryption_result.json | python3 -m json.tool

# View logs
./ransomware_simulator.sh logs

# Simulate decryption
./ransomware_simulator.sh decrypt test.txt.encrypted mykey123

# Cleanup
./ransomware_simulator.sh cleanup
```

---

## 📚 Learning Path

### Beginner (30 minutes)
1. Read this README
2. Run web server
3. Upload a test file
4. Simulate encryption
5. View ransom note
6. Try decryption

### Intermediate (2-3 hours)
1. Complete all exercises (see EXERCISES.md)
2. Study the encryption process
3. Analyze activity logs
4. Answer discussion questions

### Advanced (Full course)
1. Review all documentation
2. Create custom scenarios
3. Simulate multiple files
4. Design defense strategies
5. Study real-world cases

---

## ✅ System Requirements

**Minimum:**
- Linux/Kali Linux
- Python 3.6+
- Bash 4.0+
- Web browser
- 100 MB disk space

**Check Your System:**
```bash
python3 --version
bash --version
df -h
```

---

## 🎓 What You'll Learn

✓ How ransomware encryption works
✓ Attack flow and timelines
✓ Ransom note psychology
✓ File recovery and decryption
✓ Real-world ransomware examples
✓ Defense and prevention methods
✓ Incident response procedures
✓ Business continuity planning

---

## 🛡️ Defense Concepts Included

### Prevention
- Backup strategies (3-2-1 rule)
- Access control and MFA
- Network segmentation
- Software updates

### Detection
- File change monitoring
- Behavior analysis
- EDR tools
- Log monitoring

### Response
- Incident procedures
- Communication
- Recovery steps
- Investigation methods

---

## 📝 Command Reference

### Web Server
```bash
# Start server on port 8888
python3 ransomware_web_server.py

# Change port (edit script, find PORT = 8888)
```

### Bash Simulator
```bash
# Show ransom note
./ransomware_simulator.sh ransom_note

# Encrypt file
./ransomware_simulator.sh encrypt <file> <output> <type>

# Decrypt file
./ransomware_simulator.sh decrypt <encrypted_file> <key>

# View logs
./ransomware_simulator.sh logs

# Cleanup
./ransomware_simulator.sh cleanup
```

---

## 🔍 Example Workflow

```bash
# 1. Create test file
echo "Sensitive data" > test.txt

# 2. Make scripts executable
chmod +x ransomware_simulator.sh

# 3. Simulate encryption
./ransomware_simulator.sh encrypt test.txt output text

# 4. Check encryption details
cat /tmp/ransomware_demo/encryption_result.json | python3 -m json.tool

# 5. View ransom note
./ransomware_simulator.sh ransom_note

# 6. Check logs
./ransomware_simulator.sh logs

# 7. Simulate decryption
./ransomware_simulator.sh decrypt test.txt.encrypted test_key_123

# 8. Cleanup
./ransomware_simulator.sh cleanup
```

---

## 🐛 Troubleshooting

### "Permission denied"
```bash
chmod +x ransomware_simulator.sh
chmod +x ransomware_web_server.py
```

### "Python not found"
```bash
# Install Python 3
sudo apt-get install python3

# Verify
python3 --version
```

### "Port 8888 already in use"
```bash
# Check what's using it
lsof -i :8888

# Or edit the script and change PORT = 8888 to another number
```

### "No logs yet"
This is normal. Run some commands first to generate logs.

---

## 📖 Additional Files

- **USAGE.md** - Detailed usage and scenarios
- **EXERCISES.md** - Learning exercises and case studies
- Both files included in the package

---

## ⚖️ Legal & Ethical Use

✅ **DO:**
- Use in educational settings
- Learn defensive concepts
- Study real-world attacks
- Share knowledge responsibly

❌ **DON'T:**
- Create actual ransomware
- Use for unauthorized testing
- Modify for harmful purposes
- Ignore ethical guidelines

---

## 🌟 Key Features

**Web Interface:**
- Beautiful dark theme
- File upload support
- Real-time simulation
- Activity logging
- Ransom note display
- Responsive design

**Bash Simulator:**
- Command-line automation
- Batch processing
- JSON output
- Full customization
- Integration friendly

**Documentation:**
- Complete guides
- Learning exercises
- Case studies
- Discussion questions
- Resources

---

## 📞 Getting Help

1. Read **USAGE.md** for detailed information
2. Check **EXERCISES.md** for learning scenarios
3. Review error messages
4. Try the troubleshooting section above

---

## 🎯 Next Steps

1. Extract all files to a folder
2. Run: `python3 ransomware_web_server.py`
3. Visit: `http://localhost:8888`
4. Start learning!

---

## 📊 Real-World Ransomware

This simulator helps you understand actual threats:

**WannaCry (2017)**
- 200,000+ infections
- 150+ countries
- $4+ billion impact

**Ryuk (2018-2022)**
- $1-15 million ransoms
- Targeted enterprises
- Advanced techniques

**Conti (2020-2022)**
- Double encryption
- Data exfiltration
- $20+ million ransoms

---

## ✨ Learning Outcomes

After using this simulator, you'll understand:

- Encryption and key management
- Attack timelines and tactics
- Ransom demand mechanics
- File recovery processes
- Defense strategies
- Incident response
- Business continuity
- Ethical considerations

---

## 🚀 Ready to Start?

```bash
# 1. Make executable
chmod +x ransomware_web_server.py

# 2. Start server
python3 ransomware_web_server.py

# 3. Open browser
# http://localhost:8888

# That's it! Begin learning!
```

---

**Version:** 1.0  
**Purpose:** Educational Learning  
**Status:** Ready to Use

🔐 **Ransomware Educational Simulator** 🔐

---

*This tool is designed to teach cybersecurity concepts safely and responsibly. Use it ethically and legally.*
