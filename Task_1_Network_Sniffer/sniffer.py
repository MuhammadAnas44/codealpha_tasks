#!/usr/bin/env python3
"""A small, passive network metadata sniffer for authorized lab use."""

import argparse
import ipaddress
import sys
from datetime import datetime

try:
    from scapy.all import sniff, IP, IPv6, TCP, UDP, ICMP, DNS, ARP, get_if_list
except ImportError:
    print("Scapy is not installed. Run: python -m pip install -r requirements.txt")
    sys.exit(1)


def safe_ip(value):
    try:
        return str(ipaddress.ip_address(value))
    except ValueError:
        return "unknown"


def describe_packet(packet):
    timestamp = datetime.now().strftime("%H:%M:%S")
    src = dst = "—"
    protocol = "OTHER"
    details = ""

    if packet.haslayer(ARP):
        arp = packet[ARP]
        src, dst = arp.psrc or "—", arp.pdst or "—"
        protocol = "ARP"
        details = f"operation={arp.op}"
    elif packet.haslayer(IP):
        layer = packet[IP]
        src, dst = safe_ip(layer.src), safe_ip(layer.dst)
        protocol = "IP"
    elif packet.haslayer(IPv6):
        layer = packet[IPv6]
        src, dst = safe_ip(layer.src), safe_ip(layer.dst)
        protocol = "IPv6"

    if packet.haslayer(TCP):
        tcp = packet[TCP]
        protocol = "TCP"
        details = f"ports={tcp.sport}->{tcp.dport} flags={tcp.flags}"
    elif packet.haslayer(UDP):
        udp = packet[UDP]
        protocol = "UDP"
        details = f"ports={udp.sport}->{udp.dport}"
    elif packet.haslayer(ICMP):
        protocol = "ICMP"
        details = f"type={packet[ICMP].type} code={packet[ICMP].code}"

    if packet.haslayer(DNS):
        protocol += "/DNS"

    print(f"[{timestamp}] {protocol:<8} {src:>39} -> {dst:<39} {details}")


def main():
    parser = argparse.ArgumentParser(
        description="Passively display packet metadata on an authorized interface."
    )
    parser.add_argument("--interface", help="Network interface to monitor")
    parser.add_argument("--count", type=int, default=20, help="Packets to capture (default: 20)")
    parser.add_argument("--filter", default="ip or ip6 or arp",
                        help='BPF capture filter (default: "ip or ip6 or arp")')
    parser.add_argument("--list-interfaces", action="store_true", help="List available interfaces")
    args = parser.parse_args()

    if args.list_interfaces:
        for item in get_if_list():
            print(item)
        return
    if args.count < 1:
        parser.error("--count must be at least 1")

    print("CodeAlpha Basic Network Sniffer — metadata only")
    print("Use only on a network/device you own or are authorized to monitor.")
    print(f"Interface: {args.interface or 'Scapy default'} | Count: {args.count} | Filter: {args.filter}")
    print("-" * 145)
    try:
        sniff(iface=args.interface, filter=args.filter, prn=describe_packet,
              store=False, count=args.count)
    except PermissionError:
        print("Permission denied: run with administrator/root privileges.")
        sys.exit(2)
    except OSError as exc:
        print(f"Capture error: {exc}")
        print("On Windows, install Npcap and run the terminal as Administrator.")
        sys.exit(2)
    except Exception as exc:
        print(f"Unable to start capture: {exc}")
        print("Check the interface name, capture permissions, and packet-capture driver.")
        sys.exit(2)


if __name__ == "__main__":
    main()
