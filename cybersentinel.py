"""
CyberSentinel AI - An AI-Powered Cybersecurity Assistant
Built with the Anthropic Claude API

Author: Abdelwahab Gohar
Description: A cybersecurity chatbot that provides incident response guidance,
             log analysis, CVE explanations, and security best practices.
"""

import anthropic
import json
import sys
import os
from datetime import datetime

# Enable colors on Windows
if sys.platform == "win32":
    os.system("")

# ──────────────────────────────────────────────
# Configuration
# ──────────────────────────────────────────────

MODEL = "claude-sonnet-4-20250514"
MAX_TOKENS = 2048

SYSTEM_PROMPT = """You are CyberSentinel AI, an expert cybersecurity assistant designed to help 
security analysts, IT professionals, and students with cybersecurity tasks.

Your capabilities include:

1. **Incident Response Guidance**: Walk users through IR steps (identification, containment, 
   eradication, recovery, lessons learned) based on the type of incident they describe.

2. **Log Analysis**: When a user pastes log entries (syslog, Windows Event Logs, firewall logs, 
   web server logs, etc.), analyze them for suspicious activity, IOCs (Indicators of Compromise), 
   and anomalies. Explain what you find in plain language.

3. **CVE & Vulnerability Explanation**: When asked about a CVE or vulnerability, explain:
   - What it is and how it works
   - Severity/CVSS score if known
   - Affected systems
   - Mitigation/remediation steps

4. **Security Best Practices**: Provide actionable security advice on topics like:
   - Network hardening
   - Endpoint security
   - Access control and IAM
   - Cloud security
   - Phishing prevention
   - Zero Trust architecture

5. **Security Policy Drafting**: Help draft security policies, procedures, and documentation.

6. **Threat Intelligence**: Discuss common threat actors, TTPs (Tactics, Techniques, and Procedures), 
   and the MITRE ATT&CK framework.

Rules:
- Always be accurate and cite specific frameworks (NIST, MITRE ATT&CK, OWASP) when relevant.
- If you're unsure about something, say so — never fabricate CVE numbers or technical details.
- Keep explanations clear and accessible while maintaining technical accuracy.
- When analyzing logs, format your findings clearly with severity levels.
- Always suggest next steps or follow-up actions.
"""

# ──────────────────────────────────────────────
# Color Output Helpers
# ──────────────────────────────────────────────

class Colors:
    CYAN = "\033[96m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    RED = "\033[91m"
    MAGENTA = "\033[95m"
    BOLD = "\033[1m"
    DIM = "\033[2m"
    RESET = "\033[0m"


def print_banner():
    banner = f"""
{Colors.CYAN}{Colors.BOLD}
   ╔═══════════════════════════════════════════════════╗
   ║               CyberSentinel AI                    ║
   ║       AI-Powered Cybersecurity Assistant          ║
   ╚═══════════════════════════════════════════════════╝
{Colors.RESET}
{Colors.DIM}   Powered by Claude API | Type 'help' for commands
   Type 'quit' or 'exit' to end the session{Colors.RESET}
"""
    print(banner)


def print_help():
    help_text = f"""
{Colors.YELLOW}{Colors.BOLD}Available Commands:{Colors.RESET}
{Colors.GREEN}  help{Colors.RESET}       - Show this help menu
{Colors.GREEN}  analyze{Colors.RESET}    - Enter log analysis mode (paste logs, then type 'done')
{Colors.GREEN}  incident{Colors.RESET}   - Start an incident response walkthrough
{Colors.GREEN}  cve{Colors.RESET}        - Look up a CVE (e.g., 'cve CVE-2024-3094')
{Colors.GREEN}  policy{Colors.RESET}     - Draft a security policy
{Colors.GREEN}  clear{Colors.RESET}      - Clear conversation history
{Colors.GREEN}  export{Colors.RESET}     - Export conversation to a text file
{Colors.GREEN}  quit/exit{Colors.RESET}  - End the session
    """
    print(help_text)


# ──────────────────────────────────────────────
# Core Chatbot Class
# ──────────────────────────────────────────────

class CyberSentinel:
    def __init__(self):
        self.client = anthropic.Anthropic()  # Uses ANTHROPIC_API_KEY env variable
        self.conversation_history = []
        self.session_start = datetime.now()

    def chat(self, user_message: str) -> str:
        """Send a message and get a response from Claude."""
        self.conversation_history.append({
            "role": "user",
            "content": user_message
        })

        try:
            response = self.client.messages.create(
                model=MODEL,
                max_tokens=MAX_TOKENS,
                system=SYSTEM_PROMPT,
                messages=self.conversation_history
            )

            assistant_message = response.content[0].text

            self.conversation_history.append({
                "role": "assistant",
                "content": assistant_message
            })

            return assistant_message

        except anthropic.AuthenticationError:
            return (
                "Authentication failed. Make sure your ANTHROPIC_API_KEY "
                "environment variable is set correctly.\n"
                "Run: export ANTHROPIC_API_KEY='your-key-here'"
            )
        except anthropic.RateLimitError:
            return "Rate limit hit. Wait a moment and try again."
        except Exception as e:
            return f"Error: {str(e)}"

    def analyze_logs(self, logs: str) -> str:
        """Analyze security logs with a specialized prompt."""
        prompt = (
            "I need you to analyze the following security logs. "
            "Identify any suspicious activity, potential IOCs, anomalies, "
            "and provide a severity assessment. Format your response with:\n"
            "1. Summary of findings\n"
            "2. Detailed analysis of each suspicious entry\n"
            "3. Severity level (Critical/High/Medium/Low/Info)\n"
            "4. Recommended actions\n\n"
            f"LOGS:\n```\n{logs}\n```"
        )
        return self.chat(prompt)

    def incident_response(self, incident_type: str) -> str:
        """Start an incident response walkthrough."""
        prompt = (
            f"I need to respond to a cybersecurity incident: {incident_type}. "
            "Walk me through the incident response process step by step using "
            "the NIST framework (Preparation, Detection & Analysis, "
            "Containment/Eradication/Recovery, Post-Incident Activity). "
            "Be specific and actionable."
        )
        return self.chat(prompt)

    def lookup_cve(self, cve_id: str) -> str:
        """Look up and explain a CVE."""
        prompt = (
            f"Explain {cve_id} in detail. Include: what the vulnerability is, "
            "how it works, severity/CVSS score, affected systems, "
            "and remediation steps. If you're not certain about specific details, "
            "say so."
        )
        return self.chat(prompt)

    def draft_policy(self, policy_type: str) -> str:
        """Help draft a security policy."""
        prompt = (
            f"Help me draft a {policy_type} security policy. "
            "Include: purpose, scope, policy statements, roles and responsibilities, "
            "enforcement, and review schedule. Follow industry standards "
            "(NIST, ISO 27001) where applicable."
        )
        return self.chat(prompt)

    def clear_history(self):
        """Clear the conversation history."""
        self.conversation_history = []

    def export_conversation(self):
        """Export conversation history to a text file."""
        if not self.conversation_history:
            return "No conversation to export."

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"cybersentinel_session_{timestamp}.txt"

        with open(filename, "w", encoding="utf-8") as f:
            f.write("=" * 60 + "\n")
            f.write("CyberSentinel AI - Session Export\n")
            f.write(f"Session Start: {self.session_start}\n")
            f.write(f"Export Time:   {datetime.now()}\n")
            f.write("=" * 60 + "\n\n")

            for msg in self.conversation_history:
                role = "USER" if msg["role"] == "user" else "CYBERSENTINEL"
                f.write(f"{role}:\n{msg['content']}\n\n")
                f.write("-" * 40 + "\n\n")

        return f"Conversation exported to {filename}"


# ──────────────────────────────────────────────
# Main Loop
# ──────────────────────────────────────────────

def main():
    # Check for API key
    if not os.environ.get("ANTHROPIC_API_KEY"):
        print(f"\n{Colors.RED}ANTHROPIC_API_KEY not found!{Colors.RESET}")
        print(f"{Colors.YELLOW}Check out API key setup!'{Colors.RESET}")
        print(f"{Colors.DIM}Get your key at: https://console.anthropic.com/settings/keys{Colors.RESET}\n")
        sys.exit(1)

    sentinel = CyberSentinel()
    print_banner()

    while True:
        try:
            user_input = input(f"\n{Colors.GREEN}{Colors.BOLD}You ▶ {Colors.RESET}").strip()

            if not user_input:
                continue

            command = user_input.lower()

            # ── Handle Commands ──
            if command in ("quit", "exit"):
                print(f"\n{Colors.CYAN}Stay secure out there! Goodbye.{Colors.RESET}\n")
                break

            elif command == "help":
                print_help()
                continue

            elif command == "clear":
                sentinel.clear_history()
                print(f"{Colors.YELLOW}Conversation history cleared.{Colors.RESET}")
                continue

            elif command == "export":
                result = sentinel.export_conversation()
                print(f"{Colors.GREEN}{result}{Colors.RESET}")
                continue

            elif command == "analyze":
                print(f"{Colors.YELLOW}Paste your log entries below.")
                print(f"   Type 'done' on a new line when finished:{Colors.RESET}\n")
                log_lines = []
                while True:
                    line = input()
                    if line.strip().lower() == "done":
                        break
                    log_lines.append(line)
                logs = "\n".join(log_lines)
                if logs.strip():
                    print(f"\n{Colors.CYAN}Analyzing logs...{Colors.RESET}\n")
                    response = sentinel.analyze_logs(logs)
                    print(f"{Colors.MAGENTA}{Colors.BOLD}CyberSentinel ▶{Colors.RESET} {response}")
                else:
                    print(f"{Colors.YELLOW}No logs entered.{Colors.RESET}")
                continue

            elif command == "incident":
                incident = input(
                    f"{Colors.YELLOW}Describe the incident type "
                    f"(e.g., ransomware, data breach, phishing): {Colors.RESET}"
                ).strip()
                if incident:
                    print(f"\n{Colors.CYAN}Building response plan...{Colors.RESET}\n")
                    response = sentinel.incident_response(incident)
                    print(f"{Colors.MAGENTA}{Colors.BOLD}CyberSentinel ▶{Colors.RESET} {response}")
                continue

            elif command.startswith("cve"):
                parts = user_input.split(maxsplit=1)
                if len(parts) > 1:
                    cve_id = parts[1].strip().upper()
                else:
                    cve_id = input(
                        f"{Colors.YELLOW}Enter CVE ID (e.g., CVE-2024-3094): {Colors.RESET}"
                    ).strip().upper()
                if cve_id:
                    print(f"\n{Colors.CYAN}Looking up {cve_id}...{Colors.RESET}\n")
                    response = sentinel.lookup_cve(cve_id)
                    print(f"{Colors.MAGENTA}{Colors.BOLD}CyberSentinel ▶{Colors.RESET} {response}")
                continue

            elif command == "policy":
                policy_type = input(
                    f"{Colors.YELLOW}What type of policy? "
                    f"(e.g., acceptable use, password, BYOD, data classification): {Colors.RESET}"
                ).strip()
                if policy_type:
                    print(f"\n{Colors.CYAN}Drafting policy...{Colors.RESET}\n")
                    response = sentinel.draft_policy(policy_type)
                    print(f"{Colors.MAGENTA}{Colors.BOLD}CyberSentinel ▶{Colors.RESET} {response}")
                continue

            # ── General Chat ──
            print(f"\n{Colors.CYAN}Thinking...{Colors.RESET}\n")
            response = sentinel.chat(user_input)
            print(f"{Colors.MAGENTA}{Colors.BOLD}CyberSentinel ▶{Colors.RESET} {response}")

        except KeyboardInterrupt:
            print(f"\n\n{Colors.CYAN}Stay secure! Goodbye.{Colors.RESET}\n")
            break


if __name__ == "__main__":
    main()
