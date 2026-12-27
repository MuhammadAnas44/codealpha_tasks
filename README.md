# Task 1 — Basic Network Sniffer

## Objective
Capture a limited number of packets from an authorized interface and inspect basic packet metadata: source/destination addresses, protocol, ports, TCP flags, and DNS indication.

## How it works
- Scapy listens on the selected interface.
- A BPF filter limits the packets received.
- The callback checks common protocol layers (ARP, IPv4, IPv6, TCP, UDP, ICMP, DNS).
- Metadata is printed to the terminal; packet storage is disabled (`store=False`).

## Setup
```bash
python -m pip install -r requirements.txt
python sniffer.py --list-interfaces
python sniffer.py --count 25
```

Example (replace interface name):
```bash
python sniffer.py --interface "Wi-Fi" --count 50 --filter "ip"
```

## Expected output (illustrative)
```text
[12:00:01] TCP      192.168.1.10 -> 142.250.... ports=51520->443 flags=S
[12:00:02] UDP      192.168.1.10 -> 192.168.1.1 ports=53000->53
```

Actual addresses, ports, and protocols depend on your own network activity.

## Limitations
This beginner implementation reports packet metadata only. It does not decrypt TLS/HTTPS, identify every protocol, or determine whether a packet is malicious. Capture availability depends on OS permissions and drivers.

## Ethical use
Capture only traffic you own or have explicit permission to monitor. Avoid collecting or sharing private traffic.
