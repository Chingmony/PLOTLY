from scapy.all import Ether, IP, TCP, wrpcap
from datetime import datetime, timedelta
import random, time

packets = []

# Start time
start_time = datetime(2013, 1, 11, 15, 0, 0)

# Simulate FTP packets every few seconds with small counts
for i in range(10):  # 10 points in time
    packet_count = random.randint(1, 12)  # counts like in the graph
    for _ in range(packet_count):
        ts = start_time + timedelta(seconds=i*30)  # every 30 seconds
        src_ip = f"192.168.1.{random.randint(2,254)}"
        dst_ip = f"10.0.0.{random.randint(2,254)}"
        pkt = Ether()/IP(src=src_ip, dst=dst_ip)/TCP(sport=random.randint(1024,65535), dport=21)
        pkt.time = time.mktime(ts.timetuple())
        packets.append(pkt)

# Save to PCAP
pcap_file = "example1.pcap"
wrpcap(pcap_file, packets)
print(f"Generated PCAP: {pcap_file} with {len(packets)} FTP packets")
