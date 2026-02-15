from scapy.all import sniff, IP, TCP, UDP, ICMP
import time
import math
from collections import defaultdict

INTERFACE = "eth0"
WINDOW = 10  # seconds

def ip_entropy(counter):
    total = sum(counter.values())
    entropy = 0
    for count in counter.values():
        p = count / total
        entropy -= p * math.log2(p)
    return entropy

def extract_features():
    stats = defaultdict(int)
    ip_counter = defaultdict(int)
    sizes = []

    start = time.time()

    def process(pkt):
        if IP in pkt:
            stats["packets"] += 1
            ip_counter[pkt[IP].src] += 1
            sizes.append(len(pkt))

            if TCP in pkt and pkt[TCP].flags == "S":
                stats["syn"] += 1
            if UDP in pkt:
                stats["udp"] += 1
            if ICMP in pkt:
                stats["icmp"] += 1

    sniff(iface=INTERFACE, prn=process, timeout=WINDOW, store=False)

    pps = stats["packets"] / WINDOW
    ip_count = len(ip_counter)
    syn = stats["syn"] / WINDOW
    udp = stats["udp"] / WINDOW
    icmp = stats["icmp"] / WINDOW
    entropy = ip_entropy(ip_counter)
    avg_size = sum(sizes) / len(sizes) if sizes else 0

    features = [pps, ip_count, syn, udp, icmp, entropy, avg_size]

    offenders = [
        ip for ip, count in ip_counter.items()
        if count > 50  # heuristic
    ]

    return features, offenders
