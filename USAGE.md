# Usage Guide - Ransomware Educational Simulator

Complete guide for using the simulator in different scenarios.

---

## 📖 Table of Contents

1. Web Interface Usage
2. Command-Line Usage
3. Learning Scenarios
4. Real-World Examples
5. Troubleshooting

---

## 🌐 Web Interface Usage

### Starting the Server

```bash
chmod +x ransomware_web_server.py
python3 ransomware_web_server.py
```

**Expected output:**
```
╔════════════════════════════════════════════════════════════════╗
║         Ransomware Educational Simulator - Web Server          ║
╚════════════════════════════════════════════════════════════════╝

🌐 Server running at: http://localhost:8888
📚 Educational Purpose: Learning ransomware concepts
⚠️  No real encryption or file modification occurs

Press Ctrl+C to stop the server
```

### Using the Web Interface

**Step 1: Upload a File**
- Click on the upload area
- Select a text file
- Or drag & drop

**Step 2: Simulate Encryption**
- Click "🔒 Simulate Encryption" button
- See the encryption algorithm used
- View the generated key
- Note the timestamp

**Step 3: View Results**
- See encryption details
- Check the algorithm (RSA-2048 simulated)
- Review the encryption key
- Understand the timeline

**Step 4: Show Ransom Note**
- Click "📄 Show Ransom Note"
- See how attackers pressure victims
- Note the payment demand
- Understand the tactics

**Step 5: Attempt Decryption**
- Enter a decryption key (10+ characters)
- Click "🔓 Decrypt File"
- Observe success/failure
- Learn recovery process

**Step 6: View Activity Log**
- Check all actions taken
- Review timestamps
- See encryption details
- Understand the timeline

---

## 💻 Command-Line Usage

### Making Scripts Executable

```bash
chmod +x ransomware_simulator.sh
chmod +x ransomware_web_server.py
```

### Core Commands

#### 1. Show Help
```bash
./ransomware_simulator.sh
```

Output shows all available commands.

#### 2. Display Ransom Note
```bash
./ransomware_simulator.sh ransom_note
```

Shows a realistic ransom note used by attackers.

#### 3. Simulate Encryption
```bash
# Syntax: ransomware_simulator.sh encrypt <input> <output> <type>
./ransomware_simulator.sh encrypt test.txt output text
```

Creates:
- Encrypted file copy: `test.txt.encrypted`
- JSON result file: `/tmp/ransomware_demo/encryption_result.json`
- Log entry

#### 4. View Encryption Details
```bash
cat /tmp/ransomware_demo/encryption_result.json | python3 -m json.tool
```

Output example:
```json
{
    "status": "encrypted",
    "original_file": "test.txt",
    "file_type": "text",
    "file_size": "1024 bytes",
    "encryption_algorithm": "RSA-2048 (Simulated)",
    "encryption_key": "a1b2c3d4e5f6...",
    "timestamp": "2024-11-25 15:30:00",
    "message": "Your files have been encrypted with RSA-2048",
    "ransom_amount": "0.5 BTC (~$21,000)",
    "time_limit": "48 hours"
}
```

#### 5. View Activity Logs
```bash
./ransomware_simulator.sh logs
```

Shows all actions taken:
```
[2024-11-25 15:30:00] Encrypted: test.txt -> test.txt.encrypted
[2024-11-25 15:30:00] Encryption Key: a1b2c3d4e5f6...
[2024-11-25 15:31:00] Decrypted: test.txt.encrypted -> test.txt
```

#### 6. Simulate Decryption
```bash
# Syntax: ransomware_simulator.sh decrypt <file> <key>
./ransomware_simulator.sh decrypt test.txt.encrypted mykey123456
```

Output:
```json
{
    "status": "decrypted",
    "encrypted_file": "test.txt.encrypted",
    "decrypted_file": "test.txt",
    "timestamp": "2024-11-25 15:31:00",
    "message": "File successfully decrypted"
}
```

#### 7. Cleanup
```bash
./ransomware_simulator.sh cleanup
```

Removes all temporary files and logs.

---

## 🎓 Learning Scenarios

### Scenario 1: Single File Encryption

```bash
# 1. Create test file
echo "Important document" > important.txt

# 2. Simulate encryption
./ransomware_simulator.sh encrypt important.txt output text

# 3. View encryption details
cat /tmp/ransomware_demo/encryption_result.json | python3 -m json.tool

# 4. Check logs
./ransomware_simulator.sh logs

# 5. Questions to answer:
# - What algorithm is used?
# - How long is the key?
# - When was it encrypted?
# - Why is this encryption secure?

# 6. Cleanup
./ransomware_simulator.sh cleanup
```

### Scenario 2: Multiple Files

```bash
# Create multiple files
mkdir -p test_files
echo "Financial data" > test_files/finance.txt
echo "Employee info" > test_files/employees.txt
echo "Customer data" > test_files/customers.txt

# Encrypt all files
for file in test_files/*; do
    ./ransomware_simulator.sh encrypt "$file" output text
done

# View logs
./ransomware_simulator.sh logs

# Questions:
# - How many files were encrypted?
# - What's the pattern?
# - How long would recovery take?
# - What's the impact?

# Cleanup
./ransomware_simulator.sh cleanup
```

### Scenario 3: Recovery Process

```bash
# 1. Create and encrypt a file
echo "Secret data" > secret.txt
./ransomware_simulator.sh encrypt secret.txt output text

# 2. View logs
./ransomware_simulator.sh logs

# 3. Extract the key from logs
KEY=$(grep "Encryption Key:" /tmp/ransomware_demo/ransomware.log | head -1 | awk '{print $NF}')

# 4. Attempt decryption with correct key
./ransomware_simulator.sh decrypt secret.txt.encrypted "$KEY"

# 5. Questions:
# - How long did recovery take?
# - What if key was wrong?
# - How to prevent this?
# - What's the business impact?
```

### Scenario 4: Ransom Analysis

```bash
# 1. Display ransom note
./ransomware_simulator.sh ransom_note

# 2. Analyze tactics:
# - Time pressure (48 hours)
# - Price escalation threat
# - Payment method (Bitcoin)
# - Communication (email/onion)

# 3. Questions:
# - Why 48 hours specifically?
# - Why Bitcoin?
# - Why threatening fee increase?
# - How do victims respond?
# - Should they pay?
```

---

## 💡 Real-World Case Studies

### WannaCry (2017)

```bash
# Simulate WannaCry's impact

# Create company files
mkdir -p company/{finance,hr,it,operations}
echo "Q3 Budget" > company/finance/budget.txt
echo "Employee List" > company/hr/employees.txt
echo "Network Diagram" > company/it/network.txt
echo "Operations Plan" > company/operations/plan.txt

# Encrypt all files (like WannaCry did)
for file in $(find company -type f); do
    ./ransomware_simulator.sh encrypt "$file" output text
done

# Check logs
./ransomware_simulator.sh logs

# Questions:
# - How many files were encrypted?
# - What data was compromised?
# - How long to recover?
# - What's the cost?
# - How to prevent?
```

### Ryuk Attack

```bash
# Simulate staged Ryuk attack

# Phase 1: Initial infection (mock files)
echo "User data" > user_accounts.txt
echo "Admin creds" > admin_access.txt

# Phase 2: Lateral movement (copy to different dirs)
mkdir -p network_share
cp user_accounts.txt network_share/
cp admin_access.txt network_share/

# Phase 3: Encryption
for file in $(find . -name "*.txt" -not -path "./test*"); do
    ./ransomware_simulator.sh encrypt "$file" output text
done

# Phase 4: Ransom demand
./ransomware_simulator.sh ransom_note

# Questions:
# - How was access obtained?
# - Why multiple files?
# - Why higher ransom for enterprises?
# - What's the recovery strategy?
```

---

## 📊 Data Analysis

### Extract Encryption Keys

```bash
# Get all encryption keys from logs
cat /tmp/ransomware_demo/encryption_result.json | grep -o '"encryption_key":"[^"]*"'
```

### Parse JSON Results

```bash
# Pretty print JSON
cat /tmp/ransomware_demo/encryption_result.json | python3 -m json.tool

# Extract specific fields
cat /tmp/ransomware_demo/encryption_result.json | python3 -c "
import json, sys
data = json.load(sys.stdin)
print('Algorithm:', data['encryption_algorithm'])
print('Key Length:', len(data['encryption_key']), 'characters')
print('Timestamp:', data['timestamp'])
"
```

### Create Report

```bash
# Generate analysis report
echo "=== Ransomware Analysis Report ===" > report.txt
echo "Date: $(date)" >> report.txt
echo "Files Encrypted: $(grep -c 'Encrypted:' /tmp/ransomware_demo/ransomware.log)" >> report.txt
echo "Logs:" >> report.txt
cat /tmp/ransomware_demo/ransomware.log >> report.txt

echo "Report saved to report.txt"
```

---

## 🔍 Investigation Examples

### Timeline Analysis

```bash
# View encryption timeline
echo "=== ENCRYPTION TIMELINE ==="
./ransomware_simulator.sh logs | grep "Encrypted:" | awk '{print $1, $2, $4}'

# Calculate duration
# Can answer: How long did encryption take?
```

### File Analysis

```bash
# Analyze encrypted files
ls -la /tmp/ransomware_demo/

# Check file sizes
du -h /tmp/ransomware_demo/*

# Count files
find /tmp/ransomware_demo -type f | wc -l
```

### Log Analysis

```bash
# Find all encryption keys
grep "Encryption Key:" /tmp/ransomware_demo/ransomware.log

# Count entries
wc -l /tmp/ransomware_demo/ransomware.log

# Find errors
grep "error" /tmp/ransomware_demo/ransomware.log
```

---

## 🛡️ Defense Exercise

### Prevention Planning

```bash
# Questions to answer:
# 1. What backups would prevent this?
# 2. What access controls needed?
# 3. What network segmentation?
# 4. What monitoring systems?
# 5. What incident response plan?

# Document your answers:
cat > defense_plan.txt << EOF
1. BACKUP STRATEGY:
   - Type: Offline, encrypted
   - Frequency: Daily
   - Test: Weekly
   - Location: Air-gapped

2. ACCESS CONTROL:
   - MFA on all accounts
   - Least privilege principle
   - Admin restrictions
   - Audit logging

3. DETECTION:
   - File change monitoring
   - Behavior analysis
   - Network monitoring
   - Log correlation

4. RESPONSE:
   - Incident procedures
   - Communication plan
   - Recovery steps
   - Investigation methods

EOF
```

---

## 🐛 Common Issues & Solutions

### Issue: "Permission denied"
```bash
chmod +x ransomware_simulator.sh
chmod +x ransomware_web_server.py
./ransomware_simulator.sh ransom_note
```

### Issue: "File not found"
```bash
# Use absolute path
./ransomware_simulator.sh encrypt ~/myfile.txt output text
# or
/home/user/ransomware_simulator.sh encrypt /home/user/myfile.txt output text
```

### Issue: "No logs"
```bash
# Run a command first
./ransomware_simulator.sh encrypt test.txt output text

# Then view logs
./ransomware_simulator.sh logs
```

### Issue: "Python error"
```bash
# Ensure Python 3 is installed
python3 --version

# If not installed:
sudo apt-get install python3
```

### Issue: "Port 8888 in use"
```bash
# Find what's using it
lsof -i :8888

# Kill it
kill -9 <PID>

# Or edit ransomware_web_server.py and change PORT = 8888
```

---

## 📝 Practice Exercises

### Exercise 1: Basic Operation
- [ ] Upload a file to web interface
- [ ] Simulate encryption
- [ ] View encryption details
- [ ] Display ransom note
- [ ] Try decryption

### Exercise 2: Command-Line
- [ ] Show ransom note via CLI
- [ ] Encrypt file via CLI
- [ ] View JSON output
- [ ] Check logs
- [ ] Decrypt file

### Exercise 3: Analysis
- [ ] Encrypt multiple files
- [ ] Extract encryption keys
- [ ] Create timeline
- [ ] Calculate statistics
- [ ] Generate report

### Exercise 4: Scenario
- [ ] Create company file structure
- [ ] Simulate mass encryption
- [ ] Analyze logs
- [ ] Design recovery plan
- [ ] Document findings

---

## 📚 Further Learning

- **EXERCISES.md** - Full learning exercises
- **README.md** - Main guide
- Study real-world cases
- Research ransomware families
- Learn about defenses
- Plan incident response

---

Ready to start? Run:

```bash
python3 ransomware_web_server.py
```

Then visit: `http://localhost:8888`
