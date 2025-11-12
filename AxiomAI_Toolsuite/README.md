# 🧠 **AxiomAI LogSight**
### *AI-powered Log Analysis, Network Recon, and OSINT Toolkit*
**Version:** `v1.3`
**Author:** *Damion Houston — Axiom Alchemists LLC*

---

## 🌍 Overview
**LogSight** is a modular, Python-based security and automation toolkit built for **log analysis, AI summarization, anomaly detection, and network reconnaissance**.  

Originally designed as an educational project for the **AxiomAI Toolsuite**, LogSight now functions as a powerful hybrid between a **data analytics training platform** and a **practical cybersecurity toolset**.

---

## 🚀 Features by Phase

| Phase | Module | Description | Key Skills |
|:------|:--------|:-------------|:------------|
| **Phase 1 — Core Log Analysis** | `web_log_analyzer.py` | Parses and summarizes web server logs. | Regex, data parsing |
|  | `auth_log_analyzer.py` | Extracts SSH login attempts & failures. | Security auditing |
|  | `port_activity_analyzer.py` | Parses port scans & activity data. | Network fundamentals |
| **Phase 2 — Intelligent Analytics** | `dataguard_masker.py` | Masks IPs, emails, and PII in logs. | Regex privacy filters |
|  | `trendsense_analyzer.py` | Detects anomalies via rolling mean + SD. | Statistics, Pandas |
|  | `insightai_summary.py` | Generates human-readable AI summaries (OpenAI API). | Prompt engineering |
| **Phase 3 — Recon & OSINT** | `geoip_tracker.py` | Maps IPs to geolocation data (via ipinfo.io). | API integration |
|  | `ip_tracer.py` | WHOIS + DNS lookups for domains/IPs. | DNS/WHOIS |
|  | `vulnmapper.py` | Automates Nmap + Nikto scans. | Ethical hacking |
|  | `horus_exporter.py` | Converts data to Horus-OSINT JSON format. | Data serialization |

---

## 🧩 Directory Structure

```
Logsight/
├── analyzers/
│   ├── web_log_analyzer.py
│   ├── auth_log_analyzer.py
│   ├── port_activity_analyzer.py
│   ├── dataguard_masker.py
│   ├── trendsense_analyzer.py
│   ├── insightai_summary.py
│   ├── geoip_tracker.py
│   ├── ip_tracer.py
│   ├── vulnmapper.py
│   ├── horus_exporter.py
│   └── __init__.py
├── report/
├── sample_logs/
├── Main.py
├── requirements.txt
├── NOTES_Summary.txt
├── NOTES_Usage.txt
├── NOTES_Bugs.txt
└── README.md
```

---

## ⚙️ Installation

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/dh72729/AxiomAI_Toolsuite_LogSight.git
cd AxiomAI_Toolsuite_LogSight/Logsight
```

### 2️⃣ Create a Virtual Environment
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3️⃣ Install Requirements
```bash
pip install -r requirements.txt
```

### 4️⃣ (Optional) Install External Tools  
For `vulnmapper.py`:
```bash
brew install nmap nikto
```

---

## 🔐 Environment Setup

### OpenAI API Key (for AI summaries)
Export it for your session:
```bash
export OPENAI_API_KEY="sk-xxxxxxxxxxxxxxxxx"
```

Or store it persistently:
```bash
echo 'export OPENAI_API_KEY="sk-xxxxxxxxxxxxxxxxx"' >> ~/.zshrc
source ~/.zshrc
```

---

## 🧠 Usage

### 🔹 Core Log Analyzers
```bash
python Main.py web sample_logs/web_access.log
python Main.py auth sample_logs/auth.log
python Main.py port sample_logs/ports.log
```

### 🔹 Data Masking & AI Analytics
```bash
python Main.py mask sample_logs/web_access.log
python Main.py trend report/web_summary.csv
python Main.py ai report/web_summary.csv
```

### 🔹 Recon & OSINT
```bash
python Main.py geo sample_logs/ips.txt
python Main.py trace sample_logs/targets.txt
python Main.py vuln sample_logs/targets.txt
python Main.py horus report/geoip_report.csv
```

---

## 📊 Output Directory: `/report/`

| File | Description |
|------|--------------|
| `summary.csv` | Log summary by status code |
| `anomalies.csv` | Statistical anomaly detections |
| `ai_summary.txt` | Natural-language summary (AI or fallback) |
| `cleaned_<log>.log` | Sanitized version of input logs |
| `geoip_report.csv` | IP location data |
| `ip_trace_report.csv` | WHOIS/DNS details |
| `vulnmap_report.txt` | Nmap + Nikto results |
| `horus_export.json` | Horus OSINT-ready export |

---

## 🧰 Dependencies
All managed via `requirements.txt`

```
pandas
matplotlib
openai>=1.0.0
requests
python-whois
tqdm
```

---

## 🧩 Roadmap
| Version | Planned Features |
|----------|------------------|
| **v1.4** | Streamlit dashboard for visual analysis |
| **v1.5** | Real-time monitoring with Watchdog |
| **v1.6** | Multi-target OSINT aggregator (Horus Sync) |
| **v2.0** | Cloud-based deployment + user interface |

---

## ⚠️ Legal Notice
This toolkit is for **authorized use only**.  
Unauthorized use may violate federal or international cybersecurity laws.

> **Axiom Alchemists LLC** assumes no liability for misuse.

---

## 🧱 Credits
- **Developer:** Damion Houston  
- **Organization:** Axiom Alchemists LLC  
- **License:** MIT (Educational Project)

---
