# generate_pcap.py
from scapy.all import IP, TCP, Ether, wrpcap
import random
import time
from datetime import datetime, timedelta

# List to store packets
packets = []

# Simulate 5 days of FTP traffic
start_time = datetime(2025, 9, 12, 10, 0, 0)
num_days = 5

for day in range(num_days):
    packets_per_day = random.randint(5, 15)
    for _ in range(packets_per_day):
        ts = start_time + timedelta(days=day, seconds=random.randint(0, 86400))
        src_ip = f"192.168.1.{random.randint(2,254)}"
        dst_ip = f"10.0.0.{random.randint(2,254)}"
        pkt = Ether()/IP(src=src_ip, dst=dst_ip)/TCP(sport=random.randint(1024,65535), dport=21)
        pkt.time = time.mktime(ts.timetuple())
        packets.append(pkt)

# Save to PCAP
pcap_file = "example.pcap"
wrpcap(pcap_file, packets)
print(f"Fake PCAP generated: {pcap_file}")
