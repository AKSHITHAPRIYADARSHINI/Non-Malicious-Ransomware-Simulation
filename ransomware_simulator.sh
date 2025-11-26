#!/bin/bash

# Ransomware Educational Simulator - Bash Version
# EDUCATIONAL PURPOSE ONLY - No real encryption

TEMP_DIR="/tmp/ransomware_demo"
LOG_FILE="$TEMP_DIR/ransomware.log"

# Initialize
mkdir -p "$TEMP_DIR"

# Function to simulate encryption
simulate_encryption() {
    local input_file=$1
    local output_file=$2
    local file_type=$3
    
    # Generate encryption key
    local encryption_key=$(openssl rand -hex 32 2>/dev/null || cat /dev/urandom | head -c 32 | od -An -tx1 | tr -d ' ')
    local timestamp=$(date '+%Y-%m-%d %H:%M:%S')
    
    # Create JSON result
    cat > "$TEMP_DIR/encryption_result.json" <<EOF
{
    "status": "encrypted",
    "original_file": "$(basename $input_file)",
    "file_type": "$file_type",
    "file_size": "$(stat -c%s "$input_file" 2>/dev/null || stat -f%z "$input_file" 2>/dev/null) bytes",
    "encryption_algorithm": "RSA-2048 (Simulated)",
    "encryption_key": "$encryption_key",
    "timestamp": "$timestamp",
    "message": "Your files have been encrypted with RSA-2048",
    "ransom_amount": "0.5 BTC (~\$21,000)",
    "time_limit": "48 hours",
    "demo_note": "EDUCATIONAL SIMULATION ONLY - No actual encryption occurred"
}
EOF

    # Simulate file copy
    cp "$input_file" "$output_file.encrypted" 2>/dev/null
    
    # Log action
    echo "[$(date '+%Y-%m-%d %H:%M:%S')] Encrypted: $input_file -> $output_file.encrypted" >> "$LOG_FILE"
    echo "[$(date '+%Y-%m-%d %H:%M:%S')] Encryption Key: $encryption_key" >> "$LOG_FILE"
    
    cat "$TEMP_DIR/encryption_result.json"
}

# Function to simulate decryption
simulate_decryption() {
    local encrypted_file=$1
    local decryption_key=$2
    
    if [ ${#decryption_key} -lt 10 ]; then
        echo "{\"status\": \"error\", \"message\": \"Invalid decryption key\"}"
        return 1
    fi
    
    local original_file="${encrypted_file%.encrypted}"
    local timestamp=$(date '+%Y-%m-%d %H:%M:%S')
    
    cat > "$TEMP_DIR/decryption_result.json" <<EOF
{
    "status": "decrypted",
    "encrypted_file": "$(basename $encrypted_file)",
    "decrypted_file": "$(basename $original_file)",
    "decryption_algorithm": "RSA-2048 (Simulated)",
    "timestamp": "$timestamp",
    "message": "File successfully decrypted",
    "demo_note": "EDUCATIONAL SIMULATION ONLY"
}
EOF
    
    # Simulate recovery
    cp "$encrypted_file" "$original_file" 2>/dev/null
    echo "[$(date '+%Y-%m-%d %H:%M:%S')] Decrypted: $encrypted_file -> $original_file" >> "$LOG_FILE"
    
    cat "$TEMP_DIR/decryption_result.json"
}

# Function to show ransom note
show_ransom_note() {
    cat > "$TEMP_DIR/ransom_note.txt" <<'EOF'
╔════════════════════════════════════════════════════════════════╗
║                    RANSOMWARE SIMULATOR                        ║
║                 EDUCATIONAL DEMONSTRATION ONLY                 ║
╚════════════════════════════════════════════════════════════════╝

[!] YOUR FILES HAVE BEEN ENCRYPTED [!]

This is an EDUCATIONAL SIMULATION to demonstrate how ransomware works.

--- WHAT HAPPENED ---
Your files were encrypted using RSA-2048 encryption algorithm.
The private key is securely stored and only we have access to it.

--- TIMELINE ---
Your decryption deadline: 48 hours from now
After the deadline: Decryption fee will DOUBLE

--- PAYMENT ---
Amount: 0.5 BTC (~$21,000)
Bitcoin Wallet: 1A2B3C4D5E6F7G8H (DEMO)
Contact: attacker@ransomware.onion (DEMO)

--- HOW TO RECOVER ---
1. Pay the Bitcoin amount
2. Contact us with your victim ID
3. Receive the private decryption key
4. Decrypt all your files

[WARNING - EDUCATIONAL NOTE]
This is a SIMULATION. No real encryption occurred.
This demonstrates how actual ransomware displays ransom demands.

EOF
    cat "$TEMP_DIR/ransom_note.txt"
}

# Function to create demo file
create_demo_file() {
    local filename=$1
    local content=$2
    local filepath="$TEMP_DIR/$filename"
    
    echo "$content" > "$filepath"
    echo "$filepath"
}

# Main logic
case "$1" in
    encrypt)
        simulate_encryption "$2" "$3" "$4"
        ;;
    decrypt)
        simulate_decryption "$2" "$3"
        ;;
    ransom_note)
        show_ransom_note
        ;;
    create_demo)
        create_demo_file "$2" "$3"
        ;;
    logs)
        cat "$LOG_FILE" 2>/dev/null || echo "No logs yet"
        ;;
    cleanup)
        rm -rf "$TEMP_DIR"
        echo "Demo cleaned up"
        ;;
    *)
        echo "Ransomware Educational Simulator - Bash Version"
        echo ""
        echo "Usage: $0 {encrypt|decrypt|ransom_note|create_demo|logs|cleanup}"
        echo ""
        echo "Commands:"
        echo "  encrypt <input_file> <output_prefix> <file_type>"
        echo "    Example: $0 encrypt test.txt output text"
        echo ""
        echo "  decrypt <encrypted_file> <key>"
        echo "    Example: $0 decrypt test.txt.encrypted mykey123"
        echo ""
        echo "  ransom_note"
        echo "    Display the ransom note"
        echo ""
        echo "  logs"
        echo "    Show activity logs"
        echo ""
        echo "  cleanup"
        echo "    Remove temporary files"
        echo ""
        ;;
esac
