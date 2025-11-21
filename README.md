<p align="center">
  <img src="https://github.com/user-attachments/assets/bbd4cc2b-26f0-4cc4-9271-2f719e488dd4" width="1000" />
</p>

<h1 align="center">Red Team Simulation Lab</h1>

<p align="center">
A fully containerized cyber range for practicing Red Team operations, detection engineering, and defensive log analysis.
<br/>
This lab simulates real-world adversarial behavior while remaining safe, contained, and educational.
</p>

---

## 🧩 Overview

The **Red Team Simulation Lab** provides a complete offensive/defensive training environment that models:

- Encrypted Command & Control (C2) communication  
- Simulated malware beaconing  
- TLS-secured C2 infrastructure  
- Credential-harvesting phishing module  
- Defender-side log analysis tooling  
- Fully Dockerized isolation for reproducible testing  

This project is ideal for learning and demonstrating concepts in **adversary emulation**, **SOC analysis**, and **cybersecurity education**.

---

## 🚀 Features

### 🔴 Red Team Components
- TLS-enabled C2 Server with encrypted endpoints  
- Malware-like agent sending encrypted system beacons  
- AES/Fernet encrypted payloads  
- HTTPS communication over port **5443** using self-signed certificates  
- Phishing demo server for simulated credential harvesting  

---

### 🔵 Blue Team Components
- Defender log-analysis toolkit  
- Detection for:
  - Frequent beaconing intervals  
  - Unusual OS or fingerprint mismatches  
  - Phishing submission events  
  - Suspicious or compromised host indicators  
- SIEM-friendly **JSONL** log format  

---

### 🐳 Fully Dockerized Cyber Range
Three isolated containers provide a clean lab environment:

| Container | Purpose |
|----------|---------|
| **C2 Server** | Receives encrypted beacons via HTTPS |
| **Fake Agent** | Sends system info + encrypted beacons |
| **Phishing Server** | Simulated credential capture |

No host system modifications required.

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the Repository

git clone https://github.com/Mmxa77-1/Redteam-simulation-lab.git
cd redteam-simulation-lab
### 2️⃣ Create a Virtual Environment (Recommended)
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
### 3️⃣ Generate Encryption Keys
python crypto_key.py
### 4️⃣ Generate TLS Certificates
openssl req -new -x509 -nodes -days 365 \
  -out simulator/c2_cert.pem \
  -keyout simulator/c2_key.pem

---

### ▶️ Running the Lab
🐳 Option A: Run with Docker (Recommended)
docker-compose up --build
🖥️ Option B: Run Manually (No Docker)
Start the C2 Server: python simulator/c2_server.py
Start the Malware Agent: python simulator/fake_payload.py
Run the Defender Log Parser: python defender/log_parser.py

---

## 🔐 Encrypted C2 Beaconing

The agent:

1-  Collects system metadata

2-  Encrypts it using AES/Fernet

3-  Sends it over HTTPS to the C2 server

The C2 server then:

Decrypts the payload

Parses JSON data

Stores logs in c2_logs.jsonl

---

## 🛡️ Defender Toolkit

Run the log parser: python defender/log_parser.py
It detects:

-  Suspected compromised hosts

-  Rapid beacon intervals

-  OS anomalies

-  Phishing events

-  Behavioral red flags

---

## 📝 Summary

This lab provides a realistic hands-on introduction to:

-  Encrypted C2 infrastructure

-  Malware-style agent behavior

-  Phishing operations

-  Defensive log analysis

-  TLS-secured communication

-  Containerized cyber ranges

+All in a safe, isolated environment ideal for training and experimentation.

---

## ⚠️ Disclaimer

This project is intended strictly for educational, research, and defensive cybersecurity training purposes.
Do NOT use any part of this project in unauthorized environments or against systems you do not own or have explicit permission to test.
The author and contributors are not responsible for misuse, damages, or any unlawful activity conducted with this code.

