# 🛡️ VULNSCANNER - Dockerized Security Intelligence

VULNSCANNER is a powerful security auditing tool that combines a **CustomTkinter** desktop GUI with a **Dockerized Nmap scanning engine**. It allows security researchers to scan targets for open ports and known vulnerabilities within an isolated containerized environment.

## ✨ Key Features
- **Dockerized Scanning:** Runs Nmap within a lightweight Python container for isolation and portability[cite: 1].
- **Cyberpunk UI:** Modern dark-themed GUI built with CustomTkinter[cite: 2].
- **Real-time Monitoring:** Live terminal output showing discovered ports and vulnerabilities[cite: 2].
- **Vulnerability Scripting:** Utilizes Nmap's NSE scripts to identify potential security threats[cite: 4].
- **Report Export:** Option to save the terminal scan results into a text report[cite: 2].

## 🛠️ Technology Stack
- **Frontend:** CustomTkinter (Python)[cite: 2, 3]
- **Engine:** Nmap, Python-Nmap[cite: 3, 4]
- **Infrastructure:** Docker[cite: 1]

## 🚀 Setup Instructions

### Prerequisites
- Docker Desktop installed and running.
- Python 3.11 or higher.

### 1. Build the Docker Image
Navigate to the project root and run:
```bash
docker build -t vuln-scanner .