# CyberSentinel AI

An AI-powered cybersecurity assistant built with Python and the Anthropic Claude API. CyberSentinel helps security analysts, IT professionals, and students with incident response, log analysis, vulnerability lookups, and security best practices.

## Features

* **Security Chat** — Ask any cybersecurity question and get expert-level answers referencing NIST, MITRE ATT\&CK, and OWASP frameworks
* **Log Analysis** — Paste firewall, syslog, or Windows Event logs and get instant anomaly detection with severity ratings
* **Incident Response** — Get step-by-step IR walkthroughs based on the NIST Incident Response framework
* **CVE Lookup** — Explain any CVE with severity scores, affected systems, and remediation steps
* **Policy Drafting** — Generate security policies aligned with industry standards (NIST, ISO 27001)
* **Session Export** — Save your entire conversation to a text file for documentation

## Quick Start

### 1\. Clone the repo

```bash
git clone https://github.com/YOUR\_USERNAME/cybersentinel-ai.git
cd cybersentinel-ai
```

### 2\. Install dependencies

```bash
pip install -r requirements.txt
```

### 3\. Set your API key

```bash
export ANTHROPIC\_API\_KEY='your-api-key-here'
```

Get your key at [console.anthropic.com](https://console.anthropic.com/settings/keys)

### 4\. Run it

```bash
python cybersentinel.py
```

## Commands

|Command|Description|
|-|-|
|`help`|Show available commands|
|`analyze`|Enter log analysis mode|
|`incident`|Start an incident response walkthrough|
|`cve`|Look up a CVE (e.g., `cve CVE-2024-3094`)|
|`policy`|Draft a security policy|
|`export`|Export conversation to a text file|
|`clear`|Clear conversation history|
|`quit`|Exit the program|

## Example Usage

### Log Analysis

```
You ▶ analyze
Paste your log entries below. Type 'done' on a new line when finished:

Mar 10 03:22:15 webserver sshd\[4521]: Failed password for root from 192.168.1.105 port 43210 ssh2
Mar 10 03:22:16 webserver sshd\[4521]: Failed password for root from 192.168.1.105 port 43210 ssh2
Mar 10 03:22:17 webserver sshd\[4521]: Failed password for root from 192.168.1.105 port 43210 ssh2
done

Analyzing logs...
```

### CVE Lookup

```
You ▶ cve CVE-2024-3094
Looking up CVE-2024-3094...
```

### Incident Response

```
You ▶ incident
Describe the incident type: ransomware attack on file server
Building response plan...
```

## Tech Stack

* **Python 3.10+**
* **Anthropic Claude API** (claude-sonnet-4-20250514)
* **Frameworks Referenced**: NIST CSF, MITRE ATT\&CK, OWASP Top 10, ISO 27001

## Project Structure

```
cybersentinel-ai/
├── cybersentinel.py      # Main application
├── requirements.txt      # Python dependencies
├── .gitignore           # Git ignore rules
└── README.md            # This file
```

## Future Enhancements

* \[ ] Web UI dashboard with Flask/Streamlit
* \[ ] VirusTotal API integration for real-time threat intel
* \[ ] Automated PCAP file analysis
* \[ ] MITRE ATT\&CK technique mapping visualization
* \[ ] Multi-user session support

## License

MIT License — free to use, modify, and distribute.

## Author

Built by **Abdelwahab Gohar** — Cybersecurity Engineering Student

