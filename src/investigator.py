#!/usr/bin/env python3
"""
OSINT Investigation Simulator
A command-line tool that simulates an open-source intelligence investigation
for tracing digital identities. Educational use only.
"""

import json
import os
from datetime import datetime
from typing import Dict, List


class OSINTInvestigator:
    def __init__(self, case_id: str = None):
        self.case_id = case_id or datetime.now().strftime("OSINT-%Y%m%d-%H%M%S")
        self.entities = {
            "usernames": [],
            "emails": [],
            "domains": [],
            "social_accounts": [],
            "notes": []
        }
        self.findings = []

    def add_username(self, username: str, source: str = "manual"):
        if username not in self.entities["usernames"]:
            self.entities["usernames"].append(username)
            self._log(f"Added username: {username} (source: {source})")

    def add_email(self, email: str, source: str = "manual"):
        if email not in self.entities["emails"]:
            self.entities["emails"].append(email)
            self._log(f"Added email: {email} (source: {source})")

    def correlate_username(self, username: str):
        """Simulate username enumeration across platforms."""
        platforms = [
            "GitHub", "Reddit", "Twitter/X", "Telegram",
            "Instagram", "Discord", "Keybase", "Pastebin"
        ]
        discovered = []
        for platform in platforms:
            discovered.append({"platform": platform, "handle": username})
            self.entities["social_accounts"].append({
                "platform": platform,
                "username": username
            })
        self._log(f"Username correlation for '{username}' found {len(discovered)} potential accounts")
        return discovered

    def link_entities(self):
        """Build simple relationship links between collected entities."""
        links = []
        for username in self.entities["usernames"]:
            for email in self.entities["emails"]:
                if username.lower() in email.lower():
                    links.append({
                        "from": username,
                        "to": email,
                        "relation": "username_in_email"
                    })
        self._log(f"Generated {len(links)} entity relationships")
        return links

    def generate_report(self, output_path: str = None) -> str:
        report = f"""# OSINT Investigation Report

**Case ID:** {self.case_id}  
**Generated:** {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}  
**Status:** Simulation Complete

## Executive Summary
This report documents an open-source intelligence simulation focused on digital identity correlation.

## Collected Entities

### Usernames
{self._format_list(self.entities["usernames"])}

### Email Addresses
{self._format_list(self.entities["emails"])}

### Social Accounts
{self._format_social()}

## Investigation Log
{self._format_findings()}

## Methodology Notes
- Username enumeration simulated across common platforms
- Entity correlation based on string matching and shared identifiers
- All data in this simulation is fictional and for educational purposes

## Disclaimer
This is a simulated investigation. No real individuals or systems were targeted.
"""
        if output_path:
            os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
            with open(output_path, "w") as f:
                f.write(report)
            self._log(f"Report written to {output_path}")
        return report

    def save_case(self, filepath: str):
        data = {
            "case_id": self.case_id,
            "entities": self.entities,
            "findings": self.findings
        }
        os.makedirs(os.path.dirname(filepath) or ".", exist_ok=True)
        with open(filepath, "w") as f:
            json.dump(data, f, indent=2)
        print(f"[+] Case saved to {filepath}")

    def _log(self, message: str):
        entry = {"timestamp": datetime.now().isoformat(), "message": message}
        self.findings.append(entry)
        print(f"[*] {message}")

    def _format_list(self, items: List) -> str:
        if not items:
            return "- None recorded"
        return "\n".join(f"- {item}" for item in items)

    def _format_social(self) -> str:
        if not self.entities["social_accounts"]:
            return "- None recorded"
        lines = []
        for acc in self.entities["social_accounts"]:
            lines.append(f"- {acc['platform']}: {acc['username']}")
        return "\n".join(lines)

    def _format_findings(self) -> str:
        if not self.findings:
            return "- No actions logged"
        return "\n".join(f"- {f['timestamp'][:19]} — {f['message']}" for f in self.findings)


def main():
    print("OSINT Investigation Simulator")
    print("=" * 40)

    investigator = OSINTInvestigator()

    investigator.add_username("shadowbyte92", source="initial_report")
    investigator.add_email("shadowbyte92@protonmail.com", source="initial_report")
    investigator.add_email("s.byte92@gmail.com", source="correlation")

    investigator.correlate_username("shadowbyte92")
    investigator.link_entities()

    report_path = "reports/investigation_report.md"
    investigator.generate_report(report_path)
    investigator.save_case("data/case.json")

    print("\n[+] Simulation complete.")
    print(f"[+] Report: {report_path}")


if __name__ == "__main__":
    main()
