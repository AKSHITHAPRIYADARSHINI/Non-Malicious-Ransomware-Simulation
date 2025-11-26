# Learning Exercises - Ransomware Educational Simulator

Complete hands-on exercises for comprehensive learning.

---

## 🎓 Exercise List

- Exercise 1: Understanding Encryption
- Exercise 2: Attack Flow Analysis
- Exercise 3: Recovery Process
- Exercise 4: Scale & Impact
- Case Study 1: WannaCry
- Case Study 2: Ryuk
- Case Study 3: Conti
- Final Project: Defense Planning

---

## Exercise 1: Understanding Encryption (30 minutes)

### Objective
Learn how file encryption works in ransomware.

### Steps

**Step 1: Create test file**
```bash
echo "Confidential Document
Date: $(date)
Content: Test data for encryption simulation" > confidential.txt
```

**Step 2: Encrypt file**
```bash
chmod +x ransomware_simulator.sh
./ransomware_simulator.sh encrypt confidential.txt output text
```

**Step 3: View encryption details**
```bash
cat /tmp/ransomware_demo/encryption_result.json | python3 -m json.tool
```

**Step 4: Analyze results**

Look at the JSON output and answer:

1. **Algorithm Question:**
   - What encryption algorithm is used?
   - Why is RSA-2048 secure?
   - How many possible keys are there?
   - How long would it take to crack?

2. **Key Question:**
   - How long is the encryption key?
   - Is it random?
   - Can it be guessed?
   - How is it stored by attackers?

3. **Timeline Question:**
   - When was encryption performed?
   - How long did it take?
   - Was it instant?
   - Why instant encryption?

**Step 5: Discussion**

Discuss your answers:
- What makes this encryption unbreakable?
- How do legitimate encryption and ransomware differ?
- What role does key management play?
- Why can't victims just guess the key?

---

## Exercise 2: Attack Flow Analysis (45 minutes)

### Objective
Understand how ransomware spreads and encrypts files.

### Steps

**Step 1: Create company structure**
```bash
mkdir -p company/{finance,hr,it,operations,legal}

echo "Q3 Financial Report
Total Revenue: $5.2M
Expenses: $3.1M" > company/finance/q3_report.txt

echo "Employee Database
John Doe, Position: Manager, Salary: $85,000
Jane Smith, Position: Developer, Salary: $95,000" > company/hr/employees.txt

echo "Network Diagram
Main Server: 192.168.1.1
Database: 192.168.1.50
Workstations: 192.168.1.100-150" > company/it/network.txt

echo "Operational Procedures
Daily standup at 9 AM
Weekly review meetings" > company/operations/procedures.txt

echo "Legal Contracts
Contract with Vendor A: $50,000/year" > company/legal/contracts.txt
```

**Step 2: Simulate ransomware attack**
```bash
# Log the attack start
echo "[ATTACK START] $(date)" > attack_log.txt

# Encrypt all files
for file in $(find company -type f); do
    echo "Encrypting: $file"
    ./ransomware_simulator.sh encrypt "$file" output text
    echo "Encrypted: $file" >> attack_log.txt
done

# View logs
./ransomware_simulator.sh logs >> attack_log.txt
```

**Step 3: Analyze the attack**

Answer these questions:

1. **Scope:**
   - How many files were encrypted?
   - What types of data were compromised?
   - Which departments were affected?
   - What's the total data loss?

2. **Timeline:**
   - When did attack start?
   - How long did encryption take?
   - Was there a warning sign?
   - How to detect sooner?

3. **Impact:**
   - What business functions are disrupted?
   - Which data is critical?
   - Who needs to be notified?
   - What's the business cost?

4. **Response:**
   - What should be done first?
   - Should backups be checked?
   - Should ransom be paid?
   - Who should respond?

**Step 4: Create incident report**
```bash
cat > incident_report.txt << EOF
RANSOMWARE INCIDENT REPORT
==========================

Date/Time: $(date)
Files Encrypted: $(find company -type f | wc -l)
Data Affected: All departments
Severity: CRITICAL

Actions Taken:
- Isolated affected systems
- Activated incident response plan
- Notified stakeholders
- Checked backup status
- Preserved evidence

Recommendations:
- Restore from clean backups
- Implement additional monitoring
- Audit access logs
- Improve security awareness
- Update incident response plan

EOF
```

---

## Exercise 3: Recovery Process (1 hour)

### Objective
Understand how organizations recover from ransomware.

### Steps

**Step 1: Assess damage**
```bash
echo "DAMAGE ASSESSMENT"
echo "================="
echo "Encrypted files: $(find company -type f | wc -l)"
echo "Total data size: $(du -sh company | awk '{print $1}')"
echo "Backup status: CHECK"
echo "Recovery tools: IDENTIFY"
```

**Step 2: Create recovery plan**
```bash
cat > recovery_plan.txt << EOF
RECOVERY PLAN
=============

Phase 1: Containment (1-2 hours)
- Isolate infected systems
- Disconnect from network
- Preserve logs and evidence
- Notify security team

Phase 2: Assessment (2-4 hours)
- Determine scope
- Identify data loss
- Check backup integrity
- Estimate recovery time

Phase 3: Recovery (4-48 hours)
- Restore from backups
- Rebuild systems
- Verify file integrity
- Test functionality

Phase 4: Hardening (1-2 weeks)
- Security audit
- Implement controls
- Update policies
- Train staff

EOF
```

**Step 3: Simulate decryption**
```bash
# Get encryption key from logs
KEY=$(grep "Encryption Key:" /tmp/ransomware_demo/ransomware.log | head -1 | awk '{print $NF}')

# Simulate decryption
./ransomware_simulator.sh decrypt company/finance/q3_report.txt.encrypted "$KEY"

# View results
./ransomware_simulator.sh logs | tail -5
```

**Step 4: Calculate recovery metrics**

Answer these:

1. **Recovery Time Objective (RTO)**
   - How fast to get back online?
   - What's acceptable?
   - What can't wait?
   - What's critical?

2. **Recovery Point Objective (RPO)**
   - How much data loss is acceptable?
   - How often to backup?
   - Where to store backups?
   - How to test backups?

3. **Costs**
   - Ransom cost: $21,000 (0.5 BTC)
   - Downtime cost per hour: ?
   - Recovery cost: ?
   - Total business impact: ?

---

## Exercise 4: Scale & Impact Analysis (1.5 hours)

### Objective
Understand impact of large-scale ransomware attacks.

### Steps

**Step 1: Create large dataset**
```bash
# Create 100 test files
mkdir -p large_test
for i in {1..100}; do
    echo "Test file $i - Important business data" > large_test/file_$i.txt
done

echo "Created 100 test files"
```

**Step 2: Simulate mass encryption**
```bash
echo "Starting mass encryption..."
START_TIME=$(date +%s)

for file in large_test/*; do
    ./ransomware_simulator.sh encrypt "$file" output text 2>/dev/null
done

END_TIME=$(date +%s)
DURATION=$((END_TIME - START_TIME))

echo "Encryption took $DURATION seconds"
```

**Step 3: Analyze impact**

Calculate:

1. **Scale**
   - Total files: 100
   - Encryption time: ? seconds
   - Files per second: ?
   - Time for 1,000 files: ?
   - Time for 1,000,000 files: ?

2. **Business Impact**
   - Systems down: All
   - Productivity loss: 100%
   - Cost per hour: ? USD
   - Cost per day: ? USD
   - Cost per week: ? USD

3. **Recovery Estimate**
   - Files to restore: 100
   - Restore speed: ? files/min
   - Total restore time: ? hours
   - Backup verification: ? hours
   - Total recovery: ? hours

**Step 4: Create impact report**
```bash
cat > impact_report.txt << EOF
RANSOMWARE IMPACT ANALYSIS
===========================

Files Affected: 100
Encryption Duration: ? seconds
Business Impact: SEVERE

Financial Impact:
- Downtime cost: ? USD
- Recovery cost: ? USD
- Ransom demand: $21,000
- Total impact: ? USD

Operational Impact:
- Systems offline: Complete
- Services disrupted: All
- Customers affected: Yes
- Revenue lost: ? USD

Recommendations:
- Implement offline backups
- Improve backup testing
- Reduce RTO/RPO
- Enhance monitoring
- Strengthen defenses

EOF
```

---

## Case Study 1: WannaCry (2017)

### Background
- **Date:** May 2017
- **Impact:** 200,000+ computers in 150+ countries
- **Ransom:** $300-600 per victim
- **Total damage:** $4+ billion estimated
- **Lesson:** Importance of patching

### Simulation

**Create WannaCry simulation:**
```bash
# Create different systems
mkdir -p wannacry/{windows,linux,servers}

# Windows systems
for i in {1..30}; do
    echo "Windows system $i" > wannacry/windows/system_$i.txt
done

# Linux systems
for i in {1..20}; do
    echo "Linux system $i" > wannacry/linux/system_$i.txt
done

# Server systems
for i in {1..50}; do
    echo "Server system $i" > wannacry/servers/server_$i.txt
done

# Simulate worm spread (sequential encryption)
for file in $(find wannacry -type f); do
    echo "Encrypting: $file"
    ./ransomware_simulator.sh encrypt "$file" output text 2>/dev/null
done

# View damage
echo "WannaCry Simulation Results:"
echo "Files encrypted: $(find wannacry -name "*.encrypted" | wc -l)"
./ransomware_simulator.sh logs | wc -l
```

### Analysis Questions

1. **Technical:**
   - What vulnerability did WannaCry exploit?
   - How did it spread so fast?
   - Why were so many systems vulnerable?

2. **Business:**
   - What industries were most affected?
   - What was the global economic impact?
   - How many organizations were hit?

3. **Defense:**
   - What patch would have prevented it?
   - Why weren't systems patched?
   - What's the lesson?

4. **Response:**
   - How did organizations respond?
   - Was ransom paid?
   - What recovery methods worked?

---

## Case Study 2: Ryuk (2018-2022)

### Background
- **First seen:** August 2018
- **Target:** Large enterprises and hospitals
- **Ransom:** $1-15 million per incident
- **Technique:** Multi-stage attack
- **Lesson:** Advanced targeting and negotiation

### Simulation

**Simulate enterprise attack:**
```bash
# Create enterprise structure
mkdir -p enterprise/{finance,healthcare,manufacturing,utilities}

# Finance systems
echo "Banking Systems - Critical" > enterprise/finance/banking.txt
echo "Accounting Database" > enterprise/finance/accounting.txt
echo "Customer Records" > enterprise/finance/customers.txt

# Healthcare systems
echo "Patient Records - HIPAA" > enterprise/healthcare/patients.txt
echo "Hospital Network - Critical" > enterprise/healthcare/network.txt
echo "Prescription Database" > enterprise/healthcare/prescriptions.txt

# Manufacturing
echo "Production Schedule" > enterprise/manufacturing/schedule.txt
echo "CAD Files" > enterprise/manufacturing/designs.txt
echo "Supply Chain" > enterprise/manufacturing/supply.txt

# Utilities
echo "Power Grid Control" > enterprise/utilities/grid.txt
echo "Water Treatment" > enterprise/utilities/water.txt
echo "Backup Systems" > enterprise/utilities/backup.txt

# Simulate staged attack
echo "[Stage 1] Initial infection detected"
sleep 1

echo "[Stage 2] Lateral movement in progress"
# Copy files to simulate spread
cp enterprise/finance/*.txt enterprise/healthcare/ 2>/dev/null

echo "[Stage 3] Encryption beginning"
# Encrypt critical systems
for file in enterprise/healthcare/*; do
    ./ransomware_simulator.sh encrypt "$file" output text 2>/dev/null
done

echo "[Stage 4] Ransom demand issued"
./ransomware_simulator.sh ransom_note

echo "Ryuk Simulation Complete"
```

### Analysis Questions

1. **Attack Sophistication:**
   - What made Ryuk different?
   - Why target enterprises?
   - How was access obtained?
   - What was the reconnaissance?

2. **Negotiation:**
   - Why $1-15 million ransom?
   - How was price determined?
   - What payment methods used?
   - Why negotiate?

3. **Impact:**
   - Why was healthcare impacted so badly?
   - What critical systems were down?
   - What was recovery timeline?
   - Did organizations pay?

4. **Defense:**
   - What would have stopped it?
   - How to detect early?
   - What monitoring helps?
   - How to segment networks?

---

## Case Study 3: Conti (2020-2022)

### Background
- **First seen:** February 2020
- **Sophistication:** Double encryption, data exfiltration
- **Ransom:** $1-20+ million
- **Technique:** Steal + encrypt (extortion)
- **Lesson:** Data exposure threat

### Simulation

**Simulate double encryption attack:**
```bash
# Create organization files
mkdir -p conti_target/{secret,admin,financial,personal}

# Sensitive data
echo "Trade Secrets - Proprietary" > conti_target/secret/formula.txt
echo "Source Code Repository" > conti_target/secret/code.txt
echo "Patents and IP" > conti_target/secret/patents.txt

echo "Admin Credentials" > conti_target/admin/creds.txt
echo "Network Architecture" > conti_target/admin/network.txt
echo "Firewall Rules" > conti_target/admin/firewall.txt

echo "Financial Statements" > conti_target/financial/statements.txt
echo "Tax Returns" > conti_target/financial/taxes.txt
echo "Executive Bonuses" > conti_target/financial/bonuses.txt

echo "Employee Details" > conti_target/personal/employees.txt
echo "Customer Data" > conti_target/personal/customers.txt
echo "Medical Records" > conti_target/personal/medical.txt

echo "=== CONTI Attack Simulation ==="
echo ""

echo "[Phase 1] Data Exfiltration"
echo "Stealing sensitive data..."
mkdir -p conti_stolen
cp -r conti_target/* conti_stolen/ 2>/dev/null
echo "✓ Data exfiltrated to attacker servers"
echo ""

echo "[Phase 2] File Encryption"
echo "Encrypting files..."
for file in $(find conti_target -type f); do
    ./ransomware_simulator.sh encrypt "$file" output text 2>/dev/null
done
echo "✓ All files encrypted"
echo ""

echo "[Phase 3] Double Extortion Threat"
echo "Demanding ransom..."
./ransomware_simulator.sh ransom_note
echo ""
echo "✓ Threatening to release stolen data"
echo "✓ Setting deadline for payment"
echo ""
```

### Analysis Questions

1. **Double Extortion:**
   - What's double extortion?
   - Why steal data first?
   - Why threaten publication?
   - How does this increase pressure?

2. **Impact:**
   - What data was exposed?
   - Who was affected?
   - What are the consequences?
   - What's the liability?

3. **Business Damage:**
   - Operational loss: No systems
   - Data loss: Customer info exposed
   - Reputational damage: Lost trust
   - Legal liability: GDPR, CCPA fines
   - Total cost: Data breach costs

4. **Response:**
   - Should data breach be reported?
   - Who to notify?
   - How to handle media?
   - What legal requirements?

---

## Final Project: Defense Planning (2-3 hours)

### Objective
Design comprehensive defense strategy against ransomware.

### Task

Create a complete defense plan including:

**1. Prevention Strategy**
```bash
cat > prevention.txt << 'EOF'
PREVENTION STRATEGY
===================

Backup Policy:
- Type: [describe]
- Frequency: [describe]
- Storage: [describe]
- Testing: [describe]

Access Control:
- Authentication: [describe]
- Authorization: [describe]
- Privilege levels: [describe]

Network Security:
- Segmentation: [describe]
- Monitoring: [describe]
- Detection: [describe]

Software Management:
- Patching: [describe]
- Updates: [describe]
- Vulnerabilities: [describe]

User Training:
- Awareness: [describe]
- Phishing: [describe]
- Best practices: [describe]

EOF
```

**2. Detection Strategy**
```bash
cat > detection.txt << 'EOF'
DETECTION STRATEGY
==================

File Monitoring:
- Watch for: [describe]
- Alert on: [describe]
- Response: [describe]

Behavior Analysis:
- Suspicious activities: [describe]
- Indicators: [describe]
- Thresholds: [describe]

Log Analysis:
- Critical logs: [describe]
- Correlation: [describe]
- SIEM rules: [describe]

Threat Intelligence:
- IOCs to monitor: [describe]
- Threat feeds: [describe]
- Updates: [describe]

EOF
```

**3. Response Plan**
```bash
cat > response.txt << 'EOF'
INCIDENT RESPONSE PLAN
======================

Phase 1: Detection
- Alert triggered
- Confirmation
- Incident declared
- Team assembled

Phase 2: Containment (First 4 hours)
- Isolate affected systems
- Disconnect network
- Preserve evidence
- Notify leadership

Phase 3: Investigation (4-24 hours)
- Analyze malware
- Identify entry point
- Timeline creation
- Scope assessment

Phase 4: Recovery (1-7 days)
- Restore backups
- Rebuild systems
- Test functionality
- Verify integrity

Phase 5: Hardening (1-4 weeks)
- Patch vulnerabilities
- Update controls
- Improve monitoring
- Staff training

Phase 6: Lessons Learned (ongoing)
- Root cause analysis
- Process improvements
- Documentation
- Training updates

EOF
```

**4. Business Continuity Plan**
```bash
cat > business_continuity.txt << 'EOF'
BUSINESS CONTINUITY PLAN
========================

Recovery Time Objectives (RTO):
- Critical systems: [time]
- Important systems: [time]
- Standard systems: [time]

Recovery Point Objectives (RPO):
- Database: [time]
- Files: [time]
- Configurations: [time]

Backup Strategy:
- Backup frequency: [frequency]
- Retention period: [period]
- Storage locations: [locations]
- Testing schedule: [schedule]

Disaster Recovery:
- Alternate site: [location]
- Equipment: [list]
- Personnel: [roles]
- Communication: [methods]

EOF
```

### Evaluation

Your plan should answer:

1. **Prevention:**
   - What stops ransomware from spreading?
   - How are systems protected?
   - What training is provided?

2. **Detection:**
   - What would alert you to attack?
   - How fast can you detect?
   - What's the detection capability?

3. **Response:**
   - How long to isolate?
   - How long to recover?
   - What's the total downtime?

4. **Business Continuity:**
   - What's acceptable downtime?
   - What can't be down?
   - What's the recovery plan?

---

## Discussion Topics

1. **Should organizations pay ransom?**
   - Arguments for paying
   - Arguments against paying
   - Legal implications
   - FBI guidance
   - Your opinion

2. **Government regulation**
   - Should ransomware payments be banned?
   - What regulations help?
   - International cooperation?
   - Enforcement challenges?

3. **Shared responsibility**
   - Vendor responsibility
   - Organization responsibility
   - User responsibility
   - Government role?

4. **Future trends**
   - Ransomware evolution
   - Emerging threats
   - New attack vectors
   - Defense innovations

---

## Completion Checklist

- [ ] Exercise 1: Understanding Encryption
- [ ] Exercise 2: Attack Flow Analysis
- [ ] Exercise 3: Recovery Process
- [ ] Exercise 4: Scale & Impact
- [ ] Case Study 1: WannaCry
- [ ] Case Study 2: Ryuk
- [ ] Case Study 3: Conti
- [ ] Final Project: Defense Planning
- [ ] All questions answered
- [ ] Comprehensive understanding

---

**Congratulations!** You've completed comprehensive ransomware training!

Next steps:
- Review all documentation
- Discuss findings with team
- Implement defense strategies
- Stay current with threats
- Continue learning
