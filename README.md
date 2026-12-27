# CodeAlpha Cyber Security Internship Tasks

This repository contains three completed beginner-friendly cybersecurity tasks:

1. **Basic Network Sniffer** — passive packet capture and protocol/IP summary using Scapy.
2. **Phishing Awareness Training** — a self-contained interactive HTML learning module with examples and a quiz.
3. **Secure Coding Review** — a documented security review showing vulnerable patterns, safer fixes, and a small runnable demo.

## Requirements

- Python 3.10+
- Windows, Linux, or macOS
- For Task 1: Scapy (`python -m pip install scapy`)
- Packet capture may require administrator/root privileges and a packet-capture driver (Npcap on Windows).

## Run Task 1: Basic Network Sniffer

```bash
cd Task_1_Network_Sniffer
python -m pip install -r requirements.txt
# Windows (run terminal as Administrator); Linux/macOS (use sudo if required):
python sniffer.py --count 30
```

Choose an interface with `python sniffer.py --list-interfaces`, then run:

```bash
python sniffer.py --interface "YOUR_INTERFACE" --count 50 --filter "ip"
```

The program captures traffic on the machine/network you are authorized to monitor. It displays packet metadata and a short, sanitized payload preview; it does not save packet contents to disk.

## Run Task 2: Phishing Awareness

Open `Task_2_Phishing_Awareness/index.html` in a browser. It includes warning signs, safe practices, examples, and a short interactive quiz. No server or external libraries are required.

## Task 3: Secure Coding Review

Read `Task_3_Secure_Coding_Review/SECURITY_REVIEW.md`. Run the safe demo:

```bash
cd Task_3_Secure_Coding_Review
python secure_demo.py
```

## Ethics and authorization

Only capture traffic on systems and networks for which you have explicit permission. Do not use these materials to intercept other people's private communications, collect credentials, or test systems without authorization. The phishing module is awareness-only and does not send messages or collect information.

## Suggested submission checklist

- [ ] Run Task 1 on your own device and add a screenshot of the output to your submission if requested.
- [ ] Open and complete the Task 2 quiz.
- [ ] Read the Task 3 report and run the demo.
- [ ] Push this folder to a GitHub repository named `codealpha_tasks`.
- [ ] Paste the repository URL into the official CodeAlpha submission form.
